# Herencia múltiple

class Flyer:
  def fly(self):
    print("Puedo volar")

class Swimmer:
  def swim(self):
    print("Puedo nadar")

class Duck(Swimmer, Flyer): # la clase está heredando de más de una clase
  def quack(self):
    print("Quack")

donald = Duck()
donald.fly()
donald.swim()
donald.quack()