from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Separate databases
DATABASE_URL_A = "sqlite:///./databases/company_a.db"
DATABASE_URL_B = "sqlite:///./databases/company_b.db"

engine_a = create_engine(DATABASE_URL_A, connect_args={"check_same_thread": False})
engine_b = create_engine(DATABASE_URL_B, connect_args={"check_same_thread": False})

SessionLocalA = sessionmaker(autocommit=False, autoflush=False, bind=engine_a)
SessionLocalB = sessionmaker(autocommit=False, autoflush=False, bind=engine_b)

BaseA = declarative_base()
BaseB = declarative_base()