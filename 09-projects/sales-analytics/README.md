# Sales Analytics Dashboard

Sales data analysis, revenue forecasting, and product recommendations with ML-powered insights and interactive visualizations.

## Architecture

```mermaid
flowchart TD
    Frontend[Frontend - Chart.js]
    API[FastAPI Backend]
    SalesData[(Sales Data CSV)]
    ML[ML Model - Random Forest]
    Chroma[(ChromaDB)]

    Frontend -->|HTTP / REST| API
    API -->|Query| SalesData
    API -->|Train / Predict| ML
    API -->|Forecast| Frontend
    ML -->|Feature Importance| API
    Frontend -->|Charts| User[User]
```

## Setup

```bash
# Generate synthetic data & start backend
cd backend
pip install -r requirements.txt
python data/generate.py
uvicorn main:app --reload --port 8000
```

Or with Docker:

```bash
docker compose up --build
```

Open http://localhost:8000 to see the dashboard.

## API Endpoints

### Sales Data

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/v1/sales/records` | Sales records (paginated, filterable) |
| GET | `/api/v1/sales/summary` | Aggregated sales summary |
| GET | `/api/v1/sales/revenue-trend` | Revenue over time (daily/weekly/monthly) |
| GET | `/api/v1/sales/categories` | Revenue breakdown by category |
| GET | `/api/v1/sales/top-products` | Top products by revenue |
| GET | `/api/v1/sales/regional` | Regional sales distribution |
| GET | `/api/v1/sales/dashboard` | All dashboard data in one call |

### Predictions

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/v1/predictions/forecast` | Revenue forecast for N days |
| POST | `/api/v1/predictions/train` | Train/retrain the ML model |
| GET | `/api/v1/predictions/recommendations` | Product demand recommendations |

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `SALES_DATA_PATH` | `./data/sales_2024_2025.csv` | Path to sales CSV |
| `MODEL_PATH` | `./models/sales_model.pkl` | Path to saved model |
| `CORS_ORIGINS` | `*` | CORS allowed origins |

## Features

- **KPIs**: Total revenue, orders, avg order value, growth rate
- **Revenue Trend**: Daily/weekly/monthly with growth rate
- **Category Breakdown**: Doughnut chart with percentages
- **Regional Sales**: Bar chart comparing regions
- **Top Products**: Horizontal bar chart
- **Forecast**: ML-based revenue prediction with confidence bounds
- **Recommendations**: Product demand and stock recommendations
