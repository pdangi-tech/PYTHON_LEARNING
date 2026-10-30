class Product:
    def __init__(self,name , price , rating):
        self.name = name
        self.price = price
        self.rating = rating


p1 = Product("Iphone",12000,4.4)
p2 = Product("Andriod",20000,3.9)

print(p1.name)
print(p1.rating)
print(p1.price)


# student details:

class Student:
    def __init__(self,name,grade,age,address):
        self.name = name
        self.grade = grade
        self.age = age
        self.address = address

    def show_details(self):
        print(f"Name:{self.name}")
        print(f"Grade: {self.grade}")
        print(f"Age: {self.age}")
        print(f"Address: {self.address}\n")


s1 = Student("Ram",11,"A","Kathmandu")
s2 = Student("Hari",12,"A","Pokhara")
s3 = Student("Shyam",11,"B","Dang")

s1.show_details()
s2.show_details()
s3.show_details()


# Car 

class Car:
    def __init__(self,name,price,color):
        self.name = name 
        self.price = price 
        self.color = color

    def show_info(self):
        print(f"Name : {self.name}")
        print(f"Price : {self.price}")
        print(f"Color: {self.color}\n")

cars = [Car("Marutii",1300000,"Blue"),Car("land cruiser",1400000,"BLack"),Car("BMW",45000000,"black")]

for car in cars:
    car.show_info()

