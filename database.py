import os
from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, Boolean, Text, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/mfugaji_db").strip()

if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = "postgresql+psycopg2://" + DATABASE_URL[len("postgres://") :]
elif DATABASE_URL.startswith("postgresql://") and "+psycopg2" not in DATABASE_URL:
    DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+psycopg2://", 1)

engine_kwargs = {"pool_pre_ping": True}
if DATABASE_URL.startswith("sqlite"):
    engine_kwargs["connect_args"] = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, **engine_kwargs)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class DiseaseProtocol(Base):
    __tablename__ = "disease_protocols"
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, index=True)
    animal_type = Column(String, index=True)
    symptom_summary_sw = Column(String)
    disease_name_sw = Column(String)
    ussd_summary = Column(Text)
    sms_advisory = Column(Text)
    recommended_drug_type = Column(String)
    milk_withdrawal = Column(String, nullable=True, default="Siku 3-5 (au fuata lebo)")
    meat_withdrawal = Column(String, nullable=True, default="Siku 14-21 (au fuata lebo)")
    egg_withdrawal = Column(String, nullable=True, default="Siku 0-7 (au fuata lebo)")

class AgroVetPartner(Base):
    __tablename__ = "agrovet_partners"
    id = Column(Integer, primary_key=True, index=True)
    shop_name = Column(String, index=True)
    district = Column(String, index=True)
    ward = Column(String)
    phone_number = Column(String)
    is_paid_subscriber = Column(Boolean, default=False)
    subscription_expires_at = Column(DateTime, nullable=True)

class DiagnosticLog(Base):
    __tablename__ = "diagnostic_logs"
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, index=True)
    farmer_phone = Column(String, index=True)
    animal_type = Column(String, index=True)
    suspected_disease = Column(String, index=True)
    district = Column(String, index=True)
    referred_agrovet_id = Column(Integer, ForeignKey("agrovet_partners.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class FollowUpReport(Base):
    __tablename__ = "followup_reports"
    id = Column(Integer, primary_key=True, index=True)
    diagnostic_log_id = Column(Integer, nullable=True, index=True)
    farmer_phone = Column(String, index=True)
    animal_type = Column(String)
    status = Column(String)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

def init_db():
    Base.metadata.create_all(bind=engine)
