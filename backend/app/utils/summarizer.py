import re
import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Rule-Based Fallback logic (existing code)
def summarize_report_rule_based(text: str) -> dict:
    text_lower = text.lower()
    
    # 1. Identify Problem
    problem = "Unknown"
    problem_keywords = ["herniation", "bulge", "stenosis", "fracture", "tumor", "lesion", "tear", "swelling", "edema", "infarction", "hemorrhage"]
    for kw in problem_keywords:
        if kw in text_lower:
            problem = f"Possible {kw}"
            if kw in ["herniation", "bulge"]:
                match = re.search(r"(l\d-l\d|c\d-c\d)", text_lower)
                if match:
                    problem = f"Disc {kw} at {match.group(0).upper()}"
            elif kw == "tear" and "acl" in text_lower:
                problem = "ACL Tear"
            break
            
    # 2. Identify Metrics
    metrics = {
        "size": "Not stated",
        "location": "Not stated",
        "severity": "Not stated"
    }
    
    size_match = re.search(r"(\d+(\.\d+)?\s?(mm|cm))", text_lower)
    if size_match: metrics["size"] = size_match.group(0)
        
    loc_match = re.search(r"(l\d-l\d|c\d-c\d|knee|shoulder|spine|brain|liver|parietal lobe)", text_lower)
    if loc_match: metrics["location"] = loc_match.group(0).upper()
        
    if "severe" in text_lower: metrics["severity"] = "Severe"
    elif "moderate" in text_lower: metrics["severity"] = "Moderate"
    elif "mild" in text_lower: metrics["severity"] = "Mild"
        
    # 3. Generate Analysis
    exec_summary = f"The patient presents with findings consistent with {problem.lower()}. "
    if metrics['severity'] != 'Not stated':
        exec_summary += f"The condition is graded as {metrics['severity'].lower()}. "
    exec_summary += "Clinical correlation advised."

    insights = []
    if metrics['size'] != 'Not stated': insights.append(f"Lesion size of {metrics['size']} detected.")
    if "stenosis" in text_lower: insights.append("Evidence of neural foraminal narrowing/stenosis.")

    recommendations = ["Clinical correlation", "Consider Physical Therapy"]
    
    return {
        "problem": problem,
        "key_metrics": metrics,
        "summary": exec_summary,
        "analysis": {
             "executive_summary": exec_summary,
             "insights": insights,
             "recommendations": recommendations
        },
        "confidence_score": 0.85
    }

# Main Async Wrapper
async def summarize_report(text: str) -> dict:
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        print("GEMINI_API_KEY missing, using rule-based fallback.")
        return summarize_report_rule_based(text)
        
    try:
        genai.configure(api_key=api_key)
        # Using gemini-1.5-flash as the fast, efficient model requested
        model = genai.GenerativeModel('gemini-2.0-flash')
        
        prompt = f"""
        You are an expert AI Medical Analyst. Analyze the following medical report text and extract structured data.
        
        REPORT CONTENT:
        {text}
        
        Your task is to return a strict JSON object with this exact schema:
        {{
            "problem": "Primary diagnosis or main finding",
            "key_metrics": {{
                "size": "Observed size if any (e.g. 5mm) or 'Not stated'",
                "location": "Anatomical location (e.g. L4-L5) or 'Not stated'",
                "severity": "Mild/Moderate/Severe or 'Not stated'"
            }},
            "analysis": {{
                "executive_summary": "A professional 2-3 sentence summary of findings.",
                "insights": ["Bulleted list of patterns, risks, or anomalies detected"],
                "recommendations": ["Actionable next steps, e.g., 'Physical Therapy', 'Surgery Consult'"]
            }},
            "confidence_score": 0.95
        }}
        
        Ensure the output is pure JSON without markdown formatting.
        """
        
        response = model.generate_content(prompt)
        # Cleanup potential markdown ticks if model adds them
        cleaned_text = response.text.replace("```json", "").replace("```", "").strip()
        return json.loads(cleaned_text)
        
    except Exception as e:
        print(f"Gemini API Error: {e}")
        return summarize_report_rule_based(text)
