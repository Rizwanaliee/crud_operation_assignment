from fastapi import APIRouter, Depends, HTTPException, Query, status
from typing import List, Optional
from sqlalchemy.orm import Session
from .. import crud, schemas, models
from ..database import get_db

router = APIRouter(prefix="/products", tags=["products"])

@router.post("/", response_model=schemas.ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(product_in: schemas.ProductCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Product).filter(models.Product.name == product_in.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Product with this name already exists")
    return crud.create_product_with_audit(db, product_in)

@router.get("/", response_model=List[schemas.ProductOut])
def list_products(skip: int = 0, limit: int = 10, status: Optional[str] = Query(None), db: Session = Depends(get_db)):
    return crud.get_products(db, skip=skip, limit=limit, status=status)

@router.get("/{product_id}", response_model=schemas.ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = crud.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.put("/{product_id}", response_model=schemas.ProductOut)
def update_product(product_id: int, product_in: schemas.ProductUpdate, db: Session = Depends(get_db)):
    product = crud.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    # if new name conflicts
    if product_in.name and product_in.name != product.name:
        conflict = db.query(models.Product).filter(models.Product.name == product_in.name).first()
        if conflict:
            raise HTTPException(status_code=400, detail="Another product with this name exists")
    return crud.update_product(db, product, product_in)

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = crud.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    crud.delete_product(db, product)
    return None

@router.get("/total_products/count", response_model=List[dict])
def counts(db: Session = Depends(get_db)):
    return crud.count_by_status(db)
