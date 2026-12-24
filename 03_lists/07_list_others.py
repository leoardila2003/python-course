# Otras aplicaciones

## podemos crear las listas a mano hasta cierto índice pero no es eficiente para listas demasiado largas
numbers = [1, 2, 3, 4, 5]
## llenar listas usando la función range()

"""
Pero al usar el range no solo podemos poner hasta donde debe llegar, sino desde donde comienza, hasta donde termina (ya visto) y de cuanto en cuanto 
avanza, así es:
- range(stop) -> la primera forma de usarse, le índicamos cuando para y el inicio siempre es 0
- range(start, stop, step?) -> segunda forma de usarse, le índicamos desde donde comienza y hasta el número que llega, y de cuanto en cuanto avanza

Importante a tener en cuenta que llega un número menos que el stop, entonces si es 100 llega hasta el 99.
"""

new_numbers = list(range(1, 100)) # generamos una lista hasta 100, [1, 2, 3, 4, ..., 100]
print(new_numbers)

sentence = " ".join(['Hola', 'mundo', 'desde', 'Python']) # generamos un string usando una lista
print(sentence)

## sum, la suma de todos los elementos de una lista
print(sum(new_numbers)) # 4950
## max, obtener el valor mayor de todos los elementos de la lista
print(max(new_numbers)) # 99
## min, obtener el valor menor de todos los elementos de la lista
print(min(new_numbers)) # 1
## len, longitud o cantidad de elementos en la lista
print(len(new_numbers)) # 100