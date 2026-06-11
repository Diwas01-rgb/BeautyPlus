# app/ai/recommender.py

from sqlalchemy.orm import Session
from app.models.models import Product, SkinProfile


def score_one_product(product, profile):
    """
    Score a product 0-100 based on skin profile match.
    Returns (score, reasons, mismatches)
    """
    score = 0.0
    reasons = []
    mismatches = []

    # ── SHADE MATCH (50 points) ──────────────────────────
    if profile.monk_scale and product.monk_min and product.monk_max:
        if product.monk_min <= profile.monk_scale <= product.monk_max:
            score += 50
            reasons.append(f"Perfect shade match for your skin tone (Monk {profile.monk_scale})")
        else:
            distance = min(
                abs(profile.monk_scale - product.monk_min),
                abs(profile.monk_scale - product.monk_max)
            )
            partial = max(0, 50 - (distance * 12))
            score += partial
            if partial >= 25:
                reasons.append(f"Close shade match for your skin tone")
            else:
                mismatches.append(f"Shade may not perfectly match your skin tone (Monk {profile.monk_scale})")
    else:
        score += 50
        reasons.append("Works for all skin tones")

    # ── SKIN TYPE MATCH (30 points) ──────────────────────
    if profile.skin_type and product.suitable_skin_types:
        skin_str = profile.skin_type.value if hasattr(profile.skin_type, "value") else str(profile.skin_type)
        suitable = [s.lower() for s in product.suitable_skin_types]
        if skin_str.lower() in suitable:
            score += 30
            reasons.append(f"Formulated for {skin_str} skin")
        elif "all" in suitable:
            score += 30
            reasons.append("Suitable for all skin types")
        else:
            score += 5
            mismatches.append(f"Not specifically formulated for {skin_str} skin")
    else:
        score += 30
        reasons.append("Suitable for all skin types")

    # ── UNDERTONE MATCH (20 points) ──────────────────────
    if profile.undertone and product.suitable_undertones:
        undertone_str = profile.undertone.value if hasattr(profile.undertone, "value") else str(profile.undertone)
        suitable = [u.lower() for u in product.suitable_undertones]
        if undertone_str.lower() in suitable:
            score += 20
            reasons.append(f"Complements your {undertone_str} undertone")
        elif "neutral" in suitable:
            score += 10
            reasons.append("Neutral tones work with your undertone")
        else:
            mismatches.append(f"May not suit your {undertone_str} undertone perfectly")
    else:
        score += 20
        reasons.append("Versatile for all undertones")

    # Fallback if no reasons
    if not reasons:
        reasons.append("Generally suitable product")

    return round(score, 1), reasons, mismatches


def get_recommendations(db: Session, profile: SkinProfile, category=None, limit=12):
    """
    Score all active in-stock products and return top matches.
    """
    query = db.query(Product).filter(
        Product.is_active == True,
        Product.stock > 0
    )
    if category:
        query = query.filter(Product.category == category)

    all_products = query.all()

    scored = []
    for product in all_products:
        match_score, reasons, mismatches = score_one_product(product, profile)
        scored.append({
            "product": product,
            "match_score": match_score,
            "match_reasons": reasons,
            "match_mismatches": mismatches,
        })

    scored.sort(key=lambda x: x["match_score"], reverse=True)
    return scored[:limit]