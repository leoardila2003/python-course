# Objetos

"""
Es una instancia de una clase que contiene todos sus métodos y propiedades. Con base a una clase se puede crear más de un objeto.
"""

class Person:
  # constructor
  def __init__(self, name, age):
    self.name = name
    self.age = age

person1 = Person("Leonardo", 23) # name="Leonardo", age=23 -> creamos el objeto pasando los argumentos al constructor
print(person1)

## Podemos acceder a sus atributos y métodos haciendo:
### acceder al atributo
print(person1.name) # Leonardo
print(person1.age) # 23

person2 = Person("Fernando", 20)
print(person2.name) # Fernando
print(person2.age) # 20