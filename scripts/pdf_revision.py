"""Extract a bounded comparison baseline in a time- and memory-limited subprocess."""
import hashlib
import io
import json
import resource
import sys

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
    return {"structure": structure}


if __name__ == "__main__":
    resource.setrlimit(resource.RLIMIT_AS, (512 * 1024**2, 512 * 1024**2))
    print(json.dumps(comparison(sys.stdin.buffer.read()), ensure_ascii=False))
