# app/api/upload.py
from fastapi import APIRouter, UploadFile, File, HTTPException
import uuid
import os
import traceback

from app.storage.blob import upload_to_blob
from app.services.parser import parse_pdf, parse_docx
from app.services.ingestion import ingest

router = APIRouter()


def parse_txt(path: str):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    return [{"page_number": 1, "text": text}]


@router.post("/upload")
async def upload(file: UploadFile = File(...)):
    try:
        data = await file.read()
        doc_id = str(uuid.uuid4())

        os.makedirs("temp", exist_ok=True)
        path = f"temp/{file.filename}"

        with open(path, "wb") as f:
            f.write(data)

        url = upload_to_blob(file.filename, data)

        filename = file.filename.lower()

        if filename.endswith(".pdf"):
            pages = parse_pdf(path)
        elif filename.endswith(".docx"):
            pages = parse_docx(path)
        elif filename.endswith(".txt"):
            pages = parse_txt(path)
        else:
            raise HTTPException(
                status_code=400,
                detail="Only PDF, DOCX, and TXT are supported"
            )

        ingest(doc_id, file.filename, pages)

        return {
            "status": "done",
            "document_id": doc_id,
            "file_name": file.filename,
            "url": url
        }

    except Exception as e:
        print("UPLOAD ERROR:", str(e))
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
    