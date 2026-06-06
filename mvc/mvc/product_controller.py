#Controller layer
from product_service import ProductService

class ProductController:
    
    def __init__(self):
        self.productService=ProductService()
        
    def store(self):
        self.productService.store()
    
    def fetchAll(self):
        self.productService.fetchAll() 
    