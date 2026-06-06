from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
import models

router = APIRouter(prefix="/items", tags=["Menu"])

# Le scanner Pydantic pour valider l'entrée
class ItemCreate(BaseModel):
    restaurant_id: int
    name: str
    category: str
    price: float
    is_in_stock: bool = True

@router.post("/", status_code=201)
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    # 1. On vérifie que le resto existe bien avant d'ajouter le plat
    resto = db.query(models.Restaurant).filter(models.Restaurant.id == item.restaurant_id).first()
    if not resto:
        raise HTTPException(status_code=404, detail="Ce restaurant n'existe pas G")
    
    # 2. On grave le plat dans la base
    new_item = models.Item(**item.model_dump())
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    
    return new_item