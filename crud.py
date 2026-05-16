from sqlalchemy.orm import Session
from sqlalchemy import or_
from models import Product
from schemas import ProductCreate, ProductUpdate
from typing import List, Optional


# ─── CREATE ───────────────────────────────────────────────────────────────────
def create_product(db: Session, product: ProductCreate) -> Product:
    new_product = Product(**product.dict())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product


# ─── READ ALL ─────────────────────────────────────────────────────────────────
def get_all_products(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    category: Optional[str] = None,
    search: Optional[str] = None
) -> List[Product]:
    query = db.query(Product)

    if category:
        query = query.filter(Product.category == category)

    if search:
        query = query.filter(
            or_(
                Product.name.ilike(f"%{search}%"),
                Product.description.ilike(f"%{search}%")
            )
        )

    return query.offset(skip).limit(limit).all()


# ─── READ ONE ─────────────────────────────────────────────────────────────────
def get_product_by_id(db: Session, product_id: int) -> Optional[Product]:
    return db.query(Product).filter(Product.id == product_id).first()


# ─── UPDATE ───────────────────────────────────────────────────────────────────
def update_product(db: Session, product_id: int, product_data: ProductUpdate) -> Optional[Product]:
    product = get_product_by_id(db, product_id)
    if not product:
        return None

    update_data = product_data.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)
    return product


# ─── DELETE ───────────────────────────────────────────────────────────────────
def delete_product(db: Session, product_id: int) -> bool:
    product = get_product_by_id(db, product_id)
    if not product:
        return False

    db.delete(product)
    db.commit()
    return True
