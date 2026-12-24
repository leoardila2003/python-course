# Funciones lambda

"""
Son funciones anónimas pequeñas y de una sola línea que se definen usando la palabra clave lambda. Son una herramienta poderosa de la programación 
funcional que te permite crear funciones simples de forma concisa, sin necesidad de usar def.
Piensa en las lambda como funciones desechables que usas para operaciones rápidas y sencillas. Son especialmente útiles cuando necesitas una función 
simple como argumento para otra función y no quieres definir una función completa con def.

Sintaxis:
lambda parameters: expression
"""

## Sin lambda
def square(x):
  return x ** 2

## Con lambda
square_lambda = lambda x: x ** 2

print(square(5)) # 25, ambas trabajan igual
print(square_lambda(5))  # 25

## Ejemplos básicos de lambda

### Lambda sin parámetros
get_pi = lambda: 3.14159
print(get_pi()) # 3.14159

### Lambda con un parámetro
is_even = lambda x: x % 2 == 0

print(is_even(4)) # True
print(is_even(7)) # False

to_uppercase = lambda text: text.upper()
print(to_uppercase('hello')) # HELLO

### Lambda con múltiples parámetros
add = lambda a, b: a + b
print(add(5, 3)) # 8

rectangle_area = lambda width, height: width * height
print(rectangle_area(5, 10)) # 50

average = lambda a, b, c: (a + b + c) / 3
print(average(10, 20, 30)) # 20.0

### Lambda con condicionales
maximum = lambda a, b: a if a > b else b
print(maximum(10, 5)) # 10
print(maximum(3, 8)) # 8

classify_age = lambda age: 'Adult' if age >= 18 else 'Minor'
print(classify_age(25)) # 'Adult'
print(classify_age(15)) # 'Minor'

## Lambdas con map()

"""
map() aplica una función a cada elemento de un iterable. Las lambdas son perfectas para esto.

Sintaxis:
map(function, iterable)
"""

numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers)) # aplica el cuadrado a cada número
print(squared) # [1, 4, 9, 16, 25]

words = ['hello', 'world', 'python']
uppercase = list(map(lambda s: s.upper(), words)) # procesa cada string
print(uppercase) # ['HELLO', 'WORLD', 'PYTHON']

### Map con muchos iterables
list1 = [1, 2, 3, 4]
list2 = [10, 20, 30, 40]
sums = list(map(lambda x, y: x + y, list1, list2)) # suma el primer elemento de la lista 1 con el de la lista 2, así hasta acabar

## Lambdas con filter

"""
filter() crea un nuevo iterable con los elementos que cumplen una condición.

Sintaxis
filter(boolean_function, iterable)
"""

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = list(filter(lambda x: x % 2 == 0, numbers)) # se genera una lista de los números que son pares
print(even) # [2, 4, 6, 8, 10]

greater = list(filter(lambda x: x > 5, numbers)) # se genera una lista de los números que son mayores a 5
print(greater) # [6, 7, 8, 9, 10]

words = ['a', 'bb', 'ccc', 'dddd', 'ee']
long_words = list(filter(lambda s: len(s) >= 3, words)) # me trae las palabras que tengan una longitud mayor a 5
print(long_words) # ['ccc', 'dddd']

### Casos prácticos

prices = [10, 25, 30, 45, 60, 75, 100]
mid_range = list(filter(lambda p: 20 <= p <= 70, prices)) # filtrar precios en un rango
print(mid_range) # [25, 30, 45, 60]

emails = ["user@example.com", "invalid", "other@test.com", "malformed@"]
valid_emails = list(filter(lambda e: '@' in e and '.' in e, emails)) # validación básica de correos
print(valid_emails) # ['user@example.com', 'other@test.com']

products = [
  {"name": "A", "stock": 0},
  {"name": "B", "stock": 5},
  {"name": "C", "stock": 0},
  {"name": "D", "stock": 10}
]
available = list(filter(lambda p: p['stock'] > 0, products)) # filtrar productos en stock
print(available) # [{'name': 'B', 'stock': 5}, {'name': 'D', 'stock': 10}]
