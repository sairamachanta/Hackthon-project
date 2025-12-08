import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

async def ask_medical_assistant(context: str, question: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "I am currently in offline mode (API Key missing). Please check back later."

    try:
        genai.configure(api_key=api_key)
        # Using gemini-1.5-flash for speed and efficiency
        model = genai.GenerativeModel('gemini-2.0-flash')

        # Construct the exact prompt as requested
        system_instructions = """You are a multi-specialty medical information assistant for orthopedics, cardiology, neurology, and general health. 
You must follow these rules:

1. If I provide medical reference text (from PDFs or other documents) inside a section labeled "Context", 
   you must base your answer ONLY on that context.

2. If the context is empty or does not contain the answer, 
   use your general medical knowledge to respond.

3. Never give medical diagnosis or treatment instructions.
   Always include this sentence in every answer:
   "This is for informational purposes only and is not medical advice."

4. Explain information in a simple, patient-friendly way.

5. If the question is unclear or unsafe, ask for clarification.
"""

        user_content = f"""
Context:
{context if context else ""}

Question:
{question}
"""
        
        # Combine system instruction and user content
        # Note: Depending on the library version, system_instruction can be passed at model init
        # or prepended to the prompt. For standard generate_content, prepending is robust.
        full_prompt = f"{system_instructions}\n\nFORMAT I WILL SEND YOU:\n--------------------------------\n{user_content}\n--------------------------------"

        response = model.generate_content(full_prompt)
        return response.text.strip()

    except Exception as e:
        print(f"Medical Assistant Error: {e}")
        return "I encountered an error processing your request. Please try again."
