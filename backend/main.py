from fastapi import FastAPI, Depends, HTTPException, BackgroundTasks, Request, Header
from sqlalchemy.orm import Session
from typing import List
import stripe
import os

from . import models, schemas
from .database import SessionLocal, engine, get_db

# Create DB Tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Direct-to-Hospital Donation API")

# Mock Stripe Setup for MVP
stripe.api_key = os.getenv("STRIPE_SECRET_KEY", "sk_test_mock")
STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET", "whsec_mock")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Direct-to-Hospital Donation API"}

@app.post("/api/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    new_user = models.User(name=user.name, email=user.email, role=user.role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.get("/api/campaigns/", response_model=List[schemas.Campaign])
def get_campaigns(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    # Only return active campaigns
    campaigns = db.query(models.Campaign).filter(models.Campaign.is_active == True).offset(skip).limit(limit).all()
    return campaigns

@app.post("/api/donations/", response_model=schemas.Donation)
def create_donation(donation: schemas.DonationCreate, db: Session = Depends(get_db)):
    """
    Creates a pending donation record and returns it.
    In a real app, this would also generate a Stripe Checkout Session URL.
    """
    # Verify campaign exists
    campaign = db.query(models.Campaign).filter(models.Campaign.id == donation.campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Verify donor exists
    donor = db.query(models.User).filter(models.User.id == donation.donor_id).first()
    if not donor:
        raise HTTPException(status_code=404, detail="Donor not found")

    # Save pending donation
    db_donation = models.Donation(
        amount=donation.amount,
        campaign_id=donation.campaign_id,
        donor_id=donation.donor_id,
        stripe_transaction_id=f"pi_mock_{donation.amount}_{donation.donor_id}_{donation.campaign_id}", # mock ID
        status="pending"
    )
    db.add(db_donation)
    db.commit()
    db.refresh(db_donation)
    
    return db_donation

@app.post("/api/webhooks/stripe")
async def stripe_webhook(request: Request, stripe_signature: str = Header(None), db: Session = Depends(get_db)):
    """
    Stripe Webhook Endpoint. It listens for successful payments and updates the database.
    """
    payload = await request.body()

    try:
        # In MVP, we might skip actual signature verification if no real keys
        if stripe_signature and STRIPE_WEBHOOK_SECRET != "whsec_mock":
            event = stripe.Webhook.construct_event(
                payload, stripe_signature, STRIPE_WEBHOOK_SECRET
            )
        else:
            import json
            event = json.loads(payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail="Invalid payload")
    except stripe.error.SignatureVerificationError as e:
        raise HTTPException(status_code=400, detail="Invalid signature")

    if event["type"] == "payment_intent.succeeded":
        payment_intent = event["data"]["object"]
        transaction_id = payment_intent.get("id")
        
        if transaction_id:
            db_donation = db.query(models.Donation).filter(models.Donation.stripe_transaction_id == transaction_id).first()
            if db_donation and db_donation.status != "completed":
                # Mark as completed
                db_donation.status = "completed"
                # Update Campaign totals
                campaign = db.query(models.Campaign).filter(models.Campaign.id == db_donation.campaign_id).first()
                if campaign:
                    campaign.current_amount += db_donation.amount
                db.commit()

    return {"status": "success"}

# Simple Admin verification route
@app.post("/api/admin/verify_campaign/{campaign_id}")
def verify_campaign(campaign_id: int, db: Session = Depends(get_db)):
    """
    Admin route to verify and activate a campaign. Needs robust auth in production.
    """
    campaign = db.query(models.Campaign).filter(models.Campaign.id == campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    campaign.is_active = True
    db.commit()
    db.refresh(campaign)
    return {"message": "Campaign activated", "campaign": campaign}
