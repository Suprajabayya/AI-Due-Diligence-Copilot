from chunking import split_text_into_chunks

sample_text = """
Company revenue increased from 120 crore to 150 crore.
Borrowings increased from 28 crore to 39 crore.
Customer concentration remains high.
"""

chunks = split_text_into_chunks(sample_text, chunk_size=50, overlap=10)

for i, chunk in enumerate(chunks, start=1):
    print(f"Chunk {i}:")
    print(chunk)
    print("----------------")