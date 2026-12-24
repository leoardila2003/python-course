# Métodos de los conjuntos (set) parte 1

my_set = {1, 2, 3}

## add
my_set.add(4) # agrega un elemento en el set, si el elemento existe ignora el add
print(my_set)

## remove
my_set.remove(2) # elimna un elemento en el set, si no lo encuentra nos lanza un error
print(my_set)

## discard
my_set.discard(0) # hace lo mismo que el remove, si no encuentra al elemento retorna None en vez de error
print(my_set)

## pop
print(my_set.pop()) # elimina un elemento en el set de forma aleatoria y nos retorna el elemento que eliminó
print(my_set)
