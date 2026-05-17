from sqlalchemy import create_engine
from config.config import settings
engine=create_engine(
    settings.get_db_url(),
    pool_pre_ping=True,
    echo=True
)