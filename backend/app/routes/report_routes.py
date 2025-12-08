from fastapi import APIRouter, File, UploadFile, Depends, HTTPException, Form
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.services import report_service
from app.utils.summarizer import summarize_report
from app.utils.recommender import get_service_recommendation
from pydantic import BaseModel


import PyPDF2
import io

router = APIRouter()

class SuggestionRequest(BaseModel):
    diagnosis: str

@router.post("/suggest")
async def suggest_service(request: SuggestionRequest):
    return await get_service_recommendation(request.diagnosis)

# QnA Request Model
class QnaRequest(BaseModel):
    context: str | None = None
    question: str

@router.post("/qna")
async def ask_medical_assistant_route(request: QnaRequest):
    from app.utils.medical_assistant import ask_medical_assistant
    answer = await ask_medical_assistant(request.context, request.question)
    return {"answer": answer}

@router.post("/upload")
async def upload_report(
    file: UploadFile = File(None), 
    manual_text: str = Form(None),
    db: AsyncSession = Depends(get_db)
):
    # 1. Read content logic
    extracted_text = ""
    filename = "manual_entry.txt"
    
    # Priority 1: Manual Text
    if manual_text and manual_text.strip():
        extracted_text = manual_text
        if file: filename = file.filename
    
    # Priority 2: File Extraction (if no manual text)
    elif file:
        filename = file.filename
        content = await file.read()
        if file.filename.lower().endswith(".pdf"):
            try:
                pdf_reader = PyPDF2.PdfReader(io.BytesIO(content))
                for page in pdf_reader.pages:
                    text = page.extract_text()
                    if text:
                        extracted_text += text + "\n"
            except Exception as e:
                print(f"PDF Error: {e}")
        else:
            # Image or other format
            pass # Will fall through to smart mock
            
    # Fallback if text is still empty (e.g. scanned PDF/Image with no manual text)
    if not extracted_text.strip():
        # Smart Mocking based on filename
        fname = filename.lower()
        if "spine" in fname or "l4" in fname or "lumbar" in fname:
            extracted_text = "Mock OCR: MRI Lumbar Spine. Findings: Moderate disc herniation at L4-L5 measuring 6mm. Narrowing of neural foramina."
        elif "knee" in fname or "acl" in fname:
             extracted_text = "Mock OCR: MRI Left Knee. Findings: Full thickness tear of the ACL. Meniscus appears intact. Moderate swelling."
        elif "brain" in fname:
             extracted_text = "Mock OCR: MRI Brain. Findings: No acute infarction or hemorrhage. 3mm lesion noted in parietal lobe."
        else:
            extracted_text = "Mock OCR (Unrecognized file content): Patient reports severe pain. MRI reveals moderate swelling and inflammation in the affected area. No fracture seen."

    # 2. Summarize
    summary = await summarize_report(extracted_text)
    
    # 3. Save to DB
    saved_report = await report_service.save_report_summary(db, filename, extracted_text, summary)
    
    return {
        "id": saved_report.id,
        "filename": saved_report.filename,
        "summary": saved_report.summary_json,
        "message": "Report analyzed. " + ("Using manual text." if manual_text else ("Text extracted." if not extracted_text.startswith("Mock OCR") else "Note: Scanned PDF detected (Mock analysis used)."))
    }
