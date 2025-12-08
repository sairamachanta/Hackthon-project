import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

async def get_service_recommendation(diagnosis_text: str) -> dict:
    api_key = os.getenv("GEMINI_API_KEY")
    
    # Fallback / Mock
    if not api_key:
        print("Recommender: No API Key, using mock.")
        detected = "General Medicine"
        reason = "No API key provided, defaulting to General."
        card = "Internal Medicine"
        
        lower = diagnosis_text.lower()
        if "herniation" in lower or "fracture" in lower or "spine" in lower:
            detected = "Orthopedics"
            card = "Orthopedics"
            reason = "Spine/Bone condition detected."
        elif "heart" in lower or "chest" in lower:
            detected = "Cardiac Sciences"
            card = "Cardiac Sciences"
            reason = "Cardiac condition detected."
            
        return {
            "llm_used": "Rule-Based Mock",
            "detected_department": detected,
            "reason": reason,
            "action": "redirect_to_service_directory_medical_tab",
            "highlight_card": card,
            "package_options": ["Premium", "Budget-Friendly"]
        }

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash')
        
        prompt = f"""
        You are an intelligent medical assistant. Classify the following medical diagnosis into one of these departments:
        - Orthopedics
        - Cardiac Sciences
        - Neurology
        - Oncology
        - ENT
        - Gastroenterology
        - Transplants
        
        DIAGNOSIS: "{diagnosis_text}"
        
        Return a strict JSON object:
        {{
            "llm_used": "Gemini 2.0 Flash Thinking",
            "detected_department": "<One of the above>",
            "reason": "<Short explanation>",
            "action": "redirect_to_service_directory_medical_tab",
            "highlight_card": "<Same as detected_department>",
            "package_options": ["Premium", "Budget-Friendly"]
        }}
        """
        
        response = model.generate_content(prompt)
        text = response.text.replace("```json", "").replace("```", "").strip()
        return json.loads(text)
        
    except Exception as e:
        print(f"Recommender Error: {e}")
        return {
             "llm_used": "Gemini (Error - Fallback)",
             "detected_department": "Orthopedics", # Safe default for the demo context
             "reason": "Error calling AI, using default.",
             "action": "redirect_to_service_directory_medical_tab",
             "highlight_card": "Orthopedics",
             "package_options": ["Premium", "Budget-Friendly"]
        }
