from string import ascii_lowercase, ascii_uppercase, punctuation, digits

# Ejercicio

"""
Crear una función para generar contraseñas

-> letras
-> números
-> símbolos
--> caracteres = letras + números + símbolos
--> formula simple = (item * 7 + 3) % len(caracteres)
"""
password_length = int(input("Ingresa la longitud de la contraseña que vas a crear: "))
ALLOWED_CHARACTERS = "".join(ascii_lowercase) + "".join(ascii_uppercase) + "".join(punctuation) + "".join(digits)

def generator_passwords(password_length: int):
  password = ""
  for item in range(password_length):
    index = (item * 7 + 3) % len(ALLOWED_CHARACTERS)
    password += ALLOWED_CHARACTERS[index]
    
  return password
  

while password_length < 4:
  password_length = int(input("Ingresa la longitud de la contraseña que vas a crear: "))
else:
  print(generator_passwords(password_length))
