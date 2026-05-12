import os

from sqlalchemy import create_engine
from sqlalchemy.orm import (
    sessionmaker,
    declarative_base
)

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Local machine cannot resolve Docker service name "db"
# So replace it with localhost when running locally

if DATABASE_URL and "@db:" in DATABASE_URL:

    DATABASE_URL = DATABASE_URL.replace(
        "@db:",
        "@localhost:"
    )

engine = create_engine(
    DATABASE_URL
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()