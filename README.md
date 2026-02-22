# Direct-to-Hospital Donation Portal (MVP)

A transparent crowdfunding platform that ensures 100% of donations are routed directly to verified hospital bank accounts, completely bypassing personal middleman accounts to prevent fraud.

## 🚀 Features (MVP)
- **Direct Webhook Routing:** Demonstrates Secure backend integration using FastAPI and Stripe to simulate direct payouts to hospitals.
- **Premium UI/UX:** A stunning, modern interface built with React and Vite featuring glassmorphism and real-time donation progress bars.
- **Trust Badges:** Visual indicators showing whether a patient's medical bills and the treating hospital's bank details have been verified by the admin team.

## 🛠️ Technology Stack
- **Frontend:** React, Vite, Lucide Icons, Custom CSS
- **Backend:** FastAPI, Python, SQLAlchemy, Pydantic
- **Database:** SQLite (dev) / PostgreSQL (production ready)
- **Payments:** Stripe API Webhooks

## 🏃‍♂️ How to Run Locally

### 1. Start the Backend (FastAPI)
```bash
cd backend
python -m venv venv
# On Windows
.\venv\Scripts\Activate.ps1
# On Mac/Linux
source venv/bin/activate

pip install -r requirements.txt # (or manually: fastapi uvicorn sqlalchemy stripe pytest pydantic)
uvicorn main:app --reload
```
The backend will be running at `http://127.0.0.1:8000`. Test the API at `http://127.0.0.1:8000/docs`.

### 2. Start the Frontend (React + Vite)
Open a new terminal window:
```bash
cd frontend
npm install
npm run dev
```
The frontend will be running at `http://localhost:5173`.

## 🏗️ System Architecture
1. **Donor** browses verified campaigns on the React Frontend.
2. **Donor** initiates a donation via the Stripe Checkout Modal.
3. **Stripe** processes the payment and fires a secure webhook to the FastAPI backend.
4. **FastAPI** verifies the webhook signature and updates the SQLite database.
5. **Stripe Connect** (Integration Pending) routes the funds directly to the `Hospital.verified_bank_account`.

## 🔒 Security Highlights
- Strict Pydantic model validation on all FastAPI routes.
- Webhook signature verification to prevent spoofing.
- No personal bank accounts are ever stored or used for campaign funds.
