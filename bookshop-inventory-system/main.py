# Bookshop Inventory Management System.
class Book:
    def __init__(self,title,author,price,quantity):
        self.title = title
        self.author = author
        self.price = price
        self.quantity = quantity


    def calculate_stock_value(self):
        return self.price * self.quantity

    def display_info(self):
        print("======= Books Details ========")
        print(f"Book Title: {self.title}")
        print(f"Book Author: {self.author}")
        print(f"Book Price: GHS {self.price}")
        print(f"Book Quantity: {self.quantity}")
        print(f"Stock Value: GHS {self.calculate_stock_value():.2f}")

book1 = Book(
    "Python Prgramming",
    "Clinton",
    12,
    150
)

book1.display_info()




class Customer:
    def __init__(self,name,phone_number,email):
        self.name =  name
        self.phone_number = phone_number
        self.email = email
    
    def display_info(self):
        print("====== Customer Details ========")
        print(f"Customer Name: {self.name}")
        print(f"Customer Phone Number: {self.phone_number}")
        print(f"Customer email: {self.email}\n")

customer1 = Customer(
    "CLINTON",
    "0554874227",
    "clintonosei074@gmail.com"
)

customer1.display_info()