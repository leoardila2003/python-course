# Polimorfismo

class Animal:
  # método base
  def make_sound(self):
    print("Sonido de animal")

class Dog(Animal):
  # sobreescribimos el método
  def make_sound(self):
    print("Woof Woof!")

class Cat(Animal):
  # sobreescribimos el método
  def make_sound(self):
    print("Miau Miau!")

def make_noise(animal: Animal): # la función solo recibe objetos de tipo Animal
  if isinstance(animal, Animal): # verificamos que el objeto sí sea una instancia de la clase
    animal.make_sound()
  else:
    print("Esto no es un animal")

make_noise(Dog())
make_noise(Cat())