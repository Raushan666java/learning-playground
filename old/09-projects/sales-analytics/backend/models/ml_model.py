import os
import pickle
import warnings
from datetime import date, datetime, timedelta
from typing import List, Dict, Tuple, Optional

import numpy as np

from models.schemas import PredictionResponse, ForecastPoint, ProductRecommendation

warnings.filterwarnings("ignore")


class SalesPredictor:
    def __init__(self, model_path: Optional[str] = None):
        self.model = None
        self.feature_importance = None
        self.model_path = model_path or os.getenv("MODEL_PATH", "./models/sales_model.pkl")
        self._scaler = None

    def _prepare_features(self, sales_data: List[Dict]) -> np.ndarray:
        features = []
        for record in sales_data:
            d = datetime.strptime(record["date"], "%Y-%m-%d") if isinstance(record["date"], str) else record["date"]
            day_of_week = d.weekday()
            day_of_month = d.day
            month = d.month
            is_weekend = 1 if day_of_week >= 5 else 0
            is_holiday_season = 1 if month == 12 or (month == 11 and d.day >= 25) else 0

            features.append([
                day_of_week,
                day_of_month,
                month,
                is_weekend,
                is_holiday_season,
                record["quantity"],
                record["unit_price"],
            ])
        return np.array(features)

    def train(self, sales_data: List[Dict]) -> Tuple[float, float]:
        try:
            from sklearn.ensemble import RandomForestRegressor
            from sklearn.model_selection import train_test_split
            from sklearn.metrics import mean_absolute_error, r2_score
        except ImportError:
            raise ImportError("scikit-learn is required. Install with: pip install scikit-learn")

        X = self._prepare_features(sales_data)
        y = np.array([r["total_sales"] for r in sales_data])

        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        self.model = RandomForestRegressor(
            n_estimators=200,
            max_depth=20,
            min_samples_split=5,
            random_state=42,
            n_jobs=-1,
        )
        self.model.fit(X_train, y_train)

        y_pred = self.model.predict(X_test)
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)

        self.feature_importance = {
            "day_of_week": float(self.model.feature_importances_[0]),
            "day_of_month": float(self.model.feature_importances_[1]),
            "month": float(self.model.feature_importances_[2]),
            "is_weekend": float(self.model.feature_importances_[3]),
            "is_holiday_season": float(self.model.feature_importances_[4]),
            "quantity": float(self.model.feature_importances_[5]),
            "unit_price": float(self.model.feature_importances_[6]),
        }

        self._save_model()
        return mae, r2

    def predict(self, sales_data: List[Dict], days_ahead: int = 30) -> PredictionResponse:
        if self.model is None:
            self._load_model()
            if self.model is None:
                mae, r2 = self.train(sales_data)
            else:
                mae, r2 = self._evaluate(sales_data)
        else:
            mae, r2 = self._evaluate(sales_data)

        last_date = max(
            datetime.strptime(r["date"], "%Y-%m-%d") if isinstance(r["date"], str) else r["date"]
            for r in sales_data
        )

        predictions = []
        for i in range(1, days_ahead + 1):
            future_date = last_date + timedelta(days=i)
            avg_quantity = np.mean([r["quantity"] for r in sales_data[-100:]])
            avg_price = np.mean([r["unit_price"] for r in sales_data[-100:]])

            sample_record = {
                "date": future_date,
                "quantity": avg_quantity,
                "unit_price": avg_price,
            }
            features = self._prepare_features([sample_record])
            pred = self.model.predict(features)[0]

            noise = np.random.normal(0, pred * 0.05)
            pred += noise

            predictions.append(ForecastPoint(
                date=future_date.strftime("%Y-%m-%d"),
                predicted_value=round(float(pred), 2),
                lower_bound=round(float(pred * 0.85), 2),
                upper_bound=round(float(pred * 1.15), 2),
            ))

        return PredictionResponse(
            predictions=[p.model_dump() for p in predictions],
            model_used="RandomForestRegressor",
            mae=round(mae, 2),
            r2_score=round(r2, 4),
            feature_importance=self.feature_importance,
        )

    def recommend_products(self, sales_data: List[Dict], top_n: int = 5) -> List[ProductRecommendation]:
        if self.model is None:
            self._load_model()
            if self.model is None:
                self.train(sales_data)

        from collections import defaultdict

        product_sales = defaultdict(lambda: {"total": 0, "count": 0, "category": "", "quantities": []})
        for r in sales_data:
            p = r["product"]
            product_sales[p]["total"] += r["total_sales"]
            product_sales[p]["count"] += 1
            product_sales[p]["category"] = r["category"]
            product_sales[p]["quantities"].append(r["quantity"])

        recommendations = []
        for product, data in product_sales.items():
            avg_quantity = np.mean(data["quantities"])
            rec = ProductRecommendation(
                product=product,
                category=data["category"],
                predicted_demand=round(avg_quantity * 1.1, 2),
                recommended_stock=int(avg_quantity * 3),
                confidence=round(min(0.95, 0.5 + data["count"] / 1000), 2),
            )
            recommendations.append(rec)

        recommendations.sort(key=lambda x: x.predicted_demand, reverse=True)
        return recommendations[:top_n]

    def _evaluate(self, sales_data: List[Dict]) -> Tuple[float, float]:
        from sklearn.metrics import mean_absolute_error, r2_score

        X = self._prepare_features(sales_data)
        y = np.array([r["total_sales"] for r in sales_data])
        y_pred = self.model.predict(X)

        mae = mean_absolute_error(y, y_pred)
        r2 = r2_score(y, y_pred)
        return mae, r2

    def _save_model(self):
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        with open(self.model_path, "wb") as f:
            pickle.dump({"model": self.model, "feature_importance": self.feature_importance}, f)

    def _load_model(self):
        if os.path.exists(self.model_path):
            with open(self.model_path, "rb") as f:
                data = pickle.load(f)
                self.model = data["model"]
                self.feature_importance = data.get("feature_importance")
