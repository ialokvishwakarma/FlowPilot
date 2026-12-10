from sqlalchemy.orm import Session

from app.models.lead import Lead
from app.schemas.lead import LeadCreate


def create_lead_tool(data: dict, db: Session):
    lead_data = LeadCreate.model_validate(data)

    lead = Lead(**lead_data.model_dump())

    db.add(lead)
    db.commit()
    db.refresh(lead)

    return {
        "success": True,
        "id": lead.id,
        "name": lead.name,
        "email": lead.email,
        "company": lead.company,
        "status": lead.status,
        "priority": lead.priority
    }