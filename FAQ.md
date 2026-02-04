# ❓ Frequently Asked Questions (FAQ)

## Ethical AI Governance Checker Optimizer

---

## 📊 Tentang Tool

### Q1: Apa itu Ethical AI Governance Checker Optimizer?

**A**: Tool ini adalah web application berbasis Python + Streamlit yang membantu bisnis (terutama SMB) untuk:
- Audit workflow AI untuk compliance ethics
- Detect bias dan diskriminasi
- Generate policy templates
- Simulate dampak sosial AI
- Optimize governance score

Target: membantu bisnis di Indonesia comply dengan regulasi ESG/AI Act 2026.

---

### Q2: Apakah tool ini gratis?

**A**: Saat ini (v1.0), tool ini tersedia sebagai **prototype** yang dapat digunakan untuk:
- ✅ Personal evaluation dan testing
- ✅ Internal business audit (non-commercial)
- ✅ Educational purposes

Untuk **commercial use**, **enterprise licensing**, atau **custom development**, hubungi: aryhharyanto@proton.me

---

### Q3: Apakah tool ini open-source?

**A**: **TIDAK**. Tool ini adalah **proprietary software**. Lihat file LICENSE untuk detail.

Anda **tidak boleh**:
- ❌ Redistribute atau fork
- ❌ Modify dan share publicly
- ❌ Contribute code via pull requests

Anda **boleh**:
- ✅ Use untuk internal audit
- ✅ Provide feedback via email
- ✅ Request commercial license

---

### Q4: Siapa yang membuat tool ini?

**A**: Tool ini dibuat oleh **Ary HH** (aryhharyanto@proton.me) sebagai micro SaaS prototype untuk AI governance di Indonesia.

---

## 🔧 Instalasi & Setup

### Q5: Apa requirements untuk menjalankan tool ini?

**A**: Requirements minimal:
- **Python**: 3.9 atau lebih tinggi
- **RAM**: 2 GB minimum (4 GB recommended)
- **Storage**: 100 MB untuk dependencies
- **OS**: Windows, macOS, atau Linux
- **Browser**: Chrome, Firefox, Safari, atau Edge (terbaru)

---

### Q6: Bagaimana cara install?

**A**: 
```bash
# Step 1: Install dependencies
pip install -r requirements.txt

# Step 2: Run aplikasi
streamlit run app.py

# Step 3: Buka browser di http://localhost:8501
```

Lihat **QUICKSTART.md** untuk tutorial lengkap.

---

### Q7: Error saat install dependencies, apa yang harus dilakukan?

**A**: Coba solusi berikut:

```bash
# Update pip terlebih dahulu
pip install --upgrade pip

# Force reinstall
pip install -r requirements.txt --force-reinstall

# Jika masih error, coba satu per satu:
pip install streamlit==1.31.0
pip install pandas==2.2.0
# dst.
```

Jika masih error, kirim detail error message ke aryhharyanto@proton.me

---

## 📊 Penggunaan

### Q8: Bagaimana cara audit workflow AI saya?

**A**: 
1. Pilih halaman "🔍 Audit Workflow"
2. Isi deskripsi workflow (minimal 50 kata, lebih detail lebih baik)
3. Isi AI model details (prompt, training data, dll)
4. Set empathy index & collective responsibility scores
5. Klik "🔍 Jalankan Audit"
6. Lihat hasil dan recommendations

Tutorial lengkap ada di **QUICKSTART.md**.

---

### Q9: Apa yang dimaksud dengan "Governance Score"?

**A**: Governance Score adalah **nilai gabungan** dari 4 komponen:

```
Governance Score = (Privacy × 25%) + (Fairness × 25%) + (Transparency × 20%) + (Humane × 30%)
```

**Interpretasi**:
- **≥ 80%**: ✅ Baik (comply dengan standar)
- **60-79%**: ⚠️ Perlu improvement
- **< 60%**: ❌ Kritis (urgent action needed)

**Standard minimum**: 80% untuk governance yang baik.

---

### Q10: Bagaimana cara detect bias dalam AI saya?

**A**: 
1. Pilih halaman "📈 Simulate Impact"
2. Upload data sample dalam format CSV
3. Select protected attribute (e.g., gender, age)
4. Select target variable (e.g., hired, approved)
5. Klik "🔍 Analyze Fairness"
6. Lihat Disparate Impact Ratio:
   - **≥ 0.8**: Fair
   - **< 0.8**: Bias terdeteksi

Tool akan memberikan recommendations untuk fix bias.

---

### Q11: Format data CSV seperti apa yang harus diupload?

**A**: Format CSV yang direkomendasikan:

```csv
gender,age_group,hired
M,25-35,1
F,25-35,0
M,35-45,1
F,35-45,1
...
```

**Requirements**:
- Header row wajib
- Minimal 2 kolom: protected attribute + target variable
- Target variable harus numeric (0/1 atau binary)
- Minimal 50 rows untuk hasil yang meaningful
- Data sudah **dianonimkan** (no personal identifiable information)

Lihat **sample_hiring_data.csv** untuk contoh.

---

### Q12: Apa itu Disparate Impact Ratio?

**A**: **Disparate Impact Ratio** adalah metrik fairness yang mengukur apakah AI treatment berbeda signifikan antar grup demografis.

**Formula**:
```
DI Ratio = (Positive Rate Minoritas) / (Positive Rate Mayoritas)
```

**Contoh**:
- 80% kandidat pria di-hire
- 60% kandidat wanita di-hire
- DI Ratio = 60% / 80% = **0.75** → **Bias terdeteksi!** (< 0.8)

**Standard** (EEOC 80% rule): DI Ratio harus **≥ 0.8** untuk dianggap fair.

---

### Q13: Bagaimana cara generate policy template?

**A**: 
1. Lakukan audit workflow terlebih dahulu (di halaman "🔍 Audit Workflow")
2. Setelah audit selesai, pilih halaman "📄 Policy Generator"
3. Lihat preview policy yang auto-generated
4. Download sebagai TXT atau PDF
5. **PENTING**: Review dengan legal team sebelum implementasi!

Policy template adalah **draft awal**, bukan dokumen legal final.

---

### Q14: Apakah policy template legally binding?

**A**: **TIDAK!** Policy template adalah **draft awal** untuk guidance.

⚠️ **PENTING**:
- Template **bukan pengganti legal counsel**
- Harus di-review oleh lawyer atau certified ethics advisor
- Perlu disesuaikan dengan context bisnis spesifik
- Formal compliance butuh audit eksternal

Tool ini memberikan **starting point**, tapi final policy harus melibatkan legal professional.

---

### Q15: Apa fungsi "What-If Scenarios"?

**A**: Fitur ini untuk **simulasi optimasi**:
- Adjust parameter (privacy, fairness, transparency, humane) dengan sliders
- Lihat real-time impact terhadap governance score
- Compare baseline vs scenario
- Dapat recommendations untuk improvement

**Use case**: Jika governance score Anda 75% (di bawah 80%), simulasikan parameter mana yang perlu ditingkatkan untuk mencapai 80%+.

---

## 🔒 Privacy & Security

### Q16: Apakah data saya aman?

**A**: **YA**. Tool ini:
- ✅ **Runs locally** di komputer Anda (tidak ada cloud storage)
- ✅ **No data collection** atau tracking
- ✅ **No external API calls** (kecuali yang Anda config sendiri di future)
- ✅ **All calculations in-memory** (tidak persistent)

**Best practice**: Selalu **anonimkan data** sebelum upload (remove PII).

---

### Q17: Apakah tool ini menyimpan data audit saya?

**A**: **TIDAK secara default**. 

- Tool ini tidak punya database atau persistent storage
- Hasil audit hanya ada di session browser (hilang saat refresh page)
- **Anda harus export** hasil ke CSV/Excel/PDF untuk menyimpannya

**Future plan**: Fitur save/load audit results (v2.0+).

---

## 📈 Metodologi & Akurasi

### Q18: Seberapa akurat scoring tool ini?

**A**: Tool ini menggunakan **metode estimasi** berdasarkan:
- NIST AI Risk Management Framework (2023-2026)
- AIF360 fairness metrics
- Rule-based algorithms untuk privacy & transparency

**Akurasi**:
- ±10% confidence interval untuk governance score
- Disparate impact calculation: cukup akurat jika data representatif (50+ rows)
- Privacy & transparency: berbasis keyword analysis (heuristic)

⚠️ **PENTING**: Tool ini **bukan pengganti audit formal** oleh certified auditors.

---

### Q19: Apakah tool ini comply dengan GDPR dan AI Act 2026?

**A**: Tool ini **membantu Anda check compliance**, tapi **bukan guarantee** compliance.

- Tool memberikan **guidance** dan **preliminary assessment**
- Formal compliance requires **external audit** oleh certified auditors
- GDPR/AI Act compliance adalah **process** yang kompleks, tidak hanya tool

**Rekomendasi**: Gunakan tool ini sebagai **first step**, lalu konsultasi dengan legal counsel.

---

### Q20: Apa perbedaan tool ini dengan AIF360 atau Fairlearn?

**A**: 

| Feature | Tool Ini | AIF360/Fairlearn |
|---------|----------|------------------|
| **Target User** | SMB, non-technical | Data scientists |
| **Scope** | Full governance (privacy, fairness, transparency, humane) | Fairness only |
| **UI** | Web app (user-friendly) | Python library (code) |
| **Policy Generation** | ✅ Yes | ❌ No |
| **What-If Scenarios** | ✅ Yes | ❌ No |
| **Compliance Check** | GDPR, AI Act 2026 | No |
| **Humane Factors** | Empathy, collective responsibility | No |

Tool ini **complements** (bukan replace) AIF360/Fairlearn dengan fokus pada **end-to-end governance** untuk bisnis.

---

## 🚀 Fitur Lanjutan

### Q21: Apakah ada API untuk integrasi dengan system saya?

**A**: **Belum** di v1.0, tapi **planned** untuk Q2 2026.

Future API akan support:
- REST endpoints untuk audit workflow
- Webhook untuk real-time alerts
- Integration dengan Zapier, Slack, BambooHR

Untuk early access atau custom integration, hubungi: aryhharyanto@proton.me

---

### Q22: Apakah tool ini bisa digunakan untuk multiple workflows sekaligus?

**A**: **Tidak** di v1.0 (single workflow per session).

**Workaround**: Export hasil setiap workflow ke CSV/Excel, lalu compare secara manual.

**Future**: Multi-workflow dashboard planned untuk Q4 2026.

---

### Q23: Apakah ada AI agents untuk auto-remediation?

**A**: **Belum** di v1.0, tapi planned untuk **Q3 2026** (enterprise feature).

AI agents akan:
- Auto-detect issues dari audit
- Suggest code/prompt changes
- Implement fixes dengan approval
- Re-audit automatically

Ini akan jadi **enterprise-tier feature** dengan commercial license.

---

### Q24: Apa itu Quantum Ethics dan apakah sudah implemented?

**A**: **Quantum Ethics** adalah konsep menggunakan quantum mechanics principles untuk predict AI risk entanglement.

**Status di v1.0**: **Dummy/placeholder** (quantum simulation belum fully implemented).

**Roadmap**: Full Qiskit integration planned untuk 2027 dengan:
- Quantum risk prediction
- Entanglement modeling untuk complex ethical scenarios
- Advanced uncertainty quantification

---

## 💰 Pricing & Licensing

### Q25: Berapa harga tool ini?

**A**: 

**v1.0 (Current)**:
- ✅ **Free** untuk evaluation, internal audit, educational use

**Future Commercial Licensing** (planned):
- **Starter**: $49/month - untuk SMB (1-10 employees)
- **Professional**: $199/month - untuk medium business (10-100 employees)
- **Enterprise**: Custom pricing - untuk large organizations, dengan AI agents, API, white-label

Pricing belum final. Untuk inquiry: aryhharyanto@proton.me

---

### Q26: Apakah ada discount untuk nonprofit atau academic institutions?

**A**: **Ya!** Planned:
- **Nonprofit**: 50% discount
- **Academic**: 70% discount atau free for research purposes
- **Government**: Custom pricing

Hubungi aryhharyanto@proton.me dengan detail organization Anda.

---

## 🐛 Troubleshooting

### Q27: Tool tidak bisa dijalankan, error "ModuleNotFoundError"

**A**: 
```bash
# Install ulang dependencies
pip install -r requirements.txt --force-reinstall

# Pastikan Python versi 3.9+
python --version

# Jika masih error, coba virtual environment:
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

---

### Q28: PDF tidak ter-generate, ada error

**A**: 
```bash
# Install ulang fpdf
pip install fpdf==1.7.2

# Jika masih error, coba reportlab sebagai alternatif:
pip install reportlab
```

Jika masih error, export ke CSV/Excel sebagai alternatif.

---

### Q29: Upload CSV error "Cannot parse file"

**A**: Pastikan:
- ✅ File punya header row
- ✅ Encoding UTF-8
- ✅ No special characters di header
- ✅ Target variable adalah numeric (0/1)
- ✅ No empty rows atau columns

Coba dengan **sample_hiring_data.csv** untuk test.

---

### Q30: Streamlit stuck di "Please wait..."

**A**: 
```bash
# Stop aplikasi (Ctrl+C)
# Clear cache
rm -rf ~/.streamlit/cache  # Linux/Mac
rmdir /s ~/.streamlit/cache  # Windows

# Restart
streamlit run app.py
```

---

## 📞 Support & Contact

### Q31: Bagaimana cara dapat support?

**A**: 
- **Email**: aryhharyanto@proton.me
- **Response time**: 1-2 hari kerja
- **Office hours**: Senin-Jumat, 9 AM - 5 PM WIB

Untuk bug reports, gunakan format di **CONTRIBUTING.md**.

---

### Q32: Apakah ada community forum atau Slack channel?

**A**: **Belum** di v1.0.

Planned untuk future:
- Discord server untuk users
- Community forum untuk discussions
- Monthly webinar untuk AI governance best practices

Stay tuned untuk announcements!

---

## 🎓 Learning Resources

### Q33: Dimana saya bisa belajar lebih lanjut tentang AI governance?

**A**: Resources yang direkomendasikan:

**Official Standards**:
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework
- EU AI Act: https://eur-lex.europa.eu/
- GDPR: https://gdpr.eu/

**Open-Source Tools**:
- AIF360: https://aif360.mybluemix.net/
- Fairlearn: https://fairlearn.org/

**Research**:
- Partnership on AI: https://partnershiponai.org/
- AI Now Institute: https://ainowinstitute.org/

---

### Q34: Apakah ada tutorial video untuk tool ini?

**A**: **Belum** di v1.0, tapi planned untuk Q2 2026:
- Tutorial series di YouTube
- Step-by-step guides
- Real-world case studies

Untuk sekarang, gunakan **QUICKSTART.md** sebagai guide.

---

## 🔮 Future Development

### Q35: Apa roadmap untuk tool ini?

**A**: Lihat **CHANGELOG.md** untuk detail, tapi highlights:

**2026 Q2**:
- REST API
- Batch audit capability
- Video tutorials

**2026 Q3**:
- AI agents auto-remediation
- Multi-user dashboard

**2026 Q4**:
- Zapier integration
- HRIS connector
- Industry benchmarking

**2027**:
- Quantum simulation (full Qiskit)
- Ebook "Quantum Ethics in Business AI"
- Enterprise consulting module

---

### Q36: Apakah akan ada mobile app?

**A**: **Possibly** untuk 2027+.

Saat ini fokus pada web app dulu. Mobile-responsive design sudah tersedia di v1.0.

---

## 📊 Success Stories

### Q37: Apakah ada case study penggunaan tool ini?

**A**: **Belum** di v1.0 (baru launch).

Jika Anda menggunakan tool ini dan punya success story, share ke aryhharyanto@proton.me! 

Kami akan feature di dokumentasi (dengan permission).

---

## ❓ Pertanyaan Lain?

Jika pertanyaan Anda tidak terjawab di FAQ ini, silakan email ke:

**aryhharyanto@proton.me**

dengan subject: **[FAQ] Your Question**

---

**Last Updated**: February 4, 2026
**Version**: 1.0.0
