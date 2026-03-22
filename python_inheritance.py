class vehicle :
    def __init__(self,cost,milage):
        self.cost=cost
        self.milage=milage
        
    def show(self):
        print(f"cost={self.cost},\nmilage={self.milage}")
        
class car(vehicle):
    def __init__(self,colour,cost,milage):
        self.colour=colour
        super().__init__(cost,milage)
       
    def show(self):
        print(f"colour={self.colour}")
        super().show()
        
A=car("red",120000000,40)
B=vehicle(120000000,40)

A.show()
B.show()