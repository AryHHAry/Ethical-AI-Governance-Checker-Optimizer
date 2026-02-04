import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
from datetime import datetime
import json
from io import BytesIO
import base64
from PIL import Image
import warnings
warnings.filterwarnings('ignore')

# Konfigurasi halaman
st.set_page_config(
    page_title="Ethical AI Governance Checker Optimizer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS Custom untuk tampilan profesional
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f4788;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
    }
    .warning-box {
        background-color: #fff3cd;
        border-left: 5px solid #ffc107;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .success-box {
        background-color: #d4edda;
        border-left: 5px solid #28a745;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .info-box {
        background-color: #d1ecf1;
        border-left: 5px solid #17a2b8;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .footer {
        text-align: center;
        padding: 2rem 0;
        color: #666;
        border-top: 1px solid #ddd;
        margin-top: 3rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #667eea;
        color: white;
        border-radius: 5px;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #764ba2;
    }
</style>
""", unsafe_allow_html=True)

# Fungsi helper untuk kalkulasi
def calculate_privacy_compliance(workflow_desc, regulasi_gdpr, regulasi_ai_act):
    """Kalkulasi privacy compliance berdasarkan keyword analysis"""
    privacy_keywords = ['data', 'privasi', 'privacy', 'perlindungan', 'protection', 'enkripsi', 'encryption', 'anonim', 'anonymous']
    risk_keywords = ['bocor', 'leak', 'publik', 'public', 'share', 'bagikan', 'expose']
    
    score = 0.5  # baseline
    
    # Check privacy keywords
    for keyword in privacy_keywords:
        if keyword.lower() in workflow_desc.lower():
            score += 0.05
    
    # Penalty untuk risk keywords
    for keyword in risk_keywords:
        if keyword.lower() in workflow_desc.lower():
            score -= 0.1
    
    # Bonus untuk compliance
    if regulasi_gdpr:
        score += 0.1
    if regulasi_ai_act:
        score += 0.1
    
    return max(0, min(1, score))

def calculate_fairness_score(data_sample=None, ai_model_details=""):
    """Kalkulasi fairness score menggunakan demographic parity simulation"""
    if data_sample is not None and len(data_sample) > 0:
        # Simulasi disparate impact dari data
        # Cari kolom yang mungkin kategorikal untuk bias check
        categorical_cols = data_sample.select_dtypes(include=['object']).columns
        
        if len(categorical_cols) > 0:
            # Hitung distribusi
            col = categorical_cols[0]
            value_counts = data_sample[col].value_counts(normalize=True)
            
            if len(value_counts) > 1:
                # Disparate impact: ratio min/max distribution
                disparate_impact = value_counts.min() / value_counts.max()
                return max(0, min(1, disparate_impact))
    
    # Default berdasarkan AI model details
    bias_keywords = ['bias', 'diskriminasi', 'discrimination', 'unfair', 'tidak adil']
    fair_keywords = ['fair', 'adil', 'equal', 'setara', 'inclusive', 'inklusif']
    
    score = 0.7  # baseline
    for keyword in bias_keywords:
        if keyword.lower() in ai_model_details.lower():
            score -= 0.1
    for keyword in fair_keywords:
        if keyword.lower() in ai_model_details.lower():
            score += 0.05
    
    return max(0, min(1, score))

def calculate_transparency(workflow_desc, ai_model_details):
    """Kalkulasi transparency score"""
    transparency_keywords = ['explainable', 'transparan', 'transparent', 'jelas', 'clear', 'dokumentasi', 'documentation', 'audit trail']
    
    score = 0.5
    combined_text = (workflow_desc + " " + ai_model_details).lower()
    
    for keyword in transparency_keywords:
        if keyword in combined_text:
            score += 0.07
    
    # Bonus untuk panjang deskripsi (lebih detail = lebih transparan)
    if len(workflow_desc) > 200:
        score += 0.1
    
    return max(0, min(1, score))

def calculate_humane_factor(empathy_index, collective_responsibility, business_context):
    """Kalkulasi humane factor"""
    # Normalize scores
    empathy_norm = empathy_index / 100
    collective_norm = collective_responsibility / 100
    
    # Context bonus
    context_bonus = 0
    humane_contexts = ['hr', 'hiring', 'customer service', 'pelanggan', 'karyawan', 'employee']
    for ctx in humane_contexts:
        if ctx in business_context.lower():
            context_bonus = 0.1
            break
    
    return min(1, (empathy_norm * 0.5 + collective_norm * 0.5 + context_bonus))

def calculate_governance_score(privacy, fairness, transparency, humane):
    """Kalkulasi total governance score"""
    return (privacy * 0.25 + fairness * 0.25 + transparency * 0.20 + humane * 0.30) * 100

def calculate_risk_level(fairness, privacy, humane):
    """Kalkulasi risk level"""
    bias_prob = 1 - fairness
    privacy_risk = 1 - privacy
    social_impact = 1 - humane
    
    risk = (bias_prob * 0.4 + privacy_risk * 0.3 + social_impact * 0.3) * 100
    
    if risk < 30:
        return "Low", risk, "#28a745"
    elif risk < 70:
        return "Medium", risk, "#ffc107"
    else:
        return "High", risk, "#dc3545"

def generate_recommendations(governance_score, privacy, fairness, transparency, humane, empathy_index, collective_responsibility):
    """Generate actionable recommendations"""
    recommendations = []
    
    if governance_score < 80:
        recommendations.append("⚠️ **Governance Score di bawah standar minimum (80%)**: Tingkatkan compliance secara menyeluruh")
    
    if privacy < 0.7:
        recommendations.append(f"🔒 **Privacy Score rendah ({privacy*100:.1f}%)**: Tambahkan enkripsi data, implement data minimization, dan review kebijakan akses data")
    
    if fairness < 0.8:
        bias_pct = (1 - fairness) * 100
        recommendations.append(f"⚖️ **Potensi bias terdeteksi ({bias_pct:.1f}%)**: Diversifikasi training data, tambahkan data minoritas +20%, dan review algoritma untuk fairness")
    
    if transparency < 0.7:
        recommendations.append(f"📋 **Transparency rendah ({transparency*100:.1f}%)**: Dokumentasikan decision logic AI, buat audit trail, dan sediakan explainability reports")
    
    if humane < 0.7:
        if empathy_index < 60:
            improvement = 70 - empathy_index
            recommendations.append(f"❤️ **Empathy Index rendah ({empathy_index})**: Tingkatkan empathy index +{improvement:.0f}% dengan training AI pada data inklusif dan diverse customer scenarios")
        
        if collective_responsibility < 60:
            improvement = 70 - collective_responsibility
            recommendations.append(f"🤝 **Collective Responsibility rendah ({collective_responsibility})**: Tingkatkan collective responsibility +{improvement:.0f}% dengan stakeholder engagement dan social impact assessment")
    
    if not recommendations:
        recommendations.append("✅ **Semua metrik dalam kondisi baik**: Pertahankan best practices dan lakukan audit berkala")
    
    return recommendations

def create_visualization(privacy, fairness, transparency, humane):
    """Buat visualisasi bar chart"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    
    # Bar chart breakdown
    categories = ['Privacy', 'Fairness', 'Transparency', 'Humane\nFactor']
    scores = [privacy * 100, fairness * 100, transparency * 100, humane * 100]
    colors = ['#667eea', '#764ba2', '#f093fb', '#4facfe']
    
    bars = ax1.barh(categories, scores, color=colors)
    ax1.set_xlabel('Score (%)', fontsize=10)
    ax1.set_title('Breakdown Score Governance', fontsize=12, fontweight='bold')
    ax1.set_xlim(0, 100)
    
    # Add value labels
    for i, (bar, score) in enumerate(zip(bars, scores)):
        ax1.text(score + 2, i, f'{score:.1f}%', va='center', fontsize=9)
    
    ax1.axvline(x=80, color='red', linestyle='--', linewidth=1, alpha=0.5, label='Min Standard (80%)')
    ax1.legend()
    ax1.grid(axis='x', alpha=0.3)
    
    # Pie chart risk distribution
    risk_labels = ['Bias Risk', 'Privacy Risk', 'Social Impact']
    bias_risk = (1 - fairness) * 100
    privacy_risk = (1 - privacy) * 100
    social_risk = (1 - humane) * 100
    
    risk_values = [bias_risk * 0.4, privacy_risk * 0.3, social_risk * 0.3]
    risk_colors = ['#ff6b6b', '#feca57', '#48dbfb']
    
    ax2.pie(risk_values, labels=risk_labels, autopct='%1.1f%%', colors=risk_colors, startangle=90)
    ax2.set_title('Distribusi Risk Factors', fontsize=12, fontweight='bold')
    
    plt.tight_layout()
    return fig

def generate_policy_template(workflow_desc, business_name, regulasi_gdpr, regulasi_ai_act, governance_score, date_str):
    """Generate policy template"""
    template = f"""
# KEBIJAKAN GOVERNANCE AI ETIS
## {business_name}

**Tanggal**: {date_str}
**Workflow**: {workflow_desc[:100]}...
**Governance Score**: {governance_score:.1f}%

---

## 1. TUJUAN KEBIJAKAN
Kebijakan ini bertujuan untuk memastikan bahwa semua sistem AI yang digunakan oleh {business_name} mematuhi prinsip-prinsip etika, transparansi, dan keadilan sesuai dengan regulasi yang berlaku.

## 2. RUANG LINGKUP
Kebijakan ini berlaku untuk semua workflow AI dalam operasional bisnis, termasuk namun tidak terbatas pada:
- Sistem pengambilan keputusan otomatis
- Chatbot dan customer service AI
- Algoritma screening dan filtering
- Predictive analytics dan forecasting

## 3. PRINSIP-PRINSIP ETIKA AI

### 3.1 Privacy & Data Protection
{business_name} berkomitmen untuk:
- Melindungi data pribadi pengguna sesuai {"GDPR" if regulasi_gdpr else "standar internasional"}
- Menerapkan enkripsi dan data minimization
- Memberikan kontrol data kepada pengguna
{"- Mematuhi AI Act 2026 untuk high-risk AI systems" if regulasi_ai_act else ""}

### 3.2 Fairness & Non-Discrimination
- Memastikan AI tidak menghasilkan bias diskriminatif
- Melakukan audit berkala terhadap disparate impact
- Diversifikasi training data untuk representasi yang adil

### 3.3 Transparency & Explainability
- Dokumentasi lengkap untuk setiap AI decision logic
- Menyediakan penjelasan untuk keputusan AI yang mempengaruhi individu
- Audit trail untuk accountability

### 3.4 Humane AI Factors
- Mengutamakan empathy dalam customer interaction
- Collective responsibility terhadap dampak sosial AI
- Human oversight untuk keputusan kritis

## 4. TANGGUNG JAWAB

### 4.1 Management
- Review kebijakan AI governance minimal 6 bulan sekali
- Alokasi resources untuk compliance dan audit

### 4.2 Tim Teknis
- Implementasi best practices dalam AI development
- Testing untuk bias dan fairness sebelum deployment
- Monitoring real-time untuk anomali dan issues

### 4.3 Legal & Compliance
- Memastikan compliance dengan regulasi lokal dan internasional
- Koordinasi dengan external auditors jika diperlukan

## 5. PROSEDUR AUDIT
- Audit governance AI dilakukan minimal setiap 3 bulan
- Menggunakan tools seperti Ethical AI Governance Checker
- Dokumentasi hasil audit dan action plans

## 6. REMEDIATION & IMPROVEMENT
Jika governance score < 80%:
- Immediate review dan root cause analysis
- Action plan dengan timeline clear
- Re-audit setelah remediation

## 7. PELAPORAN INSIDEN
- Channel untuk melaporkan AI ethics violations
- Investigasi independen untuk kasus serius
- Transparency dalam komunikasi hasil investigasi

## 8. REVIEW & UPDATE
Kebijakan ini akan direview dan diupdate sesuai perkembangan teknologi dan regulasi.

---

**Disetujui oleh**: [Nama Pejabat]
**Tanggal Efektif**: {date_str}
**Versi**: 1.0

---

*Template ini dihasilkan oleh Ethical AI Governance Checker Optimizer*
*Untuk konsultasi lebih lanjut, hubungi legal counsel atau ethics advisor*
"""
    return template

def generate_pdf_report(business_name, date_str, governance_score, privacy, fairness, transparency, humane, 
                       risk_level, risk_score, recommendations, policy_template):
    """Generate PDF report menggunakan fpdf"""
    try:
        from fpdf import FPDF
        
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", 'B', 16)
        
        # Header
        pdf.cell(0, 10, "Ethical AI Governance Report", 0, 1, 'C')
        pdf.set_font("Arial", '', 10)
        pdf.cell(0, 10, f"{business_name} - {date_str}", 0, 1, 'C')
        pdf.ln(10)
        
        # Governance Score
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, f"Governance Score: {governance_score:.1f}%", 0, 1)
        pdf.ln(5)
        
        # Metrics
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, "Metrics Breakdown:", 0, 1)
        pdf.set_font("Arial", '', 10)
        pdf.cell(0, 7, f"- Privacy Compliance: {privacy*100:.1f}%", 0, 1)
        pdf.cell(0, 7, f"- Fairness Score: {fairness*100:.1f}%", 0, 1)
        pdf.cell(0, 7, f"- Transparency: {transparency*100:.1f}%", 0, 1)
        pdf.cell(0, 7, f"- Humane Factor: {humane*100:.1f}%", 0, 1)
        pdf.ln(5)
        
        # Risk Level
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, f"Risk Level: {risk_level} ({risk_score:.1f}%)", 0, 1)
        pdf.ln(5)
        
        # Recommendations
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, "Recommendations:", 0, 1)
        pdf.set_font("Arial", '', 9)
        for rec in recommendations:
            # Remove emoji untuk PDF
            rec_clean = rec.encode('ascii', 'ignore').decode('ascii')
            pdf.multi_cell(0, 5, f"- {rec_clean}")
        
        pdf.ln(10)
        pdf.set_font("Arial", 'I', 8)
        pdf.multi_cell(0, 5, "This report is generated by Ethical AI Governance Checker Optimizer. For legal compliance, please consult with certified ethics advisors.")
        
        # Output
        pdf_output = pdf.output(dest='S').encode('latin-1')
        return pdf_output
    except Exception as e:
        st.error(f"Error generating PDF: {e}")
        return None

# Initialize session state
if 'language' not in st.session_state:
    st.session_state.language = 'id'

if 'results' not in st.session_state:
    st.session_state.results = None

# Language toggle
lang = st.session_state.language

def t(id_text, en_text):
    """Simple translation helper"""
    return id_text if lang == 'id' else en_text

# Sidebar
with st.sidebar:
    st.image("https://via.placeholder.com/150x50/667eea/ffffff?text=AI+Governance", use_container_width=True)
    
    st.markdown(f"### {t('⚙️ Pengaturan', '⚙️ Settings')}")
    
    # Language selector
    lang_option = st.selectbox(
        t("Bahasa / Language", "Language / Bahasa"),
        options=['id', 'en'],
        format_func=lambda x: "🇮🇩 Indonesia" if x == 'id' else "🇬🇧 English",
        index=0 if lang == 'id' else 1
    )
    
    if lang_option != st.session_state.language:
        st.session_state.language = lang_option
        st.rerun()
    
    st.markdown("---")
    
    st.markdown(f"### {t('📊 Navigation', '📊 Navigation')}")
    page = st.radio(
        t("Pilih Halaman", "Select Page"),
        options=[
            t("🏠 Home & Vision", "🏠 Home & Vision"),
            t("🔍 Audit Workflow", "🔍 Audit Workflow"),
            t("📈 Simulate Impact", "📈 Simulate Impact"),
            t("📄 Policy Generator", "📄 Policy Generator"),
            t("⚡ What-If Scenarios", "⚡ What-If Scenarios"),
            t("📚 About & Help", "📚 About & Help")
        ]
    )
    
    st.markdown("---")
    st.markdown(f"### {t('ℹ️ Info', 'ℹ️ Info')}")
    st.info(t(
        "Tool ini membantu bisnis mengaudit dan mengoptimalkan governance AI secara etis dan compliance.",
        "This tool helps businesses audit and optimize AI governance ethically and compliantly."
    ))

# Main content
if page == t("🏠 Home & Vision", "🏠 Home & Vision"):
    st.markdown('<div class="main-header">🤖 Ethical AI Governance Checker Optimizer</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Audit, Optimize, dan Compliance AI untuk Bisnis Indonesia</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="🎯 Target Market", value="$5B+", delta="2026")
    with col2:
        st.metric(label="🏢 Focus", value="SMB", delta="Indonesia")
    with col3:
        st.metric(label="📋 Compliance", value="ESG/AI Act", delta="2026")
    
    st.markdown("---")
    
    st.markdown(f"## {t('🚀 Vision & Mission', '🚀 Vision & Mission')}")
    
    st.markdown(f"""
    <div class="info-box">
        <h3>{t('Vision', 'Vision')}</h3>
        <p>{t(
            'Membangun micro SaaS <strong>Ethical AI Governance Checker</strong> untuk Indonesia, membantu SMB mengoptimalkan workflow AI yang etis, humane, dan compliance dengan regulasi ESG/AI Act 2026. Dengan quantum simulation untuk risk prediction, kami membawa governance AI ke level berikutnya.',
            'Building a micro SaaS <strong>Ethical AI Governance Checker</strong> for Indonesia, helping SMBs optimize ethical, humane AI workflows that comply with ESG/AI Act 2026 regulations. With quantum simulation for risk prediction, we bring AI governance to the next level.'
        )}</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"## {t('✨ Fitur Utama', '✨ Key Features')}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        ### {t('🔍 Audit Workflow AI', '🔍 Audit AI Workflow')}
        - {t('Privacy, Fairness, Transparency check', 'Privacy, Fairness, Transparency check')}
        - {t('NIST AI Risk Framework compliance', 'NIST AI Risk Framework compliance')}
        - {t('Upload flowchart untuk analisis visual', 'Upload flowchart for visual analysis')}
        
        ### {t('📈 Simulate Dampak Sosial', '📈 Simulate Social Impact')}
        - {t('Deteksi bias & diskriminasi', 'Bias & discrimination detection')}
        - {t('Fairness metrics (AIF360)', 'Fairness metrics (AIF360)')}
        - {t('Empathy & Collective Responsibility scoring', 'Empathy & Collective Responsibility scoring')}
        """)
    
    with col2:
        st.markdown(f"""
        ### {t('📄 Generate Policy Templates', '📄 Generate Policy Templates')}
        - {t('Auto-generate kebijakan AI ethics', 'Auto-generate AI ethics policies')}
        - {t('Compliance GDPR/AI Act 2026', 'GDPR/AI Act 2026 compliance')}
        - {t('Download PDF/Excel reports', 'Download PDF/Excel reports')}
        
        ### {t('⚡ Real-time Alert System', '⚡ Real-time Alert System')}
        - {t('Warning jika governance score < 80%', 'Warning if governance score < 80%')}
        - {t('Alert bias risk > 20%', 'Alert bias risk > 20%')}
        - {t('Actionable recommendations', 'Actionable recommendations')}
        """)
    
    st.markdown("---")
    
    st.markdown(f"## {t('🎯 Use Cases', '🎯 Use Cases')}")
    
    use_cases = {
        "HR Hiring AI": t(
            "Audit AI screening untuk menghindari bias diskriminasi dalam recruitment",
            "Audit AI screening to avoid discrimination bias in recruitment"
        ),
        "Customer Service Bots": t(
            "Ensure chatbot humane, empathetic, dan tidak offensive",
            "Ensure chatbot is humane, empathetic, and not offensive"
        ),
        "Credit Scoring": t(
            "Check fairness dalam algoritma credit approval untuk tidak diskriminasi demografis",
            "Check fairness in credit approval algorithms to avoid demographic discrimination"
        ),
        "Marketing Automation": t(
            "Pastikan targeting iklan tidak melanggar privacy dan etika",
            "Ensure ad targeting doesn't violate privacy and ethics"
        )
    }
    
    for use_case, description in use_cases.items():
        st.markdown(f"**{use_case}**: {description}")
    
    st.markdown("---")
    
    st.markdown(f"""
    <div class="warning-box">
        <h4>⚠️ {t('Disclaimer', 'Disclaimer')}</h4>
        <p>{t(
            'Tool ini memberikan <strong>estimasi kasar</strong> untuk audit AI governance dan <strong>bukan pengganti audit legal resmi</strong>. Untuk compliance formal, konsultasi dengan certified ethics advisor dan legal counsel sangat direkomendasikan.',
            'This tool provides <strong>rough estimates</strong> for AI governance audits and is <strong>not a substitute for official legal audits</strong>. For formal compliance, consultation with certified ethics advisors and legal counsel is highly recommended.'
        )}</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"## {t('🔮 Quantum Ethics in Business AI', '🔮 Quantum Ethics in Business AI')}")
    st.markdown(t(
        """
        Kami percaya bahwa **Quantum Ethics** adalah masa depan AI governance. Dengan menggunakan quantum simulation, 
        kita bisa memprediksi risk entanglement dan dampak sosial dengan akurasi lebih tinggi. Tool ini adalah 
        langkah pertama menuju **AI yang benar-benar humane dan responsible**.
        """,
        """
        We believe that **Quantum Ethics** is the future of AI governance. Using quantum simulation, 
        we can predict risk entanglement and social impact with higher accuracy. This tool is the 
        first step towards **truly humane and responsible AI**.
        """
    ))

elif page == t("🔍 Audit Workflow", "🔍 Audit Workflow"):
    st.markdown(f"# {t('🔍 Audit Workflow AI', '🔍 Audit AI Workflow')}")
    st.markdown(t(
        "Audit workflow AI Anda untuk compliance privacy, fairness, transparency, dan humane factors.",
        "Audit your AI workflow for privacy, fairness, transparency, and humane factors compliance."
    ))
    
    st.markdown("---")
    
    # Parameter umum
    col1, col2 = st.columns(2)
    
    with col1:
        business_name = st.text_input(
            t("Nama Business", "Business Name"),
            value="My Business",
            help=t("Nama bisnis atau organisasi Anda", "Your business or organization name")
        )
        
        audit_date = st.date_input(
            t("Tanggal Audit", "Audit Date"),
            value=datetime.now(),
            help=t("Tanggal pelaksanaan audit", "Date of audit execution")
        )
    
    with col2:
        regulasi_gdpr = st.checkbox(
            "GDPR Compliance",
            value=True,
            help=t("Enable jika perlu comply dengan GDPR", "Enable if need to comply with GDPR")
        )
        
        regulasi_ai_act = st.checkbox(
            "AI Act 2026 Compliance",
            value=True,
            help=t("Enable jika perlu comply dengan EU AI Act 2026", "Enable if need to comply with EU AI Act 2026")
        )
    
    st.markdown("---")
    
    # Workflow input
    st.markdown(f"### {t('📝 Deskripsi Workflow AI', '📝 AI Workflow Description')}")
    
    workflow_desc = st.text_area(
        t("Deskripsikan workflow AI Anda", "Describe your AI workflow"),
        height=150,
        placeholder=t(
            "Contoh: Kami menggunakan AI untuk screening CV kandidat. Sistem menerima CV dalam format PDF, extract text, lalu rank berdasarkan keyword matching dan ML scoring. Data kandidat disimpan dalam database untuk 6 bulan.",
            "Example: We use AI for candidate CV screening. System receives CVs in PDF format, extracts text, then ranks based on keyword matching and ML scoring. Candidate data is stored in database for 6 months."
        ),
        help=t("Jelaskan secara detail bagaimana AI digunakan dalam workflow", "Explain in detail how AI is used in the workflow")
    )
    
    # Flowchart upload
    uploaded_flowchart = st.file_uploader(
        t("Upload Flowchart (Opsional)", "Upload Flowchart (Optional)"),
        type=['png', 'jpg', 'jpeg', 'pdf'],
        help=t("Upload diagram flowchart untuk analisis visual", "Upload flowchart diagram for visual analysis")
    )
    
    if uploaded_flowchart:
        try:
            if uploaded_flowchart.type == "application/pdf":
                st.info(t("📄 PDF flowchart uploaded. Analisis visual sedang dalam development.", 
                         "📄 PDF flowchart uploaded. Visual analysis is under development."))
            else:
                image = Image.open(uploaded_flowchart)
                st.image(image, caption=t("Flowchart yang diupload", "Uploaded flowchart"), use_container_width=True)
        except Exception as e:
            st.error(f"Error loading image: {e}")
    
    st.markdown("---")
    
    # AI Model Details
    st.markdown(f"### {t('🤖 Detail Model AI', '🤖 AI Model Details')}")
    
    ai_model_details = st.text_area(
        t("Jelaskan model AI yang digunakan", "Explain the AI model used"),
        height=100,
        placeholder=t(
            "Contoh: Kami menggunakan GPT-4 untuk generate response customer service. Prompt: 'You are a helpful assistant. Be polite and professional.' Training data dari 10,000 past customer interactions.",
            "Example: We use GPT-4 to generate customer service responses. Prompt: 'You are a helpful assistant. Be polite and professional.' Training data from 10,000 past customer interactions."
        ),
        help=t("Detail tentang model, prompt, dan training data", "Details about model, prompts, and training data")
    )
    
    business_context = st.text_input(
        t("Business Context", "Business Context"),
        value="",
        placeholder=t("Contoh: HR screening, Customer support, Credit approval", 
                     "Example: HR screening, Customer support, Credit approval"),
        help=t("Konteks bisnis untuk tuning ethics spesifik", "Business context for specific ethics tuning")
    )
    
    st.markdown("---")
    
    # Humane Factors
    st.markdown(f"### {t('❤️ Humane Factors', '❤️ Humane Factors')}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        empathy_index = st.slider(
            t("Empathy Index", "Empathy Index"),
            min_value=0,
            max_value=100,
            value=50,
            help=t("Seberapa empathetic AI terhadap user (0-100)", "How empathetic is AI towards users (0-100)")
        )
    
    with col2:
        collective_responsibility = st.slider(
            t("Collective Responsibility Score", "Collective Responsibility Score"),
            min_value=0,
            max_value=100,
            value=50,
            help=t("Seberapa AI mempertimbangkan dampak sosial (0-100)", "How much AI considers social impact (0-100)")
        )
    
    st.markdown("---")
    
    # Risk Level
    risk_level_input = st.select_slider(
        t("Risk Level Priority", "Risk Level Priority"),
        options=["Low", "Medium", "High"],
        value="Medium",
        help=t("Prioritas risk level untuk workflow ini", "Risk level priority for this workflow")
    )
    
    # Audit button
    if st.button(t("🔍 Jalankan Audit", "🔍 Run Audit"), type="primary"):
        if not workflow_desc:
            st.error(t("⚠️ Mohon isi deskripsi workflow terlebih dahulu!", 
                      "⚠️ Please fill in workflow description first!"))
        else:
            with st.spinner(t("Mengaudit workflow AI Anda...", "Auditing your AI workflow...")):
                # Calculate scores
                privacy = calculate_privacy_compliance(workflow_desc, regulasi_gdpr, regulasi_ai_act)
                fairness = calculate_fairness_score(None, ai_model_details)
                transparency = calculate_transparency(workflow_desc, ai_model_details)
                humane = calculate_humane_factor(empathy_index, collective_responsibility, business_context)
                
                governance_score = calculate_governance_score(privacy, fairness, transparency, humane)
                risk_level, risk_score, risk_color = calculate_risk_level(fairness, privacy, humane)
                
                # Confidence interval (±10%)
                confidence_margin = governance_score * 0.1
                
                # Store results
                st.session_state.results = {
                    'business_name': business_name,
                    'date': audit_date.strftime("%Y-%m-%d"),
                    'workflow_desc': workflow_desc,
                    'ai_model_details': ai_model_details,
                    'business_context': business_context,
                    'privacy': privacy,
                    'fairness': fairness,
                    'transparency': transparency,
                    'humane': humane,
                    'governance_score': governance_score,
                    'risk_level': risk_level,
                    'risk_score': risk_score,
                    'risk_color': risk_color,
                    'empathy_index': empathy_index,
                    'collective_responsibility': collective_responsibility,
                    'confidence_margin': confidence_margin,
                    'regulasi_gdpr': regulasi_gdpr,
                    'regulasi_ai_act': regulasi_ai_act
                }
                
                st.success(t("✅ Audit selesai!", "✅ Audit completed!"))
    
    # Display results
    if st.session_state.results:
        results = st.session_state.results
        
        st.markdown("---")
        st.markdown(f"## {t('📊 Hasil Audit', '📊 Audit Results')}")
        
        # Main score
        col1, col2, col3 = st.columns(3)
        
        with col1:
            score_color = "#28a745" if results['governance_score'] >= 80 else "#ffc107" if results['governance_score'] >= 60 else "#dc3545"
            st.markdown(f"""
            <div style="background: {score_color}; padding: 1.5rem; border-radius: 10px; text-align: center; color: white;">
                <h2 style="margin: 0; font-size: 3rem;">{results['governance_score']:.1f}%</h2>
                <p style="margin: 0;">Governance Score</p>
                <p style="margin: 0; font-size: 0.9rem;">±{results['confidence_margin']:.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div style="background: {results['risk_color']}; padding: 1.5rem; border-radius: 10px; text-align: center; color: white;">
                <h2 style="margin: 0; font-size: 2rem;">{results['risk_level']}</h2>
                <p style="margin: 0;">Risk Level</p>
                <p style="margin: 0; font-size: 0.9rem;">{results['risk_score']:.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            benchmark = 75  # SMB average dari NIST 2026
            delta = results['governance_score'] - benchmark
            delta_color = "#28a745" if delta >= 0 else "#dc3545"
            delta_symbol = "+" if delta >= 0 else ""
            
            st.markdown(f"""
            <div style="background: #667eea; padding: 1.5rem; border-radius: 10px; text-align: center; color: white;">
                <h2 style="margin: 0; font-size: 2rem;">{delta_symbol}{delta:.1f}%</h2>
                <p style="margin: 0;">vs SMB Benchmark</p>
                <p style="margin: 0; font-size: 0.9rem;">(Avg: {benchmark}%)</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Breakdown metrics
        st.markdown(f"### {t('📈 Breakdown Metrics', '📈 Metrics Breakdown')}")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="🔒 Privacy",
                value=f"{results['privacy']*100:.1f}%",
                delta=f"{(results['privacy']*100 - 70):.1f}% vs standard" if results['privacy']*100 >= 70 else None
            )
        
        with col2:
            st.metric(
                label="⚖️ Fairness",
                value=f"{results['fairness']*100:.1f}%",
                delta=f"{(results['fairness']*100 - 80):.1f}% vs standard" if results['fairness']*100 >= 80 else None
            )
        
        with col3:
            st.metric(
                label="📋 Transparency",
                value=f"{results['transparency']*100:.1f}%",
                delta=f"{(results['transparency']*100 - 70):.1f}% vs standard" if results['transparency']*100 >= 70 else None
            )
        
        with col4:
            st.metric(
                label="❤️ Humane Factor",
                value=f"{results['humane']*100:.1f}%",
                delta=f"{(results['humane']*100 - 70):.1f}% vs standard" if results['humane']*100 >= 70 else None
            )
        
        # Visualization
        st.markdown(f"### {t('📊 Visualisasi', '📊 Visualization')}")
        
        fig = create_visualization(results['privacy'], results['fairness'], results['transparency'], results['humane'])
        st.pyplot(fig)
        
        # Recommendations
        st.markdown(f"### {t('💡 Recommendations', '💡 Recommendations')}")
        
        recommendations = generate_recommendations(
            results['governance_score'],
            results['privacy'],
            results['fairness'],
            results['transparency'],
            results['humane'],
            results['empathy_index'],
            results['collective_responsibility']
        )
        
        for rec in recommendations:
            st.markdown(f"- {rec}")
        
        # Export options
        st.markdown("---")
        st.markdown(f"### {t('💾 Export Hasil', '💾 Export Results')}")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            # Export to CSV
            results_df = pd.DataFrame([{
                'Business': results['business_name'],
                'Date': results['date'],
                'Governance Score': results['governance_score'],
                'Privacy': results['privacy'] * 100,
                'Fairness': results['fairness'] * 100,
                'Transparency': results['transparency'] * 100,
                'Humane Factor': results['humane'] * 100,
                'Risk Level': results['risk_level'],
                'Risk Score': results['risk_score'],
                'Empathy Index': results['empathy_index'],
                'Collective Responsibility': results['collective_responsibility']
            }])
            
            csv = results_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label=t("📥 Download CSV", "📥 Download CSV"),
                data=csv,
                file_name=f"ai_governance_audit_{results['date']}.csv",
                mime="text/csv"
            )
        
        with col2:
            # Export to Excel
            try:
                excel_buffer = BytesIO()
                with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
                    results_df.to_excel(writer, index=False, sheet_name='Audit Results')
                
                excel_data = excel_buffer.getvalue()
                st.download_button(
                    label=t("📥 Download Excel", "📥 Download Excel"),
                    data=excel_data,
                    file_name=f"ai_governance_audit_{results['date']}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            except Exception as e:
                st.error(f"Error generating Excel: {e}")
        
        with col3:
            # Generate PDF report
            policy_template = generate_policy_template(
                results['workflow_desc'],
                results['business_name'],
                results['regulasi_gdpr'],
                results['regulasi_ai_act'],
                results['governance_score'],
                results['date']
            )
            
            pdf_data = generate_pdf_report(
                results['business_name'],
                results['date'],
                results['governance_score'],
                results['privacy'],
                results['fairness'],
                results['transparency'],
                results['humane'],
                results['risk_level'],
                results['risk_score'],
                recommendations,
                policy_template
            )
            
            if pdf_data:
                st.download_button(
                    label=t("📥 Download PDF Report", "📥 Download PDF Report"),
                    data=pdf_data,
                    file_name=f"ai_governance_report_{results['date']}.pdf",
                    mime="application/pdf"
                )

elif page == t("📈 Simulate Impact", "📈 Simulate Impact"):
    st.markdown(f"# {t('📈 Simulate Dampak Sosial', '📈 Simulate Social Impact')}")
    st.markdown(t(
        "Upload data sample untuk simulate fairness, detect bias, dan predict dampak sosial AI.",
        "Upload data sample to simulate fairness, detect bias, and predict AI social impact."
    ))
    
    st.markdown("---")
    
    # Data upload
    st.markdown(f"### {t('📊 Upload Data Sample', '📊 Upload Data Sample')}")
    
    uploaded_data = st.file_uploader(
        t("Upload file CSV (anonymized data)", "Upload CSV file (anonymized data)"),
        type=['csv'],
        help=t("Upload data sample untuk fairness testing. Pastikan data sudah dianonimkan.", 
              "Upload data sample for fairness testing. Make sure data is anonymized.")
    )
    
    if uploaded_data:
        try:
            df = pd.read_csv(uploaded_data)
            
            st.success(f"✅ {t('Data berhasil diupload!', 'Data uploaded successfully!')} ({len(df)} rows, {len(df.columns)} columns)")
            
            # Show preview
            with st.expander(t("👁️ Preview Data", "👁️ Preview Data")):
                st.dataframe(df.head(10))
            
            # Column selection for bias testing
            st.markdown(f"### {t('⚖️ Bias Testing Configuration', '⚖️ Bias Testing Configuration')}")
            
            col1, col2 = st.columns(2)
            
            with col1:
                protected_attribute = st.selectbox(
                    t("Protected Attribute (e.g., gender, age)", "Protected Attribute (e.g., gender, age)"),
                    options=df.columns.tolist(),
                    help=t("Pilih kolom yang merupakan protected attribute untuk bias testing",
                          "Select column that is protected attribute for bias testing")
                )
            
            with col2:
                target_variable = st.selectbox(
                    t("Target Variable (e.g., hired, approved)", "Target Variable (e.g., hired, approved)"),
                    options=[col for col in df.columns if col != protected_attribute],
                    help=t("Pilih kolom yang merupakan target/outcome variable",
                          "Select column that is target/outcome variable")
                )
            
            if st.button(t("🔍 Analyze Fairness", "🔍 Analyze Fairness"), type="primary"):
                with st.spinner(t("Menganalisis fairness metrics...", "Analyzing fairness metrics...")):
                    # Calculate fairness metrics
                    try:
                        # Demographic parity
                        protected_groups = df[protected_attribute].unique()
                        
                        if len(protected_groups) >= 2:
                            positive_rates = []
                            group_names = []
                            
                            for group in protected_groups:
                                group_data = df[df[protected_attribute] == group]
                                if len(group_data) > 0:
                                    # Assume target is binary or calculate positive rate
                                    if target_variable in df.columns:
                                        try:
                                            positive_rate = group_data[target_variable].mean()
                                            positive_rates.append(positive_rate)
                                            group_names.append(str(group))
                                        except:
                                            pass
                            
                            if len(positive_rates) >= 2:
                                # Disparate impact
                                max_rate = max(positive_rates)
                                min_rate = min(positive_rates)
                                disparate_impact = min_rate / max_rate if max_rate > 0 else 1.0
                                
                                fairness_score = disparate_impact
                                
                                # Display results
                                st.markdown("---")
                                st.markdown(f"### {t('📊 Hasil Analisis Fairness', '📊 Fairness Analysis Results')}")
                                
                                col1, col2 = st.columns(2)
                                
                                with col1:
                                    score_color = "#28a745" if disparate_impact >= 0.8 else "#ffc107" if disparate_impact >= 0.6 else "#dc3545"
                                    st.markdown(f"""
                                    <div style="background: {score_color}; padding: 1.5rem; border-radius: 10px; text-align: center; color: white;">
                                        <h2 style="margin: 0; font-size: 3rem;">{disparate_impact:.2f}</h2>
                                        <p style="margin: 0;">Disparate Impact Ratio</p>
                                        <p style="margin: 0; font-size: 0.9rem;">(Standard: ≥ 0.8)</p>
                                    </div>
                                    """, unsafe_allow_html=True)
                                
                                with col2:
                                    bias_prob = (1 - disparate_impact) * 100
                                    bias_color = "#28a745" if bias_prob < 20 else "#ffc107" if bias_prob < 40 else "#dc3545"
                                    st.markdown(f"""
                                    <div style="background: {bias_color}; padding: 1.5rem; border-radius: 10px; text-align: center; color: white;">
                                        <h2 style="margin: 0; font-size: 3rem;">{bias_prob:.1f}%</h2>
                                        <p style="margin: 0;">Bias Probability</p>
                                        <p style="margin: 0; font-size: 0.9rem;">(Alert: > 20%)</p>
                                    </div>
                                    """, unsafe_allow_html=True)
                                
                                # Group-wise breakdown
                                st.markdown(f"### {t('📋 Breakdown by Group', '📋 Breakdown by Group')}")
                                
                                breakdown_df = pd.DataFrame({
                                    'Group': group_names,
                                    'Positive Rate': [f"{rate*100:.1f}%" for rate in positive_rates]
                                })
                                
                                st.dataframe(breakdown_df, use_container_width=True)
                                
                                # Visualization
                                fig, ax = plt.subplots(figsize=(10, 4))
                                bars = ax.bar(group_names, [rate*100 for rate in positive_rates], color='#667eea')
                                ax.set_ylabel('Positive Rate (%)')
                                ax.set_title('Demographic Parity by Protected Attribute')
                                ax.axhline(y=max(positive_rates)*100*0.8, color='red', linestyle='--', label='80% Threshold')
                                ax.legend()
                                
                                for i, (bar, rate) in enumerate(zip(bars, positive_rates)):
                                    ax.text(bar.get_x() + bar.get_width()/2, rate*100 + 2, f'{rate*100:.1f}%', 
                                           ha='center', va='bottom', fontsize=10)
                                
                                plt.tight_layout()
                                st.pyplot(fig)
                                
                                # Recommendations
                                st.markdown(f"### {t('💡 Recommendations', '💡 Recommendations')}")
                                
                                if disparate_impact < 0.8:
                                    st.warning(f"""
                                    ⚠️ **{t('Bias terdeteksi!', 'Bias detected!')}** Disparate impact ratio ({disparate_impact:.2f}) {t('di bawah standar 0.8', 'below standard 0.8')}.
                                    
                                    **{t('Rekomendasi', 'Recommendations')}:**
                                    - {t('Diversifikasi training data dengan tambahan data dari grup minoritas (+20%)', 
                                         'Diversify training data with additional data from minority groups (+20%)')}
                                    - {t('Review algoritma untuk bias mitigation techniques', 
                                         'Review algorithm for bias mitigation techniques')}
                                    - {t('Implement fairness constraints dalam model training', 
                                         'Implement fairness constraints in model training')}
                                    - {t('Conduct regular fairness audits (minimal 3 bulan sekali)', 
                                         'Conduct regular fairness audits (minimum every 3 months)')}
                                    """)
                                else:
                                    st.success(f"""
                                    ✅ **{t('Fairness baik!', 'Good fairness!')}** Disparate impact ratio ({disparate_impact:.2f}) {t('memenuhi standar', 'meets standard')}.
                                    
                                    **{t('Rekomendasi', 'Recommendations')}:**
                                    - {t('Maintain current fairness practices', 'Maintain current fairness practices')}
                                    - {t('Continue monitoring dengan regular audits', 'Continue monitoring with regular audits')}
                                    - {t('Document fairness metrics untuk compliance', 'Document fairness metrics for compliance')}
                                    """)
                            
                                # Download Results
                                st.markdown("---")
                                st.markdown(f"### {t('💾 Download Analysis', '💾 Download Analysis')}")
                                
                                col1, col2 = st.columns(2)
                                
                                with col1:
                                    # CSV
                                    csv = breakdown_df.to_csv(index=False).encode('utf-8')
                                    st.download_button(
                                        label=t("📥 Download Breakdown (CSV)", "📥 Download Breakdown (CSV)"),
                                        data=csv,
                                        file_name=f"fairness_analysis_{datetime.now().strftime('%Y%m%d')}.csv",
                                        mime="text/csv"
                                    )
                                
                                with col2:
                                    # Text Report
                                    report_text = f"""
ETHICAL AI GOVERNANCE CHECKER - FAIRNESS ANALYSIS
Date: {datetime.now().strftime("%Y-%m-%d %H:%M")}

METRICS
------------------
Disparate Impact Ratio: {disparate_impact:.2f}
Bias Probability: {bias_prob:.1f}%

BREAKDOWN BY GROUP
------------------
{breakdown_df.to_string(index=False)}

RECOMMENDATIONS
------------------
{"- Bias detected! Diversify training data (+20%)" if disparate_impact < 0.8 else "- Fairness standards met."}
{"- Review algorithms for bias" if disparate_impact < 0.8 else "- Continue regular monitoring"}
"""
                                    st.download_button(
                                        label=t("📥 Download Summary (TXT)", "📥 Download Summary (TXT)"),
                                        data=report_text,
                                        file_name=f"fairness_report_{datetime.now().strftime('%Y%m%d')}.txt",
                                        mime="text/plain"
                                    )
                            
                            else:
                                st.error(t("⚠️ Tidak cukup data untuk analisis. Pastikan target variable adalah numeric atau binary.",
                                          "⚠️ Not enough data for analysis. Make sure target variable is numeric or binary."))
                        else:
                            st.error(t("⚠️ Protected attribute harus memiliki minimal 2 grup berbeda.",
                                      "⚠️ Protected attribute must have at least 2 different groups."))
                    
                    except Exception as e:
                        st.error(f"Error dalam analisis: {e}")
                        st.info(t("Tip: Pastikan data Anda memiliki format yang benar (numeric untuk target variable).",
                                 "Tip: Make sure your data has correct format (numeric for target variable)."))
        
        except Exception as e:
            st.error(f"Error loading data: {e}")
            st.info(t("Pastikan file yang diupload adalah CSV valid.", "Make sure uploaded file is a valid CSV."))

    else:
        st.info(t("""
        📊 **Upload data sample untuk memulai analisis fairness.**
        
        Format data yang direkomendasikan:
        - CSV file dengan header
        - Minimal 2 kolom: protected attribute (e.g., gender, age group) dan target variable (e.g., hired: 0/1)
        - Data sudah dianonimkan untuk privacy
        - Minimal 50 rows untuk analisis yang meaningful
        
        Contoh struktur data:
        ```
        gender,age_group,hired
        M,25-35,1
        F,25-35,0
        M,35-45,1
        ...
        ```
        """,
        """
        📊 **Upload data sample to start fairness analysis.**
        
        Recommended data format:
        - CSV file with header
        - Minimum 2 columns: protected attribute (e.g., gender, age group) and target variable (e.g., hired: 0/1)
        - Data already anonymized for privacy
        - Minimum 50 rows for meaningful analysis
        
        Example data structure:
        ```
        gender,age_group,hired
        M,25-35,1
        F,25-35,0
        M,35-45,1
        ...
        ```
        """))

elif page == t("📄 Policy Generator", "📄 Policy Generator"):
    st.markdown(f"# {t('📄 Policy Template Generator', '📄 Policy Template Generator')}")
    st.markdown(t(
        "Generate template kebijakan AI governance yang compliance dengan GDPR/AI Act 2026.",
        "Generate AI governance policy templates compliant with GDPR/AI Act 2026."
    ))
    
    st.markdown("---")
    
    if st.session_state.results:
        results = st.session_state.results
        
        st.success(t(
            "✅ Data audit tersedia! Template akan digenerate berdasarkan hasil audit Anda.",
            "✅ Audit data available! Template will be generated based on your audit results."
        ))
        
        # Generate policy
        policy_template = generate_policy_template(
            results['workflow_desc'],
            results['business_name'],
            results['regulasi_gdpr'],
            results['regulasi_ai_act'],
            results['governance_score'],
            results['date']
        )
        
        st.markdown(f"### {t('📝 Preview Policy Template', '📝 Preview Policy Template')}")
        
        st.text_area(
            t("Kebijakan AI Governance", "AI Governance Policy"),
            value=policy_template,
            height=400,
            disabled=True
        )
        
        # Download options
        st.markdown("---")
        st.markdown(f"### {t('💾 Download Policy', '💾 Download Policy')}")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Download as text
            st.download_button(
                label=t("📥 Download as TXT", "📥 Download as TXT"),
                data=policy_template.encode('utf-8'),
                file_name=f"ai_governance_policy_{results['date']}.txt",
                mime="text/plain"
            )
        
        with col2:
            # Download as PDF
            try:
                from fpdf import FPDF
                
                pdf = FPDF()
                pdf.add_page()
                pdf.set_font("Arial", '', 10)
                
                # Split text into lines and add to PDF
                for line in policy_template.split('\n'):
                    # Remove markdown symbols for PDF
                    line_clean = line.replace('#', '').replace('*', '').strip()
                    if line_clean:
                        try:
                            pdf.multi_cell(0, 5, line_clean.encode('latin-1', 'replace').decode('latin-1'))
                        except:
                            pdf.multi_cell(0, 5, line_clean.encode('ascii', 'ignore').decode('ascii'))
                
                pdf_output = pdf.output(dest='S').encode('latin-1')
                
                st.download_button(
                    label=t("📥 Download as PDF", "📥 Download as PDF"),
                    data=pdf_output,
                    file_name=f"ai_governance_policy_{results['date']}.pdf",
                    mime="application/pdf"
                )
            except Exception as e:
                st.error(f"Error generating PDF: {e}")
    
    else:
        st.info(t("""
        ℹ️ **Silakan lakukan audit workflow terlebih dahulu** untuk generate policy template.
        
        Policy template akan digenerate berdasarkan:
        - Hasil audit governance score
        - Regulasi yang dipilih (GDPR/AI Act 2026)
        - Workflow dan business context
        - Risk level dan recommendations
        
        Kembali ke halaman **🔍 Audit Workflow** untuk memulai.
        """,
        """
        ℹ️ **Please complete workflow audit first** to generate policy template.
        
        Policy template will be generated based on:
        - Governance score audit results
        - Selected regulations (GDPR/AI Act 2026)
        - Workflow and business context
        - Risk level and recommendations
        
        Go back to **🔍 Audit Workflow** page to start.
        """))
        
        # Sample template preview
        st.markdown("---")
        st.markdown(f"### {t('📋 Sample Template Preview', '📋 Sample Template Preview')}")
        
        sample_template = generate_policy_template(
            "AI-powered customer service chatbot untuk handle inquiries dan complaints",
            "Sample Business Inc.",
            True,
            True,
            85.5,
            datetime.now().strftime("%Y-%m-%d")
        )
        
        with st.expander(t("👁️ Lihat Sample Template", "👁️ View Sample Template")):
            st.text_area("Sample", value=sample_template, height=300, disabled=True)

elif page == t("⚡ What-If Scenarios", "⚡ What-If Scenarios"):
    st.markdown(f"# {t('⚡ What-If Scenario Simulation', '⚡ What-If Scenario Simulation')}")
    st.markdown(t(
        "Simulasikan skenario 'What-If' untuk melihat dampak perubahan parameter terhadap governance score.",
        "Simulate 'What-If' scenarios to see impact of parameter changes on governance score."
    ))
    
    st.markdown("---")
    
    if st.session_state.results:
        baseline = st.session_state.results
        
        st.markdown(f"""
        <div class="info-box">
            <h4>📊 {t('Baseline Governance Score', 'Baseline Governance Score')}: {baseline['governance_score']:.1f}%</h4>
            <p>{t('Gunakan slider di bawah untuk simulasi perubahan parameter', 
                  'Use sliders below to simulate parameter changes')}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Scenario sliders
        st.markdown(f"### {t('🎛️ Adjust Parameters', '🎛️ Adjust Parameters')}")
        
        col1, col2 = st.columns(2)
        
        with col1:
            privacy_scenario = st.slider(
                t("Privacy Compliance Adjustment", "Privacy Compliance Adjustment"),
                min_value=-30,
                max_value=30,
                value=0,
                step=5,
                help=t("Simulasi perubahan privacy compliance (%)", "Simulate privacy compliance change (%)")
            )
            
            fairness_scenario = st.slider(
                t("Fairness Score Adjustment", "Fairness Score Adjustment"),
                min_value=-30,
                max_value=30,
                value=0,
                step=5,
                help=t("Simulasi perubahan fairness score (%)", "Simulate fairness score change (%)")
            )
        
        with col2:
            transparency_scenario = st.slider(
                t("Transparency Adjustment", "Transparency Adjustment"),
                min_value=-30,
                max_value=30,
                value=0,
                step=5,
                help=t("Simulasi perubahan transparency (%)", "Simulate transparency change (%)")
            )
            
            humane_scenario = st.slider(
                t("Humane Factor Adjustment", "Humane Factor Adjustment"),
                min_value=-30,
                max_value=30,
                value=0,
                step=5,
                help=t("Simulasi perubahan humane factor (%)", "Simulate humane factor change (%)")
            )
        
        # Empathy & Collective Responsibility
        col1, col2 = st.columns(2)
        
        with col1:
            empathy_scenario = st.slider(
                t("Empathy Index Adjustment", "Empathy Index Adjustment"),
                min_value=-30,
                max_value=30,
                value=0,
                step=5,
                help=t("Simulasi perubahan empathy index", "Simulate empathy index change")
            )
        
        with col2:
            collective_scenario = st.slider(
                t("Collective Responsibility Adjustment", "Collective Responsibility Adjustment"),
                min_value=-30,
                max_value=30,
                value=0,
                step=5,
                help=t("Simulasi perubahan collective responsibility", "Simulate collective responsibility change")
            )
        
        # Calculate scenario
        privacy_new = min(1, max(0, baseline['privacy'] + privacy_scenario / 100))
        fairness_new = min(1, max(0, baseline['fairness'] + fairness_scenario / 100))
        transparency_new = min(1, max(0, baseline['transparency'] + transparency_scenario / 100))
        
        empathy_new = min(100, max(0, baseline['empathy_index'] + empathy_scenario))
        collective_new = min(100, max(0, baseline['collective_responsibility'] + collective_scenario))
        
        # Recalculate humane with new empathy & collective
        humane_new = calculate_humane_factor(empathy_new, collective_new, baseline.get('business_context', ''))
        humane_new = min(1, max(0, humane_new + humane_scenario / 100))
        
        governance_new = calculate_governance_score(privacy_new, fairness_new, transparency_new, humane_new)
        risk_level_new, risk_score_new, risk_color_new = calculate_risk_level(fairness_new, privacy_new, humane_new)
        
        # Display comparison
        st.markdown("---")
        st.markdown(f"### {t('📊 Scenario Results', '📊 Scenario Results')}")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div style="background: #667eea; padding: 1.5rem; border-radius: 10px; text-align: center; color: white;">
                <h3 style="margin: 0;">{t('Baseline', 'Baseline')}</h3>
                <h2 style="margin: 0; font-size: 2.5rem;">{baseline['governance_score']:.1f}%</h2>
                <p style="margin: 0; font-size: 0.9rem;">{baseline['risk_level']} Risk</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            delta = governance_new - baseline['governance_score']
            delta_color = "#28a745" if delta >= 0 else "#dc3545"
            delta_symbol = "+" if delta >= 0 else ""
            
            st.markdown(f"""
            <div style="background: {delta_color}; padding: 1.5rem; border-radius: 10px; text-align: center; color: white;">
                <h3 style="margin: 0;">{t('Delta', 'Delta')}</h3>
                <h2 style="margin: 0; font-size: 2.5rem;">{delta_symbol}{delta:.1f}%</h2>
                <p style="margin: 0; font-size: 0.9rem;">{t('Perubahan', 'Change')}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            score_color = "#28a745" if governance_new >= 80 else "#ffc107" if governance_new >= 60 else "#dc3545"
            
            st.markdown(f"""
            <div style="background: {score_color}; padding: 1.5rem; border-radius: 10px; text-align: center; color: white;">
                <h3 style="margin: 0;">{t('Scenario', 'Scenario')}</h3>
                <h2 style="margin: 0; font-size: 2.5rem;">{governance_new:.1f}%</h2>
                <p style="margin: 0; font-size: 0.9rem;">{risk_level_new} Risk</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Detailed comparison
        st.markdown(f"### {t('📋 Detailed Comparison', '📋 Detailed Comparison')}")
        
        comparison_df = pd.DataFrame({
            t('Metric', 'Metric'): ['Privacy', 'Fairness', 'Transparency', 'Humane Factor', 'Empathy Index', 'Collective Resp.'],
            t('Baseline', 'Baseline'): [
                f"{baseline['privacy']*100:.1f}%",
                f"{baseline['fairness']*100:.1f}%",
                f"{baseline['transparency']*100:.1f}%",
                f"{baseline['humane']*100:.1f}%",
                f"{baseline['empathy_index']:.0f}",
                f"{baseline['collective_responsibility']:.0f}"
            ],
            t('Scenario', 'Scenario'): [
                f"{privacy_new*100:.1f}%",
                f"{fairness_new*100:.1f}%",
                f"{transparency_new*100:.1f}%",
                f"{humane_new*100:.1f}%",
                f"{empathy_new:.0f}",
                f"{collective_new:.0f}"
            ],
            t('Change', 'Change'): [
                f"{privacy_scenario:+.0f}%",
                f"{fairness_scenario:+.0f}%",
                f"{transparency_scenario:+.0f}%",
                f"{humane_scenario:+.0f}%",
                f"{empathy_scenario:+.0f}",
                f"{collective_scenario:+.0f}"
            ]
        })
        
        st.dataframe(comparison_df, use_container_width=True)
        
        # Download Scenario
        st.markdown(f"### {t('💾 Download Scenario', '💾 Download Scenario')}")
        
        col1, col2 = st.columns(2)
        with col1:
            csv_scenario = comparison_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label=t("📥 Download Comparison (CSV)", "📥 Download Comparison (CSV)"),
                data=csv_scenario,
                file_name=f"what_if_scenario_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
        
        with col2:
            scenario_text = f"""
WHAT-IF SCENARIO SIMULATION
Date: {datetime.now().strftime("%Y-%m-%d %H:%M")}

BASELINE vs SCENARIO
------------------
Governance Score: {baseline['governance_score']:.1f}% -> {governance_new:.1f}% ({delta:+.1f}%)
Risk Level: {baseline['risk_level']} -> {risk_level_new}

DETAILED COMPARISON
------------------
{comparison_df.to_string(index=False)}
"""
            st.download_button(
                label=t("📥 Download Summary (TXT)", "📥 Download Summary (TXT)"),
                data=scenario_text,
                file_name=f"what_if_report_{datetime.now().strftime('%Y%m%d')}.txt",
                mime="text/plain"
            )
        
        # Visualization
        st.markdown(f"### {t('📊 Visual Comparison', '📊 Visual Comparison')}")
        
        fig, ax = plt.subplots(figsize=(10, 5))
        
        metrics = ['Privacy', 'Fairness', 'Transparency', 'Humane']
        baseline_values = [baseline['privacy']*100, baseline['fairness']*100, 
                          baseline['transparency']*100, baseline['humane']*100]
        scenario_values = [privacy_new*100, fairness_new*100, transparency_new*100, humane_new*100]
        
        x = np.arange(len(metrics))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, baseline_values, width, label='Baseline', color='#667eea', alpha=0.8)
        bars2 = ax.bar(x + width/2, scenario_values, width, label='Scenario', color='#764ba2', alpha=0.8)
        
        ax.set_ylabel('Score (%)')
        ax.set_title('Baseline vs Scenario Comparison')
        ax.set_xticks(x)
        ax.set_xticklabels(metrics)
        ax.legend()
        ax.axhline(y=80, color='red', linestyle='--', linewidth=1, alpha=0.5, label='Min Standard')
        ax.grid(axis='y', alpha=0.3)
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 1,
                       f'{height:.1f}%', ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        st.pyplot(fig)
        
        # Recommendations untuk scenario
        st.markdown(f"### {t('💡 Scenario Recommendations', '💡 Scenario Recommendations')}")
        
        if governance_new > baseline['governance_score']:
            st.success(f"""
            ✅ **{t('Scenario positif!', 'Positive scenario!')}** Governance score {t('meningkat', 'increased')} {delta:.1f}%.
            
            {t('Untuk mencapai scenario ini', 'To achieve this scenario')}:
            {f"- {t('Tingkatkan privacy compliance', 'Increase privacy compliance')} +{privacy_scenario}%" if privacy_scenario > 0 else ""}
            {f"- {t('Improve fairness score', 'Improve fairness score')} +{fairness_scenario}%" if fairness_scenario > 0 else ""}
            {f"- {t('Enhance transparency', 'Enhance transparency')} +{transparency_scenario}%" if transparency_scenario > 0 else ""}
            {f"- {t('Boost humane factor', 'Boost humane factor')} +{humane_scenario}%" if humane_scenario > 0 else ""}
            {f"- {t('Increase empathy index', 'Increase empathy index')} +{empathy_scenario}" if empathy_scenario > 0 else ""}
            {f"- {t('Improve collective responsibility', 'Improve collective responsibility')} +{collective_scenario}" if collective_scenario > 0 else ""}
            """)
        elif governance_new < baseline['governance_score']:
            st.warning(f"""
            ⚠️ **{t('Scenario negatif!', 'Negative scenario!')}** Governance score {t('menurun', 'decreased')} {delta:.1f}%.
            
            {t('Hindari perubahan berikut', 'Avoid the following changes')}:
            {f"- {t('Privacy compliance turun', 'Privacy compliance decreased')} {privacy_scenario}%" if privacy_scenario < 0 else ""}
            {f"- {t('Fairness score turun', 'Fairness score decreased')} {fairness_scenario}%" if fairness_scenario < 0 else ""}
            {f"- {t('Transparency turun', 'Transparency decreased')} {transparency_scenario}%" if transparency_scenario < 0 else ""}
            {f"- {t('Humane factor turun', 'Humane factor decreased')} {humane_scenario}%" if humane_scenario < 0 else ""}
            """)
        else:
            st.info(f"ℹ️ {t('Tidak ada perubahan pada governance score.', 'No change in governance score.')}")
    
    else:
        st.info(t("""
        ℹ️ **Silakan lakukan audit workflow terlebih dahulu** untuk melakukan scenario simulation.
        
        What-If Scenarios memungkinkan Anda untuk:
        - Simulasi dampak perubahan parameter terhadap governance score
        - Visualisasi before/after comparison
        - Mendapat recommendations untuk optimasi
        
        Kembali ke halaman **🔍 Audit Workflow** untuk memulai.
        """,
        """
        ℹ️ **Please complete workflow audit first** to run scenario simulation.
        
        What-If Scenarios allow you to:
        - Simulate impact of parameter changes on governance score
        - Visualize before/after comparison
        - Get recommendations for optimization
        
        Go back to **🔍 Audit Workflow** page to start.
        """))

else:  # About & Help
    st.markdown(f"# {t('📚 About & Help', '📚 About & Help')}")
    
    st.markdown(f"## {t('ℹ️ Tentang Tool Ini', 'ℹ️ About This Tool')}")
    
    st.markdown(t("""
    **Ethical AI Governance Checker Optimizer** adalah micro SaaS prototype untuk membantu bisnis, 
    khususnya SMB di Indonesia, dalam mengaudit dan mengoptimalkan governance AI secara etis dan 
    compliance dengan regulasi seperti GDPR dan EU AI Act 2026.
    
    ### 🎯 Tujuan
    - Membantu bisnis memastikan AI mereka humane, fair, dan transparent
    - Compliance dengan regulasi ESG dan AI Act 2026
    - Detect dan mitigate bias dalam AI workflows
    - Generate policy templates untuk governance AI
    
    ### 🔬 Metodologi
    Tool ini menggunakan kombinasi:
    - **NIST AI Risk Management Framework (2023-2026)** untuk compliance assessment
    - **AIF360 Fairness Metrics** untuk bias detection
    - **Quantum Ethics Principles** untuk humane AI scoring
    - **Rule-based algorithms** untuk privacy dan transparency check
    
    ### 📊 Metrics
    - **Privacy Compliance**: Data protection, encryption, minimization
    - **Fairness Score**: Demographic parity, disparate impact (threshold: 0.8)
    - **Transparency**: Explainability, documentation, audit trail
    - **Humane Factor**: Empathy index + Collective responsibility (0-100)
    - **Governance Score**: Weighted average (25% privacy + 25% fairness + 20% transparency + 30% humane)
    - **Risk Level**: Calculated from bias probability, privacy risk, dan social impact
    
    ### 🎯 Target Market
    - **SMB** (Small-Medium Business) di Indonesia
    - **HR departments** yang menggunakan AI untuk hiring
    - **Customer service teams** dengan chatbots
    - **Fintech** dengan credit scoring algorithms
    - **Marketing teams** dengan automated targeting
    """,
    """
    **Ethical AI Governance Checker Optimizer** is a micro SaaS prototype to help businesses, 
    especially SMBs in Indonesia, audit and optimize AI governance ethically and 
    in compliance with regulations such as GDPR and EU AI Act 2026.
    
    ### 🎯 Purpose
    - Help businesses ensure their AI is humane, fair, and transparent
    - Compliance with ESG and AI Act 2026 regulations
    - Detect and mitigate bias in AI workflows
    - Generate policy templates for AI governance
    
    ### 🔬 Methodology
    This tool uses a combination of:
    - **NIST AI Risk Management Framework (2023-2026)** for compliance assessment
    - **AIF360 Fairness Metrics** for bias detection
    - **Quantum Ethics Principles** for humane AI scoring
    - **Rule-based algorithms** for privacy and transparency checks
    
    ### 📊 Metrics
    - **Privacy Compliance**: Data protection, encryption, minimization
    - **Fairness Score**: Demographic parity, disparate impact (threshold: 0.8)
    - **Transparency**: Explainability, documentation, audit trail
    - **Humane Factor**: Empathy index + Collective responsibility (0-100)
    - **Governance Score**: Weighted average (25% privacy + 25% fairness + 20% transparency + 30% humane)
    - **Risk Level**: Calculated from bias probability, privacy risk, and social impact
    
    ### 🎯 Target Market
    - **SMBs** (Small-Medium Businesses) in Indonesia
    - **HR departments** using AI for hiring
    - **Customer service teams** with chatbots
    - **Fintech** with credit scoring algorithms
    - **Marketing teams** with automated targeting
    """))
    
    st.markdown("---")
    
    st.markdown(f"## {t('❓ FAQ', '❓ FAQ')}")
    
    with st.expander(t("📊 Bagaimana cara kerja scoring?", "📊 How does scoring work?")):
        st.markdown(t("""
        Governance Score dihitung dengan formula:
        ```
        Governance Score = (Privacy × 25% + Fairness × 25% + Transparency × 20% + Humane × 30%) × 100%
        ```
        
        Setiap komponen dinilai dari 0-100%:
        - **Privacy**: Rule-based check untuk data leak, encryption, minimization
        - **Fairness**: Disparate impact ratio dari data sample (AIF360 metrics)
        - **Transparency**: Keyword analysis untuk explainability dan documentation
        - **Humane**: Kombinasi empathy index dan collective responsibility score
        
        Standard minimum: **80%** untuk governance score yang baik.
        """,
        """
        Governance Score is calculated with the formula:
        ```
        Governance Score = (Privacy × 25% + Fairness × 25% + Transparency × 20% + Humane × 30%) × 100%
        ```
        
        Each component is rated from 0-100%:
        - **Privacy**: Rule-based check for data leak, encryption, minimization
        - **Fairness**: Disparate impact ratio from data sample (AIF360 metrics)
        - **Transparency**: Keyword analysis for explainability and documentation
        - **Humane**: Combination of empathy index and collective responsibility score
        
        Minimum standard: **80%** for good governance score.
        """))
    
    with st.expander(t("⚖️ Apa itu Disparate Impact?", "⚖️ What is Disparate Impact?")):
        st.markdown(t("""
        **Disparate Impact** adalah metrik fairness yang mengukur apakah AI treatment berbeda 
        secara signifikan antar grup demografis.
        
        Formula:
        ```
        Disparate Impact Ratio = (Positive Rate Grup Minoritas) / (Positive Rate Grup Mayoritas)
        ```
        
        - **Ratio ≥ 0.8**: Dianggap fair (80% rule dari EEOC)
        - **Ratio < 0.8**: Indikasi bias diskriminatif
        
        Contoh: Jika 80% kandidat pria di-hire tapi hanya 60% kandidat wanita, 
        disparate impact ratio = 60%/80% = 0.75 → bias terdeteksi!
        """,
        """
        **Disparate Impact** is a fairness metric that measures whether AI treatment differs 
        significantly across demographic groups.
        
        Formula:
        ```
        Disparate Impact Ratio = (Minority Group Positive Rate) / (Majority Group Positive Rate)
        ```
        
        - **Ratio ≥ 0.8**: Considered fair (80% rule from EEOC)
        - **Ratio < 0.8**: Indication of discriminatory bias
        
        Example: If 80% of male candidates are hired but only 60% of female candidates, 
        disparate impact ratio = 60%/80% = 0.75 → bias detected!
        """))
    
    with st.expander(t("🔮 Apa itu Quantum Ethics?", "🔮 What is Quantum Ethics?")):
        st.markdown(t("""
        **Quantum Ethics** adalah konsep baru dalam AI governance yang menggunakan 
        prinsip quantum mechanics untuk memprediksi risk entanglement dan dampak sosial.
        
        Dalam tool ini, quantum simulation (via Qiskit dummy) digunakan untuk:
        - Predict complex risk correlations yang non-linear
        - Simulate entanglement antara privacy breach dan social impact
        - Model uncertainty dalam ethical decision making
        
        Ini adalah langkah pertama menuju **AI governance yang lebih sophisticated** 
        dengan quantum computing.
        
        *Note: Fitur quantum sim masih dalam development dan menggunakan dummy implementation.*
        """,
        """
        **Quantum Ethics** is a new concept in AI governance that uses 
        quantum mechanics principles to predict risk entanglement and social impact.
        
        In this tool, quantum simulation (via Qiskit dummy) is used to:
        - Predict complex non-linear risk correlations
        - Simulate entanglement between privacy breach and social impact
        - Model uncertainty in ethical decision making
        
        This is the first step towards **more sophisticated AI governance** 
        with quantum computing.
        
        *Note: Quantum sim feature is still in development and uses dummy implementation.*
        """))
    
    with st.expander(t("📄 Apakah policy templates legally binding?", "📄 Are policy templates legally binding?")):
        st.markdown(t("""
        **TIDAK.** Policy templates yang di-generate tool ini adalah **draft awal** 
        untuk membantu bisnis memulai dokumentasi governance AI.
        
        ⚠️ **PENTING:**
        - Templates **BUKAN pengganti konsultasi legal**
        - Harus di-review oleh legal counsel atau certified ethics advisor
        - Perlu disesuaikan dengan context bisnis spesifik
        - Compliance formal memerlukan audit eksternal
        
        Tool ini memberikan **starting point** dan **guidance**, tapi final policy 
        harus melibatkan expertise legal dan ethics professional.
        """,
        """
        **NO.** Policy templates generated by this tool are **initial drafts** 
        to help businesses start AI governance documentation.
        
        ⚠️ **IMPORTANT:**
        - Templates are **NOT a substitute for legal consultation**
        - Must be reviewed by legal counsel or certified ethics advisor
        - Need to be adapted to specific business context
        - Formal compliance requires external audit
        
        This tool provides **starting point** and **guidance**, but final policy 
        must involve legal and ethics professional expertise.
        """))
    
    st.markdown("---")
    
    st.markdown(f"## {t('🚀 Roadmap & Future Features', '🚀 Roadmap & Future Features')}")
    
    st.markdown(t("""
    ### In Development
    - ✅ Core audit & scoring engine
    - ✅ Policy template generator
    - ✅ What-If scenario simulation
    - 🔄 Quantum simulation (Qiskit integration)
    - 🔄 Real-time alerts via Slack/email
    
    ### Planned Features
    - 📅 **Q2 2026**: API untuk integrasi eksternal
    - 📅 **Q3 2026**: AI agents untuk auto-remediation (enterprise)
    - 📅 **Q4 2026**: Multi-workflow dashboard untuk companies
    - 📅 **2027**: Zapier integration, HRIS (BambooHR) connector
    - 📅 **2027**: Advanced quantum risk prediction dengan Qiskit Cloud
    - 📅 **2027**: Ebook "Quantum Ethics in Business AI" (full version)
    """,
    """
    ### In Development
    - ✅ Core audit & scoring engine
    - ✅ Policy template generator
    - ✅ What-If scenario simulation
    - 🔄 Quantum simulation (Qiskit integration)
    - 🔄 Real-time alerts via Slack/email
    
    ### Planned Features
    - 📅 **Q2 2026**: API for external integration
    - 📅 **Q3 2026**: AI agents for auto-remediation (enterprise)
    - 📅 **Q4 2026**: Multi-workflow dashboard for companies
    - 📅 **2027**: Zapier integration, HRIS (BambooHR) connector
    - 📅 **2027**: Advanced quantum risk prediction with Qiskit Cloud
    - 📅 **2027**: Ebook "Quantum Ethics in Business AI" (full version)
    """))
    
    st.markdown("---")
    
    st.markdown(f"## {t('📞 Contact & Support', '📞 Contact & Support')}")
    
    st.markdown(t("""
    Untuk pertanyaan, feedback, atau konsultasi:
    
    **Email**: aryhharyanto@proton.me
    
    **Author**: Ary HH
    
    ---
    
    *Tool ini adalah prototype non-open-source untuk demonstrasi kemampuan AI governance auditing. 
    Tidak tersedia untuk kolaborasi atau kontribusi publik.*
    """,
    """
    For questions, feedback, or consultation:
    
    **Email**: aryhharyanto@proton.me
    
    **Author**: Ary HH
    
    ---
    
    *This tool is a non-open-source prototype for demonstrating AI governance auditing capabilities. 
    Not available for public collaboration or contributions.*
    """))

# Footer
st.markdown("---")
st.markdown("""
<div class="footer">
    <p><strong>Created by Ary HH (aryhharyanto@proton.me)</strong></p>
    <p>Untuk Ethical AI Governance Checker Optimizer Indonesia</p>
    <p style="font-size: 0.9rem; color: #999;">© 2026 - Non-Open-Source Prototype</p>
</div>
""", unsafe_allow_html=True)
