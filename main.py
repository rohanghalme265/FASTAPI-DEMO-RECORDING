from fastapi import FastAPI
from models import Product
from database import session, engine
import database_models

app = FastAPI()


@app.get("/")
def greet():
    return "Welcome to Sinhgad Collage"

products = [
    Product(id = 1, name = "Phone", description = "A smartphone", price = 250.99, quantity = 30),
    Product(id = 2, name = "Laptop", description = "A Powerfull Laptop", price = 500.87, quantity = 50),
    Product(id = 3, name = "Pen", description = "A Blue ink Pen", price = 99.99, quantity = 500),
    Product(id = 4, name = "Bike", description = "A 310cc Bike", price = 9999.99, quantity = 10),
    Product(id = 5, name = "Table", description = "A red Table", price = 20.99, quantity = 1000)

]

@app.get("/products")
def get_all_product():
    db = session()
    db.query()
    return products

@app.get("/products/{id}")
def get_products_by_id(id : int):
    for product in products:
        if product.id == id:
            return product
        
    return "product not found"

@app.post("/product")
def add_product(product : Product):
    products.append(product)
    return product

@app.put("/product")
def update_product(id : int, product : Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product Updated Successfully"
        
    return "No Product Found"

@app.delete("/product")
def delete_product(id : int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product Deleted"
        
    return "Product Not Found"









