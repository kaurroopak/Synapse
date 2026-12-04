"""Generate app/questions.json, concepts.json and edges.json (git-ignored) from the xlsx sources.

Run from ml-engine/:  python -m scripts.parse_excel
"""
import pandas as pd
import json

from common.paths import APP_DIR, IRT_DATA_DIR, KG_DIR

KG_XLSX = KG_DIR / "Synapse_KG_Concepts_description.xlsx"  # the copy with the `description` column

# Read Questions
df = pd.read_excel(IRT_DATA_DIR / "Synapse_Quiz_30Q.xlsx", header=1)
# Drop completely empty rows just in case
df = df.dropna(how='all')

questions = []
for index, row in df.iterrows():
    if pd.isna(row.get('Q#')):
        continue
        
    q = {
        "id": f"q_{int(row['Q#'])}",
        "chapter": row['Chapter'],
        "concept_id": row['concept_id'],
        "bloom": row['Bloom'],
        "difficulty": row.get('Difficulty', 0),
        "type": row['Type'],
        "text": row['Question Stem'],
        "options": {
            "A": row['Option A'],
            "B": row['Option B'],
            "C": row['Option C'],
            "D": row['Option D']
        },
        "correct_answer": row['Correct Answer'],
        "correct_reasoning": row.get('Correct Reasoning', '')
    }
    questions.append(q)

with open(APP_DIR / "questions.json", "w") as f:
    json.dump(questions, f, indent=2)

# Read Concepts
df_concepts = pd.read_excel(KG_XLSX, sheet_name="02_KG_Concepts", header=1)
concepts = []
for index, row in df_concepts.iterrows():
    if pd.isna(row.get('concept_id')):
        continue
    concepts.append(row.to_dict())

with open(APP_DIR / "concepts.json", "w") as f:
    json.dump(concepts, f, indent=2)

# Read Edges
df_edges = pd.read_excel(KG_XLSX, sheet_name="03_Prerequisite_Edges", header=1)
edges = []
for index, row in df_edges.iterrows():
    if pd.isna(row.get('from_concept_id')):
        continue
    edges.append(row.to_dict())

with open(APP_DIR / "edges.json", "w") as f:
    json.dump(edges, f, indent=2)

print(f"Parsed {len(questions)} questions, {len(concepts)} concepts, and {len(edges)} edges successfully.")
