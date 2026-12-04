# Knowledge-graph workbooks

Two versions of `Synapse_KG_Concepts.xlsx` existed in the original repository. They have the
same four sheets and 56 concept rows but are **not identical**, so both are kept (not merged)
under names that say how they differ:

| File | Concept sheet columns | Read by |
|---|---|---|
| `Synapse_KG_Concepts_ncert_section.xlsx` | has `ncert_section` (and `description`, `formula`, `unit`, `prerequisites`, ...) | `backend/scripts/import_concepts.ts` (`DEFAULT_XLSX`; maps `ncert_section` to `Concept.ncertSection`) |
| `Synapse_KG_Concepts_description.xlsx` | no `ncert_section` column; otherwise the same columns | `ml-engine/scripts/parse_excel.py` (generates `ml-engine/app/concepts.json` and `edges.json`) |

Originally: the first lived at `ananya_code/irt-bkt-engine/Synapse_KG_Concepts.xlsx`,
the second at `ananya_code/irt-bkt-engine/irt-engine/data/Synapse_KG_Concepts.xlsx`.

Reconciling them into a single file is a data decision for the authors; it is out of scope for
the restructure.
