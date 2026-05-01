# class computer:
#    def __init__(self):  #__init__
#       self.name = "Navin"
#       self.age = 20



# c1 = computer()
# c2 = computer()


# c1.name = "Rashi" 
# c2.age =12

# print(c1.name)
# print(c2.name)



class computer:

    def __init__(self):
        self.name = "Navin"
        self.age=28

    def update(self):
        self.age = 30

    def compare(self ,other):
            if self.age == other.age:
                 return True
            else:
                 return False

c1 = computer()
c1.age = 30
c2 = computer()


if c1.compare(c2):
    print("They are same")

else:
     print("They are different")

print(c1.name)
print(c2.name)



 