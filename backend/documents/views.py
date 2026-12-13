
import fitz

from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status

from .serializers import DocumentSerializer
from .chunking import split_text_into_chunks
from .vector_store import store_document_chunks


# Django API health check
@api_view(['GET'])
def home(request):
    return Response({
        "message": "AI Due Diligence Copilot API is working!",
        "status": "Success"
    })


# Upload PDF, extract text, create chunks and store embeddings
@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
def upload_document(request):

    serializer = DocumentSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    uploaded_file = request.FILES.get('file')

    if not uploaded_file or not uploaded_file.name.lower().endswith('.pdf'):
        return Response(
            {"error": "Please upload a valid PDF file."},
            status=status.HTTP_400_BAD_REQUEST
        )

    document = serializer.save()

    try:
        # Step 1: Extract PDF text
        with fitz.open(document.file.path) as pdf:

            extracted_text = ""

            for page_number, page in enumerate(pdf, start=1):
                page_text = page.get_text()

                extracted_text += (
                    f"\n--- Page {page_number} ---\n{page_text}"
                )

        if not extracted_text.strip():
            document.status = "Extraction Failed"
            document.save(update_fields=['status'])

            return Response(
                {
                    "error": (
                        "No readable text was found in this PDF. "
                        "It may be a scanned document."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # Step 2: Save extracted text in MySQL
        document.extracted_text = extracted_text
        document.status = "Text Extracted"
        document.save()

        # Step 3: Split text into chunks internally
        chunks = split_text_into_chunks(
            extracted_text,
            chunk_size=1000,
            overlap=150
        )

        # Step 4: Generate embeddings and store in ChromaDB
        stored_count = store_document_chunks(
            document_id=document.id,
            title=document.title,
            chunks=chunks
        )

        # Step 5: Update document processing status
        document.status = "Indexed"
        document.save(update_fields=['status'])

        # Step 6: Return only user-friendly information
        return Response({
            "message": "Document uploaded and processed successfully!",
            "document_id": document.id,
            "title": document.title,
            "status": document.status,
            "total_chunks": len(chunks),
            "stored_chunks": stored_count
        }, status=status.HTTP_201_CREATED)

    except Exception as e:

        print("Document processing error:", str(e))

        document.status = "Processing Failed"
        document.save(update_fields=['status'])

        return Response(
            {
                "error": (
                    "Document processing failed. "
                    "Please check the backend terminal."
                )
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
