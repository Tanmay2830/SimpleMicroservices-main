from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime
from pydantic import BaseModel, Field
from models.patient import PatientBase
from models.person import PersonBase  # doctor/nurse
from models.address import AddressBase

class AppointmentBase(BaseModel):
    id: UUID = Field(
        default_factory=uuid4,
        description="Appointment ID."
    )
    patient: PatientBase = Field(..., description="Patient for the appointment.")
    provider: PersonBase = Field(..., description="Doctor or nurse.")
    address: AddressBase = Field(..., description="Location for appointment.")
    appointment_time: datetime = Field(
        ...,
        description="Date and time for appointment.",
        json_schema_extra={"example": "2025-09-14T10:30:00Z"}
    )
    reason: Optional[str] = Field(
        None,
        description="Reason for appointment.",
        json_schema_extra={"example": "Routine checkup"}
    )

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentUpdate(BaseModel):
    appointment_time: Optional[datetime] = None
    reason: Optional[str] = None

class AppointmentRead(AppointmentBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
