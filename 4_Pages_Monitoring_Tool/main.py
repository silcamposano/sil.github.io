import streamlit as st
import pandas as pd

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CRMD Monitoring System",
    page_icon="📁",
    layout="wide"
)

# ==========================================
# 2. SYSTEM TITLE
# ==========================================

st.title("📁 CRMD Monitoring and Assessment System")

st.caption(
    "Bureau of the Treasury | Communications and Records Management Division"
)

st.divider()

# ==========================================
# 3. SAMPLE DOCUMENT DATABASE
# ==========================================

data = {
    "Barcode": [
        "CRMD-2026-001",
        "CRMD-2026-002",
        "CRMD-2026-003",
        "CRMD-2026-004",
        "CRMD-2026-005",
        "CRMD-2026-006",
        "CRMD-2026-007",
        "CRMD-2026-008"
    ],

    "Document Type": [
        "Incoming",
        "Incoming",
        "Outgoing",
        "Incoming",
        "Outgoing",
        "Internal",
        "Incoming",
        "Outgoing"
    ],

    "Priority": [
        "Top Management",
        "Routine",
        "Routine",
        "Top Management",
        "Routine",
        "Routine",
        "Routine",
        "Top Management"
    ],

    "Action Unit": [
        "Office of the Treasurer",
        "Accounting Service",
        "Legal Service",
        "Office of the Treasurer",
        "Administrative Service",
        "CRMD",
        "Legal Service",
        "Office of the Treasurer"
    ],

    "Status": [
        "Completed",
        "Pending",
        "Completed",
        "Completed",
        "Pending",
        "Completed",
        "Pending",
        "Completed"
    ]
}

df = pd.DataFrame(data)

# ==========================================
# 4. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("CRMD Navigation")

menu = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Document Registry",
        "Document Classification",
        "About the System"
    ]
)

# ==========================================
# 5. DASHBOARD MODULE
# ==========================================

if menu == "Dashboard":

    st.header("Document Monitoring Dashboard")

    total_documents = len(df)

    incoming = len(
        df[df["Document Type"] == "Incoming"]
    )

    outgoing = len(
        df[df["Document Type"] == "Outgoing"]
    )

    internal = len(
        df[df["Document Type"] == "Internal"]
    )

    pending = len(
        df[df["Status"] == "Pending"]
    )

    completed = len(
        df[df["Status"] == "Completed"]
    )

    # METRIC CARDS

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Documents", total_documents)
    col2.metric("Incoming Documents", incoming)
    col3.metric("Outgoing Documents", outgoing)

    col4, col5, col6 = st.columns(3)

    col4.metric("Internal Documents", internal)
    col5.metric("Pending Transactions", pending)
    col6.metric("Completed Transactions", completed)

    st.divider()

    # DOCUMENT DISTRIBUTION

    st.subheader("Document Distribution")

    distribution = df["Document Type"].value_counts()

    st.bar_chart(distribution)

    st.subheader("Transaction Status")

    status_distribution = df["Status"].value_counts()

    st.bar_chart(status_distribution)

# ==========================================
# 6. DOCUMENT REGISTRY MODULE
# ==========================================

elif menu == "Document Registry":

    st.header("Document Registry")

    st.write(
        "Search and retrieve document tracking records."
    )

    search = st.text_input(
        "Search by Barcode or Action Unit"
    )

    filtered_df = df.copy()

    if search:
        filtered_df = filtered_df[
            filtered_df.astype(str).apply(
                lambda column: column.str.contains(
                    search,
                    case=False,
                    na=False
                )
            ).any(axis=1)
        ]

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"Records displayed: {len(filtered_df)}"
    )

# ==========================================
# 7. DOCUMENT CLASSIFICATION MODULE
# ==========================================

elif menu == "Document Classification":

    st.header("Document Classification")

    classification = df.groupby(
        ["Document Type", "Priority"]
    ).size().reset_index(name="Number of Documents")

    st.dataframe(
        classification,
        use_container_width=True,
        hide_index=True
    )

# ==========================================
# 8. ABOUT THE SYSTEM
# ==========================================

elif menu == "About the System":

    st.header("About the CRMD Monitoring System")

    st.write("""
    This application is designed to support the
    Communications and Records Management Division
    in monitoring, assessing, and analyzing document
    transactions.

    Planned system capabilities include:

    - Incoming Document Monitoring
    - Outgoing Document Monitoring
    - Internal Document Tracking
    - Automatic Document Classification
    - Transaction Turnaround Time Analysis
    - Document Lifecycle Reconciliation
    - Retention Period Calculation
    - Records Management Analytics
    """)

    st.info(
        "This is the initial prototype using sample data."
    )

# ==========================================
# END OF APPLICATION
# ==========================================
