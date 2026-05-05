from fastapi import FastAPI, Depends
from database import Base, engine, SessionLocal
from sqlalchemy.orm import Session
from models import ProductTable, Product

app = FastAPI()

# Global dependency to get database session so this is kind of depedency injection so let's say below we've the get_products method so in this fastAPI will inject this get_db method because the get_products method require the db connection and that connection will be provided by this get_db method so that's the dependency injection done by fastAPI

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ----------------------------------------BASIC CRUD OPERATIONS----------------------------------------
# products = [
#     Product(id=1, name="Laptop", price=999.99),
#     Product(id=2, name="Phone", price=599.99),
#     Product(id=3, name="Tablet", price=299.99)
# ]

# @app.get("/")
# def read_root():
#     return {"Hello": "World"}

# @app.get("/products")
# def get_products():
#      return products
    

# @app.get("/products/{product_id}")   # curly braces instead of colon
# def get_product(product_id: int):
#     for product in products:
#         if product.id == product_id:
#             return product
#     return {"error": "Product not found"}

# @app.get("/ping")
# def ping():
#     return {"status": "ok"}

# @app.get("/search")
# def search(name: str):           # ?name=phone  → FastAPI picks it up
#     return {"searching_for": name}

# With optional query param + default value:
# @app.get("/search")
# def search(name: str = ""):      # like: const name = req.query.name || ""
#     return {"searching_for": name}

# @app.post("/products")    
# def create_product(product: Product):
#     products.append(product)
#     return product

# @app.delete("/products/{product_id}")
# def delete_product(product_id: int):
#     for product in products:
#         if product.id == product_id:
#             products.remove(product)
#             return {"message": "Product deleted"}
#     return {"error": "Product not found"}

# @app.put("/products/{product_id}")
# def update_product(product_id: int, product: Product):
#     for i, p in enumerate(products):
#         if p.id == product_id:
#             products[i] = product
#             return product
#     return {"error": "Product not found"}
    


# That's it. No res.json(), no return res.send(). Just return a dict and FastAPI converts it to JSON.


#   Depends(get_db) — what it does

#   def get_products(db: Session = Depends(get_db)):

#   Depends(get_db) tells FastAPI — "before running this route, run get_db first and give me whatever it yielded".

#   So FastAPI:
#   1. Calls get_db()
#   2. Gets the db session from the yield
#   3. Passes it into your route as the db parameter
#   4. After the route finishes, goes back to get_db and runs the finally

@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    return db.query(ProductTable).all()


# def create_product(product: Product, db: Session = Depends(get_db)) the product:Product is the request body we're doing the validation kind of joi or zod the Product is the schema validation that we've already create then the session fastApi dependency injection we're getting the db for use it kind of middleware.

@app.post("/create-product")
def create_product(product: Product, db: Session = Depends(get_db)):
    db_product = ProductTable(id=product.id, name=product.name, price=product.price)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

#  Get single product
@app.get("/product/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    return db.query(ProductTable).filter(ProductTable.id == product_id).first()

@app.delete("/product/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(ProductTable).filter(ProductTable.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(product)
    db.commit()
    return {"message": "Product deleted"}

@app.update("/product/{product_id}")
def update_product(product_id: int, product: Product, db: Session = Depends(get_db)):
    product = db.query(ProductTable).filter(ProductTable.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    product.name = product.name
    product.price = product.price
    db.commit()
    db.refresh(product)
    return product    

# create all tables and make connections
Base.metadata.create_all(bind=engine)

