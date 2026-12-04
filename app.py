
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pymongo import MongoClient

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Financial Fraud Detection",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F4F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101827 0%, #17243A 100%);
    border-right: 1px solid rgba(148, 163, 184, 0.12);
}

[data-testid="stSidebar"] * {
    color: #F8FAFC;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #AAB8CC;
}

/* Sidebar navigation: hilangkan radio button/titik bawaan */
[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    display: none;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] > label {
    background: transparent;
    border: 1px solid transparent;
    border-radius: 11px;
    padding: 11px 13px;
    margin: 0;
    transition: all 0.2s ease;
    cursor: pointer;
}

/* Hilangkan semua bentuk indikator radio pada berbagai versi Streamlit */
[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] input[type="radio"],
[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label > div:first-child,
[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label > span:first-child,
[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label svg,
[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label [data-testid="stRadioButton"] {
    display: none !important;
    visibility: hidden !important;
    width: 0 !important;
    min-width: 0 !important;
    height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] > label {
    display: flex !important;
    align-items: center !important;
    gap: 0 !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] > label p {
    color: #B8C4D6 !important;
    font-weight: 600;
    font-size: 14px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] > label:has(input:checked) {
    background: linear-gradient(90deg, rgba(37, 99, 235, 0.30), rgba(37, 99, 235, 0.12));
    border: 1px solid rgba(96, 165, 250, 0.28);
    box-shadow: inset 3px 0 0 #60A5FA;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] > label:has(input:checked) p {
    color: #FFFFFF !important;
    font-weight: 700;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] > label:hover {
    background: rgba(148, 163, 184, 0.12);
    border-color: rgba(148, 163, 184, 0.15);
}

[data-testid="stSidebar"] [data-testid="stButton"] button {
    background: #2563EB;
    color: white !important;
    border: 0;
    border-radius: 10px;
    font-weight: 600;
    padding: 10px;
}

[data-testid="stSidebar"] [data-testid="stButton"] button:hover {
    background: #1D4ED8;
    border: 0;
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E5EAF2;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04);
}

[data-testid="stMetricLabel"] {
    color: #64748B;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #0F172A;
    font-weight: 800;
    width: 100% !important;
    max-width: 100% !important;
    overflow: visible !important;
    text-overflow: clip !important;
    white-space: normal !important;
}

/* Angka KPI panjang dibungkus ke baris berikutnya, bukan dipotong menjadi ... */
[data-testid="stMetricValue"] > div,
[data-testid="stMetricValue"] > div > div {
    display: block !important;
    width: 100% !important;
    max-width: 100% !important;
    overflow: visible !important;
    text-overflow: clip !important;
    white-space: normal !important;
    overflow-wrap: anywhere !important;
    word-break: break-word !important;
    font-size: clamp(14px, 1.35vw, 23px) !important;
    line-height: 1.2 !important;
}

[data-testid="stMetricDelta"] {
    font-size: 12px;
}

h1, h2, h3 {
    color: #0F172A;
    font-weight: 700;
}

.section-caption {
    color: #64748B;
    font-size: 14px;
    margin-top: -10px;
}

.dashboard-card {
    background: white;
    padding: 20px;
    border: 1px solid #E5EAF2;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04);
}

.small-label {
    color: #64748B;
    font-size: 13px;
    font-weight: 600;
}

div[data-testid="stPlotlyChart"] {
    background: white;
    border: 1px solid #E5EAF2;
    border-radius: 14px;
    padding: 10px;
}

.stButton > button {
    border-radius: 8px;
}

hr {
    border-color: #E2E8F0;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. MONGODB CONNECTION
# ==========================================

@st.cache_resource
def connect_mongodb():
    client = MongoClient(
        st.secrets["MONGO_URI"],
        serverSelectionTimeoutMS=5000
    )
    client.admin.command("ping")
    return client[st.secrets["DATABASE_NAME"]]


try:
    db = connect_mongodb()
    mongo_status = True
except Exception as e:
    st.error(f"MongoDB connection failed: {e}")
    st.stop()


# ==========================================
# 4. LOAD DATA
# ==========================================

@st.cache_data(ttl=60)
def load_collection(collection_name):
    data = list(db[collection_name].find({}, {"_id": 0}))
    return pd.DataFrame(data)


def get_data(name):
    try:
        return load_collection(name)
    except Exception:
        return pd.DataFrame()


overall = get_data("overall_summary")
daily = get_data("transaction_by_date")
by_type = get_data("transaction_by_type")
by_location = get_data("transaction_by_location")
by_channel = get_data("transaction_by_channel")
by_device = get_data("transaction_by_device")
fraud_type = get_data("fraud_by_type")


# ==========================================
# 5. DATA CLEANING
# ==========================================

def convert_numeric(df, columns):
    df = df.copy()

    for col in columns:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            ).fillna(0)

    return df


daily = convert_numeric(daily, [
    "total_transactions", "total_amount",
    "total_fraud", "total_normal",
    "average_amount", "fraud_percentage"
])

by_type = convert_numeric(by_type, [
    "total_transactions", "total_amount",
    "total_fraud", "total_normal",
    "average_amount", "fraud_percentage"
])

by_location = convert_numeric(by_location, [
    "total_transactions", "total_amount",
    "total_fraud", "total_normal",
    "average_amount", "fraud_percentage"
])

by_channel = convert_numeric(by_channel, [
    "total_transactions", "total_amount",
    "total_fraud", "total_normal",
    "average_amount", "fraud_percentage"
])

by_device = convert_numeric(by_device, [
    "total_transactions", "total_fraud",
    "fraud_percentage"
])

fraud_type = convert_numeric(fraud_type, [
    "fraud_count", "fraud_amount"
])


if overall.empty:
    st.error("Collection overall_summary belum tersedia atau kosong.")
    st.stop()


stats = overall.iloc[0]


def get_number(column):
    value = pd.to_numeric(
        stats.get(column, 0),
        errors="coerce"
    )
    return 0 if pd.isna(value) else value


total_transactions = get_number("total_transactions")
total_amount = get_number("total_amount")
total_fraud = get_number("total_fraud")
total_normal = get_number("total_normal")
fraud_percentage = get_number("fraud_percentage")
average_amount = get_number("average_amount")


# ==========================================
# 6. CHART THEME
# ==========================================

COLORS = {
    "blue": "#2563EB",
    "cyan": "#06B6D4",
    "green": "#10B981",
    "red": "#EF4444",
    "orange": "#F59E0B",
    "purple": "#8B5CF6",
    "navy": "#111827"
}

def style_chart(fig, height=350):
    fig.update_layout(
        height=height,
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(
            family="Inter",
            color="#334155",
            size=12
        ),
        title_font=dict(
            size=16,
            color="#0F172A"
        ),
        margin=dict(l=20, r=20, t=60, b=30),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        xaxis=dict(
            showgrid=False,
            linecolor="#E2E8F0"
        ),
        yaxis=dict(
            gridcolor="#E2E8F0",
            zeroline=False
        )
    )
    return fig


def empty_message(message):
    st.info(message)


# ==========================================
# 7. SIDEBAR
# ==========================================

with st.sidebar:
    st.markdown("""
    <div style="padding: 12px 4px 20px 4px;">
        <div style="display:flex; align-items:center; gap:12px;">
            <div style="
                width:44px; height:44px; border-radius:13px;
                background:linear-gradient(135deg,#3B82F6,#1D4ED8);
                display:flex; align-items:center; justify-content:center;
                font-size:23px; box-shadow:0 6px 18px rgba(37,99,235,.35);">
                ◈
            </div>
            <div>
                <div style="font-size:17px;font-weight:800;color:#F8FAFC;">
                    Fraud<span style="color:#60A5FA;">Insight</span>
                </div>
                <div style="font-size:9px;letter-spacing:1.5px;color:#94A3B8;">
                    ANALYTICS PLATFORM
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div style="font-size:10px;font-weight:800;letter-spacing:1.6px;'
        'color:#71839D;padding:8px 12px 10px;">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    page = st.radio(
        "Navigasi",
        [
            "Overview",
            "Transaction Analysis",
            "Fraud Analysis",
            "XGBoost Model Evaluation"
        ],
        format_func=lambda item: {
            "Overview": "▦   Overview",
            "Transaction Analysis": "↗   Transaction Analysis",
            "Fraud Analysis": "◈   Fraud Analysis",
            "XGBoost Model Evaluation": "⌁   XGBoost Evaluation"
        }[item],
        label_visibility="collapsed"
    )

    st.markdown("<div style='height:22px'></div>", unsafe_allow_html=True)
    st.markdown(
        '<div style="font-size:10px;font-weight:800;letter-spacing:1.6px;'
        'color:#71839D;padding:8px 12px 10px;">SYSTEM</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div style="
        background:rgba(15, 23, 42, .55);
        border:1px solid rgba(148,163,184,.16);
        border-radius:12px;
        padding:13px 14px;
        margin:0 2px 12px 2px;">
        <div style="display:flex;align-items:center;gap:8px;">
            <span style="height:8px;width:8px;border-radius:50%;
                         background:#34D399;display:inline-block;
                         box-shadow:0 0 10px #34D399;"></span>
            <span style="font-size:12px;font-weight:700;color:#E2E8F0;">
                MongoDB Connected
            </span>
        </div>
        <div style="font-size:10px;color:#8FA1B8;margin-top:8px;">
            Database
        </div>
        <div style="font-size:12px;color:#DCE6F4;font-weight:600;">
            financial_fraud_db
        </div>
        <div style="font-size:10px;color:#8FA1B8;margin-top:8px;">
            Auto refresh · 60 seconds
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("↻   Refresh Dashboard", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

    st.markdown("""
    <div style="
        margin-top:30px;padding:14px 8px 4px;
        border-top:1px solid rgba(148,163,184,.15);
        color:#71839D;font-size:10px;line-height:1.7;">
        <b style="color:#AAB8CC;">FINANCIAL FRAUD DETECTION</b><br>
        Big Data Analytics Project<br>
        <span style="color:#52647D;">Dashboard v1.0</span>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# 8. HEADER
# ==========================================

st.markdown(
    f"""
    <div style="
        background: linear-gradient(120deg, #111827, #1E40AF);
        padding: 27px 30px;
        border-radius: 16px;
        margin-bottom: 25px;
    ">
        <div style="color:#93C5FD; font-size:12px;
                    font-weight:700; letter-spacing:2px;">
            FINANCIAL INTELLIGENCE
        </div>
        <div style="color:white; font-size:28px;
                    font-weight:800; margin-top:7px;">
            Financial Fraud Detection
        </div>
        <div style="color:#CBD5E1; font-size:14px;
                    margin-top:7px;">
            Transaction monitoring, fraud analytics and data insights
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 9. OVERVIEW PAGE
# ==========================================

if page == "Overview":

    st.subheader("Dashboard Overview")
    st.markdown(
        '<p class="section-caption">Summary of financial transaction activities</p>',
        unsafe_allow_html=True
    )

    # KPI CARDS

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Transactions",
        f"{total_transactions:,.0f}"
    )

    c2.metric(
        "Total Transaction Amount",
        f"{total_amount:,.2f}"
    )

    c3.metric(
        "Fraud Transactions",
        f"{total_fraud:,.0f}"
    )

    c4.metric(
        "Fraud Percentage",
        f"{fraud_percentage:.2f}%"
    )

    st.write("")

    c5, c6 = st.columns(2)

    c5.metric(
        "Normal Transactions",
        f"{total_normal:,.0f}"
    )

    c6.metric(
        "Average Transaction Amount",
        f"{average_amount:,.2f}"
    )

    st.divider()

    # FRAUD DISTRIBUTION

    left, right = st.columns([1, 1.5])

    with left:
        st.subheader("Transaction Status")

        distribution = pd.DataFrame({
            "Status": ["Fraud", "Normal"],
            "Total": [total_fraud, total_normal]
        })

        fig = px.pie(
            distribution,
            names="Status",
            values="Total",
            hole=0.65,
            color="Status",
            color_discrete_map={
                "Fraud": COLORS["red"],
                "Normal": COLORS["green"]
            }
        )

        fig.update_traces(
            textinfo="percent+label",
            hole=0.65
        )

        style_chart(fig, 330)
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Daily Transaction Trend")

        if not daily.empty and "date" in daily.columns:

            chart_daily = daily.copy()
            chart_daily["date"] = pd.to_datetime(
                chart_daily["date"], errors="coerce"
            )
            chart_daily = chart_daily.dropna(subset=["date"])
            chart_daily = chart_daily.sort_values("date")

            fig = px.line(
                chart_daily,
                x="date",
                y="total_transactions",
                markers=True,
                color_discrete_sequence=[COLORS["blue"]]
            )

            fig.update_traces(
                line=dict(width=3),
                marker=dict(size=7)
            )

            style_chart(fig, 330)
            st.plotly_chart(fig, use_container_width=True)

        else:
            empty_message("Daily transaction data is not available.")

    st.divider()

    # FRAUD TYPE

    st.subheader("Fraud Category Overview")

    if not fraud_type.empty:

        fig = px.bar(
            fraud_type.sort_values(
                "fraud_count", ascending=False
            ),
            x="fraud_type",
            y="fraud_count",
            color="fraud_count",
            color_continuous_scale="Blues",
            text_auto=True
        )

        style_chart(fig, 350)
        st.plotly_chart(fig, use_container_width=True)

    else:
        empty_message("Fraud category data is not available.")


# ==========================================
# 10. TRANSACTION ANALYSIS
# ==========================================

elif page == "Transaction Analysis":

    st.subheader("Transaction Analysis")
    st.markdown(
        '<p class="section-caption">Explore transaction patterns and behavior</p>',
        unsafe_allow_html=True
    )

    if not by_type.empty:

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Transactions by Type")

            fig = px.bar(
                by_type,
                x="transaction_type",
                y="total_transactions",
                color_discrete_sequence=[COLORS["blue"]],
                text_auto=True
            )

            style_chart(fig)
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.markdown("#### Transaction Amount by Type")

            fig = px.bar(
                by_type,
                x="transaction_type",
                y="total_amount",
                color_discrete_sequence=[COLORS["cyan"]],
                text_auto=True
            )

            style_chart(fig)
            st.plotly_chart(fig, use_container_width=True)

    else:
        empty_message("Transaction type data is not available.")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Transactions by Location")

        if not by_location.empty:

            fig = px.bar(
                by_location.sort_values(
                    "total_transactions", ascending=False
                ),
                x="location",
                y="total_transactions",
                color_discrete_sequence=[COLORS["purple"]]
            )

            style_chart(fig)
            st.plotly_chart(fig, use_container_width=True)

        else:
            empty_message("Location data is not available.")

    with col2:
        st.markdown("#### Payment Channel Distribution")

        if not by_channel.empty:

            fig = px.pie(
                by_channel,
                names="payment_channel",
                values="total_transactions",
                hole=0.55,
                color_discrete_sequence=px.colors.qualitative.Set2
            )

            style_chart(fig)
            st.plotly_chart(fig, use_container_width=True)

        else:
            empty_message("Payment channel data is not available.")

    st.divider()

    st.markdown("#### Transactions by Device")

    if not by_device.empty:

        fig = px.bar(
            by_device.sort_values(
                "total_transactions", ascending=False
            ),
            x="device_used",
            y="total_transactions",
            color_discrete_sequence=[COLORS["orange"]]
        )

        style_chart(fig)
        st.plotly_chart(fig, use_container_width=True)

    else:
        empty_message("Device data is not available.")


# ==========================================
# 11. FRAUD ANALYSIS
# ==========================================

elif page == "Fraud Analysis":

    st.subheader("Fraud Detection Analysis")
    st.markdown(
        '<p class="section-caption">Explore fraud patterns and suspicious transaction categories</p>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)

    c1.metric("Total Fraud", f"{total_fraud:,.0f}")
    c2.metric("Fraud Rate", f"{fraud_percentage:.2f}%")

    st.divider()

    st.markdown("#### Fraud by Category")

    if not fraud_type.empty:

        col1, col2 = st.columns(2)

        with col1:
            fig = px.bar(
                fraud_type.sort_values(
                    "fraud_count", ascending=False
                ),
                x="fraud_type",
                y="fraud_count",
                color_discrete_sequence=[COLORS["red"]],
                text_auto=True
            )

            style_chart(fig)
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fig = px.pie(
                fraud_type,
                names="fraud_type",
                values="fraud_count",
                hole=0.55,
                color_discrete_sequence=px.colors.qualitative.Pastel
            )

            style_chart(fig)
            st.plotly_chart(fig, use_container_width=True)

    else:
        empty_message("Fraud category data is not available.")

    st.divider()

    st.markdown("#### Fraud by Location")

    if not by_location.empty:

        fraud_location = by_location[
            by_location["total_fraud"] > 0
        ]

        if not fraud_location.empty:

            fig = px.bar(
                fraud_location.sort_values(
                    "total_fraud", ascending=False
                ),
                x="location",
                y="total_fraud",
                color_discrete_sequence=[COLORS["orange"]]
            )

            style_chart(fig)
            st.plotly_chart(fig, use_container_width=True)

        else:
            empty_message("No fraud records found by location.")

    else:
        empty_message("Location data is not available.")

    st.divider()

    st.markdown("#### Fraud by Device")

    if not by_device.empty:

        fraud_device = by_device[
            by_device["total_fraud"] > 0
        ]

        if not fraud_device.empty:

            fig = px.bar(
                fraud_device.sort_values(
                    "total_fraud", ascending=False
                ),
                x="device_used",
                y="total_fraud",
                color_discrete_sequence=[COLORS["purple"]]
            )

            style_chart(fig)
            st.plotly_chart(fig, use_container_width=True)

        else:
            empty_message("No fraud records found by device.")

    else:
        empty_message("Device data is not available.")


# ==========================================
# 12. XGBOOST MODEL EVALUATION
# ==========================================

elif page == "XGBoost Model Evaluation":

    st.subheader("XGBoost Model Evaluation")
    st.markdown(
        '<p class="section-caption">Evaluasi model deteksi fraud dengan dan tanpa fitur anomali</p>',
        unsafe_allow_html=True
    )

    # Hasil eksperimen XGBoost yang telah diperoleh
    model_results = pd.DataFrame([
        {"Scenario": "S1 - Baseline (0.50)", "Threshold": 0.50, "Accuracy": 0.6243, "Precision": 0.0359, "Recall": 0.3635, "F1-Score": 0.0653, "PR-AUC": 0.0360, "ROC-AUC": 0.4998, "MCC": -0.0009},
        {"Scenario": "S2 - Anomaly (0.50)", "Threshold": 0.50, "Accuracy": 0.3083, "Precision": 0.0440, "Recall": 0.8761, "F1-Score": 0.0838, "PR-AUC": 0.0442, "ROC-AUC": 0.5936, "MCC": 0.0677},
        {"Scenario": "S3 - Baseline (0.40)", "Threshold": 0.40, "Accuracy": 0.0437, "Precision": 0.0361, "Recall": 0.9924, "F1-Score": 0.0697, "PR-AUC": 0.0360, "ROC-AUC": 0.4998, "MCC": 0.0011},
        {"Scenario": "S4 - Anomaly (0.19)", "Threshold": 0.19, "Accuracy": 0.2150, "Precision": 0.0440, "Recall": 1.0000, "F1-Score": 0.0842, "PR-AUC": 0.0442, "ROC-AUC": 0.5936, "MCC": 0.0903},
    ])

    confusion_matrices = {
        "S1 - Baseline (0.50)": [[458366, 264553], [17237, 9844]],
        "S2 - Anomaly (0.50)": [[207519, 515400], [3355, 23726]],
        "S3 - Baseline (0.40)": [[5862, 717057], [205, 26876]],
        "S4 - Anomaly (0.19)": [[134171, 588748], [0, 27081]],
    }

    st.markdown("#### Ringkasan Eksperimen")
    st.caption("Data pengujian: 750.000 transaksi | Fitur anomali: time_since_last_transaction, spending_deviation_score, velocity_score, geo_anomaly_score")

    best = model_results.loc[model_results["F1-Score"].idxmax()]
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Skenario F1 Tertinggi", best["Scenario"])
    k2.metric("F1-Score Terbaik", f'{best["F1-Score"]:.2%}')
    k3.metric("Recall Terbaik", f'{model_results["Recall"].max():.2%}')
    k4.metric("PR-AUC Terbaik", f'{model_results["PR-AUC"].max():.4f}')

    st.divider()
    st.markdown("#### Perbandingan Kinerja Model")
    display_results = model_results.copy()
    for col in ["Accuracy", "Precision", "Recall", "F1-Score", "PR-AUC", "ROC-AUC", "MCC"]:
        display_results[col] = display_results[col].map(lambda x: f"{x:.4f}")
    st.dataframe(display_results, use_container_width=True, hide_index=True)

    metric_choice = st.selectbox(
        "Pilih metrik untuk dibandingkan",
        ["F1-Score", "Precision", "Recall", "Accuracy", "PR-AUC", "ROC-AUC", "MCC"],
        index=0
    )
    fig = px.bar(
        model_results, x="Scenario", y=metric_choice, color="Scenario",
        text_auto=".4f", color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig.update_layout(showlegend=False, yaxis_title=metric_choice, xaxis_title="Skenario")
    style_chart(fig, 370)
    st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.markdown("#### Confusion Matrix")
    selected_scenario = st.selectbox("Pilih skenario", list(confusion_matrices.keys()))
    cm = confusion_matrices[selected_scenario]
    cm_df = pd.DataFrame(cm, index=["Aktual Normal", "Aktual Fraud"], columns=["Prediksi Normal", "Prediksi Fraud"])
    fig_cm = px.imshow(
        cm_df, text_auto=True, aspect="auto", color_continuous_scale="Blues",
        labels=dict(x="Prediksi Model", y="Kondisi Aktual", color="Jumlah")
    )
    fig_cm.update_layout(height=390, paper_bgcolor="white", plot_bgcolor="white")
    st.plotly_chart(fig_cm, use_container_width=True)
    tn, fp = cm[0]
    fn, tp = cm[1]
    a, b, c, d = st.columns(4)
    a.metric("True Negative (TN)", f"{tn:,}")
    b.metric("False Positive (FP)", f"{fp:,}")
    c.metric("False Negative (FN)", f"{fn:,}")
    d.metric("True Positive (TP)", f"{tp:,}")

    st.divider()
    st.markdown("#### Hasil Optimasi Threshold")
    threshold_results = pd.DataFrame([
        {"Model": "Baseline tanpa fitur anomali", "Threshold optimal": 0.40, "Validation F1-Score": 0.0696},
        {"Model": "Model dengan fitur anomali", "Threshold optimal": 0.19, "Validation F1-Score": 0.0841},
    ])
    st.dataframe(threshold_results, use_container_width=True, hide_index=True)
    st.caption("Threshold dipilih dari rentang 0,01–0,99 dengan memaksimalkan F1-score pada data validasi.")

    st.divider()
    st.markdown("#### Feature Importance")
    feature_importance = pd.DataFrame([
        {"Feature": "time_since_last_transaction", "Importance": 0.547599},
        {"Feature": "amount", "Importance": 0.013018},
        {"Feature": "transaction_type_transfer", "Importance": 0.012997},
        {"Feature": "device_used_pos", "Importance": 0.012944},
        {"Feature": "merchant_category_restaurant", "Importance": 0.012914},
        {"Feature": "spending_deviation_score", "Importance": 0.012757},
    ]).sort_values("Importance", ascending=True)
    fig_imp = px.bar(
        feature_importance, x="Importance", y="Feature", orientation="h",
        text=feature_importance["Importance"].map(lambda x: f"{x:.4f}"),
        color="Importance", color_continuous_scale="Blues"
    )
    fig_imp.update_layout(coloraxis_showscale=False, xaxis_title="Importance", yaxis_title="")
    style_chart(fig_imp, 420)
    st.plotly_chart(fig_imp, use_container_width=True)
    st.info("Catatan: time_since_last_transaction memiliki nilai feature importance paling tinggi pada hasil eksperimen ini. Feature importance menunjukkan kontribusi relatif dalam model, bukan hubungan sebab-akibat.")

    st.download_button(
        "⬇ Download Hasil Evaluasi XGBoost (CSV)",
        data=model_results.to_csv(index=False).encode("utf-8"),
        file_name="xgboost_model_evaluation.csv",
        mime="text/csv"
    )


# ==========================================
# 13. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:10px; color:#94A3B8;">
        <b>Financial Fraud Detection Dashboard</b><br>
        Big Data Analytics | Streamlit + MongoDB + Plotly
    </div>
    """,
    unsafe_allow_html=True
)
