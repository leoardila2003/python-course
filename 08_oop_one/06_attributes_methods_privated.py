# Atributos y métodos privados

class Person:
  # constructor
  def __init__(self, name, age):
    self.name = name
    self.age = age
    # atributo privado
    self.__password = "1234" # por convención se usa __ al inicio
  
  def __generate_password(self):
    return f"$${self.name}{self.age}"

person1 = Person('Leonardo', 23)
print(person1.name)
# print(person1.__password) -> cuando se intenta llamar al método o a la propiedad nos dice que no existe