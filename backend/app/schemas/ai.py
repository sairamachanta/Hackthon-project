from pydantic import BaseModel
from typing import List, Optional, Dict, Any

# Medical Analysis Schema
class TestResult(BaseModel):
    test: str
    value: str
    normal: bool

class MedicalAnalysis(BaseModel):
    primaryDiagnosis: str
    keyFindings: List[str]
    testResults: List[TestResult]
    urgencyLevel: str
    suggestedSpecialties: List[str]
    treatmentOptions: List[str]
    redFlags: List[str]
    patientFriendlySummary: str

# Travel Itinerary Schema
class TimelineItem(BaseModel):
    day: int
    date: str
    activity: str
    location: Optional[str] = None
    notes: Optional[str] = None

class FlightSuggestions(BaseModel):
    departure: str
    arrival: str
    recommendedDates: str
    estimatedCost: str
    notes: str

class Accommodation(BaseModel):
    type: str
    estimatedCost: str
    amenities: List[str]
    distanceToHospital: str

class LocalInfo(BaseModel):
    visa: str
    currency: str
    emergencyNumbers: str

class TravelItinerary(BaseModel):
    timeline: List[TimelineItem]
    flightSuggestions: FlightSuggestions
    accommodation: Accommodation
    packingList: List[str]
    localInfo: LocalInfo

# Chat Schemas
class ChatRequest(BaseModel):
    message: str
    context: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
