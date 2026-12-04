# Migration guide: contributor folders → component folders

The repository used to be organised by contributor (`tanya_code/`, `ananya_code/`). It is now
organised by component. No application logic, API route, port (backend 5000, ML 8080,
frontend 5173), database schema or env-var name changed. All moves were done with `git mv`,
so `git log --follow <new path>` shows the full history.

## Old path → new path

| Old | New |
|---|---|
| `tanya_code/capstone-quiz-portal/frontend` | `frontend/` |
| `tanya_code/capstone-quiz-portal/backend` | `backend/` |
| `tanya_code/capstone-quiz-portal/api` | `api/` |
| `tanya_code/capstone-quiz-portal/{vercel.json, docker-compose.yml, package.json, package-lock.json}` | repo root |
| `tanya_code/capstone-quiz-portal/README_DATAFLOW.md` / `README.md` | `docs/DATAFLOW.md` / `docs/legacy/portal-README.md` |
| `backend/testApi.js`, `backend/testPrereq.js` | `scripts/dev/` |
| `backend/login.json` | deleted (committed, expired JWT) |
| `ananya_code/irt-bkt-engine/irt-engine/irt` | `ml-engine/irt` |
| `…/bkt-engine/bkt` | `ml-engine/bkt` |
| `…/adaptive_service` | `ml-engine/adaptive` (package renamed: `import adaptive`) |
| `…/rag-implementation/{rag, integration}` | `ml-engine/{rag, integration}` |
| `…/rag-implementation/{service.py, cli.py}` | `ml-engine/rag/{service.py, cli.py}` |
| `…/rag-implementation/data/{seed_questions.py, seed_content.py}` | `ml-engine/rag/` (`import rag.seed_questions`; was `data.seed_questions`) |
| `…/bkt-engine/{demo, examples}` | `ml-engine/{demo, examples}` |
| `…/bkt-engine/demo_ui/backend.py` (+ `static/`) | `ml-engine/app/main.py` (+ `app/static/`) |
| `…/evaluation/*` | `ml-engine/evaluation/` |
| `…/irt-engine/scripts/*`, `…/rag-implementation/scripts/*`, `…/parse_excel.py` | `ml-engine/scripts/` |
| `…/*/tests` | `ml-engine/tests/{irt, bkt, demo, adaptive}` |
| `…/irt-engine/data/*.json`, `Synapse_Quiz_30Q.xlsx` | `data/irt/` |
| `…/Synapse_KG_Concepts.xlsx` (has `ncert_section`) | `data/knowledge-graph/Synapse_KG_Concepts_ncert_section.xlsx` |
| `…/irt-engine/data/Synapse_KG_Concepts.xlsx` (has `description`) | `data/knowledge-graph/Synapse_KG_Concepts_description.xlsx` |
| `…/irt-engine/sample_data/*.csv` | `data/sample/` |
| `…/rag-implementation/data/ncert_pdfs/` | `data/ncert_pdfs/` |
| `…/rag-implementation/data/tutor_state.db` | `data/tutor_state.db` |
| `…/irt-engine/docs/*`, `…/bkt-engine/README.md`, `…/README.md` | `docs/ml/` |
| `start.ps1`, `setup_venv.ps1` | `scripts/start.ps1`, `scripts/setup_venv.ps1` (root `start.ps1` is a shim) |
| `DEPLOY.md` | `docs/DEPLOY.md` |
| `requirements_combined.txt` + 3 per-module `requirements.txt` | `ml-engine/requirements.txt` |
| five nested `.gitignore` files | one root `.gitignore` |

## Commands to run after pulling

```powershell
git checkout refactor/repo-structure   # or main, once merged
npm install                  # repo root (optional runner scripts)
cd backend;  npm install; npx prisma generate; npx prisma migrate deploy; cd ..
cd frontend; npm install; cd ..
pip install -r ml-engine/requirements.txt      # use the repo-root .venv
```

Git may leave empty `tanya_code/` and `ananya_code/` folders behind (ignored files such as
`node_modules`, `__pycache__`, `venv`). Delete them after copying anything you need.

## Things you must do by hand

1. **Move local `.env` files.** `irt-engine/.env` and `rag-implementation/.env` are merged into
   **`ml-engine/.env`** (see `ml-engine/.env.example`). `backend/.env` stays where it is.
2. **Local Chroma store.** If you built `rag-implementation/chroma_db/`, move it to
   `ml-engine/chroma_db/` (or set `CHROMA_PERSIST_DIR`); otherwise the tutor will rebuild an empty store.
3. **Virtual env.** Use `<repo>\.venv` (an existing `<repo>\venv` is also accepted by `start.ps1`).
4. **Generate the demo-UI JSON** once: `cd ml-engine; python -m scripts.parse_excel`.
5. **Run Python from `ml-engine\`.** `ml-engine/` is the import root; there are no `sys.path` hacks any more.
   - Old `uvicorn backend:app` (from `demo_ui`) → `uvicorn app.main:app` (from `ml-engine`).
   - Old `python scripts/x.py` → `python -m scripts.x`; `python evaluation/x.py [db] [engine-dir]` → `python -m evaluation.x [db]`.
   - Old `python cli.py --ingest` → `python -m rag.cli --ingest`.
   - Tests: `cd ml-engine; python -m pytest`.
6. **Vercel:** set **Root Directory** to the repo root (was `tanya_code/capstone-quiz-portal`).
7. **Open PRs / branches** touching moved files: rebase after the merge; git follows renames.

## Behavioural notes

- Default paths resolve to the same files as before (proof in the PR description). New optional
  override: `PRISMA_DB_PATH`.
- `scripts/start.ps1` now checks `backend\prisma\dev.db` (it used to check a non-existent
  `backend\dev.db` and re-run migrate+seed every launch) and uses `<repo>\.venv`.
- `COURSE_DATASET_DIR` default is unchanged: `<repo parent>\dataset\results` (outside the repo).
- `scripts/calibrate_chc.py` and `scripts/import_calibrated_csvs.py` still contain the original
  author's absolute `/Users/ananya/...` input paths; edit them for your machine.
