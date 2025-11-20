from pathlib import Path

from pypdf import PdfReader


def extract_pdf_to_text(pdf_path: Path) -> str:
    """
    Extracts text from a single PDF using pypdf.
    Returns the full text as a single string.
    """
    reader = PdfReader(str(pdf_path))
    parts: list[str] = []

    for page in reader.pages:
        text = page.extract_text() or ""
        parts.append(text)

    return "\n\n".join(parts)


def process_topic(topic_dir: Path, output_dir: Path) -> None:
    """
    For a given topic (e.g. data/raw/diabetes), read all PDFs and write
    a corresponding .txt file into data/processed/<topic>/.
    """
    pdf_files = list(topic_dir.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDFs found in {topic_dir}, skipping.")
        return

    output_dir.mkdir(parents=True, exist_ok=True)

    for pdf_path in pdf_files:
        print(f"Extracting text from: {pdf_path}")
        text = extract_pdf_to_text(pdf_path)

        output_path = output_dir / f"{pdf_path.stem}.txt"
        output_path.write_text(text, encoding="utf-8")

        print(f"✓ Wrote text to: {output_path}")


def main() -> None:
    """
    Entry point: walks the data/raw directory and processes each topic
    subfolder (diabetes, cvd, infection_control, gcp).
    """
    raw_root = Path("data/raw")
    processed_root = Path("data/processed")

    topics = ["diabetes", "cvd", "infection_control", "gcp"]

    for topic in topics:
        topic_raw_dir = raw_root / topic
        topic_out_dir = processed_root / topic

        if not topic_raw_dir.exists():
            print(f"Raw topic directory does not exist: {topic_raw_dir}, skipping.")
            continue

        process_topic(topic_raw_dir, topic_out_dir)


if __name__ == "__main__":
    main()
