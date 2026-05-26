import json
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models.user import User
from schemas.user import UserCreate, UserLogin, UserResponse, Token, TokenRefresh, UserUpdate
from services.auth_service import (
    hash_password, verify_password, create_access_token, create_refresh_token,
    decode_token, get_current_user,
)

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserResponse)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == user_data.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        full_name=user_data.full_name,
        email=user_data.email,
        hashed_password=hash_password(user_data.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    resp = _user_to_response(user)
    return resp


@router.post("/login", response_model=Token)
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_data.email).first()
    if not user or not verify_password(user_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    if not user.is_active:
        raise HTTPException(status_code=403, detail="Account deactivated")

    access_token = create_access_token(data={"sub": user.email})
    refresh_token = create_refresh_token(data={"sub": user.email})
    return Token(access_token=access_token, refresh_token=refresh_token)


@router.post("/refresh", response_model=Token)
def refresh(token_data: TokenRefresh, db: Session = Depends(get_db)):
    payload = decode_token(token_data.refresh_token)
    if payload.get("type") != "refresh":
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    email = payload.get("sub")
    user = db.query(User).filter(User.email == email).first()
    if not user or not user.is_active:
        raise HTTPException(status_code=401, detail="User not found")

    access_token = create_access_token(data={"sub": user.email})
    refresh_token = create_refresh_token(data={"sub": user.email})
    return Token(access_token=access_token, refresh_token=refresh_token)


@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return _user_to_response(current_user)


@router.put("/me", response_model=UserResponse)
def update_me(
    updates: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if updates.full_name is not None:
        current_user.full_name = updates.full_name
    if updates.household_size is not None:
        current_user.household_size = updates.household_size
    if updates.dietary_preferences is not None:
        current_user.dietary_preferences = json.dumps(updates.dietary_preferences)
    if updates.disliked_ingredients is not None:
        current_user.disliked_ingredients = json.dumps(updates.disliked_ingredients)
    if updates.preferred_provider is not None:
        current_user.preferred_provider = updates.preferred_provider

    db.commit()
    db.refresh(current_user)
    return _user_to_response(current_user)


def _user_to_response(user: User) -> dict:
    dietary = []
    disliked = []
    try:
        dietary = json.loads(user.dietary_preferences) if user.dietary_preferences else []
    except (json.JSONDecodeError, TypeError):
        pass
    try:
        disliked = json.loads(user.disliked_ingredients) if user.disliked_ingredients else []
    except (json.JSONDecodeError, TypeError):
        pass

    return {
        "id": user.id,
        "full_name": user.full_name,
        "email": user.email,
        "role": user.role,
        "household_size": user.household_size,
        "dietary_preferences": dietary,
        "disliked_ingredients": disliked,
        "preferred_provider": user.preferred_provider,
        "is_active": user.is_active,
        "created_at": user.created_at,
    }
