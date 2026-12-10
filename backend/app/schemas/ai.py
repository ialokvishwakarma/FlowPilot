
from pydantic import BaseModel, Field
from typing import Literal


class EnquiryAnalysis(BaseModel):
    intent: str
    category: str

    priority: Literal["HIGH", "MEDIUM", "LOW"]

    summary: str
    recommended_action: str
