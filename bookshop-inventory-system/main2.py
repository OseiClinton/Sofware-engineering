#Sell books
#Restock books
#Check if stock is low

class Book:
    def __init__(self,title,author,price,quantity):
        self.title = title
        self.author = author
        self.price  = price 
        self.quantity = quantity

    def calculate_stock_value(self):
        return self.price * self.quantity
    
    def sell_book(self,amount):
        if amount <= self.quantity:
            self.quantity -= amount
            print(f"{amount} Book(s) sold sucessully")
        else:
            print("Not enough books in stock")
    def restock_books(self,amount):
        self.quantity += amount
        print(f"{amount} Book(s) added to stocks")

    def is_low_stock(self):
        if self.quantity < 10:
            print("Warning low stocks")
        else:
            print("print stock is okay")

    def display_info(self):
        print("\n====== BOOKS DETAILS ========")
        print(f"Book Title: {self.title}")
        print(f"Book Author: {self.author}")
        print(f"Book Price;  GHS {self.price :.2f}")
        print(f"Book Qunatity: {self.quantity}")
        print(f"Stock Value: GHS {self.calculate_stock_value():.2f}")


book1 = Book(
    "Python Programming",
    "CLINTON",
    120,
    500
)




book1.display_info()
book1.sell_book(5)
book1.display_info()
book1.restock_books(10)
book1.display_info()
book1.is_low_stock()



class Product:
    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_value(self):
        return self.price * self.quantity
    
    def sell_product(self,amount):
        if amount <= self.quantity:
            self.quantity -= amount
            print(f"{amount} product sold sucessfully")
        else:
            print("Not Enough Product")

    def low_stock(self):
        if self.quantity < 10:
            print("Warning: Stock is low")
        else:
            print ("Stock is okay now")

    def restock_product(self,amount):
        self.quantity += amount
        print(f"{amount} Product added to stock")

    def display_info(self):
        print("======== Product Details ========")
        print(f"Product Name: {self.name}")
        print(f"Product price: GHS {self.price}")
        print(f"Product Quantity: {self.quantity}")
        print(f"Stock Value: GHS {self.calculate_value()}")

product1 = Product(
    "Maize",
    120,
    5000
)
product1.display_info()
product1.sell_product(5)
product1.low_stock()
product1.restock_product(10)
