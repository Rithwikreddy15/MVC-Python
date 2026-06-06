class Product:
    def __init__(self, id, description, manufacturingYear, price):
        self.id=id
        self.description=description
        self.manufacturingYear=manufacturingYear
        self.price=price
    
    def __str__(self):
        return f'ID: {self.id}- Description: {self.description}- Manufacturing year: {self.manufacturingYear}- Price: {self.price}'