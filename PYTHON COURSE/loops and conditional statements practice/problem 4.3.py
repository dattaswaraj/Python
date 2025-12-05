'''3. 
Use a while loop to reverse a given number (e.g., 123 → 321)'''
n=int(input("Enter the original number:"))
revnum=0
while (n >0):
    rem=n%10
    revnum=revnum*10+rem
    n=n//10
print(revnum)    



