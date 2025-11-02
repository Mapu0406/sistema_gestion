from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from src.config import settings

def get_database_url():
    if settings.DATABASE_URL:
        return settings.DATABASE_URL
    user = settings.DATABASE_USER
    pwd = settings.DATABASE_PASSWORD
    host = settings.DATABASE_HOST
    port = settings.DATABASE_PORT
    db = settings.DATABASE_NAME
    return f"postgresql+psycopg2://{user}:{pwd}@{host}:{port}/{db}"

DATABASE_URL = get_database_url()
engine = create_engine(DATABASE_URL, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
Base = declarative_base()
