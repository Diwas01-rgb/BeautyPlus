# app/routers/products.py

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from pydantic import BaseModel
from app.core.database import get_db
from app.core.deps import get_current_user, get_admin_user
from app.models.models import User, Product, SkinProfile
from app.schemas.schemas import ProductOut, ProductCreate, ProductUpdate, ProductWithScore, MessageResponse
from app.ai.recommender import get_recommendations

router = APIRouter(prefix="/products", tags=["Products"])


# ── Public: Browse ────────────────────────────────────────

@router.get("/", response_model=list[ProductOut])
def browse_products(
    category: Optional[str] = Query(None),
    brand: Optional[str] = Query(None),
    min_price: Optional[float] = Query(None),
    max_price: Optional[float] = Query(None),
    search: Optional[str] = Query(None),
    skip: int = Query(0),
    limit: int = Query(20),
    db: Session = Depends(get_db),
):
    query = db.query(Product).filter(Product.is_active == True)
    if category:
        query = query.filter(Product.category == category)
    if brand:
        query = query.filter(Product.brand.ilike(f"%{brand}%"))
    if min_price is not None:
        query = query.filter(Product.price >= min_price)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)
    if search:
        query = query.filter(
            Product.name.ilike(f"%{search}%") |
            Product.brand.ilike(f"%{search}%")
        )
    return query.offset(skip).limit(limit).all()


# ── MUST be before /{product_id} ──────────────────────────

@router.get("/recommend", response_model=list[ProductWithScore])
def get_my_recommendations(
    category: Optional[str] = Query(None),
    limit: int = Query(12),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get AI recommendations based on your skin profile"""
    profile = db.query(SkinProfile).filter(
        SkinProfile.user_id == current_user.id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=400,
            detail="Please upload your face photo first to get personalized recommendations."
        )

    results = get_recommendations(db, profile, category=category, limit=limit)

    output = []
    for r in results:
        p = r["product"]
        output.append(ProductWithScore(
            id=p.id,
            name=p.name,
            brand=p.brand,
            description=p.description,
            category=p.category.value if hasattr(p.category, "value") else p.category,
            price=p.price,
            stock=p.stock,
            image_url=p.image_url,
            shade_name=p.shade_name,
            shade_hex=p.shade_hex,
            monk_min=p.monk_min,
            monk_max=p.monk_max,
            suitable_skin_types=p.suitable_skin_types,
            suitable_undertones=p.suitable_undertones,
            is_active=p.is_active,
            match_score=r["match_score"],
            match_reasons=r["match_reasons"],
            match_mismatches=r.get("match_mismatches", []),
        ))
    return output


@router.get("/{product_id}", response_model=ProductOut)
def get_single_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.is_active == True
    ).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found.")
    return product


# ── Admin ─────────────────────────────────────────────────

@router.post("/", response_model=ProductOut, status_code=201)
def add_product(
    payload: ProductCreate,
    db: Session = Depends(get_db),
    _admin: User = Depends(get_admin_user),
):
    product = Product(**payload.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


@router.put("/{product_id}", response_model=ProductOut)
def update_product(
    product_id: int,
    payload: ProductUpdate,
    db: Session = Depends(get_db),
    _admin: User = Depends(get_admin_user),
):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found.")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(product, field, value)
    db.commit()
    db.refresh(product)
    return product


@router.delete("/{product_id}", response_model=MessageResponse)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(get_admin_user),
):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found.")
    product.is_active = False
    db.commit()
    return {"message": f"Product '{product.name}' removed successfully.", "success": True}