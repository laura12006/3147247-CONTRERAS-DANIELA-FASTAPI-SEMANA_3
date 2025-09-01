from fastapi import APIRouter
from utils.responses import success_response

router = APIRouter()

@router.get("/health")
def health_check():
    return success_response({"status": "ok"}, "Health check passed")
