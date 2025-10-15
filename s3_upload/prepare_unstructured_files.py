import pandas as pd
import os
import re

# Load the CSV
df = pd.read_csv("../data/structured/mtsamples.csv")

# Create output folder if not exists
os.makedirs("../data/unstructured/", exist_ok=True)

def safe_filename(name: str) -> str:
    """Sanitize string to be safe for filenames."""
    return re.sub(r'[^A-Za-z0-9_-]', '_', str(name))

# Extract a few sample notes
for i, row in df.head(10).iterrows():
    specialty = safe_filename(row["medical_specialty"])
    filename = f"{i+1}_{specialty}_note.txt"
    content = f"""Description: {row['description']}
Specialty: {row['medical_specialty']}
Keywords: {row['keywords']}

Transcription:
{row['transcription']}
"""
    path = f"../data/unstructured/{filename}"
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("✅ Created 10 synthetic unstructured text files in ../data/unstructured/")
