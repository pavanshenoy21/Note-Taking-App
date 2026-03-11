from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine

URL="postgresql://pavvy:password123@localhost:5432/notetaker"

engine= create_engine(URL)

session_local=sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base= declarative_base()

def get_db():
    db=session_local()
    try:
        yield db
    finally:
        db.close()
