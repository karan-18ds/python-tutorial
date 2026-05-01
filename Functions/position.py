#variable length
def sum1(a,b):
    c=a+b
    print(c)
sum1(5,6)

def sum(a , *b):
    c=a

    for i in b:
        c= c+i
        print(c)    

sum(5,6,34,78)       

#position
def person (name, age):
    print(name)
    print(age-5)

person('karan',20)   

#default
def person (name, age=18):
    print(name)
    print(age-5)

person('karan',20)  
