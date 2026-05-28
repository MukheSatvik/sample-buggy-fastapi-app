from fastapi import APIRouter
from app.services.user_service import get_user

router = APIRouter()


@router.get("/user")
def fetch_user():
    return {
        "user_id": get_user()
    }
