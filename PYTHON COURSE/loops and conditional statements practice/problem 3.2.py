'''2. 
 Print the multiplication table of a number (entered by user).'''

n=int(input("Enter the number:"))

for i in range(11):
    print(n,"X",i,"=", n*i)