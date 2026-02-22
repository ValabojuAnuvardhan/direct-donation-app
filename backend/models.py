from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Float, DateTime
from sqlalchemy.orm import relationship
import datetime
import enum
from sqlalchemy import Enum

from .database import Base

class RoleEnum(str, enum.Enum):
    donor = "donor"
    patient = "patient"
    admin = "admin"

class DocumentStatus(str, enum.Enum):
    pending = "pending"
    verified = "verified"
    rejected = "rejected"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    role = Column(Enum(RoleEnum), default=RoleEnum.donor)
    
    donations = relationship("Donation", back_populates="donor")
    campaigns = relationship("Campaign", back_populates="patient")

class Hospital(Base):
    __tablename__ = "hospitals"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    verified_bank_account = Column(String)
    ifsc_code = Column(String)
    is_verified = Column(Boolean, default=False)
    
    campaigns = relationship("Campaign", back_populates="hospital")

class Campaign(Base):
    __tablename__ = "campaigns"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    goal_amount = Column(Float)
    current_amount = Column(Float, default=0.0)
    is_active = Column(Boolean, default=False)  # Requires admin verification
    
    patient_id = Column(Integer, ForeignKey("users.id"))
    hospital_id = Column(Integer, ForeignKey("hospitals.id"))

    patient = relationship("User", back_populates="campaigns")
    hospital = relationship("Hospital", back_populates="campaigns")
    donations = relationship("Donation", back_populates="campaign")
    documents = relationship("Document", back_populates="campaign")

class Donation(Base):
    __tablename__ = "donations"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    stripe_transaction_id = Column(String, unique=True, index=True)
    status = Column(String, default="pending") # pending, completed, failed
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

    donor_id = Column(Integer, ForeignKey("users.id"))
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))

    donor = relationship("User", back_populates="donations")
    campaign = relationship("Campaign", back_populates="donations")

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    file_url = Column(String)
    document_type = Column(String) # e.g., "medical_bill", "aadhaar"
    status = Column(Enum(DocumentStatus), default=DocumentStatus.pending)
    uploaded_at = Column(DateTime, default=datetime.datetime.utcnow)

    campaign_id = Column(Integer, ForeignKey("campaigns.id"))
    campaign = relationship("Campaign", back_populates="documents")
