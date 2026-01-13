import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.database import Base, get_db
from backend.main import app

# Use in-memory SQLite for testing
SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function")
def db():
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    
    # Seed Mock Users
    from backend.models.user import User, UserProfile
    users = [
        User(id=1, email="alice@kraken.network", full_name="Alice (Explorer)", role="user"),
        User(id=2, email="bob@kraken.network", full_name="Bob (Builder)", role="user"),
    ]
    session.add_all(users)
    
    # Seed Profiles
    profiles = [
        UserProfile(user_id=1, current_momentum="exploring"),
        UserProfile(user_id=2, current_momentum="launching"),
    ]
    session.add_all(profiles)
    session.commit()
    
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def client(db):
    def override_get_db():
        try:
            yield db
        finally:
            db.close()
    
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    del app.dependency_overrides[get_db]
