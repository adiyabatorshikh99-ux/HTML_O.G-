class Car:
    def __init__(self, brand, color, owner): 
        self.brand = brand
        self.color = color
        self.owner = owner

    def drive(self):
        print(f"{self.color} {self.brand} {self.owner} машин давхиж байна")
Bataa_car = Car("Ferrari","black", "Bataa")        
Bataa_car.drive()