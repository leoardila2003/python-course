# Clase abstracta

"""
Clase que no puede ser instanciada, sino que se utiliza como clase base para las clases derivadas de esta.
"""

from abc import ABC, abstractmethod

# Clase abstracta
class Animal(ABC): # tiene que heredar de la clase ABC
  @abstractmethod
  def sound(self) -> str: # un método abstracto solo es la firma del método, no se implementa en la clase padre, se implementa en la clase hija
    pass
  
  def sleep(self) -> None:
    print("zzzz...")

class Dog(Animal):
  def sound(self):
    return "Woof!"

  def sleep(self):
    return super().sleep()
