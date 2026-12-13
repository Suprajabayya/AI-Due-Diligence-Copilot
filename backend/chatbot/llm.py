
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"


def generate_answer(question, retrieved_chunks):

    if not retrieved_chunks:
        return "I could not find relevant information in the uploaded document."

    # Prepare only the relevant document context
    context_parts = []

    for chunk in retrieved_chunks:
        context_parts.append(
            f"Document: {chunk['title']}\n"
            f"Content:\n{chunk['text']}"
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are a professional AI Due Diligence Copilot.

Answer the user's question using only the supplied document context.

Instructions:
- Answer directly and professionally.
- Never invent facts, figures or conclusions.
- If information is unavailable, clearly say so.
- Distinguish reported information from verified facts.
- Explain relevant financial and business risks.
- Use clear headings or bullet points when useful.
- Never mention chunks, chunk numbers, embeddings,
  vector databases, or internal retrieval processes.
- Do not begin with phrases like "According to Chunk".
- Keep the answer concise but sufficiently informative.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

PROFESSIONAL ANSWER:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "keep_alive": "10m",
            "options": {
                "temperature": 0.2,
                "num_predict": 300,
                "num_ctx": 4096
            }
        },
        timeout=(10, 180)
    )

    response.raise_for_status()

    result = response.json()

    answer = result.get("response", "").strip()

    if not answer:
        return "The AI could not generate an answer. Please try again."

    return answer
