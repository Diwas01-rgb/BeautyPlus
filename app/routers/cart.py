# app/routers/cart.py
# Handles: Add to cart, View cart, Update quantity, Remove item, Clear cart

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.models import User, CartItem, Product
from app.schemas.schemas import CartAddRequest, CartItemOut, CartOut, MessageResponse

router = APIRouter(prefix="/cart", tags=["Shopping Cart"])


@router.get("/", response_model=CartOut)
def view_cart(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """View everything in your cart with total price"""
    items = db.query(CartItem).filter(
        CartItem.user_id == current_user.id
    ).all()

    total = sum(item.product.price * item.quantity for item in items)
    item_count = sum(item.quantity for item in items)

    return CartOut(items=items, total=round(total, 2), item_count=item_count)


@router.post("/add", response_model=CartItemOut, status_code=201)
def add_to_cart(
    payload: CartAddRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Add a product to your cart"""

    # Check product exists and is available
    product = db.query(Product).filter(
        Product.id == payload.product_id,
        Product.is_active == True
    ).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found.")

    if product.stock < payload.quantity:
        raise HTTPException(
            status_code=400,
            detail=f"Only {product.stock} items left in stock."
        )

    # Check if already in cart — if yes, increase quantity
    existing = db.query(CartItem).filter(
        CartItem.user_id == current_user.id,
        CartItem.product_id == payload.product_id
    ).first()

    if existing:
        existing.quantity += payload.quantity
        db.commit()
        db.refresh(existing)
        return existing
    else:
        new_item = CartItem(
            user_id=current_user.id,
            product_id=payload.product_id,
            quantity=payload.quantity,
        )
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
        return new_item


@router.put("/{item_id}", response_model=CartItemOut)
def update_cart_quantity(
    item_id: int,
    quantity: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Change the quantity of an item in your cart"""
    item = db.query(CartItem).filter(
        CartItem.id == item_id,
        CartItem.user_id == current_user.id
    ).first()

    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found.")

    if quantity < 1:
        raise HTTPException(status_code=400, detail="Quantity must be at least 1.")

    if item.product.stock < quantity:
        raise HTTPException(
            status_code=400,
            detail=f"Only {item.product.stock} items available in stock."
        )

    item.quantity = quantity
    db.commit()
    db.refresh(item)
    return item


@router.delete("/{item_id}", response_model=MessageResponse)
def remove_from_cart(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Remove one item from your cart"""
    item = db.query(CartItem).filter(
        CartItem.id == item_id,
        CartItem.user_id == current_user.id
    ).first()

    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found.")

    db.delete(item)
    db.commit()
    return {"message": "Item removed from cart.", "success": True}


@router.delete("/", response_model=MessageResponse)
def clear_cart(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Remove ALL items from your cart"""
    db.query(CartItem).filter(CartItem.user_id == current_user.id).delete()
    db.commit()
    return {"message": "Cart cleared successfully.", "success": True}