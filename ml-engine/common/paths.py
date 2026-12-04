"""Single source of truth for filesystem locations used by the ML engine.

Everything is derived from this file's own location, so it works from any
working directory. Defaults reproduce exactly what the pre-restructure code
resolved to (see docs/MIGRATION.md for the old -> new mapping).

Overrides (all optional; the defaults are unchanged if they are not set):
    PRISMA_DB_PATH   path to the portal's SQLite database
    (rag/config.py keeps its own existing overrides: CHROMA_PERSIST_DIR,
     NCERT_PDF_DIR, TUTOR_STATE_DB, COURSE_DATASET_DIR, QUESTION_BANK_CSV,
     LEARNING_MATERIAL_CSV)
"""

import os
from pathlib import Path

ML_ROOT = Path(__file__).resolve().parents[1]      # <repo>/ml-engine
REPO_ROOT = ML_ROOT.parent                          # <repo>

DATA_DIR = REPO_ROOT / "data"
IRT_DATA_DIR = DATA_DIR / "irt"                     # item bank, cluster priors, evidence reports
SAMPLE_DATA_DIR = DATA_DIR / "sample"               # questions/responses/students CSVs
KG_DIR = DATA_DIR / "knowledge-graph"
NCERT_PDF_DIR = DATA_DIR / "ncert_pdfs"
TUTOR_STATE_DB = DATA_DIR / "tutor_state.db"

APP_DIR = ML_ROOT / "app"                           # FastAPI app + generated questions/concepts/edges.json
CHROMA_DIR = ML_ROOT / "chroma_db"                  # vector store (generated, git-ignored)

# Legacy default for the optional course dataset: a sibling folder of the repo
# (<repo>/../dataset/results). Kept as-is on purpose; override with
# COURSE_DATASET_DIR. It is NOT part of this repository.
COURSE_DATASET_DIR = REPO_ROOT.parent / "dataset" / "results"

ITEM_BANK_CHC_PATH = IRT_DATA_DIR / "item_bank_chc_v1.json"
CLUSTER_PRIORS_PATH = IRT_DATA_DIR / "cluster_priors.json"

# The portal's SQLite database (Prisma). The ML engine reads it read-only.
PRISMA_DB = Path(os.environ.get("PRISMA_DB_PATH") or (REPO_ROOT / "backend" / "prisma" / "dev.db"))
