#    * * * * *          
# _   * * * *        
# _ _  * * *         
# _ _ _ * *        
# _ _ _ _*  
n=4
a=0
for i in range(n,-1,-1):
    for j in range(a):
        print("_", end=" ")
    for j in range(i):
        print("*", end=" ")
    a=a+1
    print()