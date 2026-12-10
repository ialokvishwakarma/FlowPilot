from sqlalchemy.orm import Session

from app.models.lead import Lead
from app.schemas.lead import LeadCreate
from app.services.ai_service import analyze_enquiry


def create_lead_tool(data: dict, db: Session):

    lead_data = LeadCreate.model_validate(data)

    # Analyze the enquiry using Gemini
    analysis = analyze_enquiry(lead_data.message)

    lead = Lead(
        **lead_data.model_dump(),
        priority=analysis.priority,
        intent=analysis.intent,
        category=analysis.category,
        summary=analysis.summary,
        recommended_action=analysis.recommended_action
    )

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
        "priority": lead.priority,
        "intent": lead.intent,
        "category": lead.category,
        "summary": lead.summary,
        "recommended_action": lead.recommended_action
    }