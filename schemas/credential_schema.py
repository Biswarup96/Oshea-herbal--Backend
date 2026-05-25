# schemas/credential_schema.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CredentialResponse(BaseModel):
    id: int
    role: str
    email: str
    mobile_no: str
    created_at: Optional[datetime] = None

    class Config:
        # This tells Pydantic to read data even if it's an ORM object
        from_attributes = True

class ResetPasswordRequest(BaseModel):
    email: str
    new_password: str

class CreateCredentialRequest(BaseModel):
    role: str
    email: str
    mobile_no: str
    password: str  # User types "password", we will convert it to "password_hash"