import asyncio
from app.schemas.ai import TravelItinerary, TimelineItem, FlightSuggestions, Accommodation, LocalInfo

async def plan_travel(destination: str) -> TravelItinerary:
    await asyncio.sleep(2) # Simulate processing
    
    return TravelItinerary(
        timeline=[
            TimelineItem(day=1, date="2024-03-10", activity="Arrival in Bangkok + Hotel Check-in", notes="Wheelchair assistance requested. Rest advised."),
            TimelineItem(day=2, date="2024-03-11", activity="Pre-op Consultation at Bumrungrad", location="Bumrungrad International Hospital, Bldg A"),
            TimelineItem(day=3, date="2024-03-12", activity="Procedure: Endoscopic Discectomy", notes="NPO (Fasting) from midnight previous day."),
            TimelineItem(day=4, date="2024-03-13", activity="Hospital Recovery & Observation", location="Inpatient Ward"),
            TimelineItem(day=5, date="2024-03-14", activity="Discharge & Transfer to Hotel", notes="Collect fit-to-fly timeline from surgeon."),
            TimelineItem(day=7, date="2024-03-16", activity="Follow-up Consultation", location="Spine Center Clinic")
        ],
        flightSuggestions=FlightSuggestions(
            departure="New Delhi, India",
            arrival="Bangkok, Thailand",
            recommendedDates="March 10 - March 20, 2024",
            estimatedCost="$450 - $600",
            notes="Thai Airways offers direct flights with excellent medical assistance services."
        ),
        accommodation=Accommodation(
            type="Medical Partner Hotel (Mövenpick BDMS)",
            estimatedCost="$140/night",
            amenities=["Connected to clinic", "24/7 Nurse on call", "In-room dining"],
            distanceToHospital="0.2 km (Direct bridge access)"
        ),
        packingList=[
            "All MRI/X-Ray films and original reports",
            "Current prescription medications for 10 days",
            "Loose cotton clothing (easy to wear post-op)",
            "Universal travel adapter",
            "Insurance pre-authorization letter"
        ],
        localInfo=LocalInfo(
            visa="Visa Exemption for 30 days (Medical Purpose)",
            currency="1 USD ≈ 35 THB",
            emergencyNumbers="Tourist Police: 1155, Ambulance: 1669"
        )
    )
