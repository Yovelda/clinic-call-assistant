from pydantic import BaseModel
from typing import Optional, Literal


class AnalysisResult(BaseModel):
    intent: Literal[
        "appointment_booking",
        "prescription_refill",
        "billing_question",
        "urgent_medical_issue",
        "other",
    ]
    name: Optional[str] = None
    dob: Optional[str] = None
    phone: Optional[str] = None
    summary: Optional[str] = None
    urgency: Literal["low", "medium", "high"]