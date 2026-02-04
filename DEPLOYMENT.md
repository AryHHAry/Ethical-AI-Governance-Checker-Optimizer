# 🚀 Deployment Guide

Panduan deploy **Ethical AI Governance Checker Optimizer** ke berbagai platform.

---

## 📋 Prerequisites

Sebelum deploy, pastikan:
- ✅ Aplikasi berjalan dengan baik di local (`streamlit run app.py`)
- ✅ Semua dependencies terinstall dengan benar
- ✅ File `requirements.txt` sudah lengkap

---

## 🖥️ Local Development

### Run Locally

```bash
# Basic
streamlit run app.py

# Custom port
streamlit run app.py --server.port 8502

# External access (untuk testing dari device lain di network yang sama)
streamlit run app.py --server.address 0.0.0.0
```

### Development Mode

```bash
# Enable auto-reload saat edit code
streamlit run app.py --server.runOnSave true

# Debug mode
streamlit run app.py --logger.level debug
```

---

## ☁️ Streamlit Community Cloud (Recommended)

**FREE** dan paling mudah untuk Streamlit apps.

### Steps:

1. **Push ke GitHub** (private repo jika proprietary)
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```

2. **Login ke Streamlit Cloud**
   - Buka: https://share.streamlit.io/
   - Sign in dengan GitHub

3. **Deploy App**
   - Klik "New app"
   - Select repository: `YOUR_USERNAME/YOUR_REPO`
   - Select branch: `main`
   - Main file path: `app.py`
   - Klik "Deploy!"

4. **Configure Secrets** (jika perlu)
   - App settings → Secrets
   - Add environment variables jika ada

### URL Access:
App akan available di: `https://YOUR_USERNAME-YOUR_REPO-main-app.streamlit.app`

### Limitations:
- Free tier: 1 GB RAM, limited compute
- App sleeps setelah tidak digunakan (takes few seconds to wake up)
- Public access (tidak bisa private di free tier)

---

## 🐳 Docker Deployment

Deploy dengan Docker untuk production-ready deployment.

### 1. Create Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Copy files
COPY requirements.txt .
COPY app.py .
COPY *.md .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose port
EXPOSE 8501

# Healthcheck
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Run app
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### 2. Build Docker Image

```bash
docker build -t ethical-ai-governance-checker .
```

### 3. Run Container

```bash
docker run -p 8501:8501 ethical-ai-governance-checker
```

### 4. Docker Compose (Optional)

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8501:8501"
    environment:
      - STREAMLIT_SERVER_PORT=8501
      - STREAMLIT_SERVER_ADDRESS=0.0.0.0
    restart: unless-stopped
```

Run dengan:
```bash
docker-compose up -d
```

---

## 🌐 Heroku Deployment

Deploy ke Heroku dengan free dyno (sleep setelah 30 min inactive).

### 1. Create `setup.sh`

```bash
mkdir -p ~/.streamlit/

echo "\
[general]\n\
email = \"aryhharyanto@proton.me\"\n\
" > ~/.streamlit/credentials.toml

echo "\
[server]\n\
headless = true\n\
enableCORS=false\n\
port = \$PORT\n\
" > ~/.streamlit/config.toml
```

### 2. Create `Procfile`

```
web: sh setup.sh && streamlit run app.py
```

### 3. Deploy

```bash
# Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli

# Login
heroku login

# Create app
heroku create your-app-name

# Deploy
git push heroku main

# Open app
heroku open
```

### URL Access:
`https://your-app-name.herokuapp.com`

---

## 🔧 AWS EC2 Deployment

Deploy ke AWS untuk full control dan scalability.

### 1. Launch EC2 Instance

- Instance type: `t2.micro` (free tier) atau `t2.small` (recommended)
- OS: Ubuntu 22.04 LTS
- Security group: Open port 8501

### 2. SSH ke Instance

```bash
ssh -i your-key.pem ubuntu@your-ec2-public-ip
```

### 3. Install Dependencies

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.9+
sudo apt install python3.9 python3.9-venv python3-pip -y

# Install git
sudo apt install git -y
```

### 4. Clone & Setup App

```bash
# Clone repo (or upload files via SCP)
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO

# Create virtual environment
python3.9 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 5. Run with PM2 (Process Manager)

```bash
# Install Node.js & PM2
sudo apt install nodejs npm -y
sudo npm install -g pm2

# Start app
pm2 start "streamlit run app.py" --name ethical-ai-checker

# Auto-restart on reboot
pm2 startup
pm2 save
```

### 6. Setup Nginx (Optional, for custom domain)

```bash
# Install Nginx
sudo apt install nginx -y

# Configure Nginx
sudo nano /etc/nginx/sites-available/streamlit

# Add configuration:
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}

# Enable site
sudo ln -s /etc/nginx/sites-available/streamlit /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### URL Access:
- Direct: `http://your-ec2-public-ip:8501`
- With Nginx: `http://your-domain.com`

---

## 🔐 Security Best Practices

### For Production Deployment:

1. **HTTPS/SSL**
   ```bash
   # Use Let's Encrypt for free SSL
   sudo apt install certbot python3-certbot-nginx
   sudo certbot --nginx -d your-domain.com
   ```

2. **Environment Variables**
   - Never hardcode sensitive data
   - Use `.env` file (add to `.gitignore`)
   - Load with `python-dotenv`

3. **Firewall**
   ```bash
   # UFW on Ubuntu
   sudo ufw enable
   sudo ufw allow 22    # SSH
   sudo ufw allow 80    # HTTP
   sudo ufw allow 443   # HTTPS
   sudo ufw allow 8501  # Streamlit (jika direct access)
   ```

4. **Regular Updates**
   ```bash
   sudo apt update && sudo apt upgrade -y
   pip install --upgrade -r requirements.txt
   ```

5. **Monitoring**
   - Setup CloudWatch (AWS)
   - Or use free services like UptimeRobot
   - Monitor resource usage

---

## 📊 Performance Optimization

### 1. Streamlit Caching

Sudah implemented di `app.py` dengan `@st.cache_data`.

### 2. Lazy Loading

```python
# Load heavy libraries only when needed
if user_action == "audit":
    import heavy_library
```

### 3. Resource Limits

```bash
# Limit memory usage
ulimit -m 2048000  # 2GB

# PM2 memory limit
pm2 start app.py --max-memory-restart 2G
```

### 4. CDN for Static Assets

Jika ada images/assets banyak, gunakan CDN seperti:
- Cloudflare (free)
- AWS CloudFront
- Netlify

---

## 🧪 Testing Before Deployment

### Pre-deployment Checklist:

```bash
# 1. Test locally
streamlit run app.py

# 2. Check all pages
# Navigate ke semua pages di sidebar

# 3. Test with sample data
# Upload sample_hiring_data.csv

# 4. Test export functions
# Download CSV, Excel, PDF

# 5. Check error handling
# Test dengan invalid inputs

# 6. Performance test
# Open app di multiple tabs

# 7. Mobile test
# Open di mobile browser
```

---

## 🔄 CI/CD with GitHub Actions

Automate deployment dengan GitHub Actions.

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Streamlit Cloud

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      
      - name: Run tests
        run: |
          # Add your tests here
          echo "Tests passed!"
      
      # Streamlit Cloud auto-deploys on git push
      # No additional step needed
```

---

## 📱 Mobile Optimization

App sudah responsive, tapi untuk mobile optimization:

```python
# Detect mobile di app.py
import streamlit as st

# Check if mobile
is_mobile = st.session_state.get('is_mobile', False)

# Adjust layout
if is_mobile:
    st.set_page_config(layout="centered")
else:
    st.set_page_config(layout="wide")
```

---

## 🌍 Multi-Region Deployment

Untuk global access dengan low latency:

### Option 1: Cloudflare + Multiple Origins
- Deploy ke multiple regions (AWS US, AWS Asia, etc.)
- Use Cloudflare load balancer

### Option 2: AWS Global Accelerator
- Single endpoint, multiple regions
- Automatic routing ke closest region

---

## 📈 Scaling

### Vertical Scaling (More Resources)
- Upgrade EC2 instance type
- Increase RAM/CPU
- Use faster SSD storage

### Horizontal Scaling (More Instances)
```bash
# Behind load balancer
# AWS ELB + Auto Scaling Group
# Or Kubernetes deployment
```

### Database (Future)
Jika planning untuk persistent storage:
- AWS RDS (PostgreSQL/MySQL)
- MongoDB Atlas
- Redis for caching

---

## 🔍 Monitoring & Logging

### Application Logs

```python
import logging

logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logging.info('User audit workflow')
```

### System Monitoring

```bash
# Install monitoring tools
sudo apt install htop nethogs iotop

# PM2 monitoring
pm2 monit

# Check logs
pm2 logs ethical-ai-checker
```

### External Monitoring

Setup alerts dengan:
- **UptimeRobot** (free): https://uptimerobot.com
- **StatusCake**: https://www.statuscake.com
- **AWS CloudWatch** (paid)

---

## 💰 Cost Estimation

### Free Options:
- **Streamlit Cloud**: Free (1 GB RAM, public access)
- **Heroku**: Free dyno (sleeps after 30 min)
- **GitHub Pages**: Static hosting only (not for Streamlit)

### Paid Options:

**AWS EC2**:
- `t2.micro`: ~$8/month (free tier 1 year)
- `t2.small`: ~$17/month (recommended)
- With Nginx + SSL: +$0

**Heroku**:
- Hobby dyno: $7/month (no sleep)
- Standard: $25/month

**DigitalOcean**:
- Basic Droplet: $6/month
- With managed database: +$15/month

**Azure/GCP**: Similar pricing to AWS

---

## 🆘 Troubleshooting Deployment

### Issue: "Module not found" after deploy

**Solution**:
```bash
# Ensure requirements.txt is complete
pip freeze > requirements.txt

# Or manually add:
echo "streamlit==1.31.0" >> requirements.txt
```

### Issue: Port already in use

**Solution**:
```bash
# Find process
lsof -i :8501

# Kill process
kill -9 <PID>

# Or use different port
streamlit run app.py --server.port 8502
```

### Issue: Out of memory

**Solution**:
```bash
# Increase swap (Ubuntu)
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile

# Make permanent
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

---

## 📞 Support

Untuk deployment issues, hubungi:
- **Email**: aryhharyanto@proton.me
- **Response**: 1-2 hari kerja

Untuk enterprise deployment support (SLA, dedicated support):
- Contact for commercial licensing

---

## ✅ Deployment Checklist

Sebelum go live, pastikan:

- [ ] App tested thoroughly di local
- [ ] All dependencies in `requirements.txt`
- [ ] Secrets/API keys tidak hardcoded
- [ ] SSL/HTTPS enabled (production)
- [ ] Firewall configured
- [ ] Monitoring setup
- [ ] Backup strategy ready
- [ ] Error handling proper
- [ ] Performance optimized
- [ ] Mobile-friendly tested
- [ ] Documentation updated
- [ ] Team trained on deployment

---

**Happy Deploying! 🚀**

Last Updated: February 4, 2026
