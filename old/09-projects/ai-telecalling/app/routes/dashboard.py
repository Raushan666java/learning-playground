"""Dashboard routes — operator dashboard stats for the React frontend."""

from fastapi import APIRouter
from app.services import database

router = APIRouter()


@router.get("/api/dashboard")
async def dashboard_stats():
    stats = await database.get_dashboard_stats()
    return {"stats": stats}


@router.get("/api/analytics/costs")
async def cost_analytics():
    return await database.get_cost_analytics()


@router.get("/api/analytics/agents")
async def agent_analytics():
    return await database.get_agent_performance()


@router.get("/api/analytics/daily")
async def daily_costs():
    return await database.get_daily_costs()
