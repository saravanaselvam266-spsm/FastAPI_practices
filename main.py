from fastapi import FastAPI,Depends
from models import Product
from database import session, engine 
import database_models 
from sqlalchemy.orm import Session

app = FastAPI() 

database_models.Base.metadata.create_all(bind=engine)

@app.get("/") 

def greet():
    return "Welcome to the FastAPI world"


products = [
    Product(id = 1,name= "Phone",description="budget phone",price=99, quantity=10),
    Product(id =2,name="Laptop",description="gaming laptop",price=999, quantity=6),
    Product(id =5,name="Pen",description="A blue ink Pen",price=1.9, quantity=100),
    Product(id =6,name="Table",description="A wooden",price=199.99, quantity=20),

]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()

    count = db.query(database_models.Product).count



    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))

    db.commit()

init_db()

#fetching all the records
@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    # # db connection
    # db = session()
    # db.query  
    # # Query
    db_products = db.query(database_models.Product).all()

    return db_products

#fetching single record
@app.get("/product/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    # for product in products:
    if db_product:
        return db_product           
    return "product is not found"

#adding a new product
@app.post("/products")
def add_product(product: Product, db : Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

# Update  a product

@app.put("/products/{id}")
def update_product(id: int, product: Product, db : Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name  
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product updated"
    else:
        return "No product found"

@app.delete("/products/{id}")
def delete_product(id: int, db : Session = Depends(get_db)):
            db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
            if db_product :
                db.delete(db_product)
                db.commit()  
                return "Product Deleted Successfully"
            else:
                return "No product found"





