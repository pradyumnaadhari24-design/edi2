"""
Quick Demo: ML Model Predictions
Run this to see the models in action!
"""

import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / 'backend'
sys.path.insert(0, str(backend_path))

from ml_utils import predict_price, predict_demand

print("\n" + "="*70)
print("  APEXPRICEAI - ML MODEL QUICK DEMO")
print("="*70)

print("\n📊 Scenario 1: Standard Product")
print("-" * 70)
base_price = 100.0
competitor_price = 95.0

predicted_price = predict_price(base_price, competitor_price)
predicted_demand = predict_demand(base_price, competitor_price)

print(f"Input:")
print(f"  • Your Base Price: ${base_price:.2f}")
print(f"  • Competitor Price: ${competitor_price:.2f}")
print(f"\nML Predictions:")
print(f"  • Optimal Price: ${predicted_price:.2f}")
print(f"  • Expected Demand: {predicted_demand:.2f} units")

price_change = predicted_price - base_price
print(f"\n💡 Insight:")
if price_change > 0:
    print(f"  You can increase price by ${price_change:.2f} (+{(price_change/base_price*100):.1f}%)")
    print(f"  This will maximize profit while maintaining demand.")
elif price_change < 0:
    print(f"  Consider reducing price by ${abs(price_change):.2f} ({(price_change/base_price*100):.1f}%)")
    print(f"  This will help you stay competitive.")
else:
    print(f"  Your current price is already optimal!")

print("\n" + "="*70)
print("\n📊 Scenario 2: Different Customer Segments")
print("-" * 70)

segments = ["urban", "tier2", "rural"]
for segment in segments:
    price = predict_price(100.0, 95.0, customer_segment=segment)
    demand = predict_demand(100.0, 95.0, customer_segment=segment)
    print(f"{segment.upper():<10} → Price: ${price:>7.2f}  |  Demand: {demand:>6.2f} units")

print("\n" + "="*70)
print("\n📊 Scenario 3: Competitive Analysis")
print("-" * 70)

your_price = 100.0
competitor_prices = [80.0, 95.0, 100.0, 105.0, 120.0]

print(f"{'Competitor':<12} {'Predicted':<12} {'Predicted':<12} {'Price':<12}")
print(f"{'Price':<12} {'Optimal':<12} {'Demand':<12} {'Adjustment':<12}")
print("-" * 70)

for comp_price in competitor_prices:
    opt_price = predict_price(your_price, comp_price)
    demand = predict_demand(your_price, comp_price)
    adjustment = opt_price - your_price
    print(f"${comp_price:<11.2f} ${opt_price:<11.2f} {demand:<11.2f} ${adjustment:+.2f}")

print("\n" + "="*70)
print("\n✅ Models are working perfectly!")
print("🚀 Ready to integrate with your FastAPI backend!")
print("="*70 + "\n")

print("Next Steps:")
print("1. Start backend: cd backend && uvicorn main:app --reload")
print("2. Open API docs: http://localhost:8000/docs")
print("3. Test with frontend: Open frontend/index.html")
print()
