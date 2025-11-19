
#  _ _ _ _*        
#  _ _ _ * *           
#  _ _ *  * *           
#  _  *  * * * 
#   *  * *  * *  
n=4
a=1
for i in range(n,-1,-1):
    for j in range(i):
        print("_", end=" ")
    for j in range(a):
        print("*", end=" ")
    a=a+1
    print()