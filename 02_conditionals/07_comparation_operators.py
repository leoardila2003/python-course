# Operadores de comparación

"""
Estos operadores como su mismo nombre lo dicen, nos sirve para hacer comparaciones entre valores (mayormente numéricos) y siempren nos retornan un 
valor verdadero o falso.
Son:
- == -> igual a
- > -> mayor qué
- < -> menor qué
- >= -> mayor o igual qué
- <= -> menor o igual qué
- != -> diferente a
Estos operadores nos ayudar a hacer aún más concretas nuestras condicionales y si los combinamos con los operadores lógicos, lo 
seremos aún más.
"""

print(8 == 5) # False -> 8 no es igual a 5; ("hola" == "hola") es True
print(3 > 2) # True -> 3 es mayor a 2
print(6 < 5) # False -> 6 no es menor a 5
print(8 >= 7) # True -> 8 es mayor o igual a 7
print(7 <= 7) # True -> 7 es menor o igual a 7
print(6 != 6) # False -> 6 no es diferente a 6; ("hola" != "mundo") es True

# Ejemplo
age = 17

if age >= 18: # Lo que pasa si es mayor o igual a 18
  print("Puedes obtener la licencia y además eres mayor de edad")
elif age >= 16 and age < 18: # Lo que pasa si es mayor o igual a 16 pero menor 
  print("Puedes obtener la licencia aunque no seas mayor de edad")
else: # si no se cumple ninguna de las anteriores
  print("No tienes tan siquiera 16 años para obtener la licencia siendo menor de edad")
