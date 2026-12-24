# Métodos de eliminación en las listas

"""
Con estos métodos se nos facilitará eliminar datos de la lista original, son:
- pop(value?) -> elimina el último elemento de la lista, tiene un parámetro opcional que sería el índice (si se lo pasamos elimna el valor del índice)
- remove(value) -> elimina la primera vez que aparece ese valor en la lista
- clear() -> elimina todos los elementos de la lista
"""

numbers = [1, 2, 3, 4, 5]
print("lista original:", numbers)

## pop
numbers.pop() # por defecto coge el índice -1 pero le podemos pasar un índice para que elimine el valor ubicado
print("lista después del pop:", numbers)

## remove
numbers.remove(2) # elimina la primera vez que aparece el valor en la lista
print("lista después del remove:", numbers)

## clear
numbers.clear() # elimina todos los valores de la lista
print(numbers)
