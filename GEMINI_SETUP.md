# 🤖 Gemini API Setup Guide

This guide will help you integrate Google's Gemini AI into your ApexPriceAI application for advanced pricing insights and market analysis.

## 📋 Prerequisites

- A Google account
- Active internet connection

## 🔑 Step 1: Get Your Gemini API Key

1. **Visit Google AI Studio**
   - Go to: https://makersuite.google.com/app/apikey
   - Or visit: https://aistudio.google.com/

2. **Sign in with your Google account**

3. **Create API Key**
   - Click on "Get API Key" or "Create API Key"
   - Select "Create API key in new project" (or use existing project)
   - Copy the generated API key

   ⚠️ **Important**: Keep your API key secure and never share it publicly!

## ⚙️ Step 2: Configure the Application

1. **Open the `.env` file** in the `backend` folder:
   ```
   GRANDFINAL/backend/.env
   ```

2. **Replace the placeholder with your actual API key**:
   ```env
   # Gemini API Configuration
   GEMINI_API_KEY=AIzaSyC_your_actual_api_key_here
   
   # Database Configuration (if needed)
   # DATABASE_URL=mysql://user:password@localhost/dbname
   
   # Application Settings
   # DEBUG=True
   ```

3. **Save the file**

## 📦 Step 3: Install Required Packages

Open terminal in the `backend` folder and run:

```bash
cd backend
pip install -r requirements.txt
```

This will install:
- `google-generativeai` - Gemini API SDK
- `python-dotenv` - Environment variable loader
- All other existing dependencies

## 🚀 Step 4: Restart the Server

1. **Stop the backend server** if it's running (Ctrl+C in terminal)

2. **Restart the server**:
   ```bash
   uvicorn main:app --reload --host 127.0.0.1 --port 8000
   ```

3. **Verify Gemini is configured**:
   - Open: http://127.0.0.1:8000/supplier/gemini/status
   - You should see: `{"gemini_configured": true, "message": "Gemini API is ready"}`

## 🎯 Step 5: Test the Features

### Check Gemini Status
```bash
GET http://127.0.0.1:8000/supplier/gemini/status
```

### Get Pricing Insights for a Product
```bash
GET http://127.0.0.1:8000/supplier/products/1/insights
```

Response example:
```json
{
  "product_id": 1,
  "product_name": "Premium Widget",
  "insights": "Your predicted price of $125.50 is competitively positioned 5% above the competitor price...",
  "data": {
    "base_price": 120.00,
    "predicted_price": 125.50,
    "predicted_demand": 150.0,
    "competitor_price": 119.00
  }
}
```

### Get Market Analysis for a Product
```bash
GET http://127.0.0.1:8000/supplier/products/1/market-analysis
```

Response example:
```json
{
  "product_id": 1,
  "product_name": "Premium Widget",
  "market_analysis": "The General category shows strong growth trends...",
  "data": {
    "current_price": 120.00,
    "stock": 100,
    "predicted_demand": 150.0
  }
}
```

## 🌟 Available AI Features

### 1. Pricing Insights (`/supplier/products/{id}/insights`)
- Competitive price analysis
- Pricing strategy recommendations
- Market positioning suggestions

### 2. Market Analysis (`/supplier/products/{id}/market-analysis`)
- Market trends for product category
- Price positioning recommendations
- Key factors to consider

### 3. Status Check (`/supplier/gemini/status`)
- Verify Gemini API configuration
- Check if API is ready to use

## 📝 Using in Frontend

You can add buttons in your supplier dashboard to get AI insights:

```javascript
// Example: Get pricing insights
async function getPricingInsights(productId) {
    try {
        const response = await fetch(`http://127.0.0.1:8000/supplier/products/${productId}/insights`);
        const data = await response.json();
        
        if (response.ok) {
            console.log('AI Insights:', data.insights);
            // Display insights in UI
        } else {
            console.error('Error:', data.detail);
        }
    } catch (error) {
        console.error('Request failed:', error);
    }
}

// Example: Get market analysis
async function getMarketAnalysis(productId) {
    try {
        const response = await fetch(`http://127.0.0.1:8000/supplier/products/${productId}/market-analysis`);
        const data = await response.json();
        
        if (response.ok) {
            console.log('Market Analysis:', data.market_analysis);
            // Display analysis in UI
        } else {
            console.error('Error:', data.detail);
        }
    } catch (error) {
        console.error('Request failed:', error);
    }
}
```

## 🔧 Troubleshooting

### Issue: "Gemini API not configured" error
**Solution**: 
- Make sure you've added your API key to `backend/.env`
- Verify the API key doesn't have extra spaces or quotes
- Restart the backend server

### Issue: "Failed to generate insights" error
**Solution**:
- Check your internet connection
- Verify your API key is valid and active
- Check if you've exceeded API rate limits
- Visit https://makersuite.google.com/app/apikey to verify key status

### Issue: Import errors after installation
**Solution**:
- Make sure you're in the correct directory: `GRANDFINAL/backend`
- Run: `pip install -r requirements.txt` again
- If using virtual environment, make sure it's activated

### Issue: Module not found errors
**Solution**:
```bash
# Install packages individually if needed
pip install google-generativeai
pip install python-dotenv
```

## 📊 API Rate Limits

Google's Gemini API has rate limits:
- **Free tier**: 60 requests per minute
- Monitor your usage at: https://aistudio.google.com/

## 🔒 Security Best Practices

1. **Never commit `.env` file to Git**
   - The `.env` file is already in `.gitignore`
   - Only commit `.env.example` as a template

2. **Keep API keys secure**
   - Don't share your API key
   - Don't expose it in client-side code
   - Use environment variables only

3. **Rotate keys regularly**
   - Generate new keys periodically
   - Revoke old keys from Google AI Studio

## 🎉 You're All Set!

Your application now has AI-powered pricing insights and market analysis capabilities using Google's Gemini API.

### Next Steps:
1. Test the new endpoints in your API documentation: http://127.0.0.1:8000/docs
2. Add AI insights buttons to your supplier dashboard UI
3. Explore more Gemini capabilities in the `backend/gemini_utils.py` file

---

**Need Help?**
- Gemini API Documentation: https://ai.google.dev/docs
- API Studio: https://aistudio.google.com/
