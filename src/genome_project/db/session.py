from sqlalchemy.orm import sessionmaker
from src.genome_project.db.database import engine

SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()