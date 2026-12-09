
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ..services.gemini import troubleshoot_product

router = APIRouter(
    prefix="/assistant",
    tags=["AI Assistant"]
)


class TroubleshootRequest(BaseModel):
    product_name: str
    brand: str | None = None
    issue: str


@router.post("/troubleshoot")
def troubleshoot(request: TroubleshootRequest):
    try:
        answer = troubleshoot_product(
            request.product_name,
            request.brand,
            request.issue
        )

        return {
            "product": request.product_name,
            "issue": request.issue,
            "ai_response": answer
        }

    except ValueError as error:
        raise HTTPException(status_code=500, detail=str(error))

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"AI service error: {str(error)}"
        )
