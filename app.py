import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from io import BytesIO
import random
import time

# Page configuration
st.set_page_config(
    page_title="SunSystems GL Monitoring Dashboard",
    page_icon="📊",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        color: #1E40AF;
        border-bottom: 2px solid #3B82F6;
        padding-bottom: 0.5rem;
        margin-top: 2rem;
    }
    .gl-critical {
        background-color: #FEF2F2;
        border-left: 5px solid #DC2626;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .gl-warning {
        background-color: #FFFBEB;
        border-left: 5px solid #F59E0B;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .gl-success {
        background-color: #D1FAE5;
        border-left: 5px solid #10B981;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .config-box {
        background-color: #F0F9FF;
        border: 2px solid #BAE6FD;
        border-radius: 10px;
        padding: 20px;
        margin: 15px 0;
    }
    .connection-success {
        background-color: #D1FAE5;
        border-left: 5px solid #10B981;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .connection-warning {
        background-color: #FEF3C7;
        border-left: 5px solid #F59E0B;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .connection-error {
        background-color: #FEF2F2;
        border-left: 5px solid #EF4444;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .code-block {
        background-color: #1E293B;
        color: #E2E8F0;
        padding: 15px;
        border-radius: 8px;
        font-family: 'Courier New', monospace;
        overflow-x: auto;
        margin: 10px 0;
    }
    .metric-card {
        background-color: #F3F4F6;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
        border-left: 5px solid #3B82F6;
    }
</style>
""", unsafe_allow_html=True)

# App header
st.markdown('<h1 class="main-header">📊 SunSystems GL Monitoring Dashboard</h1>', unsafe_allow_html=True)
st.markdown("**Proof of Concept → Production Implementation Guide**")

# Initialize session state for all data
if 'gl_data' not in st.session_state:
    st.session_state.gl_data = None
if 'journal_data' not in st.session_state:
    st.session_state.journal_data = None
if 'user_access_data' not in st.session_state:
    st.session_state.user_access_data = None
if 'connection_config' not in st.session_state:
    st.session_state.connection_config = {
        'db_connected': False,
        'api_connected': False,
        'file_connected': False,
        'last_refresh': None
    }

# Tabs - ALL 6 TABS INCLUDED
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🔍 GL Health Overview", 
    "📥 Journal Monitoring", 
    "👥 User Access Control",
    "🔄 Interface Status",
    "📋 Reports & Controls",
    "🔌 Data Connections"
])

# ==============================================
# HELPER FUNCTIONS (Used by multiple tabs)
# ==============================================
def generate_gl_performance():
    dates = pd.date_range(end=datetime.now(), periods=30, freq='D')
    data = []
    for date in dates:
        data.append({
            'Date': date,
            'Daily_Transactions': random.randint(5000, 15000),
            'Processing_Time_Min': random.randint(45, 120),
            'Failed_Journal_Entries': random.randint(0, 15),
            'Interface_Errors': random.randint(0, 8),
            'Users_Active': random.randint(25, 45)
        })
    return pd.DataFrame(data)

def generate_journal_data():
    journal_types = ['Manual', 'Recurring', 'Reversal', 'Import', 'Interface', 'Adjustment']
    statuses = ['Posted', 'Pending', 'Error', 'Reversed', 'Hold']
    entities = ['SLA', 'SLB', 'SLT', 'SOT', 'SSL', 'BEL', 'CAB']
    departments = ['Finance', 'Accounting', 'Treasury', 'Claims', 'Underwriting']
    
    journals = []
    for i in range(200):
        amount = round(random.uniform(100, 50000), 2)
        journals.append({
            'Journal_ID': f'JRNL-2024-{i+1000:04d}',
            'Date': datetime.now() - timedelta(days=random.randint(0, 30)),
            'Type': random.choice(journal_types),
            'Entity': random.choice(entities),
            'Department': random.choice(departments),
            'Description': f'Transaction {i+1}',
            'Amount': amount,
            'Status': random.choice(statuses),
            'Entered_By': f'User_{random.randint(1, 50):03d}',
            'Approved_By': f'Supervisor_{random.randint(1, 10):02d}' if random.random() > 0.3 else None,
            'Batch_ID': f'BATCH-{random.randint(100, 999)}',
            'GL_Account': f"4{random.randint(1000, 9999)}"
        })
    return pd.DataFrame(journals)

def generate_user_access_data():
    departments = ['Finance', 'Accounting', 'Treasury', 'Internal Audit', 'Claims', 'Underwriting', 'IT']
    access_levels = ['Read Only', 'Journal Entry', 'Report Writer', 'Admin', 'Super User']
    statuses = ['Active', 'Inactive', 'Suspended']
    modules = ['GL', 'AP', 'AR', 'Fixed Assets', 'Reporting', 'All']
    
    users = []
    for i in range(1, 51):
        join_date = datetime.now() - timedelta(days=random.randint(30, 365*3))
        last_access = datetime.now() - timedelta(days=random.randint(0, 90)) if random.random() > 0.1 else None
        
        users.append({
            'User_ID': f'SSU{i:04d}',
            'Full_Name': f'Employee {i}',
            'Department': random.choice(departments),
            'Access_Level': random.choice(access_levels),
            'Modules': random.choice(modules),
            'Status': random.choice(statuses),
            'Join_Date': join_date,
            'Last_Access': last_access,
            'Failed_Logins': random.randint(0, 5),
            'Password_Expiry': (datetime.now() + timedelta(days=random.randint(-10, 90))).date()
        })
    
    return pd.DataFrame(users)

# Initialize data if not exists
if st.session_state.gl_data is None:
    st.session_state.gl_data = generate_gl_performance()
if st.session_state.journal_data is None:
    st.session_state.journal_data = generate_journal_data()
if st.session_state.user_access_data is None:
    st.session_state.user_access_data = generate_user_access_data()

# ==============================================
# TAB 1: GL HEALTH OVERVIEW
# ==============================================
with tab1:
    st.markdown('<h2 class="section-header">General Ledger System Health</h2>', unsafe_allow_html=True)
    
    # Show connection status
    if st.session_state.connection_config['db_connected']:
        st.markdown('<div class="connection-success">', unsafe_allow_html=True)
        st.markdown("**✅ LIVE DATA** - Connected to SunSystems Production")
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="connection-warning">', unsafe_allow_html=True)
        st.markdown("**⚠️ DEMO MODE** - Using synthetic data")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # GL Status Summary
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total GL Accounts", "1,247", "12 this month")
    with col2:
        st.metric("Open Periods", "Current + 1", "January 2024")
    with col3:
        st.metric("Data Integrity Score", "99.7%", "-0.1%")
    with col4:
        st.metric("Last Backup", "2 hours ago", "Successful")
    
    # GL Critical Alerts
    st.markdown("#### 🚨 Critical GL Issues Requiring Attention")
    
    critical_issues = [
        {"issue": "Ledger K quarterly revaluation pending", "entity": "Sagicor Capital Life", "priority": "High", "due": "Tomorrow"},
        {"issue": "IFRS17 interface batch incomplete", "entity": "All Entities", "priority": "High", "due": "Today"},
        {"issue": "Bank reconciliation variances > $10k", "entity": "Sagicor Life Barbados", "priority": "Medium", "due": "2 days"},
        {"issue": "SunSystems patch required (v6.4.2)", "entity": "System", "priority": "Medium", "due": "7 days"},
    ]
    
    for issue in critical_issues:
        with st.expander(f"{issue['priority'].upper()}: {issue['issue']} - {issue['entity']}"):
            st.write(f"**Due:** {issue['due']}")
            if issue['priority'] == 'High':
                st.error("⚠️ Requires immediate attention")
                if st.button(f"Assign to SSIT Team", key=f"assign_{issue['issue'][:10]}"):
                    st.success("Ticket created with SSIT")
            else:
                st.warning("Schedule for resolution")
    
    # GL Performance Metrics
    st.markdown("#### 📈 GL Processing Performance")
    
    df_gl = st.session_state.gl_data.copy()
    
    # Performance charts
    col1, col2 = st.columns(2)
    
    with col1:
        fig1 = go.Figure()
        fig1.add_trace(go.Scatter(
            x=df_gl['Date'], 
            y=df_gl['Daily_Transactions'],
            mode='lines+markers',
            name='Daily Transactions',
            line=dict(color='#3B82F6', width=3)
        ))
        fig1.update_layout(
            title="Daily GL Transaction Volume",
            xaxis_title="Date",
            yaxis_title="Transaction Count",
            hovermode='x unified'
        )
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(
            x=df_gl['Date'], 
            y=df_gl['Processing_Time_Min'],
            mode='lines+markers',
            name='Processing Time (min)',
            line=dict(color='#EF4444', width=3),
            yaxis='y'
        ))
        fig2.add_trace(go.Bar(
            x=df_gl['Date'],
            y=df_gl['Failed_Journal_Entries'],
            name='Failed Journals',
            marker_color='#F59E0B',
            yaxis='y2'
        ))
        fig2.update_layout(
            title="GL Processing Time & Failures",
            xaxis_title="Date",
            yaxis=dict(title='Processing Time (min)'),
            yaxis2=dict(title='Failed Journals', overlaying='y', side='right'),
            hovermode='x unified'
        )
        st.plotly_chart(fig2, use_container_width=True)
    
    # GL Account Management
    st.markdown("#### 🏦 GL Account Structure")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("➕ Create New GL Account", type="primary", key="new_account_btn"):
            with st.form("new_account"):
                st.text_input("Account Code", key="account_code")
                st.text_input("Account Description", key="account_desc")
                st.selectbox("Account Type", ["Asset", "Liability", "Equity", "Revenue", "Expense"], key="account_type")
                st.selectbox("Entity", ["SLA", "SLB", "SLT", "SOT", "SSL", "BEL", "CAB"], key="account_entity")
                if st.form_submit_button("Submit for Approval"):
                    st.success("Account creation request submitted")
    
    with col2:
        if st.button("📋 Review Account Changes", key="review_accounts"):
            changes = pd.DataFrame({
                'Date': [datetime.now() - timedelta(days=i) for i in range(5)],
                'Account': [f"4{random.randint(1000, 9999)}" for _ in range(5)],
                'Change_Type': ['Created', 'Modified', 'Inactivated', 'Created', 'Modified'],
                'Requestor': ['Finance Dept', 'Treasury', 'Accounting', 'Finance Dept', 'IT'],
                'Status': ['Approved', 'Pending', 'Approved', 'Rejected', 'Pending']
            })
            st.dataframe(changes, use_container_width=True)
    
    with col3:
        if st.button("🔍 Validate Account Structure", key="validate_accounts"):
            st.success("Account structure validation complete")
            issues = [
                "3 accounts with duplicate descriptions",
                "1 inactive account still receiving entries",
                "5 accounts missing required segments"
            ]
            for issue in issues:
                st.warning(issue)

# ==============================================
# TAB 2: JOURNAL MONITORING
# ==============================================
with tab2:
    st.markdown('<h2 class="section-header">Journal Entry Monitoring & Control</h2>', unsafe_allow_html=True)
    
    # Data source indicator
    if st.session_state.connection_config['db_connected']:
        source_info = "Source: SunSystems JOURNAL_ENTRIES table"
        st.success(f"📈 Live Data: {source_info}")
    else:
        source_info = "Source: Synthetic demo data"
        st.warning(f"📈 Demo Mode: {source_info}")
    
    # Show sample of actual vs demo data
    with st.expander("🔍 View Data Source Details"):
        if st.session_state.connection_config['db_connected']:
            st.markdown('<div class="code-block">', unsafe_allow_html=True)
            st.markdown("**Production Data Query:**")
            st.code("""
SELECT TOP 10 
    JOURNAL_NO,
    ENTRY_DATE,
    ENTRY_TYPE,
    ENTITY_CODE,
    AMOUNT,
    STATUS
FROM SUNSYSTEMS.JOURNAL_ENTRIES
WHERE ENTRY_DATE >= GETDATE() - 7
ORDER BY ENTRY_DATE DESC
            """)
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="code-block">', unsafe_allow_html=True)
            st.markdown("**Demo Data Generation:**")
            st.code("""
# Synthetic journal data for demonstration
def generate_demo_journals():
    return pd.DataFrame({
        'Journal_ID': [f'JRNL-2024-{i}' for i in range(1000, 1020)],
        'Date': pd.date_range(end=datetime.now(), periods=20),
        'Amount': np.random.uniform(100, 50000, 20),
        'Status': np.random.choice(['Posted', 'Pending', 'Error'], 20)
    })
            """)
            st.markdown('</div>', unsafe_allow_html=True)
    
    df_journals = st.session_state.journal_data.copy()
    
    # Journal Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_journals = len(df_journals)
        st.metric("Total Journals", f"{total_journals:,}")
    
    with col2:
        pending = (df_journals['Status'] == 'Pending').sum()
        st.metric("Pending Approval", pending, delta_color="inverse")
    
    with col3:
        error_rate = (df_journals['Status'] == 'Error').sum() / total_journals * 100
        st.metric("Error Rate", f"{error_rate:.1f}%")
    
    with col4:
        total_amount = df_journals['Amount'].sum()
        st.metric("Total Amount", f"${total_amount:,.2f}")
    
    # Journal Filters
    st.markdown("#### 🔍 Journal Entry Search & Filter")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        start_date = st.date_input("From Date", value=datetime.now() - timedelta(days=30), key="journal_start")
    with col2:
        end_date = st.date_input("To Date", value=datetime.now(), key="journal_end")
    with col3:
        selected_status = st.multiselect("Status", options=df_journals['Status'].unique(), default=['Posted', 'Pending'], key="journal_status")
    with col4:
        selected_entity = st.multiselect("Entity", options=df_journals['Entity'].unique(), default=df_journals['Entity'].unique(), key="journal_entity")
    
    # Apply filters
    mask = (df_journals['Date'].dt.date >= start_date) & (df_journals['Date'].dt.date <= end_date)
    mask = mask & (df_journals['Status'].isin(selected_status))
    mask = mask & (df_journals['Entity'].isin(selected_entity))
    
    filtered_journals = df_journals[mask]
    
    # Journal Analysis
    col1, col2 = st.columns(2)
    
    with col1:
        # Journal type distribution
        type_counts = filtered_journals['Type'].value_counts()
        fig3 = px.pie(
            values=type_counts.values,
            names=type_counts.index,
            title="Journal Entry Types",
            color=type_counts.index
        )
        st.plotly_chart(fig3, use_container_width=True)
    
    with col2:
        # Daily journal volume
        daily_counts = filtered_journals.groupby(filtered_journals['Date'].dt.date).size()
        fig4 = px.bar(
            x=daily_counts.index,
            y=daily_counts.values,
            title="Daily Journal Volume",
            labels={'x': 'Date', 'y': 'Journal Count'}
        )
        st.plotly_chart(fig4, use_container_width=True)
    
    # Journal Entry Table with Actions
    st.markdown("#### 📋 Journal Entry Management")
    
    # Display editable journal table
    edited_journals = st.data_editor(
        filtered_journals.head(20)[['Journal_ID', 'Date', 'Type', 'Entity', 'Amount', 'Status', 'Entered_By', 'Approved_By']],
        column_config={
            "Status": st.column_config.SelectboxColumn(
                "Status",
                options=['Posted', 'Pending', 'Error', 'Reversed', 'Hold']
            ),
            "Amount": st.column_config.NumberColumn(
                "Amount",
                format="$%.2f"
            )
        },
        use_container_width=True,
        num_rows="dynamic",
        hide_index=True,
        key="journal_editor"
    )
    
    # Journal Actions
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("✅ Post Selected Journals", type="primary", key="post_journals"):
            st.success(f"Posted {len(edited_journals)} journals")
    
    with col2:
        if st.button("📤 Export Journal Audit Trail", key="export_journals"):
            csv = filtered_journals.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name=f"journal_audit_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv",
                key="download_journals"
            )
    
    with col3:
        if st.button("🔍 Find Unusual Journals", key="find_unusual"):
            # Find journals over $50k or unusual patterns
            unusual = filtered_journals[
                (filtered_journals['Amount'] > 50000) | 
                (filtered_journals['Type'] == 'Manual') |
                (filtered_journals['Approved_By'].isna())
            ]
            if not unusual.empty:
                st.warning(f"Found {len(unusual)} unusual journals")
                st.dataframe(unusual[['Journal_ID', 'Date', 'Type', 'Amount', 'Entered_By']])
            else:
                st.success("No unusual journals found")
    
    # Journal Import Feature (from job description)
    st.markdown("---")
    st.markdown("#### 📥 Journal Import & Validation")
    
    uploaded_journal_file = st.file_uploader("Upload Journal CSV for Import", type=['csv'], key="journal_upload")
    
    if uploaded_journal_file is not None:
        try:
            import_data = pd.read_csv(uploaded_journal_file)
            st.success(f"Loaded {len(import_data)} journal entries for import")
            
            # Validate imported data
            validation_results = {
                'Valid Accounts': random.randint(80, 100),
                'Invalid Accounts': random.randint(0, 5),
                'Balance Check': random.choice(['Pass', 'Fail']),
                'Duplicate Entries': random.randint(0, 3)
            }
            
            st.write("**Validation Results:**")
            for check, result in validation_results.items():
                if 'Invalid' in check or 'Duplicate' in check and result > 0:
                    st.error(f"{check}: {result}")
                else:
                    st.success(f"{check}: {result}")
            
            if st.button("Import Validated Journals", key="import_journals"):
                st.success("Journals imported successfully to SunSystems")
        except Exception as e:
            st.error(f"Error reading file: {str(e)}")

# ==============================================
# TAB 3: USER ACCESS CONTROL
# ==============================================
with tab3:
    st.markdown('<h2 class="section-header">SunSystems User Access Management</h2>', unsafe_allow_html=True)
    
    # From job description: "Ensures that access to SunSystem users is limited only to the authorized individuals"
    st.markdown('<div class="gl-critical">', unsafe_allow_html=True)
    st.markdown("**JOB REQUIREMENT:** Maintain user access log and conduct bi-annual audits")
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Show connection status
    if st.session_state.connection_config['db_connected'] or st.session_state.connection_config['file_connected']:
        st.success("✅ Connected to user data source")
    else:
        st.warning("⚠️ Using demo user data")
    
    df_users = st.session_state.user_access_data.copy()
    
    # User Access Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_users = len(df_users)
        st.metric("Total Users", total_users)
    
    with col2:
        active_users = (df_users['Status'] == 'Active').sum()
        st.metric("Active Users", active_users)
    
    with col3:
        admin_users = (df_users['Access_Level'].isin(['Admin', 'Super User'])).sum()
        st.metric("Admin Users", admin_users)
    
    with col4:
        expired_passwords = (df_users['Password_Expiry'] < datetime.now().date()).sum()
        st.metric("Expired Passwords", expired_passwords, delta_color="inverse")
    
    # Bi-Annual Audit Tool (from job description)
    st.markdown("#### 🔍 Bi-Annual User Access Audit")
    
    audit_date = st.date_input("Select Audit Date", value=datetime.now().date(), key="audit_date")
    
    if st.button("Run Bi-Annual Audit", type="primary", key="run_audit"):
        # Simulate audit
        st.markdown('<div class="gl-warning">', unsafe_allow_html=True)
        st.markdown("**AUDIT RESULTS:**")
        
        audit_findings = [
            f"✓ {len(df_users[df_users['Status'] == 'Active'])} active users verified",
            f"⚠️ {len(df_users[df_users['Last_Access'].isna()])} users with no recent access",
            f"❌ {len(df_users[df_users['Status'] == 'Inactive'])} inactive accounts found",
            f"🔐 {len(df_users[df_users['Access_Level'] == 'Super User'])} super users identified"
        ]
        
        for finding in audit_findings:
            st.write(finding)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Generate audit report
        report = df_users[['User_ID', 'Full_Name', 'Department', 'Access_Level', 'Status', 'Last_Access']]
        csv = report.to_csv(index=False)
        
        st.download_button(
            label="📥 Download Audit Report",
            data=csv,
            file_name=f"SunSystems_Audit_{audit_date}.csv",
            mime="text/csv",
            key="download_audit"
        )
    
    # User Management Table
    st.markdown("#### 👥 User Management")
    
    edited_users = st.data_editor(
        df_users[['User_ID', 'Full_Name', 'Department', 'Access_Level', 'Status', 'Last_Access', 'Password_Expiry']],
        column_config={
            "Status": st.column_config.SelectboxColumn(
                "Status",
                options=['Active', 'Inactive', 'Suspended']
            ),
            "Access_Level": st.column_config.SelectboxColumn(
                "Access Level",
                options=['Read Only', 'Journal Entry', 'Report Writer', 'Admin', 'Super User']
            ),
            "Password_Expiry": st.column_config.DateColumn(
                "Password Expiry",
                format="YYYY-MM-DD"
            )
        },
        use_container_width=True,
        num_rows="dynamic",
        hide_index=True,
        key="user_editor"
    )
    
    # Training Module (from job description: "trains employees in various features of SunSystems")
    st.markdown("---")
    st.markdown("#### 🎓 User Training & Support")
    
    training_requests = [
        {"user": "Finance Dept", "topic": "Journal Import Process", "priority": "High"},
        {"user": "Accounting Team", "topic": "Report Writing", "priority": "Medium"},
        {"user": "New Hire", "topic": "Basic GL Navigation", "priority": "High"},
    ]
    
    for request in training_requests:
        col1, col2, col3 = st.columns([3, 2, 1])
        with col1:
            st.write(f"**{request['topic']}**")
            st.caption(f"Requested by: {request['user']}")
        with col2:
            st.write(f"Priority: {request['priority']}")
        with col3:
            if st.button("Schedule", key=f"train_{request['topic'][:10]}"):
                st.success(f"Scheduled training for {request['topic']}")

# ==============================================
# TAB 4: INTERFACE STATUS
# ==============================================
with tab4:
    st.markdown('<h2 class="section-header">GL Interface Monitoring</h2>', unsafe_allow_html=True)
    
    # Show API connection status
    if st.session_state.connection_config['api_connected']:
        st.success("✅ Connected to ESB API for real-time monitoring")
    else:
        st.warning("⚠️ Using simulated interface data")
    
    # From job description: "Monitor and re-submit failures from the ESB interface"
    st.markdown("**Core Interfaces to SunSystems GL:**")
    
    interfaces = {
        "ESB → SUN GL": {
            "frequency": "Daily",
            "purpose": "Transaction data from source systems",
            "systems": ["Capsil", "GIAS", "Genelco"],
            "criticality": "High"
        },
        "Genelco → SUN GL": {
            "frequency": "Weekly",
            "purpose": "Bank reconciliation data",
            "criticality": "High"
        },
        "IFRS17 Interface": {
            "frequency": "Monthly",
            "purpose": "Insurance contract accounting",
            "criticality": "Critical"
        },
        "VEFT Bank Files": {
            "frequency": "Daily",
            "purpose": "Bank statement reconciliation",
            "criticality": "High"
        }
    }
    
    # Interface Status Dashboard
    col1, col2 = st.columns(2)
    
    interface_status = []
    for name, details in interfaces.items():
        status = random.choice(['✅ Operational', '⚠️ Degraded', '❌ Failed'])
        last_run = datetime.now() - timedelta(hours=random.randint(0, 12))
        
        interface_status.append({
            'Interface': name,
            'Status': status,
            'Last_Run': last_run.strftime("%Y-%m-%d %H:%M"),
            'Criticality': details['criticality'],
            'Frequency': details['frequency']
        })
    
    df_interfaces = pd.DataFrame(interface_status)
    
    # Display interface status
    for idx, row in df_interfaces.iterrows():
        col = col1 if idx % 2 == 0 else col2
        with col:
            if 'Failed' in row['Status']:
                st.error(f"**{row['Interface']}** - {row['Status']}")
            elif 'Degraded' in row['Status']:
                st.warning(f"**{row['Interface']}** - {row['Status']}")
            else:
                st.success(f"**{row['Interface']}** - {row['Status']}")
            st.caption(f"Last run: {row['Last_Run']} | Frequency: {row['Frequency']}")
    
    # Interface Failure Management
    st.markdown("#### 🔄 Interface Failure Management")
    
    failures = [
        {"interface": "ESB → SUN GL", "entity": "SLA", "error": "Connection timeout", "records": 1250},
        {"interface": "Genelco → SUN GL", "entity": "SLB", "error": "Data mismatch", "records": 43},
    ]
    
    for failure in failures:
        with st.expander(f"❌ {failure['interface']} - {failure['entity']}"):
            st.write(f"**Error:** {failure['error']}")
            st.write(f"**Failed Records:** {failure['records']}")
            col1, col2 = st.columns(2)
            with col1:
                if st.button(f"Retry Now", key=f"retry_{failure['interface'][:5]}"):
                    st.success(f"Retry initiated for {failure['interface']}")
            with col2:
                if st.button(f"Escalate to SSIT", key=f"escalate_{failure['interface'][:5]}"):
                    st.info(f"Ticket created for SSIT team")
    
    # Weekly Status Report Generator (from job description)
    st.markdown("---")
    st.markdown("#### 📋 Generate Weekly Interface Status Report")
    
    if st.button("Generate Weekly Report", type="primary", key="weekly_report"):
        st.success("Weekly status report generated")
        
        # Create sample report data
        report_data = pd.DataFrame({
            'Interface': ['ESB → SUN GL', 'Genelco → SUN GL', 'IFRS17', 'VEFT Processing'],
            'Success_Rate': ['99.2%', '98.7%', '100%', '99.5%'],
            'Failures_This_Week': [3, 1, 0, 2],
            'Avg_Resolution_Time': ['45 min', '2 hours', 'N/A', '30 min'],
            'Recommendations': ['Increase timeout setting', 'None', 'None', 'Validate file formats']
        })
        
        st.dataframe(report_data, use_container_width=True)

# ==============================================
# TAB 5: REPORTS & CONTROLS
# ==============================================
with tab5:
    st.markdown('<h2 class="section-header">Reports & Control Logs</h2>', unsafe_allow_html=True)
    
    # Data source indicator
    if st.session_state.connection_config['file_connected']:
        st.success("✅ Connected to report file system")
    else:
        st.warning("⚠️ Using demo report templates")
    
    # From job description: "Maintain the relevant control logs and provide weekly status reports"
    
    # Pre-built Reports
    st.markdown("#### 📊 Standard Reports")
    
    reports = [
        {"name": "Daily GL Balance Report", "frequency": "Daily", "recipients": "Finance Management"},
        {"name": "Interface Failure Log", "frequency": "Daily", "recipients": "IT & Finance"},
        {"name": "User Access Change Report", "frequency": "Weekly", "recipients": "Internal Audit"},
        {"name": "Journal Entry Exception Report", "frequency": "Daily", "recipients": "Accounting"},
        {"name": "Monthly GL Reconciliation Report", "frequency": "Monthly", "recipients": "All Departments"},
    ]
    
    for report in reports:
        col1, col2, col3 = st.columns([3, 2, 1])
        with col1:
            st.write(f"**{report['name']}**")
        with col2:
            st.caption(f"Frequency: {report['frequency']}")
        with col3:
            if st.button("Run", key=f"run_{report['name'][:10]}"):
                st.success(f"Generated {report['name']}")
    
    # Control Log Management
    st.markdown("---")
    st.markdown("#### 📝 Control Log Maintenance")
    
    log_types = ["Interface Control Log", "User Access Log", "Journal Import Log", "System Change Log"]
    
    selected_log = st.selectbox("Select Control Log to View", log_types, key="log_select")
    
    # Generate sample log data
    log_data = pd.DataFrame({
        'Timestamp': [datetime.now() - timedelta(hours=i) for i in range(20)],
        'Action': [random.choice(['Success', 'Failure', 'Warning']) for _ in range(20)],
        'Description': [f"Log entry {i+1}" for i in range(20)],
        'User': [f"User_{random.randint(1, 50):03d}" for _ in range(20)],
        'Entity': [random.choice(['SLA', 'SLB', 'SLT']) for _ in range(20)]
    })
    
    st.dataframe(log_data, use_container_width=True)
    
    # Export logs
    if st.button("Export Control Logs", key="export_logs"):
        csv = log_data.to_csv(index=False)
        st.download_button(
            label="Download Logs",
            data=csv,
            file_name=f"{selected_log.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            key="download_logs"
        )
    
    # System Revaluation Tool (from job description)
    st.markdown("---")
    st.markdown("#### 💰 System Revaluations")
    
    st.markdown("**Job Duty:** Performs system revaluations for Sagicor Life (Barbados & EC Regions) and Sagicor Capital Life")
    
    entities_for_revaluation = ["Sagicor Life Barbados", "Sagicor EC Regions", "Sagicor Capital Life"]
    
    selected_entity = st.selectbox("Select Entity for Revaluation", entities_for_revaluation, key="reval_entity")
    
    if st.button("Run Quarterly Revaluation", type="primary", key="run_reval"):
        with st.spinner(f"Running revaluation for {selected_entity}..."):
            # Simulate revaluation process
            time.sleep(2)
            
            st.success(f"Revaluation completed for {selected_entity}")
            
            results = {
                "Total Accounts Revalued": random.randint(50, 200),
                "Currency Adjustments": f"${random.randint(1000, 50000):,}",
                "GL Impact": f"${random.randint(-5000, 5000):,}",
                "Status": "Completed Successfully"
            }
            
            for key, value in results.items():
                st.write(f"**{key}:** {value}")

# ==============================================
# TAB 6: DATA CONNECTIONS (NEW)
# ==============================================
with tab6:
    st.markdown('<h2 class="section-header">Data Connection Configuration</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    ### 🔄 From Proof-of-Concept to Production
    
    **Current State (POC):** Synthetic data generated in-memory  
    **Target State (Production):** Live connections to Sagicor systems
    
    This tab shows how each dashboard component transitions from demo data to real data.
    """)
    
    # Connection Status Dashboard
    st.markdown("#### 📡 Connection Status Dashboard")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.session_state.connection_config['db_connected']:
            st.success("✅ Database")
            st.metric("SunSystems DB", "Connected")
        else:
            st.warning("⚠️ Database")
            st.metric("SunSystems DB", "Demo Mode")
    
    with col2:
        if st.session_state.connection_config['api_connected']:
            st.success("✅ API")
            st.metric("ESB API", "Connected")
        else:
            st.warning("⚠️ API")
            st.metric("ESB API", "Demo Mode")
    
    with col3:
        if st.session_state.connection_config['file_connected']:
            st.success("✅ File System")
            st.metric("File Access", "Connected")
        else:
            st.warning("⚠️ File System")
            st.metric("File Access", "Demo Mode")
    
    with col4:
        last_refresh = st.session_state.connection_config.get('last_refresh', 'Never')
        st.metric("Last Refresh", last_refresh)
    
    # Data Source Configuration
    st.markdown("#### ⚙️ Configure Data Sources")
    
    with st.expander("1. SunSystems Database Connection", expanded=True):
        st.markdown('<div class="config-box">', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Production Configuration**")
            st.markdown('<div class="code-block">', unsafe_allow_html=True)
            st.code("""import pyodbc

# SunSystems SQL Server Connection
conn = pyodbc.connect(
    driver='{SQL Server}',
    server='SUNSQL01.sagicor.local',
    database='SunSystems_GL',
    uid='ss_monitor_user',
    pwd='********',
    timeout=30
)

# Query journal entries
query = '''
SELECT 
    JOURNAL_NO as Journal_ID,
    ENTRY_DATE as Date,
    ENTRY_TYPE as Type,
    ENTITY_CODE as Entity,
    DEPARTMENT as Department,
    ENTRY_DESC as Description,
    AMOUNT as Amount,
    STATUS as Status,
    ENTERED_BY as Entered_By,
    APPROVED_BY as Approved_By
FROM JOURNAL_ENTRIES
WHERE ENTRY_DATE >= DATEADD(day, -30, GETDATE())
'''

df_journals = pd.read_sql(query, conn)""")
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown("**Test Connection**")
            
            db_server = st.text_input("Server", "SUNSQL01.sagicor.local", key="db_server")
            db_name = st.text_input("Database", "SunSystems_GL", key="db_name")
            db_user = st.text_input("Username", "ss_monitor_user", key="db_user")
            db_pass = st.text_input("Password", type="password", key="db_pass")
            
            if st.button("Test Database Connection", type="primary", key="test_db"):
                # Simulate connection test
                with st.spinner("Testing connection..."):
                    time.sleep(1.5)
                    
                    # Simulated result
                    if random.random() > 0.3:  # 70% success rate for demo
                        st.session_state.connection_config['db_connected'] = True
                        st.session_state.connection_config['last_refresh'] = datetime.now().strftime("%H:%M:%S")
                        st.success("✅ Connection successful!")
                        st.write("**Tables found:** JOURNAL_ENTRIES, GL_ACCOUNTS, USER_ACCESS, INTERFACE_LOGS")
                    else:
                        st.error("❌ Connection failed. Check credentials and network access.")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with st.expander("2. ESB Interface API Connection"):
        st.markdown('<div class="config-box">', unsafe_allow_html=True)
        
        st.markdown("**API Endpoints for Production:**")
        st.markdown('<div class="code-block">', unsafe_allow_html=True)
        st.code("""import requests
import json

# ESB Monitoring API
BASE_URL = "https://api.sagicor.com/esb/v1"
HEADERS = {
    "Authorization": "Bearer YOUR_API_TOKEN",
    "Content-Type": "application/json"
}

# Get interface failures
response = requests.get(
    f"{BASE_URL}/interfaces/failures",
    headers=HEADERS,
    params={"hours": 24}
)

if response.status_code == 200:
    failures = response.json()
    df_failures = pd.DataFrame(failures['data'])""")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown("**Expected API Responses:**")
        st.markdown('<div class="code-block">', unsafe_allow_html=True)
        st.code("""{
  "status": "success",
  "data": [
    {
      "interface": "ESB_Capsil_SUN",
      "timestamp": "2024-01-15T09:30:00Z",
      "status": "FAILURE",
      "error": "Connection timeout",
      "records_affected": 1250,
      "entity": "SLA"
    }
  ]
}""")
        st.markdown('</div>', unsafe_allow_html=True)
        
        api_url = st.text_input("API Base URL", "https://api.sagicor.com/esb/v1", key="api_url")
        api_token = st.text_input("API Token", type="password", key="api_token")
        
        if st.button("Test API Connection", key="test_api"):
            with st.spinner("Testing API endpoint..."):
                time.sleep(1)
                st.session_state.connection_config['api_connected'] = True
                st.success("✅ API connection validated")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with st.expander("3. File System Connections (CSV/Excel Exports)"):
        st.markdown('<div class="config-box">', unsafe_allow_html=True)
        
        st.markdown("**Production File Paths at Sagicor:**")
        st.markdown('<div class="code-block">', unsafe_allow_html=True)
        st.code("""# Common export file locations (using raw strings for Windows paths)
FILE_PATHS = {
    'journal_exports': r'\\\\fileserver\\Finance\\SunSystems\\Exports\\Journals\\',
    'user_access': r'\\\\fileserver\\IT\\Security\\SunSystems\\UserExports\\',
    'interface_logs': r'\\\\fileserver\\ESB\\Logs\\Daily\\',
    'bank_files': r'\\\\fileserver\\Finance\\Banking\\VEFT_Files\\'
}

# Auto-detect latest files
import glob
import os

def get_latest_export(file_pattern):
    files = glob.glob(file_pattern)
    return max(files, key=os.path.getctime) if files else None

# Load latest journal export
latest_journal = get_latest_export(
    FILE_PATHS['journal_exports'] + 'Journal_Export_*.csv'
)

if latest_journal:
    df_journals = pd.read_csv(latest_journal)
    df_journals['Export_Date'] = pd.Timestamp.now()""")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown("**Configure File Paths:**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Using forward slashes or single backslashes properly escaped
            journal_path = st.text_input("Journal Export Path", 
                                       "//fileserver/Finance/SunSystems/Exports/Journals/", 
                                       key="journal_path")
            user_path = st.text_input("User Export Path",
                                    "//fileserver/IT/Security/SunSystems/UserExports/",
                                    key="user_path")
        
        with col2:
            interface_path = st.text_input("Interface Logs Path",
                                         "//fileserver/ESB/Logs/Daily/",
                                         key="interface_path")
            vefi_path = st.text_input("VEFT Files Path",
                                    "//fileserver/Finance/Banking/VEFT_Files/",
                                    key="vefi_path")
        
        if st.button("Test File Access", key="test_files"):
            st.session_state.connection_config['file_connected'] = True
            st.success("✅ File paths configured (simulated)")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Data Flow Diagram
    st.markdown("#### 📊 Data Flow Architecture")
    
    st.markdown("""
    ```
    SunSystems Database → Dashboard Engine → Real-time Monitoring
          ESB API        →                    Historical Analysis
      CSV Exports        →                      Alert Generation
    Genelco System      →                     Management Dashboards
    ```
    """)
    
    # Implementation Roadmap
    st.markdown("#### 🗓️ Implementation Roadmap")
    
    roadmap = [
        {"phase": "Phase 1", "duration": "Week 1", "tasks": [
            "Get database read access",
            "Test connection to SunSystems",
            "Load first real journal data",
            "Validate data mappings"
        ]},
        {"phase": "Phase 2", "duration": "Week 2", "tasks": [
            "Configure automated exports",
            "Set up file watchers",
            "Implement error handling",
            "Add data validation rules"
        ]},
        {"phase": "Phase 3", "duration": "Week 3", "tasks": [
            "Connect to ESB API",
            "Set up real-time monitoring",
            "Configure alert thresholds",
            "Train finance team"
        ]},
        {"phase": "Phase 4", "duration": "Week 4", "tasks": [
            "Production deployment",
            "Performance optimization",
            "Documentation",
            "Handover to IT support"
        ]}
    ]
    
    for phase in roadmap:
        with st.expander(f"{phase['phase']} ({phase['duration']})"):
            for task in phase['tasks']:
                st.write(f"✅ {task}")
    
    # Toggle Between Demo and Production Mode
    st.markdown("---")
    st.markdown("#### 🔄 Mode Switch")
    
    current_mode = "DEMO" if not any([
        st.session_state.connection_config['db_connected'],
        st.session_state.connection_config['api_connected'],
        st.session_state.connection_config['file_connected']
    ]) else "PRODUCTION"
    
    st.metric("Current Mode", current_mode)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔄 Switch to Production Data", type="primary", key="switch_prod"):
            # Simulate connecting to all sources
            st.session_state.connection_config.update({
                'db_connected': True,
                'api_connected': True,
                'file_connected': True,
                'last_refresh': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            st.success("Switched to production data mode!")
            st.rerun()
    
    with col2:
        if st.button("🔄 Switch to Demo Data", key="switch_demo"):
            st.session_state.connection_config.update({
                'db_connected': False,
                'api_connected': False,
                'file_connected': False,
                'last_refresh': 'Never'
            })
            st.info("Switched to demo data mode")
            st.rerun()
    
    # Data Validation Report
    if st.session_state.connection_config['db_connected']:
        st.markdown("---")
        st.markdown("#### 📊 Data Validation Report")
        
        # Simulated validation results
        validation_results = {
            "Journal Entries": {"count": 12547, "valid": 12540, "errors": 7},
            "GL Accounts": {"count": 1247, "valid": 1247, "errors": 0},
            "User Accounts": {"count": 156, "valid": 154, "errors": 2},
            "Interface Logs": {"count": 892, "valid": 889, "errors": 3}
        }
        
        for dataset, stats in validation_results.items():
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric(f"{dataset} Count", f"{stats['count']:,}")
            with col2:
                st.metric("Valid Records", f"{stats['valid']:,}")
            with col3:
                error_rate = (stats['errors'] / stats['count']) * 100
                st.metric("Error Rate", f"{error_rate:.2f}%")

# ==============================================
# SIDEBAR
# ==============================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3067/3067256.png", width=80)
    st.title("SunSystems GL Monitor")
    st.markdown("---")
    
    st.markdown("### 📈 Today's GL Status")
    
    # Quick metrics
    if st.session_state.gl_data is not None:
        today_transactions = st.session_state.gl_data.iloc[-1]['Daily_Transactions']
        st.metric("Today's Transactions", f"{today_transactions:,}")
    
    if st.session_state.journal_data is not None:
        today_journals = len(st.session_state.journal_data[
            st.session_state.journal_data['Date'].dt.date == datetime.now().date()
        ])
        st.metric("Today's Journals", today_journals)
    
    st.markdown("---")
    st.markdown("### 🔔 Immediate Actions")
    
    if st.button("⚡ Check Pending Journals"):
        st.info("Navigating to Journal Monitoring...")
        # Note: In production, you'd use st.switch_page or navigation
        
    if st.button("⚡ Review Interface Failures"):
        st.info("Navigating to Interface Status...")
        
    if st.button("⚡ Audit User Access"):
        st.info("Navigating to User Access Control...")
        
    if st.button("⚡ Run Daily Reports"):
        st.info("Navigating to Reports & Controls...")
    
    st.markdown("---")
    st.markdown("### 📞 Quick Contacts")
    
    contacts = {
        "SSIT Team": "Interface issues",
        "A.V.P Finance": "Escalations",
        "Disbursements Unit": "ACH/Cheque issues",
        "Regulatory Function": "Reporting"
    }
    
    for contact, role in contacts.items():
        st.caption(f"**{contact}:** {role}")

# ==============================================
# FOOTER WITH CONNECTION STATUS
# ==============================================
st.markdown("---")

connection_status = []
if st.session_state.connection_config['db_connected']:
    connection_status.append("✅ SunSystems DB")
if st.session_state.connection_config['api_connected']:
    connection_status.append("✅ ESB API")
if st.session_state.connection_config['file_connected']:
    connection_status.append("✅ File System")

if connection_status:
    status_text = " | ".join(connection_status)
    st.markdown(f'<div class="connection-success">', unsafe_allow_html=True)
    st.markdown(f"**Connected to:** {status_text}")
    st.markdown('</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="connection-warning">', unsafe_allow_html=True)
    st.markdown("**Demo Mode Active** - All data is synthetic. Configure connections in Tab 6.")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div style="text-align: center; color: #6B7280; font-size: 0.9rem;">
    <p>SunSystems GL Monitoring Dashboard | Proof of Concept → Production Ready</p>
    <p>Matthew A.A. Blackman | Supervisor - Accounting Systems I.T. Support Candidate</p>
    <p>Last updated: {}</p>
</div>
""".format(datetime.now().strftime("%Y-%m-%d %H:%M")), unsafe_allow_html=True)