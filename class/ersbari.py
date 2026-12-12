class Computer:
    def __init__(self,ram,hard,cpu):#constractor سازنده
        self.ram=ram
        self.hard=hard
        self.cpu=cpu

    def value(self):
        return self.ram+self.hard+self.cpu
    
class Laptop(Computer):
    
    def value(self):
        return self.ram+self.hard+self.cpu+self.size
pc1=Computer(12,2,4)
print(pc1.value())
Laptop1=Laptop(16,2,4)
Laptop1.size=13
print(Laptop1.value())

