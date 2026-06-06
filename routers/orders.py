from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from database import get_db
import models

router = APIRouter(prefix="/orders", tags=["Commandes"])

# ==========================================
# SCANNERS PYDANTIC (Validation des entrées)
# ==========================================
class OrderItemCreate(BaseModel):
    item_id: int
    quantity: int = 1
    customer_notes: Optional[str] = None

class OrderCreate(BaseModel):
    restaurant_id: int
    items: List[OrderItemCreate]

# ==========================================
# LA ROUTE DE CREATION DE COMMANDE
# ==========================================
@router.post("/", status_code=201)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    # 1. Vérifier si le resto existe
    resto = db.query(models.Restaurant).filter(models.Restaurant.id == order.restaurant_id).first()
    if not resto:
        raise HTTPException(status_code=404, detail="Restaurant introuvable G")

    # 2. Créer le ticket principal (Order)
    new_order = models.Order(restaurant_id=order.restaurant_id)
    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    # 3. Ajouter les plats sur le ticket (OrderItems)
    for item in order.items:
        # On vérifie vite fait si le plat existe dans le catalogue
        db_item = db.query(models.Item).filter(models.Item.id == item.item_id).first()
        if not db_item:
            continue # Si le plat n'existe pas, on l'ignore et on passe au suivant

        new_order_item = models.OrderItem(
            order_id=new_order.id,
            item_id=item.item_id,
            quantity=item.quantity,
            customer_notes=item.customer_notes
        )
        db.add(new_order_item)
    
    db.commit()
    db.refresh(new_order)

    return {"message": "Commande envoyée en cuisine", "order_id": new_order.id}

class OrderItemResponse(BaseModel):
    id: int
    item_id: int
    quantity: int
    customer_notes: Optional[str] = None

    class Config:
        from_attributes = True

class OrderResponse(BaseModel):
    id: int
    restaurant_id: int
    items: List[OrderItemResponse]

    class Config:
        from_attributes = True
        
# ==========================================
# LA ROUTE DE LECTURE (Pour le KDS)
# ==========================================
@router.get("/{restaurant_id}", response_model=List[OrderResponse])
def get_orders(restaurant_id: int, db: Session = Depends(get_db)):
    # On récupère toutes les commandes du resto avec leurs plats associés
    orders = db.query(models.Order).filter(models.Order.restaurant_id == restaurant_id).all()
    return orders        