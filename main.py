from fastapi import FastAPI
from models import *

app = FastAPI() 


@app.get("/") 

def greet():
    return "Welcome to the FastAPI world"


products = [
    Product(id = 1,name= "Phone",description="budget phone",price=99, quantity=10),
    Product(id =2,name="Laptop",description="gaming laptop",price=999, quantity=6),
    Product(id =5,name="Pen",description="A blue ink Pen",price=1.9, quantity=100),
    Product(id =6,name="Table",description="A wooden",price=199.99, quantity=20),

]

#fetching all the records
@app.get("/products")
def get_all_products():
    return products

#fetching single record
@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product           
    return "product is not found"

#adding a new product
@app.post("/product")
def add_product(product: Product):
    products.append(product)
    return product

# Update  a product

@app.put("/product")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product Added Successfully"
        
    return "No product found"

@app.delete("/product")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product Deleted Successfully"
        
    return "No product found"



