import re

def summarize_medical_report(text: str) -> dict:
    text_lower = text.lower()
    
    # 1. Extract Problem / Symptoms
    problem_keywords = ["pain", "swelling", "fracture", "lesion", "tumor", "herniation", "bulge", "stenosis", "spondylosis"]
    found_problems = [word for word in problem_keywords if word in text_lower]
    
    problem = "Unknown or Not clearly stated"
    if found_problems:
        # Simple rule: combine first two found problems or contextualize
        problem = f"Report indicates presence of {', '.join(found_problems[:2])}"
        # Refined rule for specific common spinal issues
        if "herniation" in text_lower or "bulge" in text_lower:
             if "l4-l5" in text_lower:
                 problem = "Disc pathology at L4-L5"
             elif "l5-s1" in text_lower:
                 problem = "Disc pathology at L5-S1"

    # 2. Extract Key Metrics
    metrics = {
        "size": "Not stated",
        "location": "Not stated",
        "severity": "Not stated",
        "duration": "Not stated"
    }
    
    # Regex for Size (e.g., 6 mm, 3.5 cm)
    size_match = re.search(r"(\d+(\.\d+)?\s?(mm|cm))", text_lower)
    if size_match:
        metrics["size"] = size_match.group(0)
        
    # Regex for Location (e.g., L4-L5, C3-C4, knee, kidney)
    location_match = re.search(r"(l\d-l\d|c\d-c\d|t\d-t\d|knee|shoulder|kidney|liver|spine)", text_lower)
    if location_match:
        metrics["location"] = location_match.group(0).upper()
        
    # Regex/Keywords for Severity
    if "severe" in text_lower:
        metrics["severity"] = "Severe"
    elif "moderate" in text_lower:
        metrics["severity"] = "Moderate"
    elif "mild" in text_lower:
        metrics["severity"] = "Mild"
        
    # Regex for Duration (e.g., 3 weeks, 6 months)
    duration_match = re.search(r"(\d+\s?(day|week|month|year)s?)", text_lower)
    if duration_match:
        metrics["duration"] = duration_match.group(0)

    # 3. Generate Summary
    summary = f"The report indicates {metrics['severity'].lower() if metrics['severity'] != 'Not stated' else 'a'} {problem.lower()}. "
    if metrics['size'] != 'Not stated':
        summary += f"A key finding measuring {metrics['size']} was noted. "
    if metrics['location'] != 'Not stated':
        summary += f"The affected area is the {metrics['location']}. "
        
    # 4. Confidence Score (Rule-based)
    confidence = 0.6
    if metrics['location'] != 'Not stated': confidence += 0.1
    if metrics['size'] != 'Not stated': confidence += 0.15
    if metrics['severity'] != 'Not stated': confidence += 0.1
    if confidence > 0.95: confidence = 0.98

    return {
        "problem": problem,
        "key_metrics": metrics,
        "summary": summary.strip(),
        "confidence_score": round(confidence, 2)
    }
