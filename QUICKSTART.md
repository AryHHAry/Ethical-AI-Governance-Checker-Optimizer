# 🚀 Panduan Cepat - Ethical AI Governance Checker Optimizer

## 📦 Instalasi (5 Menit)

### Step 1: Download & Extract
1. Download semua file project
2. Extract ke folder pilihan Anda

### Step 2: Install Dependencies
Buka terminal/command prompt di folder project, lalu jalankan:

```bash
pip install -r requirements.txt
```

**Catatan**: Pastikan Python 3.9+ sudah terinstall. Cek dengan:
```bash
python --version
```

### Step 3: Run Aplikasi
```bash
streamlit run app.py
```

### Step 4: Buka Browser
Aplikasi akan otomatis membuka browser di `http://localhost:8501`

Jika tidak otomatis, buka browser dan ketik URL tersebut.

---

## 🎯 Tutorial Penggunaan (10 Menit)

### Tutorial 1: Audit Workflow AI Sederhana

**Skenario**: Anda punya chatbot customer service dan ingin audit compliance-nya.

**Steps:**

1. **Pilih halaman "🔍 Audit Workflow"** di sidebar

2. **Isi Parameter Umum:**
   - Nama Business: "PT Maju Jaya"
   - Tanggal: (biarkan default hari ini)
   - ✅ Centang "GDPR Compliance"
   - ✅ Centang "AI Act 2026 Compliance"

3. **Deskripsi Workflow:**
   ```
   Kami menggunakan ChatGPT untuk customer service chatbot. 
   Bot menjawab pertanyaan pelanggan tentang produk dan handle complaints. 
   Data conversation disimpan untuk 90 hari untuk quality improvement.
   ```

4. **Detail Model AI:**
   ```
   Model: GPT-4
   Prompt: "You are a helpful customer service assistant. Be polite and professional."
   Training data: 5,000 past customer interactions
   ```

5. **Business Context:**
   ```
   Customer support
   ```

6. **Humane Factors:**
   - Empathy Index: 70 (chatbot cukup empathetic)
   - Collective Responsibility: 60 (lumayan aware dampak sosial)

7. **Klik "🔍 Jalankan Audit"**

8. **Lihat Hasil:**
   - Governance Score (misal: 82%)
   - Breakdown metrics
   - Risk level
   - Recommendations

9. **Download Report:**
   - Klik "📥 Download PDF Report" untuk laporan lengkap
   - Atau "📥 Download CSV" untuk data mentah

---

### Tutorial 2: Simulate Fairness (Bias Detection)

**Skenario**: Anda punya data hiring dan ingin cek apakah ada bias gender.

**Steps:**

1. **Pilih halaman "📈 Simulate Impact"**

2. **Siapkan data CSV:**
   
   Buat file `hiring_data.csv` dengan format:
   ```csv
   gender,hired
   M,1
   M,1
   M,0
   F,1
   F,0
   F,0
   M,1
   F,0
   ```

3. **Upload file CSV** ke aplikasi

4. **Select Columns:**
   - Protected Attribute: `gender`
   - Target Variable: `hired`

5. **Klik "🔍 Analyze Fairness"**

6. **Lihat Hasil:**
   - Disparate Impact Ratio (misal: 0.67 → **bias terdeteksi!**)
   - Bias Probability
   - Breakdown by gender
   - Recommendations untuk fix

---

### Tutorial 3: Generate Policy Template

**Steps:**

1. **Selesaikan Tutorial 1** (audit workflow dulu)

2. **Pilih halaman "📄 Policy Generator"**

3. **Lihat Preview** policy template yang auto-generated

4. **Download:**
   - Klik "📥 Download as PDF" untuk policy document
   - Atau "📥 Download as TXT" untuk plain text

5. **Review & Customize:**
   - Buka file downloaded
   - Review dengan legal team
   - Customize sesuai kebutuhan bisnis Anda

---

### Tutorial 4: What-If Scenario Optimization

**Skenario**: Governance score Anda 75% (di bawah standar 80%). Anda ingin simulasi bagaimana cara meningkatkannya.

**Steps:**

1. **Selesaikan Tutorial 1** (audit workflow dulu)

2. **Pilih halaman "⚡ What-If Scenarios"**

3. **Lihat Baseline Score** (misal: 75%)

4. **Adjust Parameters** dengan sliders:
   - Privacy +10%
   - Fairness +15%
   - Transparency +5%
   - Humane Factor +10%

5. **Lihat Real-time Changes:**
   - Scenario score (misal: naik jadi 85%)
   - Delta (misal: +10%)
   - Visual comparison

6. **Baca Recommendations:**
   - Untuk mencapai scenario tersebut:
     - Tingkatkan privacy compliance +10% → tambah enkripsi
     - Improve fairness +15% → diversifikasi training data
     - dst.

---

## 💡 Tips & Best Practices

### ✅ DO:
- **Lengkapi deskripsi workflow** dengan detail (minimal 100 kata)
- **Upload data sample** yang representatif (minimal 50 rows)
- **Review recommendations** dengan seksama
- **Konsultasi legal** untuk compliance formal
- **Audit berkala** (minimal 3 bulan sekali)

### ❌ DON'T:
- Jangan upload **data sensitif** yang tidak dianonimkan
- Jangan hanya andalkan **tool ini untuk legal compliance** (butuh audit formal)
- Jangan **skip empathy & collective responsibility** scores (penting!)
- Jangan abaikan **recommendations** jika governance score < 80%

---

## 🔧 Troubleshooting Cepat

### Problem: Error saat install dependencies
**Solution:**
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Problem: Streamlit tidak jalan
**Solution:**
```bash
# Coba port lain
streamlit run app.py --server.port 8502
```

### Problem: PDF tidak ter-generate
**Solution:**
```bash
pip install fpdf==1.7.2
```

### Problem: Upload CSV error
**Solution:**
- Pastikan file CSV punya header row
- Gunakan encoding UTF-8
- Cek format data (numeric untuk target variable)

---

## 📊 Interpretasi Hasil

### Governance Score:
- **≥ 80%**: ✅ Baik (comply dengan standar)
- **60-79%**: ⚠️ Perlu improvement
- **< 60%**: ❌ Kritis (urgent action needed)

### Risk Level:
- **Low**: ✅ Aman
- **Medium**: ⚠️ Monitor closely
- **High**: ❌ Immediate remediation

### Disparate Impact:
- **≥ 0.8**: ✅ Fair
- **0.6-0.79**: ⚠️ Warning zone
- **< 0.6**: ❌ Bias signifikan

---

## 📞 Butuh Bantuan?

**Email**: aryhharyanto@proton.me

**Response time**: 1-2 hari kerja

---

## 🎓 Learning Resources

Untuk belajar lebih lanjut tentang AI governance:

1. **NIST AI RMF**: https://www.nist.gov/itl/ai-risk-management-framework
2. **AIF360 Toolkit**: https://aif360.mybluemix.net/
3. **EU AI Act**: https://eur-lex.europa.eu/
4. **GDPR**: https://gdpr.eu/

---

**Selamat menggunakan! 🚀**

*"Audit AI Anda hari ini, hindari masalah besok."*
