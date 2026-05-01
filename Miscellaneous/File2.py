#write
f = open('note.txt','w')
f.write("Hello , Karan Here")


#Append
with open("note.txt","a") as f:
    f.write("/nAdding new line...")