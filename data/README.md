# data/

| Folder / file | Contents | Used by |
|---|---|---|
| `irt/` | Calibrated item bank (`item_bank_chc_v1.json`), cluster priors, evidence/evaluation reports, `Synapse_Quiz_30Q.xlsx` | `ml-engine/adaptive`, `ml-engine/irt`, `ml-engine/scripts/*`, `ml-engine/demo/run_*` |
| `knowledge-graph/` | The two concept-graph workbooks (see its README) | backend importer, `ml-engine/scripts/parse_excel.py` |
| `sample/` | `questions.csv`, `responses.csv`, `students.csv` | `irt.repository.CSVRepository.from_default_sample_data()`, `python -m irt --demo` |
| `ncert_pdfs/` | NCERT chapter PDFs for the RAG tutor | `ml-engine/rag` (override with `NCERT_PDF_DIR`) |
| `tutor_state.db` | Shared tutor response cache and explanation history (SQLite). Tracked on purpose: it holds curated, not regenerable, content | `ml-engine/rag/tutor_store.py` (override with `TUTOR_STATE_DB`) |

Not stored here: the portal database `backend/prisma/dev.db` (kept next to the Prisma schema;
the ML engine reads it via `ml-engine/common/paths.py`) and the generated Chroma vector store
(`ml-engine/chroma_db/`, git-ignored).
