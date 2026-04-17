#file=open("hello.txt")
#print(file.read())
#file.close()

#file=open("hello.txt")
#print(file.readline())
#file.close()

#file=open("hello.txt")
#print(file.readlines())
#file.close()



#file=open("hello.txt",'a')
#file.write("\n Hi guys")
#file.close()


#try:
#    file=open("lol1.txt",'r')
#except FileNotFoundError:
#    print("File not found")
#else:
#    contents=file.read()
#    print(contents)


with open('lol.txt','w') as file:
    file.write("\hello world\n Welcome guys")