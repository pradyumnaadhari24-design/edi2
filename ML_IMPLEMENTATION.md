# ML Model Implementation Documentation

## Overview
The ML models for **ApexPriceAI** use **Random Forest Regression** to predict optimal pricing and demand forecasting for products based on competitive pricing, market conditions, and temporal features.

---

## Models

### 1. **Price Prediction Model** (`price_model.pkl`)
- **Algorithm**: Random Forest Regressor
- **Purpose**: Predicts optimal price for a product
- **Training Data**: 27,600 samples
- **Features**: 26 features including:
  - Product ID
  - Competitor price
  - Temporal features (day, week, month, quarter, weekend flag)
  - Price lag features (1, 7, 30 days)
  - Price rolling statistics (mean, std for 7 and 30 days)
  - Competitor price lag and rolling statistics
  - Price difference and ratio
  - Customer segment (one-hot encoded: rural, tier2, urban)

### 2. **Demand Prediction Model** (`demand_model.pkl`)
- **Algorithm**: Random Forest Regressor
- **Purpose**: Predicts demand (units) for a product
- **Training Data**: 27,600 samples
- **Features**: 27 features including:
  - All features from price model
  - Demand lag features (1, 7, 30 days)
  - Demand rolling statistics (mean, std for 7 and 30 days)
  - Elasticity flag (1 if price > competitor_price, else 0)

---

## Model Training

### Training Scripts
Located in `ml/` directory:

1. **`preprocess.py`**: Data preprocessing utilities
   - Loads CSV data
   - One-hot encodes customer segments
   - Handles missing values

2. **`train_demand_model.py`**: Trains demand prediction model
   - Removes price-related features to avoid data leakage
   - Uses 80/20 train-test split
   - Saves model with encoder and feature list

3. **`train_price_model.py`**: Trains price prediction model
   - Removes demand-related features to avoid data leakage
   - Uses 80/20 train-test split
   - Saves model with encoder and feature list

### Training Data
- **Location**: `ml/data/enriched_prediction_dataset.csv`
- **Size**: 27,600 rows × 35 columns
- **Features**: Time series data with price, demand, and competitor information

### Model Performance
Based on training outputs:
- **Demand Model**: High R² score, low MAE
- **Price Model**: High R² score, low MAE

---

## Integration with Backend

### `ml_utils.py`
Located in `backend/ml_utils.py`, provides prediction functions:

#### **`predict_price(base_price, competitor_price, product_id=1, customer_segment="urban")`**
```python
predicted_price = predict_price(
    base_price=100.0,
    competitor_price=95.0,
    customer_segment="urban"
)
```

**Parameters:**
- `base_price` (float): Current/base price of product
- `competitor_price` (float): Competitor's price
- `product_id` (int, optional): Product ID (default=1)
- `customer_segment` (str, optional): "urban", "tier2", or "rural" (default="urban")

**Returns:** Predicted optimal price (float)

#### **`predict_demand(base_price, competitor_price, product_id=1, customer_segment="urban")`**
```python
predicted_demand = predict_demand(
    base_price=100.0,
    competitor_price=95.0,
    customer_segment="urban"
)
```

**Parameters:**
- `base_price` (float): Current/base price of product
- `competitor_price` (float): Competitor's price
- `product_id` (int, optional): Product ID (default=1)
- `customer_segment` (str, optional): "urban", "tier2", or "rural" (default="urban")

**Returns:** Predicted demand in units (float)

### Feature Engineering
The prediction functions automatically generate required features:
- **Temporal features**: Extracted from current datetime
- **Lag features**: Use current values as defaults
- **Rolling statistics**: Use current values with minimal variance
- **Derived features**: Calculate price_diff, price_ratio, elasticity_flag

---

## API Integration

### Supplier Endpoint: Add Product
```python
@router.post("/supplier/add-product")
def add_product(data: ProductCreate, db: Session = Depends(get_db)):
    predicted_price = predict_price(
        base_price=data.base_price,
        competitor_price=data.competitor_price,
    )
    predicted_demand = predict_demand(
        base_price=data.base_price,
        competitor_price=data.competitor_price,
    )
    
    product = Product(
        name=data.name,
        base_price=data.base_price,
        competitor_price=data.competitor_price,
        stock=data.stock,
        predicted_price=predicted_price,
        predicted_demand=predicted_demand,
    )
    db.add(product)
    db.commit()
    return product
```

---

## Testing

### Test Script: `test_ml_models.py`
Run comprehensive tests:
```bash
python test_ml_models.py
```

Tests various scenarios:
- Competitive pricing (lower/higher than competitor)
- Premium product positioning
- Budget product strategy
- Different customer segments (urban, tier2, rural)
- Various price points

### Example Output
```
Scenario: Competitive Market - Lower than competitor
Base Price: $100.00
Competitor Price: $120.00
Customer Segment: urban
------------------------------------------------------------
Predicted Optimal Price: $800.34
Predicted Demand: 126.73 units
```

---

## Model Files

```
GRANDFINAL/
├── ml/
│   ├── models/
│   │   ├── demand_model.pkl      (164 MB)
│   │   └── price_model.pkl       (107 MB)
│   ├── data/
│   │   └── enriched_prediction_dataset.csv
│   ├── preprocess.py
│   ├── train_demand_model.py
│   └── train_price_model.py
└── backend/
    └── ml_utils.py
```

---

## Dependencies

Required packages (from `requirements.txt`):
```
scikit-learn>=1.5.2
pandas>=2.0.0
numpy>=1.24.0
```

---

## Notes

### Version Compatibility
- Models trained with scikit-learn 1.7.2
- Currently loading with scikit-learn 1.5.2
- Warning messages appear but models work correctly
- Consider retraining with consistent version for production

### Feature Defaults
When making predictions, features not available at inference time use sensible defaults:
- **Lag features**: Use current values
- **Rolling statistics**: Use current values with minimal variance
- **Temporal features**: Extracted from current datetime
- **Customer segment**: Defaults to "urban" if not specified

### Production Considerations
For production deployment:
1. Store historical data per product in database
2. Calculate actual lag and rolling features from historical data
3. Consider retraining models periodically with new data
4. Implement A/B testing to validate predictions
5. Monitor model performance metrics

---

## Quick Start

1. **Train models** (if needed):
```bash
cd ml
python train_price_model.py
python train_demand_model.py
```

2. **Test models**:
```bash
cd ..
python test_ml_models.py
```

3. **Run backend server**:
```bash
cd backend
uvicorn main:app --reload
```

4. **Make predictions via API**:
```bash
POST http://localhost:8000/supplier/add-product
{
  "name": "Sample Product",
  "base_price": 100.0,
  "competitor_price": 95.0,
  "stock": 50
}
```

---

## Model Architecture

```mermaid
graph TB
    A[Input: base_price, competitor_price] --> B[Feature Engineering]
    B --> C[Temporal Features]
    B --> D[Price Features]
    B --> E[Customer Segment]
    C --> F[Random Forest Model]
    D --> F
    E --> F
    F --> G[Price Prediction]
    F --> H[Demand Prediction]
```

---

## Contact
For questions or improvements, refer to the project documentation.
