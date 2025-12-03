# 🚀 Gemini API Quick Start

## ⚡ Quick Setup (3 Steps)

### 1. Get API Key
Visit: https://makersuite.google.com/app/apikey

### 2. Add to .env file
```bash
# Open: backend/.env
GEMINI_API_KEY=AIzaSyC_your_actual_api_key_here
```

### 3. Install & Restart
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

## 🎯 Test Endpoints

### Check Status
```
GET http://127.0.0.1:8000/supplier/gemini/status
```

### Get Pricing Insights
```
GET http://127.0.0.1:8000/supplier/products/{product_id}/insights
```

### Get Market Analysis
```
GET http://127.0.0.1:8000/supplier/products/{product_id}/market-analysis
```

## 📁 Files Created

- `backend/.env` - Your API key (keep secret!)
- `backend/.env.example` - Template file
- `backend/config.py` - Configuration loader
- `backend/gemini_utils.py` - AI functions
- `.gitignore` - Protects your secrets

## ✅ Verify Setup

1. Check status endpoint returns: `"gemini_configured": true`
2. Test insights on an existing product
3. View detailed docs at: http://127.0.0.1:8000/docs

---

📖 **Full Guide**: See GEMINI_SETUP.md for detailed instructions
