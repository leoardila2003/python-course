# Composición

class Flyer:
  def fly(self):
    print("Puedo volar")

class Swimmer:
  def swim(self):
    print("Puedo nadar")

class Duck:
  def __init__(self):
    self.flyer = Flyer() # creo instancia de lo que hereda en el constructor
    self.swimmer = Swimmer()
  
  def quack(self):
    print("Quack")
  
  def start_fly(self): # creo mi propio método que use el método de la clase 
    self.flyer.fly()
  
  def start_swim(self):
    self.swimmer.swim()

donald = Duck()
donald.start_fly()
donald.start_swim()
donald.quack()