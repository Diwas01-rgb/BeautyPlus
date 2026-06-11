# app/routers/orders.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from app.core.database import get_db
from app.core.deps import get_current_user, get_admin_user
from app.models.models import User, Order, OrderItem, OrderStatus, Product, CartItem, PaymentMethod
from app.schemas.schemas import OrderOut, MessageResponse

router = APIRouter(prefix="/orders", tags=["Orders"])


class OrderCreateRequest(BaseModel):
    payment_method: str
    delivery_address: str
    phone: str
    notes: str = ""


class OrderStatusUpdate(BaseModel):
    status: str


@router.post("/place", response_model=OrderOut, status_code=201)
def place_order(
    payload: OrderCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    cart_items = db.query(CartItem).filter(CartItem.user_id == current_user.id).all()
    if not cart_items:
        raise HTTPException(status_code=400, detail="Your cart is empty.")

    subtotal = 0.0
    for item in cart_items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        if not product or not product.is_active:
            raise HTTPException(status_code=400, detail=f"A product is no longer available.")
        if product.stock < item.quantity:
            raise HTTPException(status_code=400, detail=f"Not enough stock for '{product.name}'.")
        subtotal += product.price * item.quantity

    delivery_fee = 0.0 if subtotal >= 1000 else 100.0
    total = subtotal + delivery_fee

    try:
        payment_method_enum = PaymentMethod(payload.payment_method)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid payment method. Use: esewa, cod")

    order = Order(
        user_id=current_user.id,
        payment_method=payment_method_enum,
        subtotal=subtotal,
        delivery_fee=delivery_fee,
        total=total,
        delivery_address=payload.delivery_address,
        phone=payload.phone,
        notes=payload.notes,
    )
    db.add(order)
    db.flush()

    for item in cart_items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        order_item = OrderItem(
            order_id=order.id,
            product_id=product.id,
            name=product.name,
            brand=product.brand,
            price=product.price,
            quantity=item.quantity,
            image_url=product.image_url,
        )
        db.add(order_item)
        product.stock -= item.quantity

    db.query(CartItem).filter(CartItem.user_id == current_user.id).delete()
    db.commit()
    db.refresh(order)
    return order


@router.get("/", response_model=List[OrderOut])
def get_my_orders(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return db.query(Order).filter(
        Order.user_id == current_user.id
    ).order_by(Order.created_at.desc()).all()


@router.get("/{order_id}", response_model=OrderOut)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    order = db.query(Order).filter(
        Order.id == order_id,
        Order.user_id == current_user.id
    ).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found.")
    return order


@router.put("/{order_id}/cancel", response_model=OrderOut)
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    order = db.query(Order).filter(
        Order.id == order_id,
        Order.user_id == current_user.id
    ).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found.")
    if order.status != OrderStatus.pending:
        raise HTTPException(status_code=400, detail="Only pending orders can be cancelled.")
    order.status = OrderStatus.cancelled
    db.commit()
    db.refresh(order)
    return order


# ── Admin ─────────────────────────────────

@router.get("/admin/all", response_model=List[OrderOut])
def admin_get_all_orders(
    db: Session = Depends(get_db),
    _admin: User = Depends(get_admin_user),
):
    return db.query(Order).order_by(Order.created_at.desc()).all()


@router.put("/admin/{order_id}/status", response_model=OrderOut)
def admin_update_order_status(
    order_id: int,
    payload: OrderStatusUpdate,
    db: Session = Depends(get_db),
    _admin: User = Depends(get_admin_user),
):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found.")
    try:
        order.status = OrderStatus(payload.status)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid status.")
    db.commit()
    db.refresh(order)
    return order