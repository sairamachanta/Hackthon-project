from app.utils.summarizer import summarize_report

sample_text = """
MRI LUMBAR SPINE REPORT
Patient Name: John Doe
Age: 42
Date of Study: 2024-11-20
CLINICAL HISTORY:
Patient presents with chronic lower back pain radiating to the left leg.
Suspected disc herniation at lumbar levels.
FINDINGS:
- Disc bulge at L4-L5 measuring approximately 6 mm.
- Mild compression of the thecal sac.
- No significant central canal stenosis.
- Mild left foraminal narrowing.
- No evidence of fracture or infection.
- Spinal alignment is normal.
IMPRESSION:
Moderate L4-L5 disc bulge causing mild nerve root compression.
Findings correlate with patient’s symptoms.
RECOMMENDATION:
Clinical correlation advised.
Consider physical therapy or neurosurgical consultation if symptoms persist.
"""

result = summarize_report(sample_text)
print("Problem:", result["problem"])
print("Metrics:", result["key_metrics"])
print("Summary:", result["summary"])
print("Confidence:", result["confidence_score"])
