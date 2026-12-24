# Conversión de tipos de datos

"""
Es importante tener en cuenta que hay conversiones de datos que van a dar error porque una cadena 'Hola' no se puede convertir a int o float, pero por ejemplo si a bool porque hay valor 
dentro de las comillas (True), si no hubiera sería False, y otra cosa es el tema de que al pasar de float a int perderemos los valores después del .
"""

value = 100
type_value = type(value)
print(type_value) # int

# int -> str
value = str(100)
type_value = type(value)
print(type_value) # str

# str -> int
value = int("100")
type_value = type(value)
print(type_value) # int

# str -> float
value = float("100")
type_value = type(value)
print(type_value) # float