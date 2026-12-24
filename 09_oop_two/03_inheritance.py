# Herencia

class Animal: # clase padre
  def __init__(self, name):
    self.name = name
  
  def sleep(self):
    print(f"{self.name} está durmiendo")

class Dog(Animal): # hacemos que Dog herede de Animal
  # esta clase también puede tener sus mismas propiedades y métodos
    def dog_sound(self):
      print(f"{self.name} dice: Guau!")

class Cat(Animal): # hacemos que Cat herede de Animal
  # esta clase también puede tener sus mismas propiedades y métodos
  def cat_sound(self):
    print(f"{self.name} dice: Miau!")

firulais = Dog('firulais') # uso el constructor de la clase padre
firulais.sleep() # de la clase hija puedo usar los métodos y propiedades de la clase padre