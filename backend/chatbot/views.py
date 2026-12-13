
import requests

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .retrieval import retrieve_relevant_chunks
from .llm import generate_answer


@api_view(['POST'])
def ask_question(request):

    question = request.data.get("question")
    document_id = request.data.get("document_id")

    # Validate question
    if not question or not str(question).strip():
        return Response(
            {"error": "Please enter a question."},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Validate document ID
    if document_id is None:
        return Response(
            {"error": "Please upload and select a document first."},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        document_id = int(document_id)

        if document_id <= 0:
            raise ValueError

    except (ValueError, TypeError):
        return Response(
            {"error": "Invalid document ID."},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        # Step 1: Retrieve relevant document information
        chunks = retrieve_relevant_chunks(
            question=question.strip(),
            document_id=document_id,
            top_k=3
        )

        if not chunks:
            return Response({
                "question": question,
                "answer": (
                    "I couldn't find relevant information "
                    "in this document. Please try asking "
                    "in a different way."
                ),
                "sources": []
            })

        # Step 2: Generate the AI answer
        answer = generate_answer(
            question.strip(),
            chunks
        )

        # Step 3: Return clean source information
        unique_sources = {}

        for chunk in chunks:
            unique_sources[chunk["document_id"]] = {
                "document_id": chunk["document_id"],
                "title": chunk["title"]
            }

        sources = list(unique_sources.values())

        return Response({
            "question": question,
            "answer": answer,
            "sources": sources
        })

    except requests.exceptions.ConnectionError:
        return Response(
            {
                "error": (
                    "Ollama is not running. "
                    "Please start Ollama."
                )
            },
            status=status.HTTP_503_SERVICE_UNAVAILABLE
        )

    except requests.exceptions.Timeout:
        return Response(
            {
                "error": (
                    "The AI response took too long. "
                    "Please try again."
                )
            },
            status=status.HTTP_504_GATEWAY_TIMEOUT
        )

    except requests.exceptions.RequestException as e:
        print("Ollama request error:", str(e))

        return Response(
            {"error": "Unable to generate an AI answer."},
            status=status.HTTP_502_BAD_GATEWAY
        )

    except Exception as e:
        print("Chatbot processing error:", str(e))

        return Response(
            {"error": "Unable to process your question."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
