# Class and object Example

# class student():
#     def __init__(self,a,b,c):
#         self.a=a
#         self.b=b
#         self.c=c
#     def call(self):
#         print(self.a,self.b,self.c)

# obj=student(10,15,20)
# obj.call()




#  Single Inheritance

# class parent():
#     def pa(self):
#         print("Hello from parent class")
# class child(parent):
#     def ch(self):
#         print("Hello from Child class")
    
# obj=child
# obj.pa()




# Multiple Inheritance

# class parent:
#     def pa(self):
#         print("Hello from parent class")
# class mother:
#     def ma(self):
#         print("Hello from Mother class")
# class child(parent,mother):
#     def ch(self):
#         print("Hello from Child class")
    
# obj=child()
# obj.pa()
# obj.ma()




# Multilevel Inheritance

# class Grand_father:
#     def gf(self):
#         print("Hello from Grandfather class")
# class father(Grand_father):
#     def fa(self):
#         print("Hello from parent class")
# class child(father):
#     def ch(self):
#         print("Hello from child class")

# obj=child()
# obj.gf()
# obj.fa()




# Hierarchy Inheritance

# class father:
#     def fa(self):
#         print("Hello from Parent class")
# class child1(father):
#     def ch1(self):
#         print("Hello from child1 class")
# class child2(father):
#     def ch2(self):
#         print("Hello from child2 class")
        
# obj1=child1()
# obj2=child2()

# obj1.fa()
# obj2.fa()
