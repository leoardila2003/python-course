# Métodos para buscar valores dentro de las listas

"""
Estos métodos nos van a ayudar a buscar elementos en la lista de forma más cómoda, son:
- index(value, start?, stop?) -> nos ayuda a saber la posición de la primera vez que aparece el elemento, además nos da otros 2 posibles valores más desde donde hasta donde buscamos
- count(value) -> nos ayuda a saber cuantas veces aparece el valor en la lista
"""

numbers = [1, 2, 3, 4, 5]
print("lista original", numbers)

## index
print(numbers.index(1)) # 0 -> buscamos el índice de la primera vez que aparece este valor
print(numbers.index(3, 1)) # 2 -> buscamos el índice de la primera vez que aparece este valor desde la posición 1
# print(numbers.index(5, 0, 3)) error -> si no encuentra el valor nos lanza un error

## count
print(numbers.count(2)) # 1 -> cuántas veces aparece el número 2 en la lista