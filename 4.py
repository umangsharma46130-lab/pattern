# 1  
# 1 *  
# 1 * 3  
# 1 * 3 *  
# 1 * 3 * 5  
n=int(input("Enter the Star line number : "))
a=1
for i in range(1,n+1):
    for j in range(1,i+1):
        if(a%2!=0):
            print(a, end=" ")
            a=a+1
        elif(a%2==0):
            print("*", end=" ")
            a=a+1
    print()
    a=a-i