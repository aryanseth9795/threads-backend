# We import BaseSettings to bind environment variables to a typed settings class
from pydantic import BaseSettings
# We import typing List to represent multiple comma-separated CORS origins
from typing import List


# Define a Settings class that reads env vars and provides defaults/types
class Settings(BaseSettings):
# Connection URL for SQLAlchemy (e.g., postgresql+psycopg2://user:pass@host:port/db)
 DATABASE_URL: str
# Secret key used to sign JWT tokens
 SECRET_KEY: str
# Algorithm for JWT signing (HS256 by default)
 ALGORITHM: str = "HS256"
# Access token lifetime in minutes
 ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
# Comma separated origins for CORS – we parse into a list at runtime
 CORS_ORIGINS: str = "http://localhost:5173,http://localhost:3000"


# Inner Config tells Pydantic to load from a .env file and be case sensitive
class Config:
env_file = ".env"
case_sensitive = True


# Create a single global settings instance to import across the app
settings = Settings()


# Convert the comma-separated string into a list that FastAPI expects
# (we keep it here to centralize config parsing)
CORS_ALLOWED_ORIGINS: List[str] = [o.strip() for o in settings.CORS_ORIGINS.split(",") if o.strip()]