import re

def summarize_report(text: str) -> dict:
    text_lower = text.lower()
    
    # 1. Identify Problem
    problem = "Unknown"
    problem_keywords = ["herniation", "bulge", "stenosis", "fracture", "tumor", "lesion", "tear", "swelling"]
    for kw in problem_keywords:
        if kw in text_lower:
            # Try to grab context
            problem = f"Possible {kw}"
            # Specific rule for disc issues
            if kw in ["herniation", "bulge"]:
                match = re.search(r"(l\d-l\d|c\d-c\d)", text_lower)
                if match:
                    problem = f"Disc {kw} at {match.group(0).upper()}"
            break
            
    # 2. Identify Metrics
    metrics = {
        "size": "Not stated",
        "location": "Not stated",
        "severity": "Not stated"
    }
    
    # Size
    size_match = re.search(r"(\d+(\.\d+)?\s?(mm|cm))", text_lower)
    if size_match:
        metrics["size"] = size_match.group(0)
        
    # Location
    loc_match = re.search(r"(l\d-l\d|c\d-c\d|knee|shoulder|spine|brain|liver)", text_lower)
    if loc_match:
        metrics["location"] = loc_match.group(0).upper()
        
    # Severity
    if "severe" in text_lower: metrics["severity"] = "Severe"
    elif "moderate" in text_lower: metrics["severity"] = "Moderate"
    elif "mild" in text_lower: metrics["severity"] = "Mild"
        
    # 3. Generate Summary
    summary_text = f"The MRI report suggests a {metrics['severity'].lower() if metrics['severity'] != 'Not stated' else ''} {problem.lower()}."
    if metrics['location'] != 'Not stated':
        summary_text += f" Location: {metrics['location']}."
    if metrics['size'] != 'Not stated':
        summary_text += f" Observed size: {metrics['size']}."
        
    # 4. Confidence Score
    confidence = 0.82 # Baseline
    if metrics['location'] != 'Not stated': confidence += 0.05
    if metrics['size'] != 'Not stated': confidence += 0.05
    
    return {
        "problem": problem,
        "key_metrics": metrics,
        "summary": summary_text,
        "confidence_score": round(min(confidence, 0.98), 2)
    }
