from pydantic import BaseModel
from typing import Optional, List, Dict, Any

# ==========================================
# SCHEMAS POUR LES RESTAURANTS
# ==========================================
class RestaurantCreate(BaseModel):
    name: str
    pin_code: str
    settings: Optional[Dict[str, Any]] = {}

class RestaurantResponse(BaseModel):
    id: int
    name: str
    settings: Optional[Dict[str, Any]] = {}

    class Config:
        from_attributes = True

# ==========================================
# SCHEMAS POUR LES LIGNES DE COMMANDE
# ==========================================
class OrderItemCreate(BaseModel):
    item_id: int
    quantity: int = 1
    customer_notes: Optional[str] = None  # Ta zone de texte libre (sans oignons, etc.)

class OrderItemResponse(BaseModel):
    id: int
    item_id: int
    quantity: int
    customer_notes: Optional[str] = None

    class Config:
        from_attributes = True