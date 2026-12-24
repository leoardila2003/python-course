# Ejercicio

"""
Recibir de forma dinámica:
- nombre
- año de nacimiento
- correo
- contraseña

y debemos imprimir los datos de esta forma:
Nombre: ----
Email: ----
Tendrás ---- años en el 2050 (2050 - año de nacimiento)
Contraseña: ---- (dependiendo de la longitud de los caracteres de la contraseña es la cantidad de *)
"""

name = input("Ingresa tu nombre: ")
year_born = int(input("Ingresa tu año de nacimiento: "))
email = input("Ingresa tu correo: ")
password = input("Ingresa tu contraseña: ")

print(f"""
      Nombre: {name}
      Email: {email}
      Tendrás {2050 - year_born} años en el 2050
      Contraseña: {'*' * len(password)}
      """)