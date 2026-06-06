from product import Product
from product_repository import ProductRepository


class ProductService:
    
    def __init__(self):
        self.productRepository=ProductRepository()
    
    def store(self):
        id=int(input('Enter product id\n'))
        description=input('Enter product description\n')
        manufacturingYear=input('Enter manufacturing year\n')
        price=float(input('Enter price\n'))
        product=Product(id, description, manufacturingYear, price)
        self.productRepository.store(product)
    
    def fetchAll(self):
        products=self.productRepository.fetchAll()
        if(len(products)>0):
            for product in products:
                print(product)
        else:
            print(products)   