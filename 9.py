
# ********** 
# ****  **** 
# ***    *** 
# **      ** 
# *        * 
n=int(input("Enter a num for pattern: "))
for i in range(1,n+1):
    for j in range(n-i+1):
        print("*", end=" ")
    for j in range(2*i-2):
        print(" ", end=" ")
    for i in range(n-i+1):
        print("*", end=" ")
    print()