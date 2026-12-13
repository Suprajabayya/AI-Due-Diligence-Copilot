
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_text_into_chunks(text, chunk_size=1000, overlap=150):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ],
        length_function=len
    )

    chunks = text_splitter.split_text(text)

    return chunks
