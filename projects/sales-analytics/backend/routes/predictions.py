import os
import csv
from typing import List, Optional

from fastapi import APIRouter, HTTPException, Query

from models.schemas import PredictionRequest, PredictionResponse, ProductRecommendation
from models.ml_model import SalesPredictor

router = APIRouter(prefix="/predictions", tags=["predictions"])

DATA_PATH = os.getenv("SALES_DATA_PATH", "./data/sales_2024_2025.csv")
predictor = SalesPredictor()


def _load_sales_data():
    if not os.path.exists(DATA_PATH):
        from data.generate import generate_sales_data
        return generate_sales_data(output_path=DATA_PATH)

    records = []
    with open(DATA_PATH, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["id"] = int(row["id"])
            row["quantity"] = int(row["quantity"])
            row["unit_price"] = float(row["unit_price"])
            row["total_sales"] = float(row["total_sales"])
            records.append(row)
    return records


@router.post("/forecast", response_model=PredictionResponse)
async def forecast_sales(request: PredictionRequest):
    try:
        sales_data = _load_sales_data()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load sales data: {str(e)}")

    if not sales_data:
        raise HTTPException(status_code=404, detail="No sales data available")

    try:
        result = predictor.predict(sales_data, days_ahead=request.days_ahead)
    except ImportError as e:
        raise HTTPException(status_code=500, detail=f"Missing dependency: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

    return result


@router.post("/train")
async def train_model():
    try:
        sales_data = _load_sales_data()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load sales data: {str(e)}")

    if not sales_data:
        raise HTTPException(status_code=404, detail="No sales data available")

    try:
        mae, r2 = predictor.train(sales_data)
    except ImportError as e:
        raise HTTPException(status_code=500, detail=f"Missing dependency: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Training failed: {str(e)}")

    return {
        "message": "Model trained successfully",
        "mae": round(mae, 2),
        "r2_score": round(r2, 4),
        "feature_importance": predictor.feature_importance,
    }


@router.get("/recommendations", response_model=List[ProductRecommendation])
async def get_product_recommendations(
    top_n: int = Query(5, ge=1, le=20),
):
    try:
        sales_data = _load_sales_data()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load sales data: {str(e)}")

    if not sales_data:
        raise HTTPException(status_code=404, detail="No sales data available")

    try:
        recommendations = predictor.recommend_products(sales_data, top_n=top_n)
    except ImportError as e:
        raise HTTPException(status_code=500, detail=f"Missing dependency: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recommendation failed: {str(e)}")

    return recommendations
