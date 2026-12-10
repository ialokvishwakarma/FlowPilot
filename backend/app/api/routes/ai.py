
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.ai_service import analyze_enquiry
from app.schemas.ai import EnquiryAnalysis

router = APIRouter(prefix="/ai", tags=["AI"])


class EnquiryRequest(BaseModel):
    message: str = Field(min_length=5, max_length=5000)


@router.post("/analyze", response_model=EnquiryAnalysis)
def analyze(request: EnquiryRequest):

    try:
        return analyze_enquiry(request.message)

    except Exception as e:
        print("GEMINI ERROR:", repr(e))

        raise HTTPException(
            status_code=502,
            detail="AI analysis failed"
        )
