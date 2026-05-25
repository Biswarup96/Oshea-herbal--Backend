from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List  # <--- THIS WAS MISSING. ADD THIS LINE.
import hashlib

from database import get_db
from models.user import User
from schemas.credential_schema import (
    CredentialResponse, 
    ResetPasswordRequest, 
    CreateCredentialRequest 
)

router = APIRouter()

# --- 1. LIST CREDENTIALS ---
@router.get("/list", response_model=List[CredentialResponse])
def get_all_credentials(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users

# --- 2. CREATE CREDENTIAL ---
@router.post("/create", status_code=status.HTTP_201_CREATED)
def create_credential(request: CreateCredentialRequest, db: Session = Depends(get_db)):
    # Check if user exists
    existing_user = db.query(User).filter(
        (User.email == request.email) | (User.mobile_no == request.mobile_no)
    ).first()
    
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="User with this Email or Mobile Number already exists."
        )

    # Hash Password
    hashed_password = hashlib.sha256(request.password.encode()).hexdigest()

    # Create Object
    new_user = User(
        role=request.role,
        email=request.email,
        mobile_no=request.mobile_no,
        password_hash=hashed_password 
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return {
            "status": "success",
            "message": "New credential created successfully",
            "data": {
                "id": new_user.id,
                "email": new_user.email,
                "created_at": new_user.created_at
            }
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

# --- 3. RESET PASSWORD ---
@router.put("/reset-password")
def reset_password(request: ResetPasswordRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == request.email).first()

    if not user:
        raise HTTPException(status_code=404, detail=f"User with email '{request.email}' not found")

    new_hash = hashlib.sha256(request.new_password.encode()).hexdigest()

    user.password_hash = new_hash
    db.commit()
    
    return {"status": "success", "message": f"Password for {user.email} has been reset."}

# --- 4. DELETE CREDENTIAL ---
@router.delete("/delete/{user_id}")
def delete_credential(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail=f"User with ID {user_id} not found")

    if user.role == "Admin" and user.email == "admin@oshrbl.com":
         raise HTTPException(status_code=400, detail="Cannot delete the main Admin account.")

    db.delete(user)
    db.commit()

    return {"status": "success", "message": f"User {user.email} has been deleted."}