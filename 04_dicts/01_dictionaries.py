# Diccionarios

"""
Son estructuras de datos organizadas en pares clave: valor, estas estructura no es ordenada así como la lista pero por medio de la clave 
podemos obtener cada valor, las claves de los diccionarios deben ser de tipos inmutables, normalmente son strings, esto nos permite tener 
congruencia en los datos. El valor de cada clave puede ser de cualquier tipo y cada par va separado por coma.

Normalmente los diccionarios se usan para describir, por ejemplo, personas, puntos cardinales y así.
"""

dictionary = {
  'key': 'value', # clave tipo string (inmutable)
  1: 'prueba' # clave tipo int (inmutable)
} ## diccionario

person = {
  'name': 'leonardo',
  'username': 'leo2003',
  'age': 2003,
  'languages': ['python', 'c#'],
  'is_married': False,
  'university_average': 4.256
}

## acceder a un valor del diccionario
print(person['languages']) # ['python', 'c#']
print(person['name']) # leonardo

### print(person['lastname']) # error, llave inexistente


