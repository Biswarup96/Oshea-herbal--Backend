from fastapi import APIRouter, Depends, HTTPException
from utils.security import get_current_user_role

router = APIRouter()

@router.get("/dashboard-data")
def dashboard_data(role: str = Depends(get_current_user_role)):
    # Security Guard: Check Role
    if role != "Admin":
        raise HTTPException(status_code=403, detail="Admins only!")

    # Return JSON Data
    return {
        "status": "success",
        "data": {
            "total_users": 1000,
            "pending_uploads": 5
        }
    }