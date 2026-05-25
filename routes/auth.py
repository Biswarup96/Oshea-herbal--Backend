from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import hashlib

from database import get_db
from models.user import User
from utils.jwt_utils import create_access_token
from schemas.auth_schema import LoginRequest # Imported Schema

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)

@router.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    # 1. PRINT WHAT WE RECEIVED
    print(f"DEBUG: Login attempt for username: {data.username}")
    print(f"DEBUG: Password received: {data.password}")

    username = data.username
    password = data.password

    user = db.query(User).filter(
        (User.email == username) | (User.mobile_no == username)
    ).first()

    # 2. CHECK IF USER FOUND
    if not user:
        print("DEBUG: User NOT found in database!")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Email/Mobile or Password"
        )
    
    print(f"DEBUG: User found: {user.email}")
    print(f"DEBUG: DB Hash: {user.password_hash}")

    input_hash = hashlib.sha256(password.encode()).hexdigest()
    print(f"DEBUG: Input Hash: {input_hash}")

    # 3. COMPARE HASHES
    if input_hash != user.password_hash:
        print("DEBUG: Hashes do NOT match! Password incorrect.")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Email/Mobile or Password"
        )

    print("DEBUG: Login Successful!")
    token = create_access_token(user.id, user.role)

    return {
        "status": "success",
        "message": "Login successful",
        "token": token,
        "role": user.role,
        "email": user.email
    }