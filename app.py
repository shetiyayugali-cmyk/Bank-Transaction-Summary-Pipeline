
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, date
import numpy as np

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="FinSight | Financial Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

DB = "bank_transactions.db"

# =====================================================
# PROFESSIONAL UI THEME
# =====================================================

st.markdown("""
<style>

/* ==================================
   GLOBAL THEME
================================== */

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
}

.stApp {
    background: #F3F6FC !important;
    color: #17243A !important;
}

/* Main content */

[data-testid="stMain"] {
    background: #F3F6FC !important;
}

.block-container {
    padding-top: 2rem !important;
    padding-bottom: 2rem !important;
    max-width: 1500px !important;
}

/* ==================================
   SIDEBAR
================================== */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101D35 0%, #172C4A 100%) !important;
    border-right: none !important;
}

[data-testid="stSidebar"] * {
    color: #E8F0FF !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #B7C7E0 !important;
}

/* Sidebar radio buttons */

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: transparent;
    border-radius: 9px;
    padding: 8px 10px;
    margin-bottom: 5px;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #263F60 !important;
}

/* ==================================
   BRAND
================================== */

.brand {
    font-size: 29px;
    font-weight: 800;
    color: #42D6C3 !important;
    letter-spacing: 1px;
}

.brand-small {
    color: #A9BCD7 !important;
    font-size: 10px;
    letter-spacing: 2px;
}

/* ==================================
   HEADINGS
================================== */

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #172B4D !important;
    letter-spacing: -0.8px;
    margin-bottom: 5px;
}

.subtitle {
    color: #64748B !important;
    font-size: 14px;
    margin-bottom: 25px;
}

.section-title {
    font-size: 21px;
    font-weight: 700;
    color: #1E3355 !important;
    margin-top: 24px;
    margin-bottom: 15px;
}

/* ==================================
   KPI CARDS
================================== */

.kpi-card {
    background: #FFFFFF !important;
    border: 1px solid #E3EAF4;
    border-radius: 16px;
    padding: 22px;
    min-height: 145px;
    box-shadow: 0 4px 15px rgba(31, 55, 90, 0.06);
    transition: all 0.2s ease;
}

.kpi-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 9px 22px rgba(31, 55, 90, 0.10);
}

.kpi-label {
    color: #64748B !important;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.8px;
}

.kpi-value {
    color: #172B4D !important;
    font-size: 29px;
    font-weight: 800;
    margin-top: 13px;
}

.kpi-note {
    color: #0D9488 !important;
    font-size: 12px;
    font-weight: 600;
    margin-top: 8px;
}

/* ==================================
   PANELS
================================== */

.panel {
    background: #FFFFFF !important;
    border: 1px solid #E3EAF4;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 4px 15px rgba(31, 55, 90, 0.05);
}

/* ==================================
   INSIGHTS
================================== */

.insight {
    background: #E8F8F4 !important;
    border-left: 5px solid #0D9488;
    padding: 17px;
    border-radius: 9px;
    margin-bottom: 12px;
    color: #155E56 !important;
    font-size: 14px;
}

.warning-insight {
    background: #FFF5E5 !important;
    border-left: 5px solid #E99B25;
    padding: 17px;
    border-radius: 9px;
    margin-bottom: 12px;
    color: #87500C !important;
    font-size: 14px;
}

/* ==================================
   METRIC WIDGETS
================================== */

[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #E1E9F3 !important;
    border-radius: 14px !important;
    padding: 18px !important;
    box-shadow: 0 3px 12px rgba(31, 55, 90, 0.05);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #64748B !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #172B4D !important;
    font-weight: 800 !important;
}

/* ==================================
   INPUTS AND LABELS
================================== */

.stApp label,
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] p {
    color: #263B59 !important;
    font-weight: 600 !important;
}

.stApp input,
.stApp textarea,
.stApp [data-baseweb="select"] > div {
    background: #FFFFFF !important;
    color: #172B4D !important;
    border-color: #D6E0ED !important;
    border-radius: 9px !important;
}

.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #8796AA !important;
}

.stApp [data-baseweb="select"] span {
    color: #172B4D !important;
}

.stApp [data-baseweb="tag"] {
    background: #E4F3FF !important;
}

.stApp [data-baseweb="tag"] span {
    color: #155E9A !important;
}

/* Dropdown menu */

[data-baseweb="popover"],
[data-baseweb="menu"] {
    background: #FFFFFF !important;
}

[data-baseweb="menu"] * {
    color: #172B4D !important;
}

/* ==================================
   BUTTONS
================================== */

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(100deg, #087F8C, #2563EB) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px !important;
    padding: 10px 19px !important;
    font-weight: 700 !important;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: linear-gradient(100deg, #066B76, #1D4ED8) !important;
    color: #FFFFFF !important;
    transform: translateY(-1px);
}

/* ==================================
   DATA TABLE
================================== */

[data-testid="stDataFrame"] {
    background: #FFFFFF !important;
    border: 1px solid #DCE5F0 !important;
    border-radius: 12px !important;
    overflow: hidden;
}

/* ==================================
   ALERTS
================================== */

[data-testid="stAlert"] {
    border-radius: 11px !important;
}

/* ==================================
   DIVIDERS AND FOOTER
================================== */

hr {
    border-color: #DCE5F0 !important;
}

.stApp footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# DATABASE
# =====================================================

def get_connection():

    conn = sqlite3.connect(
        DB,
        check_same_thread=False
    )

    conn.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        transaction_id TEXT PRIMARY KEY,
        transaction_date TEXT,
        description TEXT,
        amount REAL,
        transaction_type TEXT,
        category TEXT,
        source_file TEXT,
        imported_at TEXT
    )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS rejected_records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        transaction_id TEXT,
        original_record TEXT,
        rejection_reason TEXT,
        source_file TEXT,
        rejected_at TEXT
    )
    """)

    conn.commit()

    return conn


conn = get_connection()


# =====================================================
# CATEGORY ENGINE
# =====================================================

CATEGORY_RULES = {

    "Food & Dining": [
        "swiggy", "zomato", "restaurant",
        "cafe", "food", "grocery"
    ],

    "Transportation": [
        "uber", "ola", "metro",
        "bus", "train", "petrol", "fuel"
    ],

    "Shopping": [
        "amazon", "flipkart",
        "shopping", "clothes", "store"
    ],

    "Utilities": [
        "electricity", "water bill",
        "mobile", "internet", "recharge"
    ],

    "Housing": [
        "rent", "landlord"
    ],

    "Healthcare": [
        "hospital", "doctor",
        "pharmacy", "medicine"
    ],

    "Entertainment": [
        "movie", "netflix",
        "spotify", "cinema"
    ],

    "Education": [
        "college", "course",
        "tuition", "books"
    ],

    "Salary": [
        "salary", "payroll", "stipend"
    ],

    "Freelance": [
        "freelance", "client payment",
        "project payment"
    ],

    "Investments": [
        "dividend", "interest",
        "mutual fund", "investment"
    ]
}


def categorize(description, txn_type):

    description = str(description).lower()

    for category, keywords in CATEGORY_RULES.items():

        if any(word in description for word in keywords):
            return category

    return (
        "Other Income"
        if txn_type == "Income"
        else "Other Expense"
    )


# =====================================================
# CSV VALIDATION AND INGESTION
# =====================================================

def process_csv(df, filename):

    required = [
        "transaction_id",
        "date",
        "description",
        "amount",
        "type"
    ]

    df = df.copy()

    df.columns = [
        str(c).strip().lower()
        for c in df.columns
    ]

    missing = [
        c for c in required
        if c not in df.columns
    ]

    if missing:
        return None, None, "Missing columns: " + ", ".join(missing)

    accepted = []
    rejected = []

    existing = set(
        pd.read_sql_query(
            "SELECT transaction_id FROM transactions",
            conn
        )["transaction_id"].astype(str)
    )

    seen = set()

    for _, row in df.iterrows():

        errors = []

        txn_id = str(row["transaction_id"]).strip()
        desc = str(row["description"]).strip()

        if txn_id.lower() in ("", "nan", "none"):
            errors.append("Missing transaction ID")

        if desc.lower() in ("", "nan", "none"):
            errors.append("Missing description")

        txn_date = pd.to_datetime(
            row["date"],
            errors="coerce"
        )

        if pd.isna(txn_date):
            errors.append("Invalid date")

        amount = pd.to_numeric(
            row["amount"],
            errors="coerce"
        )

        if pd.isna(amount):
            errors.append("Invalid amount")

        elif amount <= 0:
            errors.append("Amount must be positive")

        txn_type = str(row["type"]).strip().lower()

        if txn_type not in ["income", "expense"]:
            errors.append("Invalid transaction type")

        if txn_id in seen:
            errors.append("Duplicate in uploaded file")

        elif txn_id in existing:
            errors.append("Duplicate in database")

        if errors:

            rejected.append({
                "transaction_id": txn_id,
                "original_record": str(row.to_dict()),
                "rejection_reason": "; ".join(errors),
                "source_file": filename,
                "rejected_at": datetime.now().isoformat()
            })

            continue

        seen.add(txn_id)

        txn_type = (
            "Income"
            if txn_type == "income"
            else "Expense"
        )

        accepted.append({

            "transaction_id": txn_id,

            "transaction_date":
                txn_date.strftime("%Y-%m-%d"),

            "description": desc,

            "amount": float(amount),

            "transaction_type": txn_type,

            "category": categorize(desc, txn_type),

            "source_file": filename,

            "imported_at": datetime.now().isoformat()
        })

    if rejected:

        pd.DataFrame(rejected).to_sql(
            "rejected_records",
            conn,
            if_exists="append",
            index=False
        )

    if accepted:

        pd.DataFrame(accepted).to_sql(
            "transactions",
            conn,
            if_exists="append",
            index=False
        )

    conn.commit()

    return (
        pd.DataFrame(accepted),
        pd.DataFrame(rejected),
        None
    )


# =====================================================
# DATA ACCESS
# =====================================================

def get_data():

    return pd.read_sql_query(
        "SELECT * FROM transactions",
        conn
    )


def money(value):

    return f"₹{value:,.0f}"


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown(
        '<div class="brand">◈ FINSIGHT</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-small">FINANCIAL INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.caption("WORKSPACE")

    page = st.radio(
        "Navigation",
        [
            "Executive Overview",
            "Transaction Explorer",
            "Spending Intelligence",
            "Budget Monitor",
            "Data Import",
            "Data Quality Center"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("SYSTEM INFORMATION")

    st.markdown(
        "**Database:** SQLite\n\n"
        "**Analytics:** Python + Pandas\n\n"
        "**Interface:** Streamlit"
    )

    st.divider()

    if st.button("Reset Project Database"):

        conn.execute("DELETE FROM transactions")
        conn.execute("DELETE FROM rejected_records")
        conn.commit()

        st.success("Database cleared.")

        st.rerun()

    st.caption("FinSight | Academic Analytics Project")


# =====================================================
# HEADER
# =====================================================

st.markdown(
    '<div class="main-title">Financial Intelligence Platform</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Transaction monitoring · Spending intelligence · Cash flow analytics</div>',
    unsafe_allow_html=True
)

df = get_data()

if not df.empty:

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"]
    )

    df["month"] = df[
        "transaction_date"
    ].dt.strftime("%Y-%m")


# =====================================================
# EXECUTIVE OVERVIEW
# =====================================================

if page == "Executive Overview":

    st.markdown(
        '<div class="section-title">Executive Overview</div>',
        unsafe_allow_html=True
    )

    if df.empty:

        st.info(
            "No records available. Import the sample CSV "
            "from the Data Import section."
        )

    else:

        # Date filters
        c1, c2 = st.columns([1, 3])

        with c1:

            period = st.selectbox(
                "Analysis period",
                ["All time", "Last 30 days", "Last 90 days"]
            )

        filtered = df.copy()

        if period != "All time":

            days = 30 if period == "Last 30 days" else 90

            cutoff = (
                pd.Timestamp.today().normalize()
                - pd.Timedelta(days=days)
            )

            filtered = filtered[
                filtered["transaction_date"] >= cutoff
            ]

        income = filtered.loc[
            filtered.transaction_type == "Income",
            "amount"
        ].sum()

        expense = filtered.loc[
            filtered.transaction_type == "Expense",
            "amount"
        ].sum()

        balance = income - expense

        savings_rate = (
            balance / income * 100
            if income > 0 else 0
        )

        # KPI CARDS

        k1, k2, k3, k4 = st.columns(4)

        cards = [
            ("TOTAL INCOME", money(income), "Money received"),
            ("TOTAL EXPENSES", money(expense), "Money spent"),
            ("NET CASH FLOW", money(balance), "Income minus expenses"),
            ("SAVINGS RATE", f"{savings_rate:.1f}%", "Net cash flow / income")
        ]

        for col, card in zip(
            [k1, k2, k3, k4],
            cards
        ):

            with col:

                st.markdown(
                    f"""
                    <div class="kpi-card">
                        <div class="kpi-label">{card[0]}</div>
                        <div class="kpi-value">{card[1]}</div>
                        <div class="kpi-note">{card[2]}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        st.markdown(
            '<div class="section-title">Cash Flow Performance</div>',
            unsafe_allow_html=True
        )

        monthly = (
            filtered.groupby(
                ["month", "transaction_type"]
            )["amount"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            monthly,
            x="month",
            y="amount",
            color="transaction_type",
            barmode="group",
            color_discrete_map={
                "Income": "#2DD4BF",
                "Expense": "#F59E0B"
            }
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#131F33",
            plot_bgcolor="#131F33",
            font_color="#E5EAF3",
            margin=dict(l=10, r=10, t=20, b=10),
            legend_title_text=""
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        left, right = st.columns(2)

        with left:

            st.markdown(
                '<div class="section-title">Spending Distribution</div>',
                unsafe_allow_html=True
            )

            expense_data = filtered[
                filtered.transaction_type == "Expense"
            ]

            category = (
                expense_data.groupby("category")["amount"]
                .sum()
                .reset_index()
            )

            if not category.empty:

                fig = px.pie(
                    category,
                    names="category",
                    values="amount",
                    hole=0.65
                )

                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="#131F33",
                    font_color="#E5EAF3",
                    margin=dict(l=5, r=5, t=10, b=5)
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        with right:

            st.markdown(
                '<div class="section-title">Recent Activity</div>',
                unsafe_allow_html=True
            )

            recent = filtered.sort_values(
                "transaction_date",
                ascending=False
            ).head(7)

            st.dataframe(
                recent[
                    [
                        "transaction_date",
                        "description",
                        "category",
                        "amount",
                        "transaction_type"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

        # SMART INSIGHTS

        st.markdown(
            '<div class="section-title">Smart Financial Insights</div>',
            unsafe_allow_html=True
        )

        if not category.empty:

            top = category.sort_values(
                "amount",
                ascending=False
            ).iloc[0]

            st.markdown(
                f"""
                <div class="insight">
                    <b>Highest spending category</b><br>
                    {top['category']} accounts for
                    ₹{top['amount']:,.2f} in spending.
                </div>
                """,
                unsafe_allow_html=True
            )

        if savings_rate < 20:

            st.markdown(
                """
                <div class="warning-insight">
                    <b>Cash-flow observation</b><br>
                    Your calculated savings rate is below 20%.
                    Review expenses and consider setting a budget.
                </div>
                """,
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                """
                <div class="insight">
                    <b>Positive cash-flow observation</b><br>
                    Your current net cash-flow ratio is at least 20%.
                </div>
                """,
                unsafe_allow_html=True
            )


# =====================================================
# TRANSACTION EXPLORER
# =====================================================

elif page == "Transaction Explorer":

    st.markdown(
        '<div class="section-title">Transaction Explorer</div>',
        unsafe_allow_html=True
    )

    if df.empty:

        st.info("Import transaction data first.")

    else:

        search = st.text_input(
            "Search by ID or transaction description"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            types = st.multiselect(
                "Transaction type",
                ["Income", "Expense"],
                default=["Income", "Expense"]
            )

        with col2:

            cats = st.multiselect(
                "Category",
                sorted(df.category.unique()),
                default=sorted(df.category.unique())
            )

        with col3:

            start_date = st.date_input(
                "Starting date",
                value=df.transaction_date.min().date()
            )

        result = df[
            df.transaction_type.isin(types)
            & df.category.isin(cats)
            & (df.transaction_date.dt.date >= start_date)
        ]

        if search:

            result = result[
                result.transaction_id.str.contains(
                    search,
                    case=False,
                    na=False
                )
                |
                result.description.str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        st.metric("Matching transactions", len(result))

        st.dataframe(
            result,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Export Filtered Data",
            result.to_csv(index=False).encode(),
            "filtered_transactions.csv",
            "text/csv"
        )


# =====================================================
# SPENDING INTELLIGENCE
# =====================================================

elif page == "Spending Intelligence":

    st.markdown(
        '<div class="section-title">Spending Intelligence</div>',
        unsafe_allow_html=True
    )

    if df.empty:

        st.info("Import data to view analytics.")

    else:

        expense_data = df[
            df.transaction_type == "Expense"
        ].copy()

        if expense_data.empty:

            st.info("No expense transactions found.")

        else:

            category = (
                expense_data.groupby("category")["amount"]
                .sum()
                .reset_index()
                .sort_values("amount", ascending=False)
            )

            total = category.amount.sum()

            category["percentage"] = (
                category.amount / total * 100
            )

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("#### Category Contribution")

                fig = px.treemap(
                    category,
                    path=["category"],
                    values="amount",
                    color="percentage",
                    color_continuous_scale="Teal"
                )

                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="#131F33"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            with col2:

                st.markdown("#### Spending Ranking")

                fig = px.bar(
                    category.sort_values("amount"),
                    x="amount",
                    y="category",
                    orientation="h",
                    text="amount",
                    color="amount",
                    color_continuous_scale="Teal"
                )

                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="#131F33"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            st.markdown("#### Category Analysis")

            st.dataframe(
                category,
                use_container_width=True,
                hide_index=True
            )

            # Anomaly detection using IQR
            q1 = expense_data.amount.quantile(0.25)
            q3 = expense_data.amount.quantile(0.75)
            iqr = q3 - q1

            upper_limit = q3 + (1.5 * iqr)

            anomalies = expense_data[
                expense_data.amount > upper_limit
            ]

            st.markdown("#### Unusually High Transactions")

            st.caption(
                "Statistical screening using the Interquartile Range (IQR) rule."
            )

            if anomalies.empty:

                st.success("No unusually high transactions detected.")

            else:

                st.warning(
                    f"{len(anomalies)} unusually high transaction(s) flagged."
                )

                st.dataframe(
                    anomalies,
                    use_container_width=True,
                    hide_index=True
                )


# =====================================================
# BUDGET MONITOR
# =====================================================

elif page == "Budget Monitor":

    st.markdown(
        '<div class="section-title">Budget Monitoring Centre</div>',
        unsafe_allow_html=True
    )

    if df.empty:

        st.info("Import transactions to monitor your budget.")

    else:

        expense_data = df[
            df.transaction_type == "Expense"
        ]

        if expense_data.empty:

            st.info("No expenses available.")

        else:

            categories = sorted(
                expense_data.category.unique()
            )

            st.caption(
                "Enter an illustrative monthly budget for each category."
            )

            budgets = {}

            for category_name in categories:

                budgets[category_name] = st.number_input(
                    f"{category_name} budget (₹)",
                    min_value=0.0,
                    value=5000.0,
                    step=500.0,
                    key=f"budget_{category_name}"
                )

            selected_month = st.selectbox(
                "Select month",
                sorted(expense_data.transaction_date.dt.strftime(
                    "%Y-%m"
                ).unique())
            )

            month_data = expense_data[
                expense_data.transaction_date.dt.strftime(
                    "%Y-%m"
                ) == selected_month
            ]

            st.markdown("#### Budget Utilization")

            for category_name in categories:

                actual = month_data.loc[
                    month_data.category == category_name,
                    "amount"
                ].sum()

                budget = budgets[category_name]

                percentage = (
                    actual / budget * 100
                    if budget > 0 else 0
                )

                st.write(
                    f"**{category_name}** — "
                    f"₹{actual:,.2f} / ₹{budget:,.2f}"
                )

                st.progress(
                    min(percentage / 100, 1.0)
                )

                if budget > 0 and actual > budget:

                    st.warning(
                        f"Budget exceeded by ₹{actual - budget:,.2f}"
                    )

                elif budget > 0:

                    st.caption(
                        f"{percentage:.1f}% of budget used"
                    )

                else:

                    st.caption("No budget limit set.")


# =====================================================
# DATA IMPORT
# =====================================================

elif page == "Data Import":

    st.markdown(
        '<div class="section-title">Data Ingestion Centre</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="panel">Upload synthetic transaction CSV data. '
        'The validation engine will check each record before storage.</div>',
        unsafe_allow_html=True
    )

    uploaded = st.file_uploader(
        "Upload transaction CSV",
        type=["csv"]
    )

    if uploaded:

        try:

            preview = pd.read_csv(uploaded)

            st.markdown("#### Data Preview")

            st.dataframe(
                preview.head(10),
                use_container_width=True
            )

            if st.button(
                "Run Validation & Import",
                type="primary"
            ):

                valid, rejected, error = process_csv(
                    preview,
                    uploaded.name
                )

                if error:

                    st.error(error)

                else:

                    a, b = st.columns(2)

                    a.metric(
                        "Accepted Records",
                        len(valid)
                    )

                    b.metric(
                        "Rejected Records",
                        len(rejected)
                    )

                    st.success(
                        "Data processing completed."
                    )

        except Exception as e:

            st.error(f"Unable to process file: {e}")


# =====================================================
# DATA QUALITY CENTER
# =====================================================

elif page == "Data Quality Center":

    st.markdown(
        '<div class="section-title">Data Quality & Audit Centre</div>',
        unsafe_allow_html=True
    )

    accepted = get_data()

    rejected = pd.read_sql_query(
        "SELECT * FROM rejected_records ORDER BY id DESC",
        conn
    )

    a, b, c = st.columns(3)

    a.metric("Accepted Records", len(accepted))
    b.metric("Rejected Records", len(rejected))

    duplicates = (
        accepted.transaction_id.duplicated().sum()
        if not accepted.empty else 0
    )

    c.metric("Duplicate IDs in Database", duplicates)

    st.markdown("#### Rejected Record Audit Trail")

    if rejected.empty:

        st.success("No rejected records.")

    else:

        st.dataframe(
            rejected,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Export Rejected Records",
            rejected.to_csv(index=False).encode(),
            "rejected_audit.csv",
            "text/csv"
        )

    st.markdown("#### Processed Database Records")

    st.dataframe(
        accepted,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "FINSIGHT | Financial Intelligence Platform | "
    "Educational Project | Synthetic Data Only"
)
