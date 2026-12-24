# Constructores

"""
Es la función o método que primero se ejecuta al crear una instancia o el objeto de la clase, es la que lo construye en sí.

def __init__(self) (usamos underscore method)
"""

class Person:
  # constructor
  def __init__(self, name, age): # el self siempre debe estar, hace referencia así mismo, a los métodos y propiedades que están en la clase
    self.name = name # el self.name es la propiedad de la clase entonces el self.name = name, es porque se le va asignar el valor que llegue de afuera
    self.age = age
