from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
import models, schemas

router = APIRouter(
    prefix="/restaurants",
    tags=["Restaurants"]
)

@router.post("/", response_model=schemas.RestaurantResponse, status_code=status.HTTP_201_CREATED)
def create_restaurant(restaurant: schemas.RestaurantCreate, db: Session = Depends(get_db)):
    existing_resto = db.query(models.Restaurant).filter(models.Restaurant.name == restaurant.name).first()
    if existing_resto:
        raise HTTPException(status_code=400, detail="Un restaurant avec ce nom existe déjà.")
    
    db_restaurant = models.Restaurant(
        name=restaurant.name,
        pin_code=restaurant.pin_code,
        settings=restaurant.settings
    )
    
    db.add(db_restaurant)
    db.commit()
    db.refresh(db_restaurant)
    return db_restaurant