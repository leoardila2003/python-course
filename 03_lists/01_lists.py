# Listas

"""
Las listas son estructuras de datos ordenadas por índices, van desde el elemento 0 hasta la n en posiciones similares a las cadenas, 
además nos permiten almacenar varios tipos de datos en la misma lista, no nos límita solo ha uno.

Importante saber que estas son mutables a diferencia de las cadenas que no pueden ser modificadas, estas se les puede actualizar, agregar 
y eliminar, además se les puede iterar, o sea que puede recorrerse elemento por elemento.

exameple_list = [1, True, 90.2, -7, 'Leo'] # índices: 0 -> 1, 1 -> True, 2 -> 90.2, 3 -> -7, 4 -> 'Leo'
"""

numbers = [1, 2, 3, 4, 5]
letters = ['a', 'b', 'c']

## No nos límita a un solo tipo de dato
list_mix = [2, 'z', True, [1, 2, 3], 10.5]

# Ejemplo de la vida real
shopping_cart_elements = ['laptop', 'silla gamer', 'café']
print(shopping_cart_elements)
print(type(list_mix))