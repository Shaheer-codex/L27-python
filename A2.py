class Person(object):
    def __init__ (self, name, idnumber):
        self.name = name
        self.idnumber = idnumber
    def display(self): 
        print(self.name)

class Employee(Person):
    def __init__ (self, name, idnumber,salary, post):
        self.idnumber = idnumber
        self.name = name
        self.post = post
        self.salary = salary

a = Employee('Chippa Sab', 22763, 9999999, "CEO")
a.display()
print(a.salary)
print(a.post)