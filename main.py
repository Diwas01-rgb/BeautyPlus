# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from app.core.database import Base, engine
from app.models import models

Base.metadata.create_all(bind=engine)
Path("uploads/faces").mkdir(parents=True, exist_ok=True)

app = FastAPI(
    title="BeautyPlus API",
    description="AI Powered Cosmetic Recommendation Platform",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

from app.routers import auth, skin, products, cart, orders, payment

app.include_router(auth.router)
app.include_router(skin.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(orders.router)
app.include_router(payment.router)


@app.get("/", tags=["Home"])
def home():
    return {
        "app": "BeautyPlus API",
        "version": "1.0.0",
        "status": "running",
        "message": "Welcome to BeautyPlus - AI Powered Beauty Recommendations",
        "docs": "Visit /docs to see all available API endpoints"
    }


@app.get("/health", tags=["Home"])
def health_check():
    return {"status": "healthy", "app": "BeautyPlus"}