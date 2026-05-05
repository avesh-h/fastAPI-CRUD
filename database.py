import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

# This is your connection string — same concept as in Node.js:
# postgresql://username:password@host:port/database_name
DATABASE = os.getenv("DATABASE_URI")

# engine = the actual connection to your DB (like the pool in pg/Sequelize)
engine = create_engine(DATABASE)

# SessionLocal = a factory that creates DB sessions
# Think of a "session" like a single request's DB transaction context
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base = the parent class all your DB models will inherit from
# Think of it as registering your models with SQLAlchemy
Base = declarative_base()


