import os
from sqlalchemy import create_engine

engine = create_engine(os.getenv("DATABASE_URL", "postgresql+psycopg://krisko:krisko_dev@localhost:5432/krisko"), pool_pre_ping=True)
