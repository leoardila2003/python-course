# @staticmethod

"""
Método completamente independiente, no depende de instancia ni de clase sino que se llama de forma independiente, lo puede llamar una instacia 
o la clase misma
"""


class Person:
  specie = "Humano"
  
  def __init__(self, name, age):
    self.name = name
    self.age = age
    
  @staticmethod
  def is_older(age):
    return age >= 18

print(Person.is_older(12)) # la misma clase puede llamar al método
leonardo = Person('Leonardo', 23)
print(leonardo.is_older(leonardo.age))