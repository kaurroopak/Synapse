"""
Rebuild the vector index from the NCERT PDFs (data/ncert_pdfs or $NCERT_PDF_DIR)
plus the seed concept notes.

    python scripts/seed.py
"""
import os
import sys


from rag.ingestion import rebuild_index


def main():
    print("Rebuilding vector index...")
    result = rebuild_index(verbose=True)
    print(f"\nDone: {result['chunks_ingested']} chunks ({len(result['pdfs'])} PDFs, {result['material_topics']} material topics).")


if __name__ == "__main__":
    main()
