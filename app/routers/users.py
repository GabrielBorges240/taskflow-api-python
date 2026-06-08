from fastapi import APIRouter, HTTPException, status
from app.database import db
from app.models import UserRegister, UserLogin
from app.auth import hash_password, verify_password, create_access_token
import traceback

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(user: UserRegister):
    try:
        existing = await db.users.find_one({"email": user.email})
        if existing:
            raise HTTPException(status_code=400, detail="Email já cadastrado")
        user_dict = user.dict()
        user_dict["password"] = hash_password(user.password)
        result = await db.users.insert_one(user_dict)
        return {"message": "Usuário criado com sucesso", "id": str(result.inserted_id)}
    except HTTPException:
        raise
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/login")
async def login(user: UserLogin):
    try:
        db_user = await db.users.find_one({"email": user.email})
        if not db_user or not verify_password(user.password, db_user["password"]):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciais inválidas")
        token = create_access_token({"sub": str(db_user["_id"])})
        return {"access_token": token, "token_type": "bearer"}
    except HTTPException:
        raise
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
