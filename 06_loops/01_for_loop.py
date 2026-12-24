# Bucle for

"""
Este bucle está diseñado para iterar sobre secuencias. A diferencia de otros lenguajes donde for se basa en contadores, en Python for recorre directamente 
los elementos de una colección.

for iterator in iterable:
  # código que se ejecuta en cada iteración
"""

for item in 'Python':
  print(item) # P y t h o n
  # O sea que en cada iteración a item se le asigna una letra de la palabra

fruits = ['manzana', 'banana', 'sandia']
for fruit in fruits:
  print(fruit) # 'manzana', 'banana', 'sandia'
  # A fruit se le asigna cada elemento de la lista
  
numbers = [1, 2, 3, 4, 5]
for num in numbers:
  per_two = num * 2 # A cada elemento se le multiplica por 2
  print(f"El número {num} multiplicado x 2 es: {per_two}")