
# Using For Loop
pos = -1

def search(list,n):
    
    for i in range(len(list)):
        if list[i] == n:
            return i
    return -1
    


list=[5,8,6,3,2,9,7]
n=9
pos = search(list,n)

if pos!=-1:
    print("Found at",pos+1)
else:
    print("Not Found")    