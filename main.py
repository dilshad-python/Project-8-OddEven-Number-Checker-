def Even():
    
        print(f"{User} is Even Number")
    

def Odd():
    
        print(f"{User} is Odd Number")
    
print("Find The Number which you want to find even or odd")
while True:
    User = int(input("Enter The Number : "))
    if User % 2 == 0:
           Even()
    elif User % 2 != 0:
           Odd()
    
