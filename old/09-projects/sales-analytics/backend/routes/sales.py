import csv
import os
from datetime import date, datetime
from typing import List, Optional
from collections import defaultdict, OrderedDict

from fastapi import APIRouter, HTTPException, Query

from models.schemas import (
    SalesRecord,
    SalesSummary,
    RevenueTrend,
    CategoryBreakdown,
    DashboardData,
)

router = APIRouter(prefix="/sales", tags=["sales"])

DATA_PATH = os.getenv("SALES_DATA_PATH", "./data/sales_2024_2025.csv")


def _load_sales_data() -> List[dict]:
    if not os.path.exists(DATA_PATH):
        from data.generate import generate_sales_data
        data = generate_sales_data(output_path=DATA_PATH)
        return data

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


def _filter_records(records: List[dict], start_date: Optional[str] = None, end_date: Optional[str] = None,
                     category: Optional[str] = None, region: Optional[str] = None) -> List[dict]:
    filtered = records
    if start_date:
        filtered = [r for r in filtered if r["date"] >= start_date]
    if end_date:
        filtered = [r for r in filtered if r["date"] <= end_date]
    if category:
        filtered = [r for r in filtered if r["category"].lower() == category.lower()]
    if region:
        filtered = [r for r in filtered if r["region"].lower() == region.lower()]
    return filtered


@router.get("/records", response_model=List[SalesRecord])
async def get_sales_records(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=5000),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    category: Optional[str] = None,
    region: Optional[str] = None,
):
    records = _load_sales_data()
    records = _filter_records(records, start_date, end_date, category, region)
    return records[skip : skip + limit]


@router.get("/summary", response_model=SalesSummary)
async def get_sales_summary(start_date: Optional[str] = None, end_date: Optional[str] = None):
    records = _load_sales_data()
    records = _filter_records(records, start_date, end_date)

    if not records:
        raise HTTPException(status_code=404, detail="No sales data found for the given period")

    total_revenue = sum(r["total_sales"] for r in records)
    total_orders = len(records)
    total_quantity = sum(r["quantity"] for r in records)
    avg_order_value = round(total_revenue / total_orders, 2) if total_orders else 0

    product_revenue = defaultdict(float)
    category_revenue = defaultdict(float)
    for r in records:
        product_revenue[r["product"]] += r["total_sales"]
        category_revenue[r["category"]] += r["total_sales"]

    top_product = max(product_revenue, key=product_revenue.get) if product_revenue else None
    top_category = max(category_revenue, key=category_revenue.get) if category_revenue else None
    dates = sorted(set(r["date"] for r in records))

    return SalesSummary(
        total_revenue=round(total_revenue, 2),
        total_orders=total_orders,
        total_quantity=total_quantity,
        avg_order_value=avg_order_value,
        top_product=top_product,
        top_category=top_category,
        period_start=date.fromisoformat(dates[0]) if dates else date.today(),
        period_end=date.fromisoformat(dates[-1]) if dates else date.today(),
    )


@router.get("/revenue-trend", response_model=RevenueTrend)
async def get_revenue_trend(
    period: str = Query("monthly", regex="^(daily|weekly|monthly)$"),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
):
    records = _load_sales_data()
    records = _filter_records(records, start_date, end_date)

    if not records:
        raise HTTPException(status_code=404, detail="No data found")

    grouped = OrderedDict()
    for r in records:
        d = datetime.strptime(r["date"], "%Y-%m-%d")
        if period == "daily":
            key = r["date"]
        elif period == "weekly":
            iso = d.isocalendar()
            key = f"{iso[0]}-W{iso[1]:02d}"
        else:
            key = f"{d.year}-{d.month:02d}"
        grouped[key] = grouped.get(key, 0) + r["total_sales"]

    dates_list = list(grouped.keys())
    revenues = [round(v, 2) for v in grouped.values()]

    growth_rate = 0.0
    if len(revenues) >= 2:
        growth_rate = round(((revenues[-1] - revenues[0]) / revenues[0]) * 100, 2)

    return RevenueTrend(dates=dates_list, revenues=revenues, growth_rate=growth_rate)


@router.get("/categories", response_model=List[CategoryBreakdown])
async def get_category_breakdown(start_date: Optional[str] = None, end_date: Optional[str] = None):
    records = _load_sales_data()
    records = _filter_records(records, start_date, end_date)

    if not records:
        raise HTTPException(status_code=404, detail="No data found")

    cat_revenue = defaultdict(float)
    for r in records:
        cat_revenue[r["category"]] += r["total_sales"]

    total = sum(cat_revenue.values())
    breakdown = sorted(
        [
            CategoryBreakdown(
                category=cat,
                revenue=round(rev, 2),
                percentage=round((rev / total) * 100, 2) if total else 0,
            )
            for cat, rev in cat_revenue.items()
        ],
        key=lambda x: x.revenue,
        reverse=True,
    )
    return breakdown


@router.get("/top-products")
async def get_top_products(
    top_n: int = Query(10, ge=1, le=50),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
):
    records = _load_sales_data()
    records = _filter_records(records, start_date, end_date)

    product_stats = defaultdict(lambda: {"revenue": 0, "quantity": 0, "orders": 0})
    for r in records:
        p = r["product"]
        product_stats[p]["revenue"] += r["total_sales"]
        product_stats[p]["quantity"] += r["quantity"]
        product_stats[p]["orders"] += 1

    sorted_products = sorted(product_stats.items(), key=lambda x: x[1]["revenue"], reverse=True)[:top_n]

    return [
        {
            "product": product,
            "total_revenue": round(stats["revenue"], 2),
            "total_quantity": stats["quantity"],
            "total_orders": stats["orders"],
            "avg_order_value": round(stats["revenue"] / stats["orders"], 2) if stats["orders"] else 0,
        }
        for product, stats in sorted_products
    ]


@router.get("/regional")
async def get_regional_sales(start_date: Optional[str] = None, end_date: Optional[str] = None):
    records = _load_sales_data()
    records = _filter_records(records, start_date, end_date)

    regional = defaultdict(lambda: {"revenue": 0, "orders": 0, "products": set()})
    for r in records:
        reg = r["region"]
        regional[reg]["revenue"] += r["total_sales"]
        regional[reg]["orders"] += 1
        regional[reg]["products"].add(r["product"])

    return sorted(
        [
            {
                "region": reg,
                "total_revenue": round(stats["revenue"], 2),
                "total_orders": stats["orders"],
                "unique_products": len(stats["products"]),
            }
            for reg, stats in regional.items()
        ],
        key=lambda x: x["total_revenue"],
        reverse=True,
    )


@router.get("/dashboard", response_model=DashboardData)
async def get_dashboard():
    records = _load_sales_data()

    total_revenue = sum(r["total_sales"] for r in records)
    total_orders = len(records)
    total_quantity = sum(r["quantity"] for r in records)

    product_revenue = defaultdict(float)
    category_revenue = defaultdict(float)
    for r in records:
        product_revenue[r["product"]] += r["total_sales"]
        category_revenue[r["category"]] += r["total_sales"]

    top_product_name = max(product_revenue, key=product_revenue.get) if product_revenue else None
    top_category_name = max(category_revenue, key=category_revenue.get) if category_revenue else None

    dates_sorted = sorted(set(r["date"] for r in records))

    summary = SalesSummary(
        total_revenue=round(total_revenue, 2),
        total_orders=total_orders,
        total_quantity=total_quantity,
        avg_order_value=round(total_revenue / total_orders, 2) if total_orders else 0,
        top_product=top_product_name,
        top_category=top_category_name,
        period_start=date.fromisoformat(dates_sorted[0]) if dates_sorted else date.today(),
        period_end=date.fromisoformat(dates_sorted[-1]) if dates_sorted else date.today(),
    )

    grouped = OrderedDict()
    for r in records:
        d = datetime.strptime(r["date"], "%Y-%m-%d")
        key = f"{d.year}-{d.month:02d}"
        grouped[key] = grouped.get(key, 0) + r["total_sales"]

    revenues = [round(v, 2) for v in grouped.values()]
    growth = round(((revenues[-1] - revenues[0]) / revenues[0]) * 100, 2) if len(revenues) >= 2 else 0

    revenue_trend = RevenueTrend(dates=list(grouped.keys()), revenues=revenues, growth_rate=growth)

    cat_total = sum(category_revenue.values())
    category_breakdown = sorted(
        [
            CategoryBreakdown(category=cat, revenue=round(rev, 2), percentage=round((rev / cat_total) * 100, 2))
            for cat, rev in category_revenue.items()
        ],
        key=lambda x: x.revenue,
        reverse=True,
    )

    product_stats = defaultdict(lambda: {"revenue": 0, "quantity": 0, "orders": 0})
    for r in records:
        p = r["product"]
        product_stats[p]["revenue"] += r["total_sales"]
        product_stats[p]["quantity"] += r["quantity"]
        product_stats[p]["orders"] += 1

    top_products = sorted(product_stats.items(), key=lambda x: x[1]["revenue"], reverse=True)[:5]
    top_products_list = [
        {
            "product": prod,
            "total_revenue": round(st["revenue"], 2),
            "total_quantity": st["quantity"],
            "total_orders": st["orders"],
        }
        for prod, st in top_products
    ]

    regional = defaultdict(lambda: {"revenue": 0, "orders": 0})
    for r in records:
        regional[r["region"]]["revenue"] += r["total_sales"]
        regional[r["region"]]["orders"] += 1

    regional_list = sorted(
        [{"region": reg, "total_revenue": round(st["revenue"], 2), "total_orders": st["orders"]} for reg, st in regional.items()],
        key=lambda x: x["total_revenue"],
        reverse=True,
    )

    return DashboardData(
        summary=summary,
        revenue_trend=revenue_trend,
        category_breakdown=category_breakdown,
        top_products=top_products_list,
        regional_sales=regional_list,
    )
