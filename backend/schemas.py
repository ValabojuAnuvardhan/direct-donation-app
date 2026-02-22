from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional
from datetime import datetime
from .models import RoleEnum, DocumentStatus

# Users
class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr

class UserCreate(UserBase):
    role: RoleEnum = RoleEnum.donor

class User(UserBase):
    id: int
    role: RoleEnum
    class Config:
        from_attributes = True

# Hospitals
class HospitalBase(BaseModel):
    name: str = Field(..., min_length=2)
    verified_bank_account: str
    ifsc_code: str = Field(..., min_length=11, max_length=11)

class HospitalCreate(HospitalBase):
    pass

class Hospital(HospitalBase):
    id: int
    is_verified: bool
    class Config:
        from_attributes = True

# Campaigns
class CampaignBase(BaseModel):
    title: str = Field(..., min_length=5, max_length=200)
    description: str
    goal_amount: float = Field(..., gt=0)

class CampaignCreate(CampaignBase):
    patient_id: int
    hospital_id: int

class Campaign(CampaignBase):
    id: int
    current_amount: float
    is_active: bool
    patient_id: int
    hospital_id: int
    class Config:
        from_attributes = True

# Donations
class DonationBase(BaseModel):
    amount: float = Field(..., gt=0)
    campaign_id: int
    donor_id: int

class DonationCreate(DonationBase):
    pass

class Donation(DonationBase):
    id: int
    stripe_transaction_id: str
    status: str
    timestamp: datetime
    class Config:
        from_attributes = True

# Documents
class DocumentBase(BaseModel):
    file_url: str
    document_type: str

class DocumentCreate(DocumentBase):
    campaign_id: int

class Document(DocumentBase):
    id: int
    status: DocumentStatus
    uploaded_at: datetime
    campaign_id: int
    class Config:
        from_attributes = True
