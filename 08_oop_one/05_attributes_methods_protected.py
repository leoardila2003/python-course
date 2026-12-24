# Atributos y métodos protegidos

## Esto es para uso interno, tiene más sentido en herencia

class Person:
  # constructor
  def __init__(self, name):
    self.name = name
    # atributo protegido
    self._energy = 100

  # método protegido
  def _wasted_energy(self, quantity):
    self._energy -=  quantity
    print(self._energy)


person1 = Person('Leonardo')
print(person1._energy)
person1._wasted_energy(10)
