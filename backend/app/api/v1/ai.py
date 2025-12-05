from fastapi import APIRouter, File, UploadFile, HTTPException
from typing import Optional
from app.schemas.ai import MedicalAnalysis, TravelItinerary
from app.services import ai_medical, ai_travel
from app.config import settings
import os
import shutil

router = APIRouter()

@router.post("/analyze-report", response_model=MedicalAnalysis)
async def analyze_report(file: UploadFile = File(...)):
    if not file:
        raise HTTPException(status_code=400, detail="No file uploaded")
        
    # 1. Create upload dir if not exists
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    
    # 2. Save file
    file_path = os.path.join(settings.UPLOAD_DIR, file.filename)
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Could not save file: {str(e)}")
         
    # 3. Analyze
    # We pass 'None' for text_content, letting the mock extract it or use the dummy
    return await ai_medical.analyze_medical_report(file_path=file_path)

@router.post("/plan-travel", response_model=TravelItinerary)
async def plan_travel(destination: str):
    return await ai_travel.plan_travel(destination)
