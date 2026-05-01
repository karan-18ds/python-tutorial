from fastapi import FastAPI
from fastapi import Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session , engine
import database_model
from sqlalchemy.orm import Session


app = FastAPI()


app.add_middleware(
 
   CORSMiddleware,
   allow_origins=["http://localhost:3000"],
   allow_methods=["*"]

)

database_model.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome to Telusko Trac"

products = [
    Product(id=1, name="Phone", description="Budget Phone", price=999, quantity=10),
    Product(id=2, name="Laptop", description="Budget Laptop", price=100, quantity=6),
    Product(id=3, name="Watch", description="Budget Watch", price=888, quantity=10),
    Product(id=2, name="Tablet", description="Budget Tablet", price=1000, quantity=6)
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()    
   

def init_db():
    db = session()
    count = db.query(database_model.Product).count

    if count == 0:
        for product in products:
            db.add(database_model.Product(**product.model_dump()))
        db.commit()

init_db()        

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
   db_products = db.query(database_model.Product).all()

   return db_products


@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        return db_product
    return "product not found"

@app.post("/products")
def add_product(product: Product, db: Session=Depends(get_db)):
    db.add(database_model.Product(**product.model_dump()))
    products.append(product)
    db.commit()
    return product


@app.put("/products")
def update_product(id: int, product:Product, db:Session = Depends(get_db)):
    db_product = db.query(database_model.Product).flter(database_model.Product.idd == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product updated"
    else:
        return "No product found"

    


@app.delete("/product")
def delete_product(id:int):
    
    db_product = db.query(database_model.Product).filter(database_model.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()

    else:
     return "Product Not Found"    
