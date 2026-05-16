from fastapi import FastAPI, HTTPException, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional

import models
import crud
import schemas
from database import engine, get_db

# ─── Create Tables in MySQL ───────────────────────────────────────────────────
models.Base.metadata.create_all(bind=engine)

# ─── FastAPI App ──────────────────────────────────────────────────────────────
app = FastAPI(
    title="Product Inventory System",
    description="""
    ## Product Inventory Management API
    
    A full backend application built with **FastAPI** and **MySQL**.
    
    ### Features:
    - Add new products to inventory
    - View all products with search and filter
    - Get single product details
    - Update product information
    - Delete products from inventory
    """,
    version="1.0.0",
    contact={
        "name": "Muhammad Abubakar",
        "github": "https://github.com/MuhaammadAbubakar"
    }
)


# ─── Root ─────────────────────────────────────────────────────────────────────
@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Welcome to Product Inventory System API",
        "docs": "/docs",
        "version": "1.0.0"
    }


# ─── CREATE Product ───────────────────────────────────────────────────────────
@app.post(
    "/products/",
    response_model=schemas.ProductResponse,
    status_code=201,
    tags=["Products"],
    summary="Add a new product"
)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    """
    Add a new product to the inventory with the following details:
    - **name**: Product name (required)
    - **description**: Product description (optional)
    - **category**: Product category (required)
    - **price**: Product price in PKR (must be > 0)
    - **quantity**: Stock quantity (must be >= 0)
    """
    return crud.create_product(db=db, product=product)


# ─── READ ALL Products ────────────────────────────────────────────────────────
@app.get(
    "/products/",
    response_model=List[schemas.ProductResponse],
    tags=["Products"],
    summary="Get all products"
)
def get_all_products(
    skip:     int            = Query(0,    ge=0,   description="Skip N records"),
    limit:    int            = Query(100,  ge=1,   description="Max records to return"),
    category: Optional[str] = Query(None,          description="Filter by category"),
    search:   Optional[str] = Query(None,          description="Search by name or description"),
    db: Session = Depends(get_db)
):
    """
    Retrieve all products. Supports:
    - **Pagination**: skip & limit
    - **Filter**: by category
    - **Search**: by name or description
    """
    products = crud.get_all_products(db, skip=skip, limit=limit, category=category, search=search)
    return products


# ─── READ ONE Product ─────────────────────────────────────────────────────────
@app.get(
    "/products/{product_id}",
    response_model=schemas.ProductResponse,
    tags=["Products"],
    summary="Get product by ID"
)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """Get a single product by its ID."""
    product = crud.get_product_by_id(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product with ID {product_id} not found")
    return product


# ─── UPDATE Product ───────────────────────────────────────────────────────────
@app.put(
    "/products/{product_id}",
    response_model=schemas.ProductResponse,
    tags=["Products"],
    summary="Update a product"
)
def update_product(product_id: int, product: schemas.ProductUpdate, db: Session = Depends(get_db)):
    """
    Update any field of a product. Only send the fields you want to change.
    """
    updated = crud.update_product(db, product_id, product)
    if not updated:
        raise HTTPException(status_code=404, detail=f"Product with ID {product_id} not found")
    return updated


# ─── DELETE Product ───────────────────────────────────────────────────────────
@app.delete(
    "/products/{product_id}",
    tags=["Products"],
    summary="Delete a product"
)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    """Remove a product from inventory by ID."""
    deleted = crud.delete_product(db, product_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Product with ID {product_id} not found")
    return {"message": f"Product with ID {product_id} deleted successfully"}
