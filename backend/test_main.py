from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .database import Base, get_db
from .main import app
from .models import RoleEnum

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Direct-to-Hospital Donation API"}

def test_create_user():
    response = client.post(
        "/api/users/",
        json={"name": "Test User", "email": "test@example.com", "role": "donor"}
    )
    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"
    assert response.json()["role"] == "donor"

def test_create_user_duplicate_email():
    # Should fail as the first user was created
    response = client.post(
        "/api/users/",
        json={"name": "Test User 2", "email": "test@example.com", "role": "donor"}
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Email already registered"
