# List comprehensions

"""
Una list comprehension es una forma compacta de crear una lista a partir de otra cosa iterable (una lista, una tupla, un range, un string...) en una sola línea.
Sin eso usaríamos un bucle for:

numeros = [1, 2, 3, 4, 5]
dobles = []
for n in numeros:
  dobles.append(n * 2)

print(dobles) # [2, 4, 6, 8, 10]

La forma compacta, en menos líneas:

numeros = [1, 2, 3, 4, 5]
dobles = [n * 2 for n in numeros]
print(dobles) # [2, 4, 6, 8, 10]

Una línea mismo resultado. Más rápido. Y, una vez te acostumbras, mucho más legible.
"""

## Sintaxis

"""
La estructura es simpre la misma:

[expresion for variable in iterable]
"""

numbers = [n for n in range(0, 6)]
print(numbers) # [0, 1, 2, 3, 4, 5]

### Filtros

#### Añadir un if

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pairs = [n for n in numbers if n % 2 == 0]
print(pairs) # [2, 4, 6, 8, 10]

words = ['sol', 'elefante', 'luz', 'extraordinario', 'casa']
longs = [p for p in words if len(p) > 4]
print(longs) # ['elefante', 'extraordinario']

#### Transformaciones

names = ['ana', 'PEDRO', 'Luis', 'MARÍA']
capitalizes = [n.capitalize() for n in names]
print(capitalizes) # ['Ana', 'Pedro', 'Luis', 'María']

longs = [len(n) for n in names]
print(longs) # [3, 5, 4, 5]

with_long = [(n.capitalize(), len(n)) for n in names] # lista de tuplas con palabra capitalizada y su longitud
print(with_long) # [('Ana', 3), ('Pedro', 5), ('Luis', 4), ('María', 5)]

##### Combinando transformaciones con condicionales

answers = ['  ', 'Madrid', 'barcelona  ', '', '  VALENCIA']
cities = [r.strip().capitalize() for r in answers if r.strip()] # quitar espacios, capitalizar y dejar solo las que tengan algo
print(cities) # ['Madrid', 'Barcelona', 'Valencia']

### Condicionales if/else juntas
numbers = [1, 2, 3, 4, 5, 6]
pair_no_pair = ['par' if n % 2 == 0 else 'impar' for n in numbers]
print(pair_no_pair) # ['impar', 'par', 'impar', 'par', 'impar', 'par']

## Anidadas

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]] # aplanar listas
plain = [n for row in matrix for n in row]
print(plain) # [1, 2, 3, 4, 5, 6, 7, 8, 9]

colors = ['rojo', 'azul']
sizes = ['s', 'm', 'l']
combinations = [(c, s) for c in colors for s in sizes]
print(combinations) # [('rojo', 's'), ('rojo', 'm'), ('rojo', 'l'), ('azul', 's'), ('azul', 'm'), ('azul', 'l')]

## Anidación a la inversa

table = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(table) # [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

## Hermanos

### Dict comprehension

names = ['ana', 'pedro', 'luis']
longs = {n: len(n) for n in names} # diccionario, nombre -> longitud
print(longs) # {'ana': 3, 'pedro': 5, 'luis': 4}

ages = {'Ana': 30, 'Pedro': 25, 'Luis': 40}
invert = {age: name for name, age in ages.items()}
print(invert) # {30: 'Ana', 25: 'Pedro', 40: 'Luis'}

### Set comprehension

text = 'el pythonista'
letters = {c for c in text if c != ' '} # letras únicas, sin espacios
print(letters) # {'e', 'l', 'p', 'y', 't', 'h', 'o', 'n', 'i', 's', 'a'}

