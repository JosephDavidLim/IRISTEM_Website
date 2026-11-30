"""Remove internal layout codes from public PDFs and refresh download metadata.

Run after importing or regenerating PDFs. Requires PyMuPDF.
"""
import json
import re
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[1]
CODE = re.compile(r"\d+\s*(?:/\s*\d+|\|\s*[A-Z &/]+)")


def main():
    data = ROOT / "main/data/curriculums.json"
    items = json.loads(data.read_text())
    removed = 0
    for item in items:
        path = ROOT / "main/pdfs/curriculums" / (item["slug"] + ".pdf")
        doc = fitz.open(path)
        changed = False
        for page in doc:
            count = 0
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    text = "".join(span["text"] for span in line["spans"]).strip()
                    if CODE.fullmatch(text):
                        # Keep artwork and background colors; remove only text.
                        page.add_redact_annot(fitz.Rect(line["bbox"]), fill=False)
                        count += 1
            if count:
                page.apply_redactions(images=0, graphics=0)
                removed += count
                changed = True
        if changed:
            temporary = path.with_suffix(".tmp.pdf")
            doc.save(temporary, garbage=4, deflate=True)
            doc.close()
            temporary.replace(path)
        else:
            doc.close()
        with fitz.open(path) as verified:
            item["pages"] = len(verified)
        item["pdfBytes"] = path.stat().st_size
    data.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n")
    print(f"Removed {removed} internal labels; refreshed {len(items)} PDF records.")


if __name__ == "__main__":
    main()
