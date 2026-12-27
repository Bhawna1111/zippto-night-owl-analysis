import json
import time
import threading
from collections import deque
from pathlib import Path

import pandas as pd
import duckdb
import sqlglot
from sqlglot import exp

import streamlit as st
from google import genai
from google.genai import types


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

MODEL = "gemini-3.5-flash-lite"

DATA_DIR = Path(__file__).resolve().parent / "data"

MAX_QUESTION_LENGTH = 500
MAX_RESULT_ROWS = 50
MAX_SESSION_QUESTIONS = 5
MAX_HOURLY_QUESTIONS = 15

ALLOWED_TABLES = {
    "performance",
    "repeat_metrics",
    "store_weekly",
    "experiment_summary",
    "statistical_tests",
    "weekly_experiment_metrics",
    "weekly_treatment_lift",
    "break_even_analysis",
    "customer_value_summary",
    "daytime_segment_summary",
    "forecast_break_even",
    "forecast_business_scenarios",
    "four_week_demand_forecast"
}

ALLOWED_FUNCTIONS = {
    "SUM", "AVG", "COUNT", "MIN", "MAX",
    "ROUND", "ABS", "COALESCE", "NULLIF",
    "CAST", "TRY_CAST", "LOWER", "UPPER",
    "TRIM", "IF", "CASE", "CEIL", "FLOOR",
    "ROW_NUMBER", "RANK", "DENSE_RANK",
    "LAG", "LEAD", "STDDEV", "STDDEV_POP",
    "VARIANCE", "GREATEST", "LEAST",
    "AND", "OR", "NOT"
}


# --------------------------------------------------
# DATABASE
# --------------------------------------------------

def create_database():

    connection = duckdb.connect(
        database=":memory:",
        config={
            "enable_external_access": "false",
            "autoinstall_known_extensions": "false",
            "autoload_known_extensions": "false",
            "memory_limit": "256MB",
            "threads": "2"
        }
    )

    try:
        for table in sorted(ALLOWED_TABLES):

            file_path = DATA_DIR / f"{table}.csv"

            df = pd.read_csv(file_path)

            connection.register("temporary_data", df)

            connection.execute(
                f'CREATE TABLE "{table}" AS '
                'SELECT * FROM temporary_data'
            )

            connection.unregister("temporary_data")

        connection.execute("SET lock_configuration = true")

        return connection

    except Exception:
        connection.close()
        raise


def get_database_schema(connection):

    schema = {}

    for table in sorted(ALLOWED_TABLES):

        columns = connection.execute(
            f'DESCRIBE "{table}"'
        ).fetchdf()

        schema[table] = dict(
            zip(
                columns["column_name"],
                columns["column_type"]
            )
        )

    return schema


# --------------------------------------------------
# SQL VALIDATION
# --------------------------------------------------

def validate_sql(sql):

    statements = sqlglot.parse(
        sql,
        read="duckdb"
    )

    if len(statements) != 1:
        raise ValueError(
            "Only one SQL statement is permitted."
        )

    tree = statements[0]

    if not isinstance(tree, exp.Select):
        raise ValueError(
            "Only SELECT queries are permitted."
        )

    nodes = list(tree.walk())

    if len(nodes) > 250:
        raise ValueError("Query is too complex.")

    if sum(
        isinstance(node, exp.Select)
        for node in nodes
    ) != 1:
        raise ValueError(
            "Nested queries are not permitted."
        )

    for node in nodes:

        if isinstance(
            node,
            (
                exp.Join,
                exp.Subquery,
                exp.CTE,
                exp.Into,
                exp.Union
            )
        ):
            raise ValueError(
                "Unsupported SQL operation."
            )

        if isinstance(node, exp.Func):

            if isinstance(node, exp.Anonymous):
                name = node.name.upper()
            else:
                name = node.sql_name().upper()

            if name not in ALLOWED_FUNCTIONS:
                raise ValueError(
                    f"Unsupported function: {name}"
                )

    tables = list(tree.find_all(exp.Table))

    if len(tables) != 1:
        raise ValueError(
            "Exactly one approved table is required."
        )

    for table in tables:

        if not isinstance(table.this, exp.Identifier):
            raise ValueError(
                "Table functions are not permitted."
            )

        if table.db or table.catalog:
            raise ValueError(
                "External schemas are not permitted."
            )

        if table.name.lower() not in ALLOWED_TABLES:
            raise ValueError(
                "Unauthorized database table."
            )

    return tree.sql(dialect="duckdb")


def execute_safe_query(connection, sql):

    safe_sql = validate_sql(sql)

    timer = threading.Timer(
        10.0,
        connection.interrupt
    )

    timer.start()

    try:

        result = connection.execute(
            f"SELECT * FROM ({safe_sql}) AS result "
            f"LIMIT {MAX_RESULT_ROWS + 1}"
        ).fetchdf()

    finally:
        timer.cancel()
        timer.join()

    truncated = len(result) > MAX_RESULT_ROWS

    return (
        result.head(MAX_RESULT_ROWS),
        truncated,
        safe_sql
    )


# --------------------------------------------------
# BUSINESS CONTEXT
# --------------------------------------------------

BUSINESS_CONTEXT = """
You are a business data analyst for Zippto,
an online grocery delivery company.

The objective is to evaluate the profitability
of its Night Owl delivery service.

DATA DEFINITIONS:

- Night means 00:00 to 04:00 IST.
- Night delivery launched on 28 September 2026.
- Weeks 1-8 are pre-launch.
- Weeks 9-16 are post-launch.
- All historical analysis uses cleaned delivered orders.
- Monetary values are in Indian rupees.

Use post-launch data by default unless the user
requests another period.

PERFORMANCE TABLE:

Each row contains aggregated orders for a
city, store, week, hour and experiment group.

Use SUM(total_orders) for order counts.

Gross GMV = SUM(gross_gmv).

Net GMV = SUM(net_gmv).

AOV = SUM(gross_gmv) /
NULLIF(SUM(total_orders), 0).

Contribution margin = SUM(total_cm).

Contribution margin per order = SUM(total_cm) /
NULLIF(SUM(total_orders), 0).

On-time percentage = 100 * SUM(on_time_orders) /
NULLIF(SUM(total_orders), 0).

Refund percentage = 100 * SUM(total_refunds) /
NULLIF(SUM(gross_gmv), 0).

Do not average previously calculated percentages
or per-order metrics when aggregating orders.

REPEAT METRICS TABLE:

This table already contains exact repeat customer
counts and rates for combinations of city,
hour_band, experiment_group, start_week and end_week.

active_customers means customers who placed
at least one order in the selected scope.

repeat_customers means customers who placed
at least two orders in the selected scope.

repeat_rate_pct is the exact repeat percentage.

For overall post-launch night repeat rate, use:

city = 'All'
AND hour_band = 'Night'
AND experiment_group = 'All'
AND start_week = 9
AND end_week = 16

Always select the matching scope.
Do not sum overlapping repeat metric rows.

EXPERIMENT:

The free_delivery and control groups were
randomly assigned.

Experiment_summary contains intent-to-treat
results including customers with zero orders.

Statistical_tests contains effects, confidence
intervals, p-values and significance.

Weekly_treatment_lift contains the promotional
effect over time.

FORECAST:

Forecast tables contain four-week projections
and hypothetical profitability scenarios.

These are estimates, not guaranteed outcomes.

HYPOTHETICAL QUESTIONS:

Hypothetical financial calculations are supported
when the required historical quantities exist.

For example, if delivery fees increase by X INR:

Revised margin =
SUM(total_cm) + X * SUM(total_orders).

If packaging costs increase by X INR:

Revised margin =
SUM(total_cm) - X * SUM(total_orders).

Assume demand and other costs remain constant,
unless another explicit assumption is supplied.

Clearly distinguish scenarios from actual results.

LIMITATIONS:

Do not invent missing information.
Do not calculate unsupported customer-level metrics.
Do not claim an association establishes causation.
Do not invent statistical significance.
"""


# --------------------------------------------------
# GEMINI SQL GENERATION
# --------------------------------------------------

def generate_sql(client, question, schema):

    prompt = f"""
{BUSINESS_CONTEXT}

DATABASE SCHEMA:

{json.dumps(schema, indent=2)}

USER QUESTION:

{question}

Generate one DuckDB SELECT query that answers
the analytical question.

RULES:

- Use only tables and columns in the schema.
- Use only one table per query.
- Do not use joins, CTEs or subqueries.
- Do not use external files or table functions.
- Use the correct city and period filters.
- Return supported=false if the question cannot
  be answered using the available data.

Return only a JSON object with this structure:

{{
    "supported": true,
    "sql": "SELECT ...",
    "explanation": "Brief calculation explanation"
}}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.1,
            response_mime_type="application/json",
            max_output_tokens=1500
        )
    )

    plan = json.loads(response.text)

    if not isinstance(plan.get("supported"), bool):
        raise ValueError("Invalid AI query plan.")

    if plan["supported"]:

        if not isinstance(plan.get("sql"), str):
            raise ValueError("Invalid generated SQL.")

    return plan


# --------------------------------------------------
# BUSINESS ANSWER GENERATION
# --------------------------------------------------

def generate_business_answer(
    client,
    question,
    plan,
    result,
    truncated=False
):

    records = result.to_json(
        orient="records",
        date_format="iso"
    )

    prompt = f"""
{BUSINESS_CONTEXT}

USER QUESTION:
{question}

EXECUTED SQL:
{plan["sql"]}

CALCULATION:
{plan.get("explanation", "")}

ACTUAL DATABASE RESULTS:
{records}

RESULT TRUNCATED:
{truncated}

Answer the user's question using the actual
database results.

Requirements:

1. Give the direct answer first.
2. Present important numbers clearly.
3. Explain what the results mean in simple language.
4. Include business implications when relevant.
5. State assumptions and limitations.
6. Mention the analysis scope and source table.

Do not invent numbers or additional findings.

If results are truncated, make this clear.

Avoid unnecessary repetition and lengthy explanations.

Use readable Markdown.
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2,
            max_output_tokens=1800
        )
    )

    if not response.text:
        raise ValueError("Empty AI response.")

    return response.text


# --------------------------------------------------
# COMPLETE QUESTION-ANSWER PIPELINE
# --------------------------------------------------

def answer_with_ai(question, api_key):

    client = genai.Client(api_key=api_key)

    connection = create_database()

    try:

        schema = get_database_schema(connection)

        plan = generate_sql(
            client,
            question,
            schema
        )

        if not plan["supported"]:

            return {
                "answer": (
                    "I cannot reliably answer this question "
                    "using the available Zippto dataset.\n\n"
                    + str(plan.get("explanation", ""))
                ),
                "sql": None
            }

        result, truncated, safe_sql = execute_safe_query(
            connection,
            plan["sql"]
        )

        if result.empty:

            return {
                "answer": (
                    "No matching data was found for "
                    "the requested conditions."
                ),
                "sql": safe_sql
            }

        plan["sql"] = safe_sql

        answer = generate_business_answer(
            client,
            question,
            plan,
            result,
            truncated
        )

        return {
            "answer": answer,
            "sql": safe_sql
        }

    finally:
        connection.close()


# --------------------------------------------------
# API USAGE LIMIT
# --------------------------------------------------

@st.cache_resource
def get_rate_limiter():

    return {
        "lock": threading.Lock(),
        "requests": deque()
    }


def reserve_request():

    limiter = get_rate_limiter()

    now = time.monotonic()

    with limiter["lock"]:

        requests = limiter["requests"]

        while requests and now - requests[0] >= 3600:
            requests.popleft()

        if len(requests) >= MAX_HOURLY_QUESTIONS:
            return False

        requests.append(now)

        return True


# --------------------------------------------------
# STREAMLIT CHAT INTERFACE
# --------------------------------------------------

def render_chatbot():

    st.header("Ask Your Data — AI Analyst")

    st.caption(
        "Ask business questions about Zippto. "
        "Gemini generates SQL, DuckDB calculates "
        "the results, and AI explains the findings."
    )

    try:
        api_key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        api_key = ""

    if not api_key:

        st.info(
            "The AI assistant is currently unavailable. "
            "All dashboard analytics remain accessible."
        )

        return

    with st.expander("Example questions"):

        st.markdown("""
        - Which city has the lowest night margin per order?
        - Did free delivery improve profitability?
        - What is the night repeat customer rate?
        - What is the four-week demand forecast?
        - What happens if packaging costs increase by ₹5?
        - What happens if Hyderabad increases its
          night delivery fee by ₹10?
        """)

    st.caption(
        "Answers use historical and forecast project data. "
        "Hypothetical calculations depend on assumptions. "
        "AI-generated analysis should be verified."
    )

    if "ai_messages" not in st.session_state:
        st.session_state.ai_messages = []

    if "ai_request_count" not in st.session_state:
        st.session_state.ai_request_count = 0

    if st.button("Clear conversation", key="clear_ai_chat"):
        st.session_state.ai_messages = []

    for message in st.session_state.ai_messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("sql"):

                with st.expander("View executed SQL"):
                    st.code(message["sql"], language="sql")

    remaining = max(
        0,
        MAX_SESSION_QUESTIONS -
        st.session_state.ai_request_count
    )

    st.caption(
        f"Remaining questions in this session: {remaining}"
    )

    question = st.chat_input(
        "Ask a question about Zippto...",
        key="zippto_ai_question",
        max_chars=MAX_QUESTION_LENGTH,
        disabled=(remaining == 0)
    )

    if not question:
        return

    question = question.strip()

    if not question:
        return

    if not reserve_request():

        st.warning(
            "The shared AI usage limit has been reached. "
            "Please try again later."
        )

        return

    st.session_state.ai_request_count += 1

    st.session_state.ai_messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Analyzing Zippto data..."):

            try:

                result = answer_with_ai(
                    question,
                    api_key
                )

            except Exception:

                result = {
                    "answer": (
                        "I could not complete this analysis. "
                        "The question may require unsupported "
                        "calculations, or the AI service may "
                        "be temporarily unavailable."
                    ),
                    "sql": None
                }

        st.markdown(result["answer"])

        if result["sql"]:

            with st.expander("View executed SQL"):

                st.code(
                    result["sql"],
                    language="sql"
                )

    st.session_state.ai_messages.append({
        "role": "assistant",
        "content": result["answer"],
        "sql": result["sql"]
    })