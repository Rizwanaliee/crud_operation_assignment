from sqlalchemy.orm import Session
from . import models, schemas
from sqlalchemy import text


def create_product_with_audit(db: Session, product_in: schemas.ProductCreate):
    """Create product and create an audit row in a single transaction."""
    try:
        new_product = models.Product(
            name=product_in.name,
            brand=product_in.brand,
            description=product_in.description,
            status=product_in.status
        )
        db.add(new_product)
        db.flush()  # get new_product.id

        audit = models.ProductAudit(product_id=new_product.id, action="created")
        db.add(audit)
       
        db.commit()
        db.refresh(new_product)
        return new_product
    except Exception:
        db.rollback()
        raise


def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()



def get_products(db: Session, skip: int = 0, limit: int = 10, status: str = None):
    q = db.query(models.Product)
    if status:
        q = q.filter(models.Product.status == status)
    return q.offset(skip).limit(limit).all()



def update_product(db: Session, product: models.Product, product_in: schemas.ProductUpdate):
    for field, value in product_in.dict(exclude_unset=True).items():
        setattr(product, field, value)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def delete_product(db: Session, product: models.Product):
    db.delete(product)
    db.commit()
    return True


def count_by_status(db: Session):
    stmt = text("SELECT status, COUNT(*) as cnt FROM products GROUP BY status")
    res = db.execute(stmt)
    return [{"status": row[0], "count": row[1]} for row in res]
