# app/schemas/schemas.py

from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional, List
from datetime import datetime
from enum import Enum


# ══════════════════════════════════════════
#  ENUMS
# ══════════════════════════════════════════

class UserRole(str, Enum):
    customer = "customer"
    admin = "admin"

class SkinType(str, Enum):
    oily = "oily"
    dry = "dry"
    combination = "combination"
    sensitive = "sensitive"
    normal = "normal"

class Undertone(str, Enum):
    warm = "warm"
    cool = "cool"
    neutral = "neutral"

class OrderStatus(str, Enum):
    pending = "pending"
    confirmed = "confirmed"
    processing = "processing"
    shipped = "shipped"
    delivered = "delivered"
    cancelled = "cancelled"

class ProductCategory(str, Enum):
    foundation = "foundation"
    lipstick = "lipstick"
    skincare = "skincare"
    eyeshadow = "eyeshadow"
    blush = "blush"
    concealer = "concealer"
    other = "other"


# ══════════════════════════════════════════
#  AUTH SCHEMAS
# ══════════════════════════════════════════

class RegisterRequest(BaseModel):
    full_name: str
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def password_length(cls, v):
        if len(v) < 6:
            raise ValueError("Password must be at least 6 characters")
        return v

    @field_validator("full_name")
    @classmethod
    def name_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Full name cannot be empty")
        return v.strip()


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
    full_name: str
    role: str


# ══════════════════════════════════════════
#  USER SCHEMAS
# ══════════════════════════════════════════

class UserOut(BaseModel):
    id: int
    full_name: str
    email: str
    role: str
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}

    @field_validator("role", mode="before")
    @classmethod
    def extract_role(cls, v):
        if hasattr(v, "value"):
            return v.value
        return v


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None


# ══════════════════════════════════════════
#  SKIN PROFILE SCHEMAS
# ══════════════════════════════════════════

class SkinProfileOut(BaseModel):
    id: int
    user_id: int
    monk_scale: Optional[int] = None
    ita_angle: Optional[float] = None
    skin_type: Optional[str] = None
    undertone: Optional[str] = None
    dominant_color: Optional[str] = None
    analyzed_at: datetime

    model_config = {"from_attributes": True}


# ══════════════════════════════════════════
#  PRODUCT SCHEMAS
# ══════════════════════════════════════════

class ProductCreate(BaseModel):
    name: str
    brand: str
    description: Optional[str] = None
    category: str
    price: float
    stock: int = 0
    image_url: Optional[str] = None
    shade_name: Optional[str] = None
    shade_hex: Optional[str] = None
    monk_min: Optional[int] = None
    monk_max: Optional[int] = None
    suitable_skin_types: Optional[List[str]] = None
    suitable_undertones: Optional[List[str]] = None

    @field_validator("price")
    @classmethod
    def price_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError("Price must be greater than 0")
        return v


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    brand: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    image_url: Optional[str] = None
    is_active: Optional[bool] = None
    monk_min: Optional[int] = None
    monk_max: Optional[int] = None
    suitable_skin_types: Optional[List[str]] = None
    suitable_undertones: Optional[List[str]] = None


class ProductOut(BaseModel):
    id: int
    name: str
    brand: str
    description: Optional[str] = None
    category: str
    price: float
    stock: int
    image_url: Optional[str] = None
    shade_name: Optional[str] = None
    shade_hex: Optional[str] = None
    monk_min: Optional[int] = None
    monk_max: Optional[int] = None
    suitable_skin_types: Optional[List] = None
    suitable_undertones: Optional[List] = None
    is_active: bool

    model_config = {"from_attributes": True}


class ProductWithScore(ProductOut):
    match_score: float
    match_reasons: List[str]
    match_mismatches: List[str] = []


# ══════════════════════════════════════════
#  CART SCHEMAS
# ══════════════════════════════════════════

class CartAddRequest(BaseModel):
    product_id: int
    quantity: int = 1

    @field_validator("quantity")
    @classmethod
    def quantity_positive(cls, v):
        if v < 1:
            raise ValueError("Quantity must be at least 1")
        return v


class CartItemOut(BaseModel):
    id: int
    product_id: int
    quantity: int
    product: ProductOut

    model_config = {"from_attributes": True}


class CartOut(BaseModel):
    items: List[CartItemOut]
    total: float
    item_count: int


# ══════════════════════════════════════════
#  ORDER SCHEMAS
# ══════════════════════════════════════════

class OrderItemOut(BaseModel):
    id: int
    product_id: Optional[int] = None
    name: str
    brand: str
    price: float
    quantity: int
    image_url: Optional[str] = None

    model_config = {"from_attributes": True}


class OrderOut(BaseModel):
    id: int
    user_id: int
    status: str
    payment_method: str
    payment_status: str
    subtotal: float
    delivery_fee: float
    total: float
    delivery_address: str
    phone: Optional[str] = None
    notes: Optional[str] = None
    esewa_ref_id: Optional[str] = None
    created_at: datetime
    items: List[OrderItemOut]

    model_config = {"from_attributes": True}

    @field_validator("status", "payment_method", "payment_status", mode="before")
    @classmethod
    def extract_enum(cls, v):
        if hasattr(v, "value"):
            return v.value
        return v


# ══════════════════════════════════════════
#  GENERAL RESPONSE
# ══════════════════════════════════════════

class MessageResponse(BaseModel):
    message: str
    success: bool = True