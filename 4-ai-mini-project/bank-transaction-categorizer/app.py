
import streamlit as st
import pandas as pd
import os
import json
import hashlib
import re

from dotenv import load_dotenv
from groq import Groq

# --------------------------------------------------
# BASE DIRECTORY AND ENVIRONMENT
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

load_dotenv(os.path.join(BASE_DIR, ".env"))


# --------------------------------------------------
# SECURE API KEY LOADING
# --------------------------------------------------

def get_api_key():

    try:
        api_key = st.secrets.get("GROQ_API_KEY")
    except Exception:
        api_key = None

    return api_key or os.getenv("GROQ_API_KEY")


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Bank Transaction Categorizer",
    page_icon="💳",
    layout="wide"
)

CATEGORIES = [
    "Food", "Rent", "Shopping",
    "Salary", "Transfer", "EMI", "Other"
]

MODEL = "openai/gpt-oss-20b"


# --------------------------------------------------
# LOAD SAMPLE DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    data_path = os.path.join(
        BASE_DIR, "data", "bank_transactions.csv"
    )

    return pd.read_csv(data_path)


# --------------------------------------------------
# VALIDATE CSV DATA
# --------------------------------------------------

def validate_data(df):

    required = [
        "txn_date", "narration",
        "debit", "credit", "balance"
    ]

    if df.empty:
        raise ValueError("The CSV file is empty.")

    missing = set(required) - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {', '.join(sorted(missing))}"
        )

    df = df.copy()

    df["narration"] = (
        df["narration"]
        .fillna("")
        .astype(str)
        .str.strip()
    )

    if (df["narration"] == "").any():
        raise ValueError("Missing transaction narration found.")

    df["txn_date"] = pd.to_datetime(
        df["txn_date"],
        errors="coerce"
    )

    if df["txn_date"].isna().any():
        raise ValueError("Invalid transaction date found.")

    for col in ["debit", "credit", "balance"]:

        original = df[col]

        converted = pd.to_numeric(
            original,
            errors="coerce"
        )

        invalid = (
            converted.isna()
            & original.notna()
            & original.astype(str).str.strip().ne("")
        )

        if invalid.any():
            raise ValueError(
                f"Invalid numeric value in {col} column."
            )

        df[col] = converted

    df["debit"] = df["debit"].fillna(0)
    df["credit"] = df["credit"].fillna(0)

    if df["balance"].isna().any():
        raise ValueError("Missing or invalid balance value found.")

    if (df[["debit", "credit"]] < 0).any().any():
        raise ValueError("Negative transaction amounts are invalid.")

    has_debit = df["debit"] > 0
    has_credit = df["credit"] > 0

    if (has_debit == has_credit).any():
        raise ValueError(
            "Each transaction must have either debit or credit, not both."
        )

    return df.reset_index(drop=True)


# --------------------------------------------------
# MASK SENSITIVE INFORMATION
# --------------------------------------------------

def mask_sensitive_information(text):

    text = str(text)

    text = re.sub(
        r"\b\d{8,}\b",
        "[MASKED]",
        text
    )

    text = re.sub(
        r"\b\d{4}[- ]\d{4}[- ]\d{4,}\b",
        "[MASKED]",
        text
    )

    return text


# --------------------------------------------------
# HIGHLIGHT TRANSACTIONS NEEDING REVIEW
# --------------------------------------------------

def highlight_review_rows(row):

    if row["status"] == "Needs review":

        return [
            "background-color: #fff3cd; color: #664d03"
        ] * len(row)

    return [""] * len(row)


def display_transaction_table(data):

    styled_data = data.style.apply(
        highlight_review_rows,
        axis=1
    )

    st.dataframe(
        styled_data,
        use_container_width=True
    )


# --------------------------------------------------
# GROQ AI CATEGORIZATION
# --------------------------------------------------

def categorize_transactions(df):

    api_key = get_api_key()

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing from Streamlit Secrets or .env."
        )

    client = Groq(api_key=api_key)

    prompt_path = os.path.join(
        BASE_DIR, "prompts", "categorization_prompt.txt"
    )

    with open(
        prompt_path,
        "r",
        encoding="utf-8"
    ) as file:

        system_prompt = file.read()

    results = []

    for start in range(0, len(df), 20):

        batch = df.iloc[start:start + 20]

        transactions = []

        for index, row in batch.iterrows():

            transactions.append({
                "txn_index": int(index),
                "narration": mask_sensitive_information(
                    row["narration"]
                ),
                "debit": float(row["debit"]),
                "credit": float(row["credit"])
            })

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": json.dumps({
                        "transactions": transactions,
                        "allowed_categories": CATEGORIES
                    })
                }
            ],
            response_format={"type": "json_object"},
            temperature=0
        )

        content = response.choices[0].message.content

        if not content:
            raise ValueError("AI returned an empty response.")

        try:
            result = json.loads(content)

        except json.JSONDecodeError:
            raise ValueError("AI returned invalid JSON.")

        if not isinstance(result, dict):
            raise ValueError("AI response must be a JSON object.")

        batch_results = result.get("categories")

        if not isinstance(batch_results, list):
            raise ValueError("Invalid AI JSON structure.")

        expected_indexes = set(batch.index.tolist())
        received_indexes = set()

        for item in batch_results:

            if not isinstance(item, dict):
                raise ValueError("Invalid transaction result.")

            txn_index = item.get("txn_index")
            category = item.get("category")
            confidence = item.get("confidence")

            if isinstance(txn_index, bool) or not isinstance(txn_index, int):
                raise ValueError("Invalid transaction index.")

            if txn_index not in expected_indexes:
                raise ValueError("Unexpected transaction index.")

            if txn_index in received_indexes:
                raise ValueError("Duplicate transaction index.")

            if category not in CATEGORIES:
                raise ValueError("Invalid transaction category.")

            if isinstance(confidence, bool) or not isinstance(
                confidence, (int, float)
            ):
                raise ValueError("Invalid confidence score.")

            if not 0 <= confidence <= 1:
                raise ValueError("Confidence must be between 0 and 1.")

            received_indexes.add(txn_index)

            results.append({
                "txn_index": txn_index,
                "category": category,
                "confidence": float(confidence)
            })

        if received_indexes != expected_indexes:
            raise ValueError("AI omitted one or more transactions.")

    results.sort(key=lambda x: x["txn_index"])

    return results


# --------------------------------------------------
# MONTHLY FINANCIAL CALCULATIONS
# --------------------------------------------------

def calculate_monthly_finances(df):

    approved = df[
        df["status"] == "Approved"
    ].copy()

    if approved.empty:

        return pd.DataFrame(
            columns=["month", "income", "spending", "savings"]
        )

    approved["month"] = (
        approved["txn_date"].dt.to_period("M").astype(str)
    )

    monthly = (
        approved.groupby("month")
        .agg(
            income=("credit", "sum"),
            spending=("debit", "sum")
        )
        .reset_index()
    )

    monthly["savings"] = (
        monthly["income"] - monthly["spending"]
    )

    return monthly


# --------------------------------------------------
# AI MONTHLY SPENDING INSIGHT
# --------------------------------------------------

def generate_monthly_insight(month_summary, category_summary):

    api_key = get_api_key()

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing from Streamlit Secrets or .env."
        )

    client = Groq(api_key=api_key)

    prompt_path = os.path.join(
        BASE_DIR, "prompts", "insights_prompt.txt"
    )

    with open(
        prompt_path,
        "r",
        encoding="utf-8"
    ) as file:

        system_prompt = file.read()

    insight_data = {
        "month": month_summary["month"],
        "income": float(month_summary["income"]),
        "spending": float(month_summary["spending"]),
        "savings": float(month_summary["savings"]),
        "category_spending": [
            {
                "category": row["category"],
                "amount": float(row["debit"])
            }
            for _, row in category_summary.iterrows()
            if row["debit"] > 0
        ]
    }

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": json.dumps(insight_data)
            }
        ],
        temperature=0.3
    )

    content = response.choices[0].message.content

    if not content or not content.strip():
        raise ValueError("AI returned an empty insight.")

    return content.strip()


# --------------------------------------------------
# APPLICATION TITLE
# --------------------------------------------------

st.title("💳 AI Bank Transaction Categorizer")
st.caption("AI-powered personal finance analysis")


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    ["Dashboard", "Transactions", "Insights"]
)

threshold = st.sidebar.slider(
    "Confidence Threshold",
    min_value=0.0,
    max_value=1.0,
    value=0.70,
    step=0.05
)

st.sidebar.caption(
    "Transactions below this confidence score need manual review."
)


# --------------------------------------------------
# CSV UPLOAD AND VALIDATION
# --------------------------------------------------

st.subheader("📂 Upload Bank Statement")

uploaded_file = st.file_uploader(
    "Choose a bank transaction CSV file",
    type=["csv"]
)

try:

    if uploaded_file is not None:

        df = pd.read_csv(uploaded_file)
        st.success(f"Uploaded: {uploaded_file.name}")

    else:

        df = load_data()
        st.info("Using the sample bank transaction dataset.")

    df = validate_data(df)

    dataset_signature = hashlib.sha256(
        df.to_csv(index=False).encode("utf-8")
    ).hexdigest()

    st.subheader("CSV Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

    st.caption(f"Total transactions loaded: {len(df)}")

except pd.errors.EmptyDataError:

    st.error("The uploaded CSV file is empty.")
    st.stop()

except Exception as error:

    st.error(f"Dataset error: {error}")
    st.stop()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "dataset_signature" not in st.session_state:

    st.session_state.dataset_signature = None

if st.session_state.dataset_signature != dataset_signature:

    st.session_state.categorized_df = None
    st.session_state.monthly_insights = {}
    st.session_state.dataset_signature = dataset_signature

if "categorized_df" not in st.session_state:

    st.session_state.categorized_df = None

if "monthly_insights" not in st.session_state:

    st.session_state.monthly_insights = {}


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.subheader("Financial Overview")

    if st.button("🤖 Categorize Transactions with AI"):

        try:

            with st.spinner("AI is analyzing transactions..."):

                ai_results = categorize_transactions(df)

                ai_df = pd.DataFrame(ai_results)

                categorized = df.copy()

                categorized["category"] = ai_df["category"].values
                categorized["confidence"] = ai_df["confidence"].values

                categorized["status"] = categorized[
                    "confidence"
                ].apply(
                    lambda score:
                    "Approved" if score >= threshold
                    else "Needs review"
                )

                st.session_state.categorized_df = categorized

            st.success("Categorization completed!")

        except Exception as error:

            st.error(f"AI categorization failed: {error}")

    if st.session_state.categorized_df is None:

        st.info("Click the AI button to categorize transactions.")

    else:

        categorized = st.session_state.categorized_df.copy()

        categorized["status"] = categorized[
            "confidence"
        ].apply(
            lambda score:
            "Approved" if score >= threshold
            else "Needs review"
        )

        review_count = (
            categorized["status"] == "Needs review"
        ).sum()

        approved_count = (
            categorized["status"] == "Approved"
        ).sum()

        col1, col2 = st.columns(2)

        col1.metric("Transactions Approved", approved_count)
        col2.metric("Transactions Needing Review", review_count)

        if review_count > 0:

            st.warning(
                f"⚠️ {review_count} transactions need manual review. "
                "They are highlighted in amber below."
            )

        else:

            st.success("All transactions passed the confidence threshold.")

        st.subheader("Monthly Financial Summary")

        monthly = calculate_monthly_finances(categorized)

        if monthly.empty:

            st.warning("No approved transactions available.")

        else:

            st.dataframe(monthly, use_container_width=True)

            selected_month = st.selectbox(
                "Select Month",
                monthly["month"].tolist()
            )

            selected = monthly[
                monthly["month"] == selected_month
            ].iloc[0]

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Monthly Income",
                f"₹{selected['income']:,.2f}"
            )

            col2.metric(
                "Monthly Spending",
                f"₹{selected['spending']:,.2f}"
            )

            col3.metric(
                "Monthly Savings",
                f"₹{selected['savings']:,.2f}"
            )

            st.subheader("Monthly Income vs Spending")

            st.bar_chart(
                monthly.set_index("month")[["income", "spending"]]
            )

        st.subheader("Categorized Transactions")

        display_transaction_table(categorized)

        st.download_button(
            "Download Categorized CSV",
            data=categorized.to_csv(index=False),
            file_name="categorized_transactions.csv",
            mime="text/csv"
        )


# --------------------------------------------------
# TRANSACTIONS
# --------------------------------------------------

elif page == "Transactions":

    st.subheader("Transaction Details")

    if st.session_state.categorized_df is None:

        st.warning("Categorize transactions first.")

    else:

        categorized = st.session_state.categorized_df.copy()

        categorized["status"] = categorized[
            "confidence"
        ].apply(
            lambda score:
            "Approved" if score >= threshold
            else "Needs review"
        )

        filter_status = st.selectbox(
            "Filter Transactions",
            ["All", "Approved", "Needs review"]
        )

        if filter_status != "All":

            categorized = categorized[
                categorized["status"] == filter_status
            ]

        review_count = (
            categorized["status"] == "Needs review"
        ).sum()

        if review_count > 0:

            st.warning(
                f"{review_count} transactions require manual review."
            )

        display_transaction_table(categorized)


# --------------------------------------------------
# INSIGHTS
# --------------------------------------------------

elif page == "Insights":

    st.subheader("Financial Insights")

    if st.session_state.categorized_df is None:

        st.warning("Categorize transactions first.")

    else:

        categorized = st.session_state.categorized_df.copy()

        categorized["status"] = categorized[
            "confidence"
        ].apply(
            lambda score:
            "Approved" if score >= threshold
            else "Needs review"
        )

        approved = categorized[
            categorized["status"] == "Approved"
        ].copy()

        monthly = calculate_monthly_finances(categorized)

        if monthly.empty:

            st.warning("No approved transactions available.")

        else:

            st.subheader("Monthly Financial Summary")

            selected_month = st.selectbox(
                "Choose a month for AI insights",
                monthly["month"].tolist(),
                key="insight_month"
            )

            selected = monthly[
                monthly["month"] == selected_month
            ].iloc[0]

            month_transactions = approved[
                approved["txn_date"].dt.to_period("M").astype(str)
                == selected_month
            ]

            category_summary = (
                month_transactions.groupby("category")
                .agg(debit=("debit", "sum"))
                .reset_index()
                .sort_values("debit", ascending=False)
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Monthly Income",
                f"₹{selected['income']:,.2f}"
            )

            col2.metric(
                "Monthly Spending",
                f"₹{selected['spending']:,.2f}"
            )

            col3.metric(
                "Monthly Savings",
                f"₹{selected['savings']:,.2f}"
            )

            st.subheader("Category-wise Spending")

            st.bar_chart(
                category_summary.set_index("category")["debit"]
            )

            st.dataframe(
                category_summary,
                use_container_width=True
            )

            insight_payload = {
                "month": selected_month,
                "income": float(selected["income"]),
                "spending": float(selected["spending"]),
                "savings": float(selected["savings"]),
                "categories": category_summary.to_dict("records")
            }

            insight_key = hashlib.sha256(
                json.dumps(
                    insight_payload,
                    sort_keys=True
                ).encode("utf-8")
            ).hexdigest()

            if st.button("✨ Generate AI Monthly Insight"):

                try:

                    with st.spinner("AI is analyzing monthly spending..."):

                        insight = generate_monthly_insight(
                            selected,
                            category_summary
                        )

                        st.session_state.monthly_insights[
                            insight_key
                        ] = insight

                except Exception as error:

                    st.error(f"Insight generation failed: {error}")

            if insight_key in st.session_state.monthly_insights:

                st.subheader("🤖 AI Spending Analysis")

                st.write(
                    st.session_state.monthly_insights[insight_key]
                )

            st.caption(
                "Financial totals are calculated using Pandas. "
                "Groq AI is used only to explain spending patterns."
            )

        st.write(
            f"Approved transactions: {len(approved)}"
        )

        st.write(
            f"Transactions requiring review: "
            f"{len(categorized) - len(approved)}"
        )
