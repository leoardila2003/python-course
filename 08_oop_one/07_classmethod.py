# @classmethod

"""
Una función a la cuál vamos a poder acceder para modificar atributos de clase y no de instancia. O sea no cambiar solo en el objeto 
sino en la clase como tal, entonces los demás objetos se verían afectados.
"""

class Person:
  specie = "Humano"
  
  def __init__(self, name, age):
    self.name = name
    self.age = age
  
  @classmethod
  def change_specie(cls, new_specie): # sin el classmethod solo se ejecuta dentro de una única instancia, ahora con el classmethod no usa self sino cls para que no sea por instancia sino nivel clase
    cls.specie = new_specie

person1 = Person('Leonardo', 23)
print(person1.name)
print(person1.age)
print(person1.specie)
# person1.change_specie("Humanoide") # solo lo cambió para el
person1.change_specie("Androide") # cambió para todos
print(person1.specie)

person2 = Person('Daniel', 20)
print(person2.specie) # el cambio que se hizo en person1 se refleja acá
