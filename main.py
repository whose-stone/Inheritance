
#Car Dealership Inventory Tool for CSC 500 Week 11

car_list = []
truck_list = []
suv_list = []

#Superclass
class Automobile:

    #first thing: init method
    def __init__(self, make, year, price):
        self.auto_make = make
        self.auto_year = year
        self.auto_price = price


    #setters: set, or assign values to variables in methods (this was backwards in the video)
    def set_make(self, make):
        self.auto_make = make

    def set_year(self, year):
        self.auto_year = year

    def set_price(self, price):
        self.auto_price = price

    #getters: return current property
    def get_make(self):
        return self.auto_make

    def get_year(self): 
        return self.auto_year
    
    def get_price(self):
        return self.auto_price

#subclass: Car

class Car(Automobile):

    #First: call init method. In the init method: call the superclass init
    def __init__(self, make, year, price, doors):
        Automobile.__init__(self, make, year, price)
        self.auto_doors = doors
        catalog_number = len(car_list) + 1
        car_list.append([catalog_number,make, year, price, doors])

    def set_doors(self, doors):
        self.auto_doors = doors

    def get_doors(self):
        return self.auto_doors
    
    def remove_car():
        catno = input("What is the catalog number of the car you wish to remove? ")
        found = False
        for index, car in enumerate(car_list):
            if car[0] == int(catno):
                car_list.pop(index)
                print(f"Car at catalog number {catno} has been removed.")
                found = True
                break
        if not found:
            print("Catalog Number not found.")
        return car_list
  
    
#subclass: Truck
class Truck(Automobile):

    def __init__(self, make, year, price, drive_type):
        Automobile.__init__(self, make, year, price)
        self.auto_drive_type = drive_type
        catalog_number = len(truck_list) + 1
        truck_list.append([catalog_number,make, year, price, drive_type])

    def set_drive_type(self, drive_type):
        self.auto_drive_type = drive_type
    
    def get_drive_type(self):
        return self.auto_drive_type
    
    def remove_truck():
        catno = input("What is the catalog number of the truck you wish to remove?")
        truck_list.pop(int(catno)-1)
        print(f"Truck at catalog number {catno} has been removed.")

#subclass: SUV
class SUV(Automobile):

    def __init__(self, make, year, price, pass_cap):
        Automobile.__init__(self, make, year, price)
        self.auto_pass_cap = pass_cap
        catalog_number = len(suv_list) + 1
        suv_list.append([catalog_number,make, year, price, pass_cap])

    def set_pass_cap(self, pass_cap):
        self.auto_pass_cap = pass_cap

    def get_pass_cap(self):
        return self.auto_pass_cap
    
    def remove_suv():
        catno = input("What is the catalog number of the SUV you wish to remove?")
        suv_list.pop(int(catno)-1)
        print(f"SUV at catalog number {catno} has been removed.")
        


def main():

    car1 = Car('BMW', 2020, 20000, 4)
    car2 = Car('Toyota', 2014, 25000, 4)
    car3 = Car('Porsche', 2008, 32000, 2)
    car4 = Car('Honda', 2014, 12000, 4)

    truck1 = Truck('Toyota', 2021, 15000, '4WD')
    truck2 = Truck('Ford', 2006, 5000, '2WD')
    truck3 = Truck('Chevy', 2021, 15000, '4WD')

    suv1 = SUV('Hyundai', 2013, 1200, 6)
    suv2 = SUV('Lexus', 2025, 76000, 7)


    print(car_list)
    print(truck_list)
    print(suv_list)

    Car.remove_car()
    Truck.remove_truck()
    SUV.remove_suv()

    print(car_list)
    print(truck_list)
    print(suv_list)

    Car.remove_car()
    print(car_list)

main()
    
