# app/routers/payment.py
# Handles eSewa payment integration

import base64
import json
import hmac
import hashlib
import httpx
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.models import User, Order, PaymentStatus
from pydantic import BaseModel
import os

router = APIRouter(prefix="/payment", tags=["Payment"])

# eSewa sandbox credentials (replace with live in production)
ESEWA_SECRET_KEY = os.getenv("ESEWA_SECRET_KEY", "8gBm/:&EnhH.1/q")
ESEWA_PRODUCT_CODE = os.getenv("ESEWA_PRODUCT_CODE", "EPAYTEST")
ESEWA_VERIFY_URL = "https://rc-epay.esewa.com.np/api/epay/transaction/status/"


class EsewaInitiateRequest(BaseModel):
    order_id: int


class EsewaVerifyRequest(BaseModel):
    encoded_data: str


def generate_esewa_signature(message: str, secret: str) -> str:
    """Generate HMAC-SHA256 signature for eSewa"""
    key = secret.encode("utf-8")
    msg = message.encode("utf-8")
    signature = hmac.new(key, msg, hashlib.sha256).digest()
    return base64.b64encode(signature).decode("utf-8")


@router.post("/esewa/initiate")
def initiate_esewa_payment(
    payload: EsewaInitiateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Initiate eSewa payment for an order"""
    order = db.query(Order).filter(
        Order.id == payload.order_id,
        Order.user_id == current_user.id
    ).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found.")

    transaction_uuid = f"BP-{order.id}-{current_user.id}"
    amount = str(order.total)
    tax_amount = "0"
    total_amount = amount
    product_delivery_charge = "0"
    product_service_charge = "0"

    # Build signature
    message = f"total_amount={total_amount},transaction_uuid={transaction_uuid},product_code={ESEWA_PRODUCT_CODE}"
    signature = generate_esewa_signature(message, ESEWA_SECRET_KEY)

    return {
        "amount": amount,
        "tax_amount": tax_amount,
        "total_amount": total_amount,
        "transaction_uuid": transaction_uuid,
        "product_code": ESEWA_PRODUCT_CODE,
        "product_service_charge": product_service_charge,
        "product_delivery_charge": product_delivery_charge,
        "success_url": "http://localhost:5174/payment/success",
        "failure_url": "http://localhost:5174/payment/failure",
        "signed_field_names": "total_amount,transaction_uuid,product_code",
        "signature": signature,
        "esewa_payment_url": "https://rc-epay.esewa.com.np/api/epay/main/v2/form",
    }


@router.post("/esewa/verify")
async def verify_esewa_payment(
    payload: EsewaVerifyRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Verify eSewa payment after redirect"""
    try:
        decoded = base64.b64decode(payload.encoded_data).decode("utf-8")
        data = json.loads(decoded)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid payment data.")

    transaction_uuid = data.get("transaction_uuid", "")
    status = data.get("status", "")

    # Extract order_id from transaction_uuid (BP-{order_id}-{user_id})
    try:
        parts = transaction_uuid.split("-")
        order_id = int(parts[1])
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid transaction reference.")

    order = db.query(Order).filter(
        Order.id == order_id,
        Order.user_id == current_user.id
    ).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found.")

    if status == "COMPLETE":
        order.payment_status = PaymentStatus.paid
        order.esewa_ref_id = data.get("ref_id", "")
        db.commit()
        return {"success": True, "message": "Payment verified successfully.", "order_id": order_id}
    else:
        order.payment_status = PaymentStatus.failed
        db.commit()
        raise HTTPException(status_code=400, detail="Payment was not successful.")