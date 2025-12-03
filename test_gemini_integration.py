"""
Test script to verify Gemini API integration

Run this script to check if:
1. Environment variables are loaded correctly
2. Gemini API is configured
3. All utility functions are accessible
"""

import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

print("=" * 60)
print("🧪 GEMINI API INTEGRATION TEST")
print("=" * 60)

# Test 1: Config loading
print("\n1️⃣  Testing configuration loading...")
try:
    from backend.config import settings
    print("   ✅ Config module loaded successfully")
    
    if settings.GEMINI_API_KEY:
        if settings.GEMINI_API_KEY == "your_gemini_api_key_here":
            print("   ⚠️  API key is set to default placeholder")
            print("   📝 Action needed: Add your real API key to backend/.env")
        else:
            masked_key = settings.GEMINI_API_KEY[:10] + "..." + settings.GEMINI_API_KEY[-4:]
            print(f"   ✅ API key found: {masked_key}")
    else:
        print("   ❌ API key not found in .env file")
        print("   📝 Action needed: Add GEMINI_API_KEY to backend/.env")
        
except Exception as e:
    print(f"   ❌ Error loading config: {e}")
    sys.exit(1)

# Test 2: Gemini utils loading
print("\n2️⃣  Testing Gemini utilities...")
try:
    from backend.gemini_utils import (
        generate_pricing_insights,
        generate_market_analysis,
        is_gemini_configured
    )
    print("   ✅ Gemini utilities loaded successfully")
    
    configured = is_gemini_configured()
    if configured:
        print("   ✅ Gemini API is configured and ready")
    else:
        print("   ⚠️  Gemini API not configured")
        print("   📝 Set GEMINI_API_KEY in backend/.env to enable AI features")
        
except Exception as e:
    print(f"   ❌ Error loading Gemini utilities: {e}")
    sys.exit(1)

# Test 3: ML utils still work
print("\n3️⃣  Testing ML utilities (existing functionality)...")
try:
    from backend.ml_utils import predict_price, predict_demand
    print("   ✅ ML utilities loaded successfully")
    
    # Test prediction
    test_price = predict_price(base_price=100.0, competitor_price=95.0)
    test_demand = predict_demand(base_price=100.0, competitor_price=95.0)
    print(f"   ✅ Test prediction - Price: ${test_price:.2f}, Demand: {test_demand:.0f}")
    
except Exception as e:
    print(f"   ❌ Error with ML utilities: {e}")

# Test 4: Dependencies installed
print("\n4️⃣  Checking required packages...")
required_packages = [
    ('google.generativeai', 'google-generativeai'),
    ('dotenv', 'python-dotenv'),
]

all_installed = True
for module_name, package_name in required_packages:
    try:
        __import__(module_name)
        print(f"   ✅ {package_name} is installed")
    except ImportError:
        print(f"   ❌ {package_name} not installed")
        print(f"      Run: pip install {package_name}")
        all_installed = False

# Summary
print("\n" + "=" * 60)
print("📊 SUMMARY")
print("=" * 60)

if is_gemini_configured() and all_installed:
    print("✅ All systems ready! Gemini API integration is complete.")
    print("\n🚀 Next steps:")
    print("   1. Start the backend: uvicorn main:app --reload")
    print("   2. Test endpoint: http://127.0.0.1:8000/supplier/gemini/status")
    print("   3. View API docs: http://127.0.0.1:8000/docs")
elif all_installed:
    print("⚠️  Dependencies installed but API key needs configuration")
    print("\n📝 Action needed:")
    print("   1. Get API key from: https://makersuite.google.com/app/apikey")
    print("   2. Add to backend/.env: GEMINI_API_KEY=your_key_here")
    print("   3. Restart backend server")
else:
    print("⚠️  Some dependencies missing")
    print("\n📝 Action needed:")
    print("   Run: pip install -r backend/requirements.txt")

print("=" * 60)
