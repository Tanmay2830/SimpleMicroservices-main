from typing import Optional, List
from uuid import UUID, uuid4
from datetime import date, datetime
from pydantic import BaseModel, Field, EmailStr
from models.address import AddressBase

class PatientBase(BaseModel):
    medical_id: str = Field(
        ...,
        description="Unique medical record number.",
        json_schema_extra={"example": "MRN123456"}
    )
    first_name: str = Field(
        ...,
        description="Given name.",
        json_schema_extra={"example": "John"}
    )
    last_name: str = Field(
        ...,
        description="Family name.",
        json_schema_extra={"example": "Doe"}
    )
    date_of_birth: date = Field(
        ...,
        description="Date of birth.",
        json_schema_extra={"example": "1990-05-12"}
    )
    email: Optional[EmailStr] = Field(
        None, description="Contact email.",
        json_schema_extra={"example": "john.doe@example.com"}
    )
    addresses: List[AddressBase] = Field(
        default_factory=list,
        description="Patient home address(es)."
    )
    insurance_number: Optional[str] = Field(
        None,
        description="Health insurance number.",
        json_schema_extra={"example": "INS-12838732"}
    )

class PatientCreate(PatientBase):
    pass

class PatientUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    email: Optional[EmailStr] = None
    addresses: Optional[List[AddressBase]] = None
    insurance_number: Optional[str] = None

class PatientRead(PatientBase):
    id: UUID = Field(default_factory=uuid4)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
