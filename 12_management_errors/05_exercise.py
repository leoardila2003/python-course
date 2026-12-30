# Ejercicio

"""
Registrar un usuario y validar, edad y correo
"""

class InvalidAgeError(Exception): # validación de edad invalida
  def __init__(self, age, message="Age must be greater or equal than 18"):
    self.age = age
    self.message = message
    super().__init__(self.message)

class InvalidEmailError(Exception): # validación de email invalido
  def __init__(self, email, message="Email isn't valid"):
    self.email = email
    self.message = message
    super().__init__(self.message)

def register_user(name: str, age: int, email: str):
  if age < 18:
    raise InvalidAgeError(age)

  if '@' in email or '.' in email.split("@")[-1]:
    raise InvalidEmailError(email)
  
  return f"Usuario registrado con: nombre {name}, edad {age} y correo {email}"

name = input("Ingresa tu nombre: ")
age = int(input("Ingresa tu edad: "))
email = input("Ingresa un correo válido: ")

try:
  print(register_user(name, age, email))
except InvalidAgeError as e:
  print(f"{e.message}")
except InvalidEmailError as e:
  print(f"{e.message}")