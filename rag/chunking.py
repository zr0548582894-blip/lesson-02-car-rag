"""Splits documents into chunks. Each chunk keeps its own text and a copy of the document's metadata."""
from dataclasses import dataclass

from rag.loader import Doc


@dataclass
class Chunk:
    id: str            # "<doc id>#<number>", e.g. "of-210-city#2"
    doc_id: str
    text: str          # the original text, exactly as it will be shown to the model
    meta: dict


def chunk_fixed(doc: Doc, size: int = 350, overlap: int = 50) -> list[Chunk]:
    """Baseline: cut every `size` characters, with `overlap` characters repeated between neighbours."""
    chunks = []
    step = size - overlap
    for start in range(0, max(len(doc.text), 1), step):
        piece = doc.text[start:start + size]
        if piece.strip():
            chunks.append(Chunk(f"{doc.id}#{len(chunks)}", doc.id, piece, dict(doc.meta)))
        if start + size >= len(doc.text):
            break
    return chunks



def chunk_by_headings(doc: Doc) -> list[Chunk]:
    """Split a document into chunks by section headings."""

    chunks = []
    buffer = []
    section = ""

    def save_chunk():
        content = "\n".join(buffer).strip()

        if not content:
            return

        path = f"{doc.title} › {section}" if section else doc.title
        text = path + "\n" + content

        chunks.append(Chunk(
            id=f"{doc.id}#{len(chunks)}",
            doc_id=doc.id,
            text=text,
            meta={**doc.meta, "section": section}
        ))

    for line in doc.text.splitlines():

        if line.startswith("# "):
            continue

        if line.startswith("## "):
            save_chunk()
            buffer = []
            section = line[3:].strip()

        else:
            buffer.append(line)

    save_chunk()

    return chunks