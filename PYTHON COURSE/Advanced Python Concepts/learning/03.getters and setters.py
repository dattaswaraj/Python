class Employee:
    def __init__(self,name,salary,gender):
        self.name=name
        self.salary=salary
        self.gender=gender
        '''this part is initialize the objects using a constructer'''
    @property #getter
    def first_name(self):
        l=self.name.split(" ")
        return l[0]
    
    @first_name.setter #setter
    def first_name(self,value):
        first,last=value
        middle=self.name.split(" ")[1]
        new_name= f"{first} {middle} {last}"
        self.name=new_name
    def __repr__(self):
        return str(tuple(self.__dict__.values()))    
e=Employee("Monkey D Luffy",300000,"male")      #for a getter statement
print(e.first_name) # prints the getter name
e.first_name=("Datta","Swaraj")# for a settter functon
print(e.name)#print the setter /changed name
del e.salary
print(e)

