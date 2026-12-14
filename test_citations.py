from rag.answer import Answer, Citation, verify_citations
from rag.chunking import Chunk

chunks = [
    Chunk(
        id="1",
        doc_id="test",
        text="אחריות ל-7 שנים",
        meta={}
    )
]

answer = Answer(
    answer="תשובה לבדיקה",
    insufficient_context=False,
    citations=[
        Citation(chunk_id="1", quote="אחריות ל-7 שנים"),
        Citation(chunk_id="1", quote="אחריות ל-10 שנים"),
        Citation(chunk_id="2", quote="אחריות ל-7 שנים")
    ]
)

bad = verify_citations(answer, chunks)

print("Invalid citations:", len(bad))

for citation in bad:
    print(citation)