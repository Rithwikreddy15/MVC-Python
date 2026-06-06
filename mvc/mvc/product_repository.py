# class ProductRepository:
#     def __init__(self):
#         self.products=[]
    
#     def store(self, product):
#         self.products.append(product)
        
#     def fetchAll(self):
#         return self.products
    
#     def fetchById(self,id):
#         for product in self.products:
#             if product['id']==id:
#                 return product
#         return 'Product not found'        

class ProductRepository:
    def __init__(self):
        self.products=[]
    
    def store(self, product):
        self.products.append(product)
        
    def fetchAll(self):
        return self.products
    
    def fetchById(self,id):
        for product in self.products:
            if product['id']==id:
                return product
        return 'Product not found' 
    