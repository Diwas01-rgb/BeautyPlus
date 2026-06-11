# app/routers/skin.py
# Handles: Upload face photo, Run AI analysis, Get skin profile

import os
import uuid
from pathlib import Path
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.core.config import settings
from app.models.models import User, SkinProfile, SkinType, Undertone
from app.schemas.schemas import SkinProfileOut
from app.ai.skin_analyzer import analyze_image

router = APIRouter(prefix="/skin", tags=["Skin Analysis"])

# Only allow these image types
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_SIZE = 10 * 1024 * 1024  # 10MB


@router.post("/analyze", response_model=SkinProfileOut)
async def analyze_face(
    file: UploadFile = File(..., description="Upload a clear front-facing photo"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Upload your face photo.
    BeautyPlus will analyze your skin tone, skin type, and undertone.
    """

    # Check file type
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Only JPEG, PNG or WebP images are accepted."
        )

    # Read file and check size
    contents = await file.read()
    if len(contents) > MAX_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Image is too large. Maximum size is 10MB."
        )

    # Save image to uploads/faces folder
    save_folder = Path(settings.UPLOAD_DIR) / "faces"
    save_folder.mkdir(parents=True, exist_ok=True)

    file_extension = Path(file.filename).suffix or ".jpg"
    file_name = f"user_{current_user.id}_{uuid.uuid4().hex[:8]}{file_extension}"
    file_path = save_folder / file_name

    with open(file_path, "wb") as f:
        f.write(contents)

    # Run AI analysis
    try:
        result = analyze_image(str(file_path))
    except ValueError as e:
        # Delete the file if analysis fails
        file_path.unlink(missing_ok=True)
        raise HTTPException(status_code=422, detail=str(e))
    except Exception:
        file_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code=500,
            detail="Analysis failed. Please try again with a clearer photo."
        )

    # Save results to database
    profile = db.query(SkinProfile).filter(
        SkinProfile.user_id == current_user.id
    ).first()

    if profile:
        # Update existing profile
        profile.monk_scale = result["monk_scale"]
        profile.ita_angle = result["ita_angle"]
        profile.skin_type = SkinType(result["skin_type"])
        profile.undertone = Undertone(result["undertone"])
        profile.dominant_color = result["dominant_color"]
        profile.image_path = str(file_path)
    else:
        # Create new profile
        profile = SkinProfile(
            user_id=current_user.id,
            monk_scale=result["monk_scale"],
            ita_angle=result["ita_angle"],
            skin_type=SkinType(result["skin_type"]),
            undertone=Undertone(result["undertone"]),
            dominant_color=result["dominant_color"],
            image_path=str(file_path),
        )
        db.add(profile)

    db.commit()
    db.refresh(profile)
    return profile


@router.get("/profile", response_model=SkinProfileOut)
def get_my_skin_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get your saved skin analysis results"""
    profile = db.query(SkinProfile).filter(
        SkinProfile.user_id == current_user.id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="No skin profile found. Please upload a face photo first."
        )
    return profile