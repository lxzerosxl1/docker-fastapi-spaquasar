
from fastapi import APIRouter, Depends
from app.api.dependencies import get_current_user, require_role
from app.db import models

router = APIRouter()

@router.get("/")
def list_items(current_user: models.User = Depends(get_current_user)):
    # Ejemplo: items visibles al usuario autenticado
    return {
        "user": {"id": current_user.id, "username": current_user.username, "role": current_user.role},
        "items": ["item1", "item2"]
    }

@router.post("/admin-only")
def admin_action(current_user: models.User = Depends(require_role("admin"))):
    # Sólo accesible si el rol del usuario es 'admin'
