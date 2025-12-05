class Employee:
    company="HP"
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def _print_info(self):
        info= f"The Name is {self.name}and the salary is {self.salary}"
        print(info)
e1=Employee("jack",3455)
e2=Employee("jill",3455)
e1.print_info()
e1.print_info()
    