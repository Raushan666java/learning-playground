"""Lead routes — manage leads, CSV import, DND."""

import csv
import io
from fastapi import APIRouter, HTTPException, UploadFile, File
from app.models.schemas import CreateLeadRequest, UpdateLeadRequest
from app.services import database

router = APIRouter()


@router.get("/api/leads")
async def list_leads(status: str = None, limit: int = 100, offset: int = 0):
    leads = await database.get_leads(status=status, limit=limit, offset=offset)
    return {"leads": leads, "count": len(leads)}


@router.post("/api/leads")
async def create_lead(req: CreateLeadRequest):
    lid = await database.insert_lead(
        req.name, req.phone_number, req.email, req.company_name,
        req.source, req.language, req.notes,
    )
    return {"id": lid, "status": "created"}


@router.put("/api/leads/{phone_number}")
async def update_lead(phone_number: str, req: UpdateLeadRequest):
    lead = await database.get_lead(phone_number)
    if not lead:
        raise HTTPException(404, "Lead not found")
    updates = {}
    if req.status is not None:
        updates["status"] = req.status
    if req.notes is not None:
        updates["notes"] = req.notes
    if req.follow_up_date is not None:
        updates["follow_up_date"] = req.follow_up_date
    if req.dnd is not None:
        updates["dnd"] = req.dnd
    if req.dnd_reason is not None:
        updates["dnd_reason"] = req.dnd_reason
    if req.lead_score is not None:
        updates["lead_score"] = req.lead_score
    if updates:
        await database.update_lead(phone_number, **updates)
    return {"status": "updated"}


@router.post("/api/leads/import")
async def import_leads_csv(file: UploadFile = File(...)):
    content = await file.read()
    text = content.decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(text))

    leads_data = []
    for row in reader:
        leads_data.append({
            "name": row.get("name", row.get("Name", "")),
            "phone": row.get("phone", row.get("Phone", row.get("phone_number", ""))),
            "email": row.get("email", row.get("Email", "")),
            "company": row.get("company", row.get("Company", row.get("company_name", ""))),
            "source": "csv",
            "language": row.get("language", row.get("Language", "en")),
        })

    inserted = await database.import_leads_bulk(leads_data)
    return {"status": "ok", "total_rows": len(leads_data), "inserted": inserted}
