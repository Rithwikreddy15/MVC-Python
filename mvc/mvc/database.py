//db_connection.py
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker, declarative_base

engine = create_engine("mysql://root:root@localhost:3306/mydbms", echo=True)
Session=sessionmaker(engine)
Base=declarative_base()

//product.py
#'Product' is entity

from sqlalchemy import create_engine, String, Integer, Column, Float
from db_connection import Base, engine

class Product(Base):
    __tablename__ = "product"
     
    id=Column(Integer, primary_key=True)        #SQLAlchemy uses it as auto increment field
    description= Column(String(250))
    manufacturingYear=Column(String(250))
    price = Column(Float)
    
    def __str__(self):
        return f"<Product(ID='{self.id}',Description='{self.description}', Manufacturing Year='{self.manufacturingYear}', Price='{self.price}')>"

    # def __repr__(self):
    #     return f"<Product(ID='{self.id}',Description='{self.description}', Manufacturing Year='{self.manufacturingYear}', Price='{self.price}')>"

# Table creation 
Base.metadata.create_all(engine)

//product_repository.py
#Repository layer
from product import Product
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker
from db_connection import engine, Base

class ProductRepository:
    def __init__(self):
        Base.metadata.create_all(engine)
        Session=sessionmaker(bind=engine)
        self.session=Session()

    def store(self, product):
        self.session.add(product)
        self.session.commit()    # To save the object
        self.session.close()

        
    def fetchAll(self):
        products=self.session.query(Product).all()     
        self.session.close()
        return products
    
    def fetchById(self,id):
        product=self.session.query(Product).filter_by(id=id).first()
        self.session.close()
        return product
        
//product_service.py
#Service layer
from product import Product
from product_repository import ProductRepository


class ProductService:
    
    def __init__(self):
        self.productRepository=ProductRepository()
    
    def store(self, product):
        self.productRepository.store(product)
        
    def fetchAll(self):
        return self.productRepository.fetchAll()
    
    def fetchById(self,id):
        return self.productRepository.fetchById(id)
    
//product_controller.py
#Controller layer
from product_service import ProductService
from product import Product

class ProductController:
    
    def __init__(self):
        self.productService=ProductService()
        
    def store(self):
        id=int(input('Enter product id\n'))
        description=input('Enter product description\n')
        manufacturingYear=input('Enter manufacturing year\n')
        price=float(input('Enter price\n'))
        product = Product(
            id=id,
            description=description,
            manufacturingYear=manufacturingYear,
            price=price
        )
        self.productService.store(product)
    
    def fetchAll(self):
        products=self.productService.fetchAll()
        if(len(products)>0):
            for product in products:
                print(product)
        else:
            print('No product available')       
            
    def fetchById(self):         
        id=int(input('Enter product id\n'))
        product=self.productService.fetchById(id)
        if product:
            print(product)
        else:
            print('Product not found')    