from app.core.database import SessionLocal
from app.models.models import CartItem, User

db = SessionLocal()

print("=== ALL USERS ===")
users = db.query(User).all()
for u in users:
    print(f"User ID: {u.id} | Email: {u.email} | Role: {u.role}")
    items = db.query(CartItem).filter(CartItem.user_id == u.id).all()
    print(f"  Cart items: {len(items)}")
    for item in items:
        print(f"    CartItem ID: {item.id} | Product ID: {item.product_id} | Qty: {item.quantity}")

print("")
print("=== ALL CART ITEMS ===")
all_items = db.query(CartItem).all()
print(f"Total cart items in database: {len(all_items)}")
for item in all_items:
    print(f"  CartItem ID: {item.id} | User ID: {item.user_id} | Product ID: {item.product_id}")

db.close()
print("Done!")