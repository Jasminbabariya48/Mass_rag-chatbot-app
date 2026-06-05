from fastapi import APIRouter
from datetime import datetime

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)

@router.get("/")
def health_check():

    return {
        "status": "healthy",
        "service": "MASS ERS AI Assistant",
        "timestamp": datetime.utcnow()
    }