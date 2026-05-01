#read
f = open('Mydata.txt' , 'r')

#print(f.read())
print(f.readline())
print(f.readline())

#write
f = open('note.txt','w')
f.write("Hello , Karan Here")
