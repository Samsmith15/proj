
from fastapi import Depends ,  FastAPI 
from fastapi.middleware.cors import CORSMiddleware 
from model import product 
from database import session , engine 
import  database_models  
from sqlalchemy.orm import Session 

app = FastAPI()  

app.add_middleware(
    CORSMiddleware , 
    allow_origins = ["http://localhost:3000"] , 
    
    allow_headers = ["*"], 
    allow_methods = ["*"] 
)

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")


def greet():
    return "welcome to web"

products = [
    product( id = 100 , name = "phone " , discription = " a smart phone "  ,  price =  50000 , quantity =  50 ), 
    product( id =  300, name = " Laptop  " , discription =  " a smart  Laptop  " ,  price = 600000 ,  quantity = 40 ),
    product( id = 200 , name = "Ipad " , discription = " A big phone" , price =  50000 , quantity = 14  ) , 
    product( id = 400 , name = "Pen " , discription= " A writing object " , price = 50 , quantity= 100 ), 
    product( id = 500 , name = "keyboard "  , discription = " A typing object " , price = 2000 , quantity= 500  )
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


def init_db():
    db = session()
    try:
        count = db.query(database_models.product).count()
        if count == 0:
            for product  in products:
                db.add(database_models.product(**product.model_dump()))
            db.commit()
    finally:
        db.close()
        
        
init_db()    
    


@app.get("/products")

def get_all_products(db : Session = Depends(get_db)):
    db_products = db.query(database_models.product).all()
    
    
    return db_products

@app.get("/products/{id}")
def  get_product_by_id(id : int  , db : Session = Depends(get_db) ):
    
    db.product = db.query(database_models.product).filter(database_models.product.id == id ).first()
    if db.product:
        return db.product 
    
    return "Product not found " 

@app.post("/products") 

def post_product (product :product , db : Session = Depends(get_db) ):
    db.add(database_models.product(**product.model_dump())) 
    
    db.commit() 
    
    
    return product 

@app.put("/products")

def update_product(id : int, product: product , db : Session = Depends(get_db)):
    db_product = db.query(database_models.product).filter(database_models.product.id == id ).first()
    if db_product:
        
        db_product.name = product.name 
        db_product.discription = product.discription
        db_product.price = product.price 
        db_product.quantity = product.quantity 
        db.commit() 
        return "product updated successfully "
   
    else :
        return "product not fount "
@app.delete("/products/{id}") 

def delelte_product( id : int , db : Session = Depends(get_db)  ) :
    db_product = db.query(database_models.product).filter(database_models.product.id == id ).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully "
        
    else :
        return "Product not Found "
    