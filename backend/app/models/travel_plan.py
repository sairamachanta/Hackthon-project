from sqlalchemy import Column, String, ForeignKey, DateTime, Numeric
from sqlalchemy.dialects.postgresql import UUID, JSONB
import uuid
from datetime import datetime
from app.database import Base

class TravelPlan(Base):
    __tablename__ = "travel_plans"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    destination = Column(String)
    start_date = Column(DateTime)
    
    # Stores the comprehensive itinerary
    itinerary = Column(JSONB)
    # Example structure:
    # {
    #   "timeline": [...],
    #   "flightSuggestions": {...},
    #   "accommodation": {...},
    #   "packingList": [...],
    #   "localInfo": {...}
    # }

    created_at = Column(DateTime, default=datetime.utcnow)
