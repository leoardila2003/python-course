# Métodos de ordenamiento en las listas

"""
Estos métodos nos ayudarán a ordenar de forma más fácil una lista, son:
- sort(reverse=True?) -> es una forma de ordenar la lista de forma ascendente y si le pasamos el reverse=True, lo hacemos de forma descendente
"""

letters = ['a', 'b', 'm', 'o', 'c', 'z', 'g', 'd', 'e']
print("lista original:", letters)

## sort
letters.sort() # este método muta la lista original
print("lista ordenada de menor a mayor", letters)
letters.sort(reverse=True)
print("lista ordenada de mayor a menor", letters)

## sorted
letters_sort = sorted(letters) # en vez de ser un método, es una built-in function que crea una lista nueva

## reverse
letters.reverse() # solo modifica la lista y la ordena de forma descendente