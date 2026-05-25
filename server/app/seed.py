"""
Seed script — populates dummy Users and Products.

Usage:
    python seed.py

Requirements (add to your project if missing):
    pip install passlib[bcrypt] faker
"""

from app.database import Base, engine, SessionLocal
from app.models import Product, User

from faker import Faker
from passlib.context import CryptContext

fake = Faker()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# ── Config ────────────────────────────────────────────────────────────────────
NUM_USERS = 5
PRODUCTS_PER_USER = 4  # each user gets this many products

SAMPLE_PRODUCTS = [
    ("Wireless Headphones", "Premium noise-cancelling over-ear headphones", 129.99),
    ("Mechanical Keyboard", "Compact TKL keyboard with Cherry MX switches", 89.99),
    ("USB-C Hub", "7-in-1 hub with HDMI, USB 3.0, and PD charging", 49.99),
    ("Webcam 1080p", "Full HD webcam with built-in microphone", 74.99),
    ("Monitor Stand", "Adjustable aluminum monitor riser with storage", 39.99),
    ("LED Desk Lamp", "Touch-dimming lamp with wireless charging base", 34.99),
    ("Laptop Sleeve", "Water-resistant neoprene sleeve for 15\" laptops", 19.99),
    ("Portable SSD", "500 GB USB-C external solid state drive", 64.99),
    ("Smart Plug", "Wi-Fi enabled outlet with energy monitoring", 14.99),
    ("Cable Organiser", "Silicone clips and velcro ties bundle", 9.99),
    ("Ergonomic Mouse", "Vertical mouse for wrist-friendly use", 44.99),
    ("Screen Cleaner Kit", "Microfibre cloth and spray solution set", 7.99),
    ("Phone Stand", "Adjustable aluminium desk phone holder", 12.99),
    ("Drawing Tablet", "6×4 inch pen tablet for digital illustration", 59.99),
    ("Streaming Mic", "Cardioid USB condenser microphone", 99.99),
    ("Gaming Chair Mat", "120×90 cm PVC floor protector", 29.99),
    ("Desk Organiser", "5-slot bamboo desktop storage unit", 24.99),
    ("Blue Light Glasses", "Anti-glare lenses in matte black frames", 17.99),
    ("Power Bank 20K", "20,000 mAh dual-port portable charger", 39.99),
    ("Travel Adapter", "Universal adapter with 4 USB ports", 22.99),
]


# ── Helpers ───────────────────────────────────────────────────────────────────
def make_user(index: int) -> User:
    first = fake.first_name()
    last = fake.last_name()
    return User(
        email=f"{first.lower()}.{last.lower()}{index}@{fake.free_email_domain()}",
        username=f"{first.lower()}{last.lower()}{index}",
        hashed_password=pwd_context.hash("password123"),
    )


def make_product(owner_id: int, offset: int) -> Product:
    name, description, base_price = SAMPLE_PRODUCTS[offset % len(SAMPLE_PRODUCTS)]
    # slight price variation per user so data isn't identical
    price = round(base_price + fake.pyfloat(min_value=-5, max_value=5, right_digits=2), 2)
    return Product(
        name=name,
        description=description,
        price=max(0.99, price),
        stock=fake.random_int(min=0, max=200),
        image_url=f"https://picsum.photos/seed/{name.replace(' ', '')}/400/300",
        owner_id=owner_id,
    )


# ── Main ──────────────────────────────────────────────────────────────────────
def seed():
    # Create tables if they don't exist yet (safe to run on existing DBs too)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        # Skip if data already present
        if db.query(User).count() > 0:
            print("Database already has users — skipping seed.")
            return

        users = [make_user(i) for i in range(1, NUM_USERS + 1)]
        db.add_all(users)
        db.flush()  # get auto-generated IDs without committing

        products = []
        for u_idx, user in enumerate(users):
            for p_idx in range(PRODUCTS_PER_USER):
                products.append(make_product(user.id, u_idx * PRODUCTS_PER_USER + p_idx))

        db.add_all(products)
        db.commit()

        print(f"✓ Seeded {len(users)} users and {len(products)} products.")
        for user in users:
            print(f"  • {user.username} ({user.email})  password: password123")

    except Exception as exc:
        db.rollback()
        raise exc
    finally:
        db.close()


if __name__ == "__main__":
    seed()