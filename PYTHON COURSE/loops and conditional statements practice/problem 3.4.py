'''4. 

Print the following pattern using a 
 *
 **
 ***
 ****'''

n=int(input("Enter the number of rows and columns"))

for i in range(n-1):
    for j in range(i+1):
        print("*",end=" ")
    print()    

    '''
    or 
    
    for i in range(1-5):
        print("*" *i)'''