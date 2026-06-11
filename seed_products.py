# seed_products.py
# Run: python seed_products.py

import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal
from app.models.models import Product, ProductCategory
from sqlalchemy import func

db = SessionLocal()

products = [

    # ══════════════════════════════════════════
    # FOUNDATIONS
    # ══════════════════════════════════════════
    Product(name="Luminous Silk Foundation", brand="Armani Beauty",
        description="Lightweight foundation with a natural luminous finish. Buildable coverage that looks like real skin. Infused with micro-fil technology for a second-skin feel.",
        category=ProductCategory.foundation, price=64.00, stock=50,
        image_url="https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=400",
        shade_name="1 - Porcelain", shade_hex="#F5E6D3", monk_min=1, monk_max=2,
        suitable_skin_types=["dry","normal"], suitable_undertones=["cool","neutral"]),

    Product(name="Luminous Silk Foundation", brand="Armani Beauty",
        description="Lightweight foundation with a natural luminous finish. Perfect hydration for dry skin types.",
        category=ProductCategory.foundation, price=64.00, stock=45,
        image_url="https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=400",
        shade_name="3 - Sand", shade_hex="#E8C9A0", monk_min=3, monk_max=4,
        suitable_skin_types=["dry","normal","combination"], suitable_undertones=["warm","neutral"]),

    Product(name="Luminous Silk Foundation", brand="Armani Beauty",
        description="Lightweight luminous foundation perfect for medium warm skin tones.",
        category=ProductCategory.foundation, price=64.00, stock=40,
        image_url="https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=400",
        shade_name="5 - Warm Beige", shade_hex="#C8956C", monk_min=5, monk_max=6,
        suitable_skin_types=["dry","normal","combination"], suitable_undertones=["warm","neutral"]),

    Product(name="Luminous Silk Foundation", brand="Armani Beauty",
        description="Rich coverage luminous foundation for deep skin tones.",
        category=ProductCategory.foundation, price=64.00, stock=35,
        image_url="https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=400",
        shade_name="9 - Deep Espresso", shade_hex="#5C3317", monk_min=8, monk_max=10,
        suitable_skin_types=["dry","normal","combination"], suitable_undertones=["warm","neutral"]),

    Product(name="Pro Filt'r Soft Matte Foundation", brand="Fenty Beauty",
        description="Full coverage matte foundation with a soft skin-like finish. Controls oil production all day. 40+ shades for all skin tones. Non-comedogenic and fragrance-free.",
        category=ProductCategory.foundation, price=38.00, stock=80,
        image_url="https://images.unsplash.com/photo-1583241475880-083f84372725?w=400",
        shade_name="110W - Light Warm", shade_hex="#F0D5B0", monk_min=1, monk_max=3,
        suitable_skin_types=["oily","combination"], suitable_undertones=["warm"]),

    Product(name="Pro Filt'r Soft Matte Foundation", brand="Fenty Beauty",
        description="Full coverage matte foundation. Oil-control formula perfect for oily skin types.",
        category=ProductCategory.foundation, price=38.00, stock=75,
        image_url="https://images.unsplash.com/photo-1583241475880-083f84372725?w=400",
        shade_name="240W - Medium Warm", shade_hex="#C8814A", monk_min=4, monk_max=6,
        suitable_skin_types=["oily","combination"], suitable_undertones=["warm"]),

    Product(name="Pro Filt'r Soft Matte Foundation", brand="Fenty Beauty",
        description="Full coverage matte foundation for deep skin tones. 24-hour wear.",
        category=ProductCategory.foundation, price=38.00, stock=65,
        image_url="https://images.unsplash.com/photo-1583241475880-083f84372725?w=400",
        shade_name="490N - Deep Neutral", shade_hex="#3D1F0D", monk_min=8, monk_max=10,
        suitable_skin_types=["oily","combination"], suitable_undertones=["neutral","warm"]),

    Product(name="Double Wear Stay-in-Place Foundation", brand="Estee Lauder",
        description="24-hour wear foundation with flawless matte finish. Stays perfect even in heat and humidity.",
        category=ProductCategory.foundation, price=52.00, stock=60,
        image_url="https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=400",
        shade_name="1C0 Shell - Fair Cool", shade_hex="#F5E0CC", monk_min=1, monk_max=2,
        suitable_skin_types=["oily","combination","normal"], suitable_undertones=["cool"]),

    Product(name="Double Wear Stay-in-Place Foundation", brand="Estee Lauder",
        description="24-hour wear matte foundation for medium warm skin tones.",
        category=ProductCategory.foundation, price=52.00, stock=55,
        image_url="https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=400",
        shade_name="3W1 Tawny - Medium Warm", shade_hex="#BA7D52", monk_min=5, monk_max=7,
        suitable_skin_types=["oily","combination","normal"], suitable_undertones=["warm"]),

    # ══════════════════════════════════════════
    # CONCEALERS
    # ══════════════════════════════════════════
    Product(name="Radiant Creamy Concealer", brand="NARS",
        description="Creamy buildable concealer that brightens and covers dark circles without creasing. Hydrating formula with vitamin E.",
        category=ProductCategory.concealer, price=32.00, stock=90,
        image_url="https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=400",
        shade_name="Chantilly - Fair Neutral", shade_hex="#F4E0CC", monk_min=1, monk_max=3,
        suitable_skin_types=["dry","normal","sensitive"], suitable_undertones=["neutral","cool"]),

    Product(name="Radiant Creamy Concealer", brand="NARS",
        description="Creamy buildable concealer for medium to deep skin tones.",
        category=ProductCategory.concealer, price=32.00, stock=85,
        image_url="https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=400",
        shade_name="Caramel - Medium Deep Warm", shade_hex="#A0693A", monk_min=6, monk_max=8,
        suitable_skin_types=["dry","normal","combination"], suitable_undertones=["warm"]),

    Product(name="Shape Tape Full Coverage Concealer", brand="Tarte",
        description="Ultra-creamy full coverage concealer with 24-hour wear. Contours and corrects blemishes and dark circles.",
        category=ProductCategory.concealer, price=30.00, stock=95,
        image_url="https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=400",
        shade_name="12N Fair Neutral", shade_hex="#F0D8C0", monk_min=1, monk_max=3,
        suitable_skin_types=["oily","combination"], suitable_undertones=["neutral"]),

    Product(name="Shape Tape Full Coverage Concealer", brand="Tarte",
        description="Full coverage 24-hour concealer for medium to tan skin tones.",
        category=ProductCategory.concealer, price=30.00, stock=80,
        image_url="https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=400",
        shade_name="38N Medium-Tan Neutral", shade_hex="#B07848", monk_min=5, monk_max=7,
        suitable_skin_types=["oily","combination"], suitable_undertones=["neutral","warm"]),

    # ══════════════════════════════════════════
    # LIPSTICKS
    # ══════════════════════════════════════════
    Product(name="Ruby Woo Lipstick", brand="MAC Cosmetics",
        description="Iconic blue-red retro matte lipstick universally flattering on all skin tones. Long-lasting matte formula.",
        category=ProductCategory.lipstick, price=22.00, stock=120,
        image_url="https://images.unsplash.com/photo-1586495777744-4e6232bf8c54?w=400",
        shade_name="Ruby Woo - Blue Red", shade_hex="#9B1B30", monk_min=1, monk_max=10,
        suitable_skin_types=["all"], suitable_undertones=["cool","neutral"]),

    Product(name="Velvet Teddy Lipstick", brand="MAC Cosmetics",
        description="Deep-tone beige matte lipstick. Perfect everyday nude for medium to deep skin tones.",
        category=ProductCategory.lipstick, price=22.00, stock=100,
        image_url="https://images.unsplash.com/photo-1586495777744-4e6232bf8c54?w=400",
        shade_name="Velvet Teddy - Beige Brown", shade_hex="#9E6B52", monk_min=4, monk_max=8,
        suitable_skin_types=["all"], suitable_undertones=["warm","neutral"]),

    Product(name="Mehr Lipstick", brand="MAC Cosmetics",
        description="Dirty rose with mauve undertone. Perfect pink-nude for fair to medium skin tones.",
        category=ProductCategory.lipstick, price=22.00, stock=110,
        image_url="https://images.unsplash.com/photo-1586495777744-4e6232bf8c54?w=400",
        shade_name="Mehr - Dirty Rose Mauve", shade_hex="#C4788A", monk_min=1, monk_max=5,
        suitable_skin_types=["all"], suitable_undertones=["cool","neutral"]),

    Product(name="Stunna Lip Paint Longwear", brand="Fenty Beauty",
        description="Long-wearing liquid lip color in a universally flattering red. Stays on all day without drying.",
        category=ProductCategory.lipstick, price=26.00, stock=130,
        image_url="https://images.unsplash.com/photo-1586495777744-4e6232bf8c54?w=400",
        shade_name="Uncensored - Universal Red", shade_hex="#C0392B", monk_min=1, monk_max=10,
        suitable_skin_types=["all"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Comfort Zone Lip Color", brand="Bobbi Brown",
        description="Creamy moisturizing lipstick with shea butter. Perfect nude shades for dry lips.",
        category=ProductCategory.lipstick, price=30.00, stock=85,
        image_url="https://images.unsplash.com/photo-1586495777744-4e6232bf8c54?w=400",
        shade_name="Nude Pink - Fair Skin Nude", shade_hex="#E8B4A0", monk_min=1, monk_max=4,
        suitable_skin_types=["dry","normal","sensitive"], suitable_undertones=["warm","neutral"]),

    # ══════════════════════════════════════════
    # BLUSH
    # ══════════════════════════════════════════
    Product(name="Orgasm Blush", brand="NARS",
        description="Iconic peachy-pink blush with golden shimmer. Universally flattering and buildable from subtle to bold.",
        category=ProductCategory.blush, price=34.00, stock=100,
        image_url="https://images.unsplash.com/photo-1631214524020-3c69d1b04c35?w=400",
        shade_name="Orgasm - Peachy Pink Gold", shade_hex="#E8917A", monk_min=1, monk_max=6,
        suitable_skin_types=["all"], suitable_undertones=["warm","neutral"]),

    Product(name="Laguna Bronzer Blush", brand="NARS",
        description="Sun-kissed bronzer blush for medium to deep skin tones wanting a natural warm glow.",
        category=ProductCategory.blush, price=34.00, stock=90,
        image_url="https://images.unsplash.com/photo-1631214524020-3c69d1b04c35?w=400",
        shade_name="Laguna - Bronze", shade_hex="#B5693A", monk_min=4, monk_max=9,
        suitable_skin_types=["all"], suitable_undertones=["warm"]),

    Product(name="Cheeky Blush Pale Pink", brand="Bobbi Brown",
        description="Natural flush blush in pale pink. Gentle buildable formula ideal for sensitive skin.",
        category=ProductCategory.blush, price=38.00, stock=75,
        image_url="https://images.unsplash.com/photo-1631214524020-3c69d1b04c35?w=400",
        shade_name="Pale Pink", shade_hex="#F0A8B0", monk_min=1, monk_max=3,
        suitable_skin_types=["sensitive","dry","normal"], suitable_undertones=["cool","neutral"]),

    # ══════════════════════════════════════════
    # EYESHADOW
    # ══════════════════════════════════════════
    Product(name="Naked3 Eyeshadow Palette", brand="Urban Decay",
        description="12 rose-toned neutrals from matte to shimmer. Flattering on fair to medium skin tones.",
        category=ProductCategory.eyeshadow, price=54.00, stock=60,
        image_url="https://images.unsplash.com/photo-1512207736890-6ffed8a84e8d?w=400",
        shade_name="Rose Neutrals Palette", shade_hex="#D4A0A0", monk_min=1, monk_max=5,
        suitable_skin_types=["all"], suitable_undertones=["cool","neutral"]),

    Product(name="Naked Heat Eyeshadow Palette", brand="Urban Decay",
        description="12 amber and rust-toned neutrals. Stunning on medium to deep skin tones with warm undertones.",
        category=ProductCategory.eyeshadow, price=54.00, stock=55,
        image_url="https://images.unsplash.com/photo-1512207736890-6ffed8a84e8d?w=400",
        shade_name="Warm Amber Palette", shade_hex="#C47840", monk_min=4, monk_max=10,
        suitable_skin_types=["all"], suitable_undertones=["warm"]),

    Product(name="Chocolate Bar Palette", brand="Too Faced",
        description="16 chocolate-inspired warm eyeshadows. Perfect for everyday and evening looks on medium skin tones.",
        category=ProductCategory.eyeshadow, price=49.00, stock=50,
        image_url="https://images.unsplash.com/photo-1512207736890-6ffed8a84e8d?w=400",
        shade_name="Warm Neutrals", shade_hex="#8B5E3C", monk_min=3, monk_max=8,
        suitable_skin_types=["all"], suitable_undertones=["warm","neutral"]),

    # ══════════════════════════════════════════
    # SKINCARE - CLEANSERS
    # ══════════════════════════════════════════
    Product(name="Hydrating Gentle Cleanser", brand="CeraVe",
        description="Gentle hydrating cleanser with 3 essential ceramides and hyaluronic acid. Cleans skin without disrupting the natural barrier. Non-comedogenic and fragrance-free.",
        category=ProductCategory.skincare, price=18.00, stock=150,
        image_url="https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400",
        suitable_skin_types=["dry","normal","sensitive"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Foaming Acne Cleanser", brand="La Roche-Posay",
        description="Foaming facial cleanser with salicylic acid that removes excess oil, unclogs pores, and helps prevent acne breakouts.",
        category=ProductCategory.skincare, price=22.00, stock=130,
        image_url="https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=400",
        suitable_skin_types=["oily","combination"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Rice Water Bright Cleanser", brand="The Face Shop",
        description="Brightening cleanser infused with rice water extract. Gently removes impurities while brightening dull skin.",
        category=ProductCategory.skincare, price=15.00, stock=100,
        image_url="https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=400",
        suitable_skin_types=["normal","combination","dry"], suitable_undertones=["warm","cool","neutral"]),

    # SERUMS
    Product(name="Niacinamide 10% + Zinc 1% Serum", brand="The Ordinary",
        description="High-strength niacinamide serum that reduces pore appearance, controls sebum, improves texture, and reduces blemishes. Best for oily acne-prone skin.",
        category=ProductCategory.skincare, price=14.00, stock=200,
        image_url="https://images.unsplash.com/photo-1617897903246-719242758050?w=400",
        suitable_skin_types=["oily","combination"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Vitamin C 23% + HA Spheres 2%", brand="The Ordinary",
        description="High-strength vitamin C serum that brightens dark spots, evens skin tone, and provides antioxidant protection. Reduces hyperpigmentation visibly.",
        category=ProductCategory.skincare, price=20.00, stock=150,
        image_url="https://images.unsplash.com/photo-1625772452859-1c03d5bf1137?w=400",
        suitable_skin_types=["normal","dry","combination"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Hyaluronic Acid 2% + B5", brand="The Ordinary",
        description="Deep hydration serum with 3 forms of hyaluronic acid. Plumps and moisturizes dehydrated skin for 24 hours. Suitable for sensitive skin.",
        category=ProductCategory.skincare, price=12.00, stock=220,
        image_url="https://images.unsplash.com/photo-1570194065650-d99fb4ee7694?w=400",
        suitable_skin_types=["dry","sensitive","normal"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="AHA 30% + BHA 2% Peeling Solution", brand="The Ordinary",
        description="10-minute exfoliating facial. Alpha and beta hydroxy acids improve skin radiance and reduce visible blemishes. Not for sensitive skin.",
        category=ProductCategory.skincare, price=16.00, stock=120,
        image_url="https://images.unsplash.com/photo-1570194065650-d99fb4ee7694?w=400",
        suitable_skin_types=["oily","combination","normal"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Snail Mucin 96% Power Essence", brand="COSRX",
        description="96% snail secretion filtrate that repairs damaged skin, fades acne scars, deeply hydrates, and soothes irritation. Works for all skin types.",
        category=ProductCategory.skincare, price=25.00, stock=140,
        image_url="https://images.unsplash.com/photo-1570194065650-d99fb4ee7694?w=400",
        suitable_skin_types=["sensitive","combination","normal","dry"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Retinol 0.3% Night Serum", brand="CeraVe",
        description="Gentle retinol serum that reduces fine lines, improves skin texture, and evens skin tone overnight. With ceramides to prevent dryness.",
        category=ProductCategory.skincare, price=26.00, stock=100,
        image_url="https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400",
        suitable_skin_types=["normal","combination"], suitable_undertones=["warm","cool","neutral"]),

    # MOISTURIZERS
    Product(name="Oil-Free Daily Moisturizer", brand="Neutrogena",
        description="Lightweight oil-free moisturizer that provides 24-hour hydration without clogging pores. Perfect daily moisturizer for oily skin.",
        category=ProductCategory.skincare, price=16.00, stock=160,
        image_url="https://images.unsplash.com/photo-1571781926291-c477ebfd024b?w=400",
        suitable_skin_types=["oily","combination"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Moisture Surge 100H Hydrator", brand="Clinique",
        description="Intense hydrating gel-cream with activated aloe water. Provides 100 hours of continuous hydration. Non-greasy for dry skin.",
        category=ProductCategory.skincare, price=42.00, stock=110,
        image_url="https://images.unsplash.com/photo-1612817288484-6f916006741a?w=400",
        suitable_skin_types=["dry","sensitive"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Ceramide Repair Moisturizer", brand="Dr. Jart+",
        description="Rich ceramide cream that restores the skin barrier, locks in moisture for 72 hours, and reduces sensitivity.",
        category=ProductCategory.skincare, price=38.00, stock=90,
        image_url="https://images.unsplash.com/photo-1625772452859-1c03d5bf1137?w=400",
        suitable_skin_types=["dry","sensitive"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Dramatically Different Moisturizing Lotion", brand="Clinique",
        description="Balances combination skin with oil-free hydration. Controls shine in T-zone while moisturizing dry patches.",
        category=ProductCategory.skincare, price=32.00, stock=120,
        image_url="https://images.unsplash.com/photo-1570194065650-d99fb4ee7694?w=400",
        suitable_skin_types=["combination","normal"], suitable_undertones=["warm","cool","neutral"]),

    # SUNSCREENS
    Product(name="Invisible SPF 50+ Sunscreen", brand="Supergoop!",
        description="Lightweight invisible broad-spectrum SPF 50+. No white cast on all skin tones including dark skin. Daily essential.",
        category=ProductCategory.skincare, price=36.00, stock=150,
        image_url="https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400",
        suitable_skin_types=["oily","combination","normal","sensitive","dry"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Anthelios SPF 60 Sunscreen", brand="La Roche-Posay",
        description="Broad-spectrum SPF 60 for sensitive skin. Melts into skin without residue. Tested on eczema-prone skin.",
        category=ProductCategory.skincare, price=34.00, stock=130,
        image_url="https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=400",
        suitable_skin_types=["sensitive","normal","dry"], suitable_undertones=["warm","cool","neutral"]),

    # TONERS
    Product(name="AHA BHA Exfoliating Toner", brand="COSRX",
        description="Gentle AHA/BHA toner that exfoliates dead skin, unclogs pores, removes blackheads, and smooths skin texture.",
        category=ProductCategory.skincare, price=20.00, stock=120,
        image_url="https://images.unsplash.com/photo-1570194065650-d99fb4ee7694?w=400",
        suitable_skin_types=["oily","combination"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Hydrating Rose Toner", brand="Fresh",
        description="Alcohol-free rose water toner that hydrates, soothes, and preps skin. Reduces redness in sensitive skin.",
        category=ProductCategory.skincare, price=28.00, stock=90,
        image_url="https://images.unsplash.com/photo-1617897903246-719242758050?w=400",
        suitable_skin_types=["dry","sensitive","normal"], suitable_undertones=["warm","cool","neutral"]),

    # MASKS
    Product(name="Jeju Volcanic Pore Clay Mask", brand="Innisfree",
        description="Deep-cleansing volcanic ash clay mask that absorbs excess sebum, unclogs pores, and minimizes pore size. Perfect weekly treatment.",
        category=ProductCategory.skincare, price=24.00, stock=85,
        image_url="https://images.unsplash.com/photo-1515377905703-c4788e51af15?w=400",
        suitable_skin_types=["oily","combination"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Water Sleeping Mask", brand="Laneige",
        description="Overnight sleeping mask that intensely hydrates with mineral water. Wake up with plump glowing skin.",
        category=ProductCategory.skincare, price=30.00, stock=80,
        image_url="https://images.unsplash.com/photo-1570194065650-d99fb4ee7694?w=400",
        suitable_skin_types=["dry","normal","sensitive"], suitable_undertones=["warm","cool","neutral"]),

    # SPOT TREATMENTS
    Product(name="Acne Spot Treatment 2.5% BP", brand="Paula's Choice",
        description="Fast-acting benzoyl peroxide spot treatment that kills acne bacteria, reduces redness, and clears breakouts overnight.",
        category=ProductCategory.skincare, price=18.00, stock=110,
        image_url="https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=400",
        suitable_skin_types=["oily","combination"], suitable_undertones=["warm","cool","neutral"]),

    Product(name="Dark Spot Corrector Serum", brand="Murad",
        description="Targeted dark spot corrector with tranexamic acid and niacinamide. Fades post-acne marks, sun spots, and uneven pigmentation.",
        category=ProductCategory.skincare, price=35.00, stock=95,
        image_url="https://images.unsplash.com/photo-1625772452859-1c03d5bf1137?w=400",
        suitable_skin_types=["oily","combination","normal","dry"], suitable_undertones=["warm","cool","neutral"]),
]


def seed():
    try:
        existing = db.query(Product).count()
        if existing > 0:
            print(f"Found {existing} existing products. Clearing...")
            db.query(Product).delete()
            db.commit()

        db.add_all(products)
        db.commit()

        total = db.query(Product).count()
        print(f"\n✅ Successfully seeded {total} products!\n")

        counts = db.query(Product.category, func.count(Product.id)).group_by(Product.category).all()
        print("Products by category:")
        for cat, count in counts:
            cat_name = cat.value if hasattr(cat, "value") else str(cat)
            print(f"  {cat_name:<15} {count} products")

    except Exception as e:
        db.rollback()
        print(f"Error: {e}")
        import traceback; traceback.print_exc()
    finally:
        db.close()


if __name__ == "__main__":
    seed()