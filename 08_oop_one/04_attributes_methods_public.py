# Atributos y métodos públicos

"""
Atributos: son caracteristicas que va a tener el objeto que estemos creando, cuando los atributos se generan desde el constructor se les llama atributos 
de instancia
Métodos: acciones que puede usar el objeto.
"""

class Person:
  specie = "Humano" # atributos de clase
  # constructor
  def __init__(self, name, age):
    self.name = name # atributos de instancia
    self.age = age
    
  # Método
  def work(self): # le pasamos self para que pueda usar los atributos de la clase
    return f"{self.name} está trabajando muy duro"
  
  def eat(self, food): # los métodos también pueden recibir parámetros
    if food.lower() == 'tacos':
      return 'superpowers'
    else:
      return 'more energy'

person1 = Person('Leonardo', 20)
print(person1.name)
print(person1.age)
print(person1.specie) # Humano
print(person1.work()) # Leonardo está trabajando muy duro
print(person1.eat('tacos')) # superpowers
print(person1.eat('sandwich')) # more energy