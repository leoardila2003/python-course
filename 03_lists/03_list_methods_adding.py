# Métodos de agregación en las listas

"""
Como sabemos que todo en Python son objetos, entonces una lista ya es uno, estos tienen métodos o funcionalidades que nos ayudan a manipularlos 
y de mejor forma operarlas, estos serían métodos para agregar datos a las listas:
- append(value) -> nos ayuda agregar un valor al final de la lista
- insert(index, value) -> nos ayuda a insertar un valor en el índice indicado
- extend([values]) -> recibe una lista y extiende la original desde el último índice
"""

numbers = [1, 2, 3, 4, 5]
print("lista original:", numbers)

## append
numbers.append(100) # agregamos el 100 al final de la lista
print("lista después del append:", numbers)

## insert
numbers.insert(0, 0) # agregamos el 0 al principio de la lista
print("lista después del insert:", numbers)

## extend
numbers.extend([200, 300, 400, 500]) # combina esta lista con la original y le agrega estos valores desde la última posición
print("lista después del extend:", numbers)
