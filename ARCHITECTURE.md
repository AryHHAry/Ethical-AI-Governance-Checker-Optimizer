# 🏗️ Architecture Documentation

Technical architecture documentation for **Ethical AI Governance Checker Optimizer**.

---

## 📋 Table of Contents

1. [System Overview](#system-overview)
2. [Technology Stack](#technology-stack)
3. [Application Architecture](#application-architecture)
4. [Data Flow](#data-flow)
5. [Module Structure](#module-structure)
6. [Algorithms & Formulas](#algorithms--formulas)
7. [Security Architecture](#security-architecture)
8. [Performance Considerations](#performance-considerations)
9. [Future Architecture](#future-architecture)

---

## 🎯 System Overview

### Purpose
Web-based AI governance auditing tool untuk SMB di Indonesia, fokus pada compliance ethics dan bias detection.

### Architecture Pattern
- **Monolithic web application** (v1.0)
- **Client-Server model** dengan Streamlit framework
- **Stateless** design (no database/persistent storage)
- **Single-page application** dengan multiple views

### Deployment Model
- **Local deployment** (development)
- **Cloud deployment** (Streamlit Cloud, AWS EC2, Heroku)
- **Containerized** (Docker support)

---

## 🔧 Technology Stack

### Core Framework
```
Streamlit 1.31.0
├── Web UI framework
├── Built-in routing & state management
└── WebSocket for real-time updates
```

### Data Processing
```
Python 3.9+
├── Pandas 2.2.0        → Data manipulation & CSV handling
├── NumPy 1.26.3        → Numerical computations
└── OpenPyXL 3.1.2      → Excel export
```

### Visualization
```
Matplotlib 3.8.2
├── Bar charts (metrics breakdown)
├── Pie charts (risk distribution)
└── Comparison charts (baseline vs scenario)
```

### PDF Generation
```
FPDF 1.7.2
├── Policy template exports
└── Audit report generation
```

### Image Processing
```
Pillow 10.2.0
└── Flowchart upload handling (PNG/JPG)
```

### Future Integrations (Planned)
```
- Qiskit          → Quantum simulation
- Fairlearn       → Advanced fairness metrics
- Transformers    → NLP for prompt analysis
- Scikit-learn    → ML-based bias detection
- PuLP            → Optimization recommendations
```

---

## 🏛️ Application Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                      User Browser                        │
│              (Chrome, Firefox, Safari, Edge)             │
└────────────────────┬────────────────────────────────────┘
                     │ HTTP/WebSocket
                     ▼
┌─────────────────────────────────────────────────────────┐
│                   Streamlit Server                       │
│  ┌──────────────────────────────────────────────────┐   │
│  │              Frontend (Rendered)                  │   │
│  │  • Multi-page UI (Home, Audit, Simulate, etc.)   │   │
│  │  • Custom CSS styling                            │   │
│  │  • Reactive components (sliders, forms, charts)  │   │
│  └──────────────────┬───────────────────────────────┘   │
│                     │                                     │
│  ┌──────────────────▼───────────────────────────────┐   │
│  │            Business Logic Layer                   │   │
│  │  • Audit engine (calculate_governance_score)     │   │
│  │  • Fairness calculator (disparate impact)        │   │
│  │  • Policy generator (template engine)            │   │
│  │  • Scenario simulator (what-if analysis)         │   │
│  └──────────────────┬───────────────────────────────┘   │
│                     │                                     │
│  ┌──────────────────▼───────────────────────────────┐   │
│  │              Data Layer                           │   │
│  │  • Session state (st.session_state)              │   │
│  │  • In-memory data processing (Pandas)            │   │
│  │  • File I/O (CSV, Excel, PDF export)             │   │
│  └───────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

### Component Breakdown

#### 1. **Presentation Layer** (Streamlit UI)
- **Pages**: 6 main pages (Home, Audit, Simulate, Policy, What-If, About)
- **Components**: Forms, sliders, file uploaders, dataframes, charts
- **State Management**: `st.session_state` for cross-page data
- **Styling**: Custom CSS via `st.markdown()`

#### 2. **Business Logic Layer** (Python Functions)
Core calculation functions:
- `calculate_privacy_compliance()` → Privacy score (0-1)
- `calculate_fairness_score()` → Fairness metrics
- `calculate_transparency()` → Transparency assessment
- `calculate_humane_factor()` → Humane scoring
- `calculate_governance_score()` → Composite score
- `calculate_risk_level()` → Risk assessment
- `generate_recommendations()` → Action items
- `generate_policy_template()` → Policy docs

#### 3. **Data Layer**
- **Session State**: Temporary storage untuk audit results
- **File Processing**: Pandas untuk CSV/Excel, FPDF untuk PDF
- **No Database**: v1.0 adalah stateless (no persistent storage)

---

## 🔄 Data Flow

### Audit Workflow Data Flow

```
User Input
    │
    ├─→ Workflow Description (text)
    ├─→ AI Model Details (text)
    ├─→ Business Context (text)
    ├─→ Empathy Index (0-100)
    ├─→ Collective Responsibility (0-100)
    ├─→ Regulasi Flags (GDPR/AI Act)
    │
    ▼
Calculation Engine
    │
    ├─→ calculate_privacy_compliance()
    │       • Keyword analysis
    │       • Risk keyword penalties
    │       • Regulasi bonuses
    │       → Privacy Score (0-1)
    │
    ├─→ calculate_fairness_score()
    │       • Disparate impact (if data available)
    │       • Keyword analysis (if no data)
    │       → Fairness Score (0-1)
    │
    ├─→ calculate_transparency()
    │       • Transparency keyword check
    │       • Description length bonus
    │       → Transparency Score (0-1)
    │
    ├─→ calculate_humane_factor()
    │       • Empathy index normalization
    │       • Collective responsibility normalization
    │       • Context bonus
    │       → Humane Score (0-1)
    │
    ▼
Composite Scoring
    │
    └─→ Governance Score = Privacy×25% + Fairness×25% + 
                           Transparency×20% + Humane×30%
    │
    └─→ Risk Level = BiasProb×40% + PrivacyRisk×30% + 
                     SocialImpact×30%
    │
    ▼
Results Storage (Session State)
    │
    ├─→ st.session_state.results = {
    │       governance_score, privacy, fairness, 
    │       transparency, humane, risk_level, ...
    │   }
    │
    ▼
Visualization & Export
    │
    ├─→ Charts (matplotlib)
    ├─→ Recommendations (text)
    ├─→ CSV export (pandas)
    ├─→ Excel export (openpyxl)
    └─→ PDF report (fpdf)
```

### Fairness Analysis Data Flow

```
User Upload CSV
    │
    ▼
Pandas DataFrame
    │
    ├─→ Select protected_attribute (e.g., gender)
    ├─→ Select target_variable (e.g., hired)
    │
    ▼
Disparate Impact Calculation
    │
    ├─→ Group by protected_attribute
    ├─→ Calculate positive_rate per group
    │       positive_rate = mean(target_variable)
    │
    ├─→ Find max_rate, min_rate
    │
    └─→ Disparate Impact Ratio = min_rate / max_rate
    │
    ▼
Bias Assessment
    │
    ├─→ if DI_Ratio >= 0.8: FAIR ✅
    ├─→ if DI_Ratio < 0.8: BIASED ❌
    │
    └─→ Bias Probability = (1 - DI_Ratio) × 100%
    │
    ▼
Visualization
    │
    ├─→ Bar chart (positive rates by group)
    ├─→ Breakdown table
    └─→ Recommendations
```

---

## 📦 Module Structure

### File Organization

```
ethical-ai-governance-checker/
│
├── app.py                      # Main application (6,000+ lines)
│   ├── Configuration & Setup
│   ├── Helper Functions
│   │   ├── calculate_privacy_compliance()
│   │   ├── calculate_fairness_score()
│   │   ├── calculate_transparency()
│   │   ├── calculate_humane_factor()
│   │   ├── calculate_governance_score()
│   │   ├── calculate_risk_level()
│   │   ├── generate_recommendations()
│   │   ├── create_visualization()
│   │   ├── generate_policy_template()
│   │   └── generate_pdf_report()
│   ├── UI Components
│   │   ├── Sidebar (navigation)
│   │   ├── Page: Home & Vision
│   │   ├── Page: Audit Workflow
│   │   ├── Page: Simulate Impact
│   │   ├── Page: Policy Generator
│   │   ├── Page: What-If Scenarios
│   │   └── Page: About & Help
│   └── Footer
│
├── requirements.txt            # Python dependencies
├── README.md                   # Main documentation
├── QUICKSTART.md              # Quick start guide
├── FAQ.md                     # Frequently asked questions
├── CHANGELOG.md               # Version history
├── CONTRIBUTING.md            # Contribution policy
├── LICENSE                    # Proprietary license
├── DEPLOYMENT.md              # Deployment guide
├── ARCHITECTURE.md            # This file
├── .gitignore                 # Git ignore rules
│
└── sample_hiring_data.csv     # Sample data for testing
```

### Function Dependencies

```
Main Flow:
    streamlit UI
        ↓
    User Input
        ↓
    calculate_privacy_compliance()
    calculate_fairness_score()
    calculate_transparency()
    calculate_humane_factor()
        ↓
    calculate_governance_score()
        ↓
    calculate_risk_level()
        ↓
    generate_recommendations()
        ↓
    create_visualization()
        ↓
    Display Results
        ↓
    generate_policy_template()
    generate_pdf_report()
        ↓
    Export (CSV/Excel/PDF)
```

---

## 🧮 Algorithms & Formulas

### 1. Privacy Compliance Score

**Algorithm**: Rule-based keyword analysis

```python
def calculate_privacy_compliance(workflow_desc, regulasi_gdpr, regulasi_ai_act):
    score = 0.5  # baseline
    
    # Privacy keywords bonus
    privacy_keywords = ['data', 'privasi', 'privacy', 'perlindungan', 
                       'protection', 'enkripsi', 'encryption', 
                       'anonim', 'anonymous']
    for keyword in privacy_keywords:
        if keyword in workflow_desc.lower():
            score += 0.05
    
    # Risk keywords penalty
    risk_keywords = ['bocor', 'leak', 'publik', 'public', 
                    'share', 'bagikan', 'expose']
    for keyword in risk_keywords:
        if keyword in workflow_desc.lower():
            score -= 0.1
    
    # Regulasi bonus
    if regulasi_gdpr:
        score += 0.1
    if regulasi_ai_act:
        score += 0.1
    
    return max(0, min(1, score))  # clamp to [0, 1]
```

**Formula**:
```
Privacy = 0.5 + Σ(privacy_keyword_bonuses) 
              - Σ(risk_keyword_penalties)
              + regulasi_bonuses
          
Clamped to [0, 1]
```

### 2. Fairness Score

**Algorithm**: Disparate Impact Ratio (AIF360-inspired)

```python
def calculate_fairness_score(data_sample):
    if data_sample is not None:
        # Calculate demographic parity
        protected_groups = data_sample[protected_attr].unique()
        positive_rates = []
        
        for group in protected_groups:
            group_data = data_sample[data_sample[protected_attr] == group]
            positive_rate = group_data[target_var].mean()
            positive_rates.append(positive_rate)
        
        # Disparate Impact
        max_rate = max(positive_rates)
        min_rate = min(positive_rates)
        disparate_impact = min_rate / max_rate
        
        return disparate_impact  # [0, 1]
    else:
        # Fallback: keyword analysis
        return keyword_based_score()  # [0, 1]
```

**Formula**:
```
Fairness = min(positive_rate_i) / max(positive_rate_i)

Where:
  positive_rate_i = proportion of positive outcomes for group i
  
Standard: Fairness >= 0.8 (EEOC 80% rule)
```

### 3. Transparency Score

**Algorithm**: Keyword analysis + length heuristic

```python
def calculate_transparency(workflow_desc, ai_model_details):
    score = 0.5  # baseline
    
    transparency_keywords = ['explainable', 'transparan', 'transparent',
                            'jelas', 'clear', 'dokumentasi',
                            'documentation', 'audit trail']
    
    combined_text = (workflow_desc + " " + ai_model_details).lower()
    
    for keyword in transparency_keywords:
        if keyword in combined_text:
            score += 0.07
    
    # Length bonus (more detail = more transparent)
    if len(workflow_desc) > 200:
        score += 0.1
    
    return max(0, min(1, score))
```

**Formula**:
```
Transparency = 0.5 + Σ(transparency_keyword_bonuses)
                   + length_bonus

Clamped to [0, 1]
```

### 4. Humane Factor Score

**Algorithm**: Weighted average of empathy + collective responsibility

```python
def calculate_humane_factor(empathy_index, collective_responsibility, context):
    empathy_norm = empathy_index / 100
    collective_norm = collective_responsibility / 100
    
    # Context bonus
    context_bonus = 0
    humane_contexts = ['hr', 'hiring', 'customer service', 
                      'pelanggan', 'karyawan', 'employee']
    for ctx in humane_contexts:
        if ctx in context.lower():
            context_bonus = 0.1
            break
    
    return min(1, (empathy_norm * 0.5 + collective_norm * 0.5 + context_bonus))
```

**Formula**:
```
Humane = (Empathy/100 × 0.5) + (Collective_Responsibility/100 × 0.5) 
         + context_bonus

Clamped to [0, 1]
```

### 5. Governance Score

**Algorithm**: Weighted composite score

```python
def calculate_governance_score(privacy, fairness, transparency, humane):
    return (privacy * 0.25 + 
            fairness * 0.25 + 
            transparency * 0.20 + 
            humane * 0.30) * 100
```

**Formula**:
```
Governance Score = (Privacy × 25% + Fairness × 25% + 
                   Transparency × 20% + Humane × 30%) × 100%

Range: [0, 100]
Standard: >= 80%
```

**Weights Rationale**:
- **Humane (30%)**: Highest weight karena focus on human-centric AI
- **Privacy (25%)**: Critical untuk GDPR/AI Act compliance
- **Fairness (25%)**: Essential untuk non-discrimination
- **Transparency (20%)**: Important tapi bisa kompensasi dengan dokumentasi eksternal

### 6. Risk Level

**Algorithm**: Weighted risk composite

```python
def calculate_risk_level(fairness, privacy, humane):
    bias_prob = 1 - fairness
    privacy_risk = 1 - privacy
    social_impact = 1 - humane
    
    risk = (bias_prob * 0.4 + 
            privacy_risk * 0.3 + 
            social_impact * 0.3) * 100
    
    if risk < 30:
        return "Low", risk, "#28a745"
    elif risk < 70:
        return "Medium", risk, "#ffc107"
    else:
        return "High", risk, "#dc3545"
```

**Formula**:
```
Risk = (Bias_Probability × 40% + Privacy_Risk × 30% + 
        Social_Impact × 30%) × 100%

Where:
  Bias_Probability = 1 - Fairness
  Privacy_Risk = 1 - Privacy
  Social_Impact = 1 - Humane

Classification:
  Low: Risk < 30%
  Medium: 30% <= Risk < 70%
  High: Risk >= 70%
```

---

## 🔒 Security Architecture

### Current Security (v1.0)

#### 1. **Local Execution**
- ✅ No external API calls (default)
- ✅ All processing in-memory
- ✅ No data sent to third parties

#### 2. **Data Privacy**
- ✅ No persistent storage
- ✅ Session-based state (cleared on browser close)
- ✅ User responsible for data anonymization

#### 3. **Input Validation**
```python
# File upload validation
if uploaded_file:
    if uploaded_file.type not in ['text/csv', 'image/png', 'image/jpeg']:
        st.error("Invalid file type")
        return
    
    if uploaded_file.size > 5 * 1024 * 1024:  # 5 MB limit
        st.error("File too large")
        return
```

#### 4. **XSS Prevention**
- Streamlit auto-escapes user input
- No eval() or exec() di code
- Markdown rendering sanitized

#### 5. **CSRF Protection**
- Streamlit built-in CSRF tokens
- WebSocket authentication

### Future Security Enhancements

#### 1. **Authentication & Authorization** (v2.0+)
```python
# Planned
import streamlit_authenticator as stauth

authenticator = stauth.Authenticate(
    credentials,
    cookie_name='governance_checker',
    cookie_expiry_days=30
)

name, auth_status, username = authenticator.login('Login', 'main')
if auth_status:
    # Show app
else:
    st.error("Access denied")
```

#### 2. **Data Encryption**
```python
# Planned for sensitive data
from cryptography.fernet import Fernet

def encrypt_data(data, key):
    f = Fernet(key)
    return f.encrypt(data.encode())
```

#### 3. **Rate Limiting**
```python
# Planned to prevent abuse
from slowapi import Limiter

limiter = Limiter(key_func=lambda: request.remote_addr)

@limiter.limit("10/minute")
def audit_workflow():
    ...
```

#### 4. **Audit Logging**
```python
# Planned for compliance
import logging

logging.basicConfig(
    filename='audit.log',
    level=logging.INFO,
    format='%(asctime)s - %(user)s - %(action)s - %(ip)s'
)

logging.info(f"User {user_id} performed audit on workflow {workflow_id}")
```

---

## ⚡ Performance Considerations

### Current Optimizations (v1.0)

#### 1. **Streamlit Caching**
```python
@st.cache_data
def load_heavy_data():
    # Expensive computation cached
    return result
```

#### 2. **Lazy Loading**
```python
# Heavy libraries imported only when needed
if user_action == "audit":
    import heavy_library
```

#### 3. **Efficient Data Structures**
```python
# Use NumPy arrays instead of lists for numerical ops
import numpy as np
scores = np.array([privacy, fairness, transparency, humane])
governance = np.average(scores, weights=[0.25, 0.25, 0.20, 0.30])
```

### Performance Benchmarks

**Hardware**: MacBook Pro M1, 16 GB RAM

| Operation | Time (avg) | Notes |
|-----------|-----------|-------|
| Page load | 0.5s | First load |
| Audit calculation | 0.1s | With description input |
| Fairness analysis | 0.3s | With 1000 rows CSV |
| PDF generation | 1.2s | Full report |
| Chart rendering | 0.2s | Matplotlib |

### Bottlenecks Identified

1. **PDF Generation**: Slowest operation (~1.2s)
   - **Solution**: Async PDF generation (planned v2.0)

2. **Large CSV Processing**: Slows with >10,000 rows
   - **Solution**: Sampling or chunking (planned)

3. **Session State Size**: Can grow large with multiple audits
   - **Solution**: LRU cache for session state (planned)

### Scalability Plan

#### Vertical Scaling
- **Current**: Single-threaded Streamlit
- **Future**: Multi-worker deployment (Gunicorn)

#### Horizontal Scaling
- **Current**: Single instance
- **Future**: Load balancer + multiple instances

#### Database (v2.0+)
- **Storage**: PostgreSQL for persistent audit history
- **Cache**: Redis for session data
- **Queue**: Celery for async tasks (PDF generation, etc.)

---

## 🔮 Future Architecture

### Planned Architecture (v2.0) - Multi-Tier

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend Tier                         │
│  ┌────────────────────────────────────────────────────┐  │
│  │  Streamlit UI (Multiple Instances)                 │  │
│  │  • Load balanced                                   │  │
│  │  • Session affinity                                │  │
│  └────────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                    API Gateway                           │
│  • Rate limiting                                         │
│  • Authentication                                        │
│  • Request routing                                       │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                  Application Tier                        │
│  ┌────────────────────────────────────────────────────┐  │
│  │  FastAPI REST API                                  │  │
│  │  • /api/audit (POST)                               │  │
│  │  • /api/fairness (POST)                            │  │
│  │  • /api/policy (GET)                               │  │
│  └────────────────────────────────────────────────────┘  │
│  ┌────────────────────────────────────────────────────┐  │
│  │  Celery Workers (Async Tasks)                      │  │
│  │  • PDF generation                                  │  │
│  │  • Heavy computations                              │  │
│  └────────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                    Data Tier                             │
│  ┌────────────────────────────────────────────────────┐  │
│  │  PostgreSQL (Audit History)                        │  │
│  │  • Users, Workflows, Audits                        │  │
│  └────────────────────────────────────────────────────┘  │
│  ┌────────────────────────────────────────────────────┐  │
│  │  Redis (Cache & Session)                           │  │
│  │  • Session state                                   │  │
│  │  • Calculation cache                               │  │
│  └────────────────────────────────────────────────────┘  │
│  ┌────────────────────────────────────────────────────┐  │
│  │  S3 (File Storage)                                 │  │
│  │  • Uploaded CSVs                                   │  │
│  │  • Generated PDFs                                  │  │
│  └────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

### Microservices Architecture (v3.0+)

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  Audit Service  │────▶│  Policy Service │────▶│  Report Service │
└─────────────────┘     └─────────────────┘     └─────────────────┘
        │                       │                       │
        ▼                       ▼                       ▼
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│ Fairness Service│     │  Quantum Service│     │ Notification Svc│
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

---

## 📊 Data Model (Future - v2.0+)

### Planned Database Schema

```sql
-- Users table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255),
    company VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Workflows table
CREATE TABLE workflows (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    name VARCHAR(255),
    description TEXT,
    ai_model_details TEXT,
    business_context VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Audits table
CREATE TABLE audits (
    id SERIAL PRIMARY KEY,
    workflow_id INT REFERENCES workflows(id),
    governance_score DECIMAL(5,2),
    privacy_score DECIMAL(5,2),
    fairness_score DECIMAL(5,2),
    transparency_score DECIMAL(5,2),
    humane_score DECIMAL(5,2),
    risk_level VARCHAR(50),
    empathy_index INT,
    collective_responsibility INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Recommendations table
CREATE TABLE recommendations (
    id SERIAL PRIMARY KEY,
    audit_id INT REFERENCES audits(id),
    text TEXT,
    priority VARCHAR(50)
);
```

---

## 📝 API Design (Future)

### Planned REST API Endpoints

```
POST /api/v1/audit
Request:
{
    "workflow_description": "...",
    "ai_model_details": "...",
    "business_context": "...",
    "empathy_index": 70,
    "collective_responsibility": 60,
    "regulasi_gdpr": true,
    "regulasi_ai_act": true
}

Response:
{
    "governance_score": 85.5,
    "privacy": 0.8,
    "fairness": 0.85,
    "transparency": 0.75,
    "humane": 0.9,
    "risk_level": "Low",
    "recommendations": [...]
}

POST /api/v1/fairness
Request:
{
    "data": [...],
    "protected_attribute": "gender",
    "target_variable": "hired"
}

Response:
{
    "disparate_impact_ratio": 0.75,
    "bias_probability": 25.0,
    "fair": false,
    "breakdown": {...}
}

GET /api/v1/policy/{audit_id}
Response:
{
    "policy_template": "...",
    "pdf_url": "..."
}
```

---

## 🧪 Testing Strategy (Planned)

### Unit Tests
```python
def test_privacy_compliance():
    workflow = "We use encryption and data minimization"
    score = calculate_privacy_compliance(workflow, True, True)
    assert score >= 0.7

def test_fairness_score():
    data = pd.DataFrame({
        'gender': ['M', 'M', 'F', 'F'],
        'hired': [1, 1, 0, 1]
    })
    score = calculate_fairness_score(data)
    assert 0 <= score <= 1
```

### Integration Tests
```python
def test_full_audit_flow():
    # Simulate full user workflow
    results = run_audit(sample_workflow)
    assert results['governance_score'] > 0
    assert 'recommendations' in results
```

### Performance Tests
```python
def test_audit_performance():
    import time
    start = time.time()
    run_audit(large_workflow)
    duration = time.time() - start
    assert duration < 1.0  # Must complete in < 1 second
```

---

## 📞 Contact

For technical questions or architecture discussions:
- **Email**: aryhharyanto@proton.me
- **Response**: 1-2 business days

---

**Last Updated**: February 4, 2026
**Version**: 1.0.0
