import os

from sqlalchemy import create_engine
from sqlalchemy.orm import (
    sessionmaker,
    declarative_base
)

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Detect whether code runs inside Docker
# Docker containers usually have this file

RUNNING_IN_DOCKER = os.path.exists("/.dockerenv")

# If running locally, replace Docker hostname with localhost

if not RUNNING_IN_DOCKER:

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