"""Extract a bounded comparison baseline in a time- and memory-limited subprocess."""
import hashlib
import io
import json
import resource
import sys
import unicodedata

from pypdf import PdfReader, PdfWriter


def comparison(body):
    reader = PdfReader(io.BytesIO(body), strict=True)
    if reader.is_encrypted:
        return {}
    # Retain the document object graph (including graphics, annotations and forms).
    # Only discard file identifiers and the document-info metadata before hashing.
    for key in ("/ID", "/Info"):
        reader.trailer.pop(key, None)
    writer = PdfWriter(clone_from=reader)
    serialized = io.BytesIO()
    writer.write(serialized)
    structure = hashlib.sha256(serialized.getbuffer()).hexdigest()
    lines = []
    budget = 16000
    for name, field in (reader.get_fields() or {}).items():
        value = [str(field.get(k, "")) for k in ("/FT", "/TU", "/Ff", "/V", "/Opt")]
        line = f"表單欄位 {name} {' '.join(value)}".strip()
        if len(line) > budget:
            break
        lines.append(line)
        budget -= len(line) + 1
    for number, page in enumerate(reader.pages, 1):
        if budget <= 0:
            break
        for row in page.extract_text(extraction_mode="layout").splitlines():
            row = " ".join(unicodedata.normalize("NFKC", row).split())
            if row:
                line = f"p.{number} {row}"
                if len(line) > budget:
                    budget = 0
                    break
                lines.append(line)
                budget -= len(line) + 1
    return {"structure": structure, "excerpt": lines}


if __name__ == "__main__":
    resource.setrlimit(resource.RLIMIT_AS, (512 * 1024**2, 512 * 1024**2))
    print(json.dumps(comparison(sys.stdin.buffer.read()), ensure_ascii=False))
