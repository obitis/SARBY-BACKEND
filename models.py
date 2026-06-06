from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, JSON, Enum
from sqlalchemy.orm import relationship
from database import Base
import enum

# ==========================================
# LES STATUTS DU KDS
# ==========================================
class OrderStatus(str, enum.Enum):
    PENDING = "PENDING"       # En attente
    PREPARING = "PREPARING"   # En cuisine
    READY = "READY"           # Prêt à servir

# ==========================================
# LES TABLES
# ==========================================
class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    pin_code = Column(String, nullable=False)
    settings = Column(JSON, default={"is_open": True, "theme": "dark"})

    # Relations : Si on supprime le resto, ça supprime son menu et ses commandes (cascade)
    items = relationship("Item", back_populates="restaurant", cascade="all, delete-orphan")
    orders = relationship("Order", back_populates="restaurant", cascade="all, delete-orphan")


class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    restaurant_id = Column(Integer, ForeignKey("restaurants.id"), index=True)
    name = Column(String, nullable=False)
    # index=True sur category pour filtrer super vite ("affiche moi que les Burgers")
    category = Column(String, index=True, nullable=False)
    price = Column(Float, nullable=False)
    is_in_stock = Column(Boolean, default=True)

    restaurant = relationship("Restaurant", back_populates="items")
    order_items = relationship("OrderItem", back_populates="item", cascade="all, delete-orphan")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    restaurant_id = Column(Integer, ForeignKey("restaurants.id"), index=True)
    
    # Le cœur du KDS : l'état du ticket
    status = Column(Enum(OrderStatus), default=OrderStatus.PENDING)

    restaurant = relationship("Restaurant", back_populates="orders")
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")


class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), index=True)
    item_id = Column(Integer, ForeignKey("items.id"), index=True)
    quantity = Column(Integer, default=1)
    customer_notes = Column(String, nullable=True)

    order = relationship("Order", back_populates="items")
    item = relationship("Item", back_populates="order_items")