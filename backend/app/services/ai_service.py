
from google import genai

from app.core.config import settings
from app.schemas.ai import EnquiryAnalysis

client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)


def analyze_enquiry(message: str) -> EnquiryAnalysis:

    prompt = f"""
    Analyze this business enquiry:

    {message}

    Return the following fields:
    - intent
    - category
    - priority (HIGH, MEDIUM, LOW)
    - summary
    - recommended_action

    Assign priority based on purchase intent and urgency.
    Do not invent customer information.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": EnquiryAnalysis
        }
    )

    return EnquiryAnalysis.model_validate_json(response.text)
