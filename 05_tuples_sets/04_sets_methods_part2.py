# Métodos de los conjuntos (set) parte 2

one_set = {1, 2, 3}
two_set = {4, 5, 6}

## tener en cuenta, el set que prima es el set que usa el método no el que se pasa como argumento

## union
union_set = one_set.union(two_set) # retorna un nuevo set uniendo el set que usa el método con el que se pasa como argumento
print(union_set)

## intersection
one_set = {1, 2, 3, 4}
two_set = {3, 4, 5, 6}
intersection_set = one_set.intersection(two_set) # retorna un nuevo set con los elementos en común del el set que usa el método con el que se pasa como argumento
print(intersection_set)

## difference
one_set = {1, 2, 3, 4}
two_set = {3, 4, 5, 6}
difference_set = one_set.difference(two_set) # retorna un nuevo set con los elementos que se encuentran en el primero (el que usa el método) que no tiene el segundo (el que se pasa como argumento)
print(difference_set) # {1, 2}
difference_set = two_set.difference(one_set)
print(difference_set) # {5, 6}