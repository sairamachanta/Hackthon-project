import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# --- HARDCODED DATA AS SOURCE OF TRUTH (Requested by User) ---

HARDCODED_HOSPITALS = [
    # Cardiology
    { "S.No": 1, "Hospital Name": "HeartCare Institute", "Speciality": "Cardiology", "Success Percentage": 92, "City": "Mumbai" },
    { "S.No": 2, "Hospital Name": "Global Cardio Center", "Speciality": "Cardiology", "Success Percentage": 89, "City": "Delhi" },
    { "S.No": 3, "Hospital Name": "Apollo Heart Centre", "Speciality": "Cardiology", "Success Percentage": 95, "City": "Chennai" },
    { "S.No": 4, "Hospital Name": "Fortis Escorts Heart", "Speciality": "Cardiology", "Success Percentage": 94, "City": "Delhi" },
    { "S.No": 5, "Hospital Name": "Narayana Hrudayalaya", "Speciality": "Cardiology", "Success Percentage": 93, "City": "Bangalore" },
    { "S.No": 6, "Hospital Name": "Asian Heart Institute", "Speciality": "Cardiology", "Success Percentage": 91, "City": "Mumbai" },
    { "S.No": 7, "Hospital Name": "Max Smart Super Speciality", "Speciality": "Cardiology", "Success Percentage": 90, "City": "Delhi" },
    { "S.No": 8, "Hospital Name": "Medanta The Medicity", "Speciality": "Cardiology", "Success Percentage": 96, "City": "Gurgaon" },

    # Neurology
    { "S.No": 9, "Hospital Name": "NeuroPrime Hospital", "Speciality": "Neurology", "Success Percentage": 90, "City": "Kolkata" },
    { "S.No": 10, "Hospital Name": "NIMHANS", "Speciality": "Neurology", "Success Percentage": 98, "City": "Bangalore" },
    { "S.No": 11, "Hospital Name": "Artemis Hospital", "Speciality": "Neurology", "Success Percentage": 92, "City": "Gurgaon" },
    
    # Orthopedics
    { "S.No": 12, "Hospital Name": "OrthoSpine Excellence", "Speciality": "Orthopedics", "Success Percentage": 96, "City": "Delhi" },
    { "S.No": 13, "Hospital Name": "JointCare Global", "Speciality": "Orthopedics", "Success Percentage": 94, "City": "Mumbai" },
    { "S.No": 14, "Hospital Name": "Bone & Joint Institute", "Speciality": "Orthopedics", "Success Percentage": 91, "City": "Chennai" },
    { "S.No": 15, "Hospital Name": "SpineAlign Center", "Speciality": "Orthopedics", "Success Percentage": 89, "City": "Bangalore" },
    { "S.No": 16, "Hospital Name": "MoveWell Ortho Clinic", "Speciality": "Orthopedics", "Success Percentage": 92, "City": "Hyderabad" },
    { "S.No": 17, "Hospital Name": "Hosmat Hospital", "Speciality": "Orthopedics", "Success Percentage": 93, "City": "Bangalore" },
    { "S.No": 18, "Hospital Name": "Sparsh Hospital", "Speciality": "Orthopedics", "Success Percentage": 95, "City": "Bangalore" },
    { "S.No": 19, "Hospital Name": "Indian Spinal Injuries Centre", "Speciality": "Orthopedics", "Success Percentage": 94, "City": "Delhi" },
    { "S.No": 20, "Hospital Name": "Ganga Hospital", "Speciality": "Orthopedics", "Success Percentage": 97, "City": "Coimbatore" },
    { "S.No": 21, "Hospital Name": "Sancheti Hospital", "Speciality": "Orthopedics", "Success Percentage": 91, "City": "Pune" },
    { "S.No": 22, "Hospital Name": "MIOT International", "Speciality": "Orthopedics", "Success Percentage": 90, "City": "Chennai" },
    { "S.No": 23, "Hospital Name": "KIMS - Krishna Institute", "Speciality": "Orthopedics", "Success Percentage": 89, "City": "Hyderabad" },
    { "S.No": 24, "Hospital Name": "Columbia Asia (Manipal)", "Speciality": "Orthopedics", "Success Percentage": 88, "City": "Bangalore" },
    { "S.No": 25, "Hospital Name": "Sunshine Hospitals", "Speciality": "Orthopedics", "Success Percentage": 92, "City": "Hyderabad" },
    { "S.No": 26, "Hospital Name": "Breach Candy Hospital", "Speciality": "Orthopedics", "Success Percentage": 95, "City": "Mumbai" }
]

HARDCODED_PACKAGES = [
    {
        "id": "cardio_prem_1",
        "Package Name": "Comprehensive Heart Care Premium",
        "Department": "Cardiac Sciences",
        "Price": "$12,000",
        "Category": "Premium",
        "Inclusions": ["Robotic Surgery","5-Star Suit Stay","Post-op Rehab","24/7 Nurse"],
        "Duration": "14 Days"
    },
    {
        "id": "ortho_prem_1",
        "Package Name": "Titanium Spine Reconstruction",
        "Department": "Orthopedics",
        "Price": "$15,000",
        "Category": "Premium",
        "Inclusions": ["Minimally Invasive Surgery","Swiss Implants","Hydrotherapy Rehab","Business Class Transfers"],
        "Duration": "21 Days"
    },
     {
        "id": "ortho_budg_1",
        "Package Name": "Standard Spine Fixation",
        "Department": "Orthopedics",
        "Price": "$6,800",
        "Category": "Budget-Friendly",
        "Inclusions": ["Laminectomy/Discectomy","Twin Sharing Room","Basic Physio","Follow-up Video Call"],
        "Duration": "7 Days"
    }
]

import re

OFFLINE_DEFINITIONS = {
    "cardiology": "Cardiology is a medical specialty that deals with the disorders of the heart as well as some parts of the circulatory system. It includes medical diagnosis and treatment of congenital heart defects, coronary artery disease, heart failure, valvular heart disease and electrophysiology.",
    "orthopedics": "Orthopedics is the branch of surgery concerned with conditions involving the musculoskeletal system. Orthopedic surgeons use both surgical and nonsurgical means to treat musculoskeletal trauma, spine diseases, sports injuries, degenerative diseases, tumors, and congenital disorders.",
    "neurology": "Neurology is a branch of medicine dealing with disorders of the nervous system. It deals with the diagnosis and treatment of all categories of conditions and disease involving the central and peripheral nervous systems, including their coverings, blood vessels, and all effector tissue.",
    "general": "I am a specialized Medical Advisor. In Offline Mode, I can provide verified data on Hospitals and Treatment Packages. For detailed medical answers, please enable Online Mode."
}

async def advisor_chat(query: str, department: str, history: list = []) -> str:
    """
    Advisor Chat with Hybrid Logic:
    1. Tries Gemini LLM (grounded in hardcoded data) for natural, flexible responses.
    2. Falls back to Smart Regex logic (parsing counts like 'top 3') if API key matches failed.
    """
    
    # Normalize inputs
    query_lower = query.lower()
    dept_norm = department.strip()
    
    # --- 1. Filter Data ---
    relevant_packages = [
        p for p in HARDCODED_PACKAGES 
        if p.get("Department", "").lower() == dept_norm.lower() 
        or (dept_norm.lower() == "cardiology" and p.get("Department") == "Cardiac Sciences")
    ]
    
    relevant_hospitals = [
        h for h in HARDCODED_HOSPITALS 
        if h.get("Speciality", "").lower() == dept_norm.lower()
        or (dept_norm.lower() == "cardiac sciences" and h.get("Speciality") == "Cardiology")
    ]
    
    # --- 2. Try Gemini LLM ---
    api_key = os.getenv("GEMINI_API_KEY")
    print(f"DEBUG: Checking API Key... Found: {bool(api_key)}")

    if api_key:
        try:
            print("DEBUG: Attempting Gemini API Call...")
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-2.0-flash')
            
            # Prepare Context
            context_str = f"Available Data for {department}:\n\n"
            if relevant_hospitals:
                context_str += "HOSPITALS:\n" + json.dumps(relevant_hospitals, indent=2) + "\n\n"
            if relevant_packages:
                context_str += "PACKAGES:\n" + json.dumps(relevant_packages, indent=2) + "\n\n"
                
            prompt = f"""
            You are a knowledgeable Medical Advisor.
            
            CONTEXT DATA (Verified Records):
            {context_str}
            
            USER QUERY: "{query}"
            
            INSTRUCTIONS:
            1. Use the Context Data as a verified starting point for Hospitals/Packages.
            2. **CRITICAL**: If the user asks for a list (e.g., "Top 20 Hospitals") and the Context Data has fewer items, YOU MUST USE YOUR OWN GENERAL KNOWLEDGE to generate the remaining items.
            3. **MEDICAL QUERIES**: If the user asks about **symptoms, exercises, precautions, or recovery**, YOU MUST ANSWER fully using your general medical knowledge. Do NOT refuse.
            4. Provide helpful, actionable information (e.g., list specific exercises or symptoms).
            5. Add a brief disclaimer: "Note: Consult a doctor for personalized advice."
            6. Format clearly with Markdown.
            """
            
            response = model.generate_content(prompt)
            print("DEBUG: Gemini API Call Successful")
            return response.text.strip()
            
        except Exception as e:
            print(f"CRITICAL LLM ERROR: {e}")
            # If explicit API key was provided but failed, we should probably tell the user why
            # instead of pretending to be offline, so they can fix usage limits etc.
            return f"**System Error (Online Mode)**: Unable to connect to AI Service. \n\nError Details: {str(e)}\n\n(Falling back to Offline Data not possible for this specific query type)."
            # Fall through to rule-based ONLY if it's a connection error that we want to mask?
            # For now, let's expose it to debug.
    
    # --- 3. Smart Rule-Based Fallback ---
    
    response_parts = []
    
    # Extract Count Intent (e.g., "top 3", "5 hospitals")
    count_match = re.search(r'\b(\d+)\b', query)
    limit = int(count_match.group(1)) if count_match else 5 # Default to 5
    
    is_greeting = "hello" in query_lower or "hi" == query_lower
    wants_premium = "premium" in query_lower
    wants_budget = "budget" in query_lower or "cheap" in query_lower
    wants_hospitals = "hospital" in query_lower or "top" in query_lower
    wants_all_packages = "package" in query_lower and not (wants_premium or wants_budget)
    wants_definition = "what is" in query_lower or "define" in query_lower or "about" in query_lower

    # HALLWAY 1: GREETING
    if is_greeting and not (wants_premium or wants_budget or wants_hospitals or wants_all_packages or wants_definition):
        return (
            f"Hello! I am your AI Advisor for **{department}**.\n\n"
            "I can help you with **Premium Packages**, **Budget-Friendly Options**, and **Top Hospitals**.\n"
            "Try asking: *'Show me top 3 hospitals'* or *'What are the premium packages?'*"
        )

    # HALLWAY 1.5: DEFINITIONS (Offline QnA)
    if wants_definition:
        # Check if asking about the current department
        if dept_norm.lower() in query_lower or "it" in query_lower or "this" in query_lower:
             defn = OFFLINE_DEFINITIONS.get(dept_norm.lower())
             if defn:
                 return f"**{dept_norm}**: {defn}\n\n*System: Definition from Offline Knowledge Base*"
    
    # HALLWAY 2: SPECIFIC INTENTS
    if wants_hospitals:
        if relevant_hospitals:
            response_parts.append(f"### 🏥 Top Hospitals (Showing {min(limit, len(relevant_hospitals))})")
            sorted_h = sorted(relevant_hospitals, key=lambda x: x.get("Success Percentage", 0), reverse=True)[:limit]
            for i, h in enumerate(sorted_h, 1):
                response_parts.append(f"{i}. **{h['Hospital Name']}** ({h['City']}) - {h['Success Percentage']}% Success")
            response_parts.append("")

    if wants_premium or wants_budget or wants_all_packages:
        premiums = [p for p in relevant_packages if p.get("Category") == "Premium"]
        budgets = [p for p in relevant_packages if p.get("Category") == "Budget-Friendly"]
        
        if wants_premium or wants_all_packages:
            if premiums:
                response_parts.append("### 🏆 Premium Options")
                for p in premiums:
                     response_parts.append(f"- **{p['Package Name']}** ({p['Price']})")
                response_parts.append("")

        if wants_budget or wants_all_packages:
            if budgets:
                response_parts.append("### 💰 Budget-Friendly Options")
                for p in budgets:
                     response_parts.append(f"- **{p['Package Name']}** ({p['Price']})")
                response_parts.append("")
    
    # HALLWAY 3: DATA FALLBACK (Only if explicit data is requested or query is empty/unclear but not a random question)
    # If the user asked a question (contains '?' or 'what' or 'how') and we didn't match an intent above,
    # AND we are offline, we should NOT dump the data. We should apologize.
    
    is_question = "?" in query or "what" in query_lower or "how" in query_lower or "why" in query_lower
    
    if not response_parts:
         if is_question and not (wants_premium or wants_budget or wants_hospitals or wants_all_packages):
             return (
                 "I am currently in **Offline Mode** and can only answer questions about available **Hospitals** and **Treatment Packages**.\n\n"
                 "Please ask me about:\n"
                 "- Top Hospitals\n"
                 "- Premium/Budget Packages\n"
                 "- Costs and Inclusions"
             )
         
         # Otherwise, default to showing data for generic prompts like "show me" or empty
         response_parts.append(f"Here is the available data for **{department}**:\n")
         
         if relevant_hospitals:
            response_parts.append("### 🏥 Top Hospitals")
            sorted_h = sorted(relevant_hospitals, key=lambda x: x.get("Success Percentage", 0), reverse=True)[:limit] # Respect regex limit even in fallback
            for i, h in enumerate(sorted_h, 1):
                response_parts.append(f"{i}. **{h['Hospital Name']}** ({h['City']}) - {h['Success Percentage']}% Success")
            response_parts.append("")
            
         if relevant_packages:
            response_parts.append("### 📦 Available Packages")
            for p in relevant_packages:
                 response_parts.append(f"- **{p['Package Name']}** ({p['Category']}) - {p['Price']}")

    if not response_parts:
        return f"I could not find specific data for **{department}** in the records."

    final_msg = "\n".join(response_parts)
    return final_msg + "\n\n*System: Data from Internal Medical Database (Offline Mode)*"
