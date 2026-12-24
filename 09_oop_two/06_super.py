# Super

class Animal: # clase padre
  def __init__(self, name, age):
    self.name = name
    self.age = age
  
  def info(self):
    print(f"Soy {self.name}, tengo {self.age} años")
  
  def sound(self):
    print(f"{self.name} hace un sonido")

class Dog(Animal): # hacemos que Dog herede de Animal
  def __init__(self, name, age, breed): # ponemos los atributos del padre y los del hijo
    super().__init__(name, age) # usamos el constructor del padre
    self.breed = breed
  
  def sound(self):
    super().sound() # cuando usamos el super, es que necesitamos acceder a métodos o atributos de la clase padre
    print(f"{self.name} dice: Guau!")
  
  def info(self):
    super().info()
    print(f"Soy raza {self.breed}")

class Cat(Animal): # hacemos que Cat herede de Animal
  def sound(self):
    super().sound()
    print(f"{self.name} dice: Miau!")

firulais = Dog("Firulais", 2, "Chiuahua")
firulais.sound()
firulais.info()