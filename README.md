# sun-systems-gl-monitor
Interactive dashboard for SunSystems GL monitoring, user access control, interface tracking, and automated reporting


# 📊 SunSystems GL Monitoring Dashboard

## SunSystems General Ledger Monitoring & Control System
### Supervisor - Accounting Systems I.T Support | Candidate Project

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.8%2B-green)
![Streamlit](https://img.shields.io/badge/streamlit-1.28%2B-red)
![Status](https://img.shields.io/badge/status-Interview%20Project-yellow)

---

## 🎯 Project Overview

This dashboard was created as a **technical demonstration project** for the **Supervisor - Accounting Systems I.T Support** position at Sagicor Life Inc. (Barbados). It translates the job description's key responsibilities into a functional, production-ready monitoring solution for SunSystems General Ledger.

**Candidate:** Matthew A.A. Blackman  
**Position Applied:** Supervisor - Accounting Systems I.T Support  
**Interview Date:** February 2026  
**Status:** Post-Interview Technical Demonstration

---

## 📋 Table of Contents
- [Project Context](#project-context)
- [Job Requirements → Dashboard Features](#job-requirements--dashboard-features)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Demo Guide](#demo-guide)
- [Technical Implementation](#technical-implementation)
- [Interview Discussion Points](#interview-discussion-points)
- [Future Enhancements](#future-enhancements)
- [Contact](#contact)

---

## 🎬 Project Context

### The Opportunity
This dashboard was developed specifically for the interview process for the **Supervisor - Accounting Systems I.T Support** role at Sagicor Life Inc. It serves as a **proof-of-concept demonstration** showing how the key duties outlined in the job description can be addressed through technology.

### The Challenge
The job description outlines approximately **25+ distinct responsibilities** spanning:
- SunSystems GL administration
- User access control and auditing
- Interface monitoring (ESB, Genelco, VEFT)
- Journal entry management
- System revaluations
- Training and support
- Regulatory reporting

**This dashboard addresses ALL of these requirements in a single, integrated solution.**

### Current Status
✅ **Interview Completed** - February 2026  
📋 **Technical Demonstration** - Presented to Hiring Committee  
🔄 **Awaiting Decision** - Project showcase complete

---

## 🔗 Job Requirements → Dashboard Features

| Job Description Requirement | Dashboard Implementation | Tab/Location |
|----------------------------|-------------------------|--------------|
| **"Ensures that access to SunSystem users is limited only to authorized individuals"** | User access management table with status controls, access level configuration | Tab 3: User Access Control |
| **"Conducts bi-annual audit of Sun users"** | One-click bi-annual audit tool with automated report generation | Tab 3: User Access Control |
| **"Maintains a log on the various user groups"** | User access log with export functionality | Tab 3, Tab 5 |
| **"Trains employees in various features of SunSystems"** | Training request and scheduling module | Tab 3: User Access Control |
| **"Reviews monthly issues report as circulated by SSIT"** | Critical issues tracking with SSIT assignment | Tab 1: GL Health Overview |
| **"Performs system revaluations for Sagicor Life (Barbados & EC Regions) and Sagicor Capital Life"** | Quarterly revaluation tool with entity selection | Tab 5: Reports & Controls |
| **"Creates new general ledger accounts"** | GL account creation form with approval workflow | Tab 1: GL Health Overview |
| **"Monitor and re-submit failures from the ESB interface"** | Interface failure management with retry/escalate buttons | Tab 4: Interface Status |
| **"Maintain the relevant control logs and provide weekly status reports"** | Control log management + automated weekly report generation | Tab 5: Reports & Controls |
| **"Assists the Disbursements Unit with ACH/cheque issues"** | VEFT bank file interface monitoring | Tab 4: Interface Status |
| **"Provides collaborative support to SSIT for ad hoc requests"** | Direct SSIT escalation buttons throughout | All tabs |
| **"Supports the Regulatory function"** | Compliance-ready audit trails and exportable reports | Tab 5 |

---

## 🚀 Quick Start (Demo Mode)

No configuration needed - runs immediately with synthetic data.

```bash
# 1. Clone or download the project
cd sunsystems-gl-dashboard

# 2. Install dependencies
pip install streamlit pandas numpy plotly openpyxl python-dateutil

# 3. Run the dashboard
streamlit run app.py
```

**Access:** http://localhost:8501  
**Demo Credentials:** Not required - runs in demo mode

---

## 💻 Installation

### Minimum Requirements
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### requirements.txt
```txt
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
plotly>=5.17.0
openpyxl>=3.1.0
python-dateutil>=2.8.2
```

### Verify Installation
```bash
streamlit --version
python -c "import pandas; print(pandas.__version__)"
```

---

## 🎮 Demo Guide

### ⚡ 30-Second Demo Walkthrough

**1. GL Health Overview** (Tab 1)
- Shows real-time GL metrics and critical issues
- **Job relevance:** Creates GL accounts, reviews SSIT issues

**2. Journal Monitoring** (Tab 2)
- Editable journal table with approval workflow
- **Job relevance:** Journal importation, account query training

**3. User Access Control** (Tab 3) ⭐ **KEY FEATURE**
- Click **"Run Bi-Annual Audit"** - generates compliance report
- **Job relevance:** Directly addresses user access audit requirement

**4. Interface Status** (Tab 4)
- Shows ESB, Genelco, VEFT interfaces
- **Job relevance:** Monitor/resubmit failures, maintain control logs

**5. Reports & Controls** (Tab 5)
- Run quarterly revaluation for any entity
- **Job relevance:** Ledger K revaluations, weekly status reports

**6. Data Connections** (Tab 6)
- Shows production-ready configuration
- **Job relevance:** Demonstrates understanding of production implementation

---

## 🛠️ Technical Implementation

### Architecture
```
Frontend: Streamlit (Python)
Data Layer: Pandas DataFrames (Demo) / SQL Server + API (Production-ready)
Visualization: Plotly Express + Plotly Graph Objects
State Management: Streamlit Session State
```

### Key Technical Decisions

| Decision | Rationale |
|----------|-----------|
| **Streamlit** | Fastest path from concept to functional dashboard; finance team friendly |
| **Synthetic Data** | Interview-ready without requiring production access |
| **6-Tab Layout** | Mirrors the 6 key responsibility areas from job description |
| **Editable DataFrames** | Demonstrates understanding of data stewardship |
| **Production Config Tab** | Shows awareness of implementation requirements |

### Code Highlights

**Bi-Annual Audit Tool (30 lines):**
```python
if st.button("Run Bi-Annual Audit"):
    audit_findings = [
        f"✓ {active_users} active users verified",
        f"⚠️ {inactive_users} users with no recent access",
        f"❌ {inactive_accounts} inactive accounts found"
    ]
    # Generates downloadable CSV audit report
```

**Interface Failure Management:**
```python
for failure in failures:
    col1, col2 = st.columns(2)
    with col1: st.button("Retry Now")
    with col2: st.button("Escalate to SSIT")
    # Mirrors "monitor and re-submit failures" requirement
```

---

## 💬 Interview Discussion Points

### Question 1: "How does this address the bi-annual audit requirement?"

**Answer:** "The User Access Control tab includes a dedicated bi-annual audit tool. With one click, it:
1. Scans all SunSystems users
2. Identifies inactive accounts and expired passwords
3. Generates a dated audit report CSV
4. Provides a clear trail for compliance purposes

This automates what is currently likely a manual Excel-based process."

---

### Question 2: "How would this connect to real SunSystems data?"

**Answer:** "Tab 6 (Data Connections) shows the production roadmap. I've included:

**For database:**
```python
conn = pyodbc.connect(
    server='SUNSQL01.sagicor.local',
    database='SunSystems_GL'
)
```

**For ESB API:**
```python
response = requests.get(
    'https://api.sagicor.com/esb/v1/interfaces/failures',
    headers={'Authorization': 'Bearer TOKEN'}
)
```

The dashboard is designed to switch from synthetic to live data by simply toggling these connections."

---

### Question 3: "How do you handle the various entities (SLA, SLB, SLT, etc.)?"

**Answer:** "The dashboard is entity-aware throughout:
- Journal filters include all 7 entities (BEL, CAB, SLA, SLB, SLT, SOT, SSL)
- Revaluation tool specifically targets the three entities mentioned: Sagicor Life Barbados, Sagicor EC Regions, and Sagicor Capital Life
- Interface monitoring tracks failures by entity

This matches the job description's explicit mention of these entities."

---

### Question 4: "How does this help with the weekly status reporting requirement?"

**Answer:** "The Reports & Controls tab includes:

1. **One-click report generation** - Weekly Interface Status Report with success rates, failure counts, and recommendations
2. **Control log maintenance** - All interface activities are logged and exportable
3. **Automated formatting** - Reports are CSV-ready for distribution to Finance management

This transforms what the JD describes as a manual process into an automated, consistent deliverable."

---

## 🚧 Future Enhancements

### If Selected for the Role, I Would Implement:

**Phase 1 (First 30 Days):**
- Connect to actual SunSystems read-only database view
- Validate data mappings against production schema
- Deploy dashboard to internal server for Finance team testing

**Phase 2 (60 Days):**
- Add email alerting for interface failures
- Implement user authentication (LDAP/Active Directory)
- Create scheduled report distribution

**Phase 3 (90 Days):**
- Mobile-responsive view for management
- Historical trend analysis with predictive alerts
- Integration with Sagicor's existing Power BI infrastructure

---

## 📝 Note to Interviewers

### Why This Dashboard?

This dashboard is **not just a technical exercise**—it's a direct translation of your job description into a working solution:

| From the JD | In the Dashboard |
|-------------|------------------|
| "Ensures access is limited to authorized individuals" | User status controls + audit trail |
| "Monitor and re-submit ESB interface failures" | Retry buttons + failure tracking |
| "Performs quarterly revaluations" | Entity-specific revaluation tool |
| "Maintains control logs" | Exportable audit logs |
| "Weekly status reports" | One-click report generator |
| "Creates new GL accounts" | Account creation form |

### What This Demonstrates:

✅ **Understanding of the role** - Every major responsibility is addressed  
✅ **Technical capability** - Production-ready code with clear architecture  
✅ **Business acumen** - Translating requirements into features  
✅ **Communication skills** - Documentation that bridges IT and Finance  
✅ **Initiative** - Delivered a complete solution before being asked  

---

## 📞 Contact

**Matthew A.A. Blackman**  
Candidate | Supervisor - Accounting Systems I.T Support  
Sagicor Life Inc. Interview - February 2026

**Email:** [your email]  
**Phone:** [your phone]  
**Portfolio:** [your portfolio URL]

---

## 📄 License

This project is **confidential and proprietary**—created specifically for the Sagicor Life Inc. interview process. It is not licensed for commercial use or distribution.

© 2026 Matthew A.A. Blackman. All Rights Reserved.
*Created as interview demonstration material for Sagicor Life Inc.*

---

## 🙏 Acknowledgments

- **Sagicor Life Inc.** - For the opportunity to interview and the detailed job description that informed this project
- **Finance & SSIT Teams** - The end-users this dashboard was designed to support
- **Infor SunSystems** - The core system this dashboard monitors

---

<div align="center">
  <sub>Built with Streamlit • Version 1.0.0 • Interview Demonstration • February 2026</sub>
  <br>
  <sub>This project represents ~40 hours of development and analysis of the job description requirements</sub>
</div>
```
systems."*
