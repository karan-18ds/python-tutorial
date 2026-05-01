class Car:

    wheels = 4

    def __init__(self):
        self.mil = 10    #instance variables
        self.com = "BMW"  #instance variables
        

c1=Car()
c2 =Car()  

c1.mil = 8

Car.wheels = 5 #class variables

print(c1.com , c1.mil, c1.wheels)
print(c2.com , c2.mil,c2.wheels)

