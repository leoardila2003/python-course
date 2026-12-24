# Iterables

"""
Es un objeto que se puede recorrer, son:
- iterables
- listas
- diccionarios
- sets
- tuplas

El iterador es un objeto que recuerda su posición y devuelve el siguiente valor cuando se le llama
"""

numbers = [1, 2, 3, 4, 5]
for num in numbers:
  print(num)
  
## crear iterador
iterator = iter(numbers)
print(iterator)
print(next(iterator)) # 1, con next llamo a la siguiente posición
print(next(iterator)) # 2
print(next(iterator))
print(next(iterator))
print(next(iterator))
# print(next(iterator)) # cuando ya se pasa de la longitud de la lista, la función next nos retorna un error

user = {
  'name': 'Leonardo',
  'age': 23,
  'can_swim': False
}

for item in user:
  print(item) # solo traemos las llaves
  print(user[item]) # traemos los valores por las llaves usando dict[key] -> value
  
## desempaquetando un diccionario
for key, value in user.items():
  print(f"La llave: {key} contiene el valor: {value}")