import os 
from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker 


user = os.getenv("postgres")
password = os.getenv("Password@123")
db = os.getenv("Vedant")

db_url = f"postgresql://postgres:Password%40123@localhost:5432/Vedant" 
engine = create_engine(db_url)
session = sessionmaker( autocommit = False , autoflush = False , bind = engine )

