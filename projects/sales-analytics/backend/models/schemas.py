from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import date, datetime
from enum import Enum


class ProductCategory(str, Enum):
    electronics = "Electronics"
    clothing = "Clothing"
    home = "Home & Garden"
    books = "Books"
    sports = "Sports"
    food = "Food & Beverages"


class SalesRecord(BaseModel):
    id: int
    date: date
    product: str
    category: ProductCategory
    quantity: int
    unit_price: float
    total_sales: float
    region: str
    customer_segment: str


class SalesSummary(BaseModel):
    total_revenue: float
    total_orders: int
    total_quantity: int
    avg_order_value: float
    top_product: Optional[str]
    top_category: Optional[str]
    period_start: date
    period_end: date


class RevenueTrend(BaseModel):
    dates: List[str]
    revenues: List[float]
    growth_rate: float


class CategoryBreakdown(BaseModel):
    category: str
    revenue: float
    percentage: float


class PredictionRequest(BaseModel):
    days_ahead: int = Field(default=30, ge=1, le=365)
    include_seasonality: bool = True


class PredictionResponse(BaseModel):
    predictions: List[Dict[str, object]]
    model_used: str
    mae: float
    r2_score: float
    feature_importance: Optional[Dict[str, float]] = None


class ProductRecommendation(BaseModel):
    product: str
    category: str
    predicted_demand: float
    recommended_stock: int
    confidence: float


class ForecastPoint(BaseModel):
    date: str
    predicted_value: float
    lower_bound: Optional[float] = None
    upper_bound: Optional[float] = None


class SalesFilter(BaseModel):
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    category: Optional[ProductCategory] = None
    region: Optional[str] = None
    min_revenue: Optional[float] = None


class DashboardData(BaseModel):
    summary: SalesSummary
    revenue_trend: RevenueTrend
    category_breakdown: List[CategoryBreakdown]
    top_products: List[Dict[str, object]]
    regional_sales: List[Dict[str, object]]
