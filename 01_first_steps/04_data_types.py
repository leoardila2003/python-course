# Tipos de datos
"""
Datos básicos

string -> str --> cadenas de texto, se escriben con comillas simples o dobles
integer -> int --> números enteros positivos o negativos
float -> float --> números de punto flotante positvos o negativos
booleanos -> bool --> True o False, representan un estado en sí esto es como 1 y 0 respectivamente en binario

Datos especiales

lists -> list --> lista de datos de cualquier tipo, es una colección de datos indexada por índices desde el 0 hasta la n posición mutable
tuples -> tuple -> lista de datos de cualquier tipo, es una colección de datos indexada por índices desde el 0 hasta la n posición inmutable
sets -> set -> conjunto de datos que no se repiten de cualquier tipo, es una colección de datos que representa un conjunto (se asemeja a lo que es un conjunto en las matemáticas)
dictionaries -> dict -> conjunto de datos almacenados por pares clave: valor, la llave siempre es un string y el valor puede ser de cualquier tipo
"""

# String
name = "Leonardo"

# Int
age = 23
negative_num = -9912

# Float
decimal = 8.90
negative_decimal = -999.10

# Bool
is_married = False
is_programmer = True

# Datos especiales

# List
vocals = ['a', 'e', 'i', 'o', 'u']

# Tuple
keywords = ('w', 'a', 's', 'd', 'e')

# Set
data_set = {'Leonardo', 23, True}

# Dict
my_info = {
  'name': 'Leonardo', # clave: valor
  'age': 23,
  'is_married': False,
  'is_programmer': True
}

# Todo en Python es un objeto
## Podemos ver que es un objeto de un clase, así pasará con los demás tipos de datos; esto nos permiten tener ventajas de manipulaciíon a través de métodos
print(type(name)) # <class 'str'> -> significa que hace parte de la clase de string
print(type(data_set)) # <class 'set'> -> significa que hace parte de clase de set