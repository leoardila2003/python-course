# Tuplas

"""
Las tuplas son estructuras de datos indexadas por índices desde la posición 0 hasta la n, estas pueden recibir cualquier tipo de dato en ellas pero 
tienen una caracteristica, son inmutables, no se pueden agrandar, actualizar o eliminar datos de esta estructura.
"""

my_tuple = (1, 2, 3, 4, 'Hola', True, 2, 'Hi', 5)
print(my_tuple)

## son ordenadas
print(my_tuple[2]) # obtengo valor por el índice

## Métodos

### count, saber cuantas veces aparece un valor en la tupla, si no existe el valor retorna 0
print(my_tuple.count(2))

### index, me trae el índice del valor, también tiene los posibles valores de start y stop (siempre trae la primera aparición)
### start, desde que índice va a empezar la búsqueda
### stop, hasta que índice va a llegar
print(my_tuple.index("Hola")) 
