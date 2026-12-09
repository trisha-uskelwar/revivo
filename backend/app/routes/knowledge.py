
from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Product
from ..services.rag import ingest_pdf, ask_manual

router = APIRouter(
    prefix="/knowledge",
    tags=["RAG Knowledge Base"]
)


class ManualQuestion(BaseModel):
    product_id: int
    question: str


@router.post("/upload")
async def upload_manual(
    product_id: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    product = db.query(Product).filter(
        Product.product_id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found."
        )

    pdf_bytes = await file.read()

    if len(pdf_bytes) > 15 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF must be smaller than 15 MB."
        )

    try:
        count = ingest_pdf(
            pdf_bytes,
            file.filename,
            product_id
        )

        return {
            "message": "Product manual successfully indexed.",
            "product_id": product_id,
            "product_name": product.product_name,
            "filename": file.filename,
            "chunks_created": count
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@router.post("/ask")
def ask_question(request: ManualQuestion):
    try:
        return ask_manual(
            request.question,
            request.product_id
        )

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )
