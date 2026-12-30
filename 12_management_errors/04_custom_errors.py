# Errores personalizados


class InvalidAgeError(Exception):
  def __init__(self, age, message="Age must be greater or equal than 18"):
    self.age = age
    self.message = message
    super().__init__(self.message) # le mandamos el mensaje al constructor de la clase Exception

def register_user(name, age):
  if age < 18:
    raise InvalidAgeError(age) # lanzamos el error con la palabra raise
  print(f"Usuario {name} registrado con la edad {age}")

name = input("Ingresa tu nombre: ")
age = int(input("Ingresa tu edad: "))

try:
  register_user(name, age)
except InvalidAgeError as e:
  print(f"{e.message}")
  