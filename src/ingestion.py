from pathlib import Path
import json
from pypdf import PdfReader


def extract_pdf(filepath: Path):
    """Extract text from a PDF, page by page."""
    reader = PdfReader(str(filepath))
    pages = []

    for i, page in enumerate(reader.pages, 1):
        text = page.extract_text() or ""
        text = text.strip()
        if text:
            pages.append(
                {
                    "page_number": i,
                    "text": text,
                    "char_count": len(text),
                }
            )

    return pages


def main():
    docs = []

    doc_list = [
        ("diabetes", "nice_ng28", "nice_ng28_type2_diabetes.pdf", "NICE"),
        ("cvd", "nice_ng238", "nice_ng238_cvd_risk_lipid.pdf", "NICE"),
        ("infection_control", "nhs_nipcm", "nhs_nipcm_england.pdf", "NHS"),
        ("gcp", "ich_e6r2", "ich_e6r2_gcp_guideline.pdf", "ICH"),
    ]

    for topic, doc_id, filename, source in doc_list:
        filepath = Path(f"data/raw/{topic}/{filename}")
        if not filepath.exists():
            print(f"⚠ Missing: {filepath}")
            continue

        print(f"Extracting: {filename}")
        pages = extract_pdf(filepath)
        print(f"  → {len(pages)} pages with text")

        docs.append(
            {
                "doc_id": doc_id,
                "topic": topic,
                "source": source,
                "filepath": str(filepath),
                "pages": pages,
            }
        )

    output = Path("data/processed/extracted_documents.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(docs, indent=2), encoding="utf-8")
    print(f"\n✓ Saved extracted docs to {output}")


if __name__ == "__main__":
    main()
