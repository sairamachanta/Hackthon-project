from sqlalchemy import Column, String, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID, JSONB
import uuid
from datetime import datetime
from app.database import Base

class MedicalReport(Base):
    __tablename__ = "medical_reports"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    file_path = Column(String)
    file_name = Column(String)
    
    # Stores the complex AI analysis
    ai_analysis = Column(JSONB) 
    # Example structure:
    # {
    #   "primaryDiagnosis": "...",
    #   "keyFindings": [...],
    #   "testResults": [...],
    #   "urgencyLevel": "...",
    #   "suggestedSpecialties": [...],
    #   "redFlags": [...]
    # }

    uploaded_at = Column(DateTime, default=datetime.utcnow)
