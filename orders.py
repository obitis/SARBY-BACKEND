from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
import models, schemas
from typing import List

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_order(restaurant_id: int, items: List[schemas.OrderItemCreate], db: Session = Depends(get_db)):
    # 1. On vérifie si le resto existe
    resto = db.query(models.Restaurant).filter(models.Restaurant.id == restaurant_id).first()
    if not resto:
        raise HTTPException(status_code=404, detail="Restaurant introuvable")

    # 2. On crée le ticket de caisse vierge
    new_order = models.Order(restaurant_id=restaurant_id)
    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    # 3. On remplit le ticket avec chaque plat et les notes du client
    for item in items:
        # Petite sécurité : on vérifie que le plat existe bien dans le menu
        db_item = db.query(models.Item).filter(models.Item.id == item.item_id).first()
        if db_item:
            order_item = models.OrderItem(
                order_id=new_order.id,
                item_id=item.item_id,
                quantity=item.quantity,
                customer_notes=item.customer_notes # Bam, la note rentre ici
            )
            db.add(order_item)
    
    db.commit() # On grave le tout dans PostgreSQL
    
    return {
        "status": "success", 
        "message": "Commande envoyée en cuisine", 
        "order_id": new_order.id
    }