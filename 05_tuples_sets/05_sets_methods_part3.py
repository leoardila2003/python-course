# Métodos de conjuntos (set) parte 3
one_set = {1, 2, 3, 4}
two_set = {3, 4, 5, 6}

## symmetric_difference
symmetric_difference_set = one_set.symmetric_difference(two_set) # nos retorna un nuevo set con los elementos que están en los dos conjuntos más no los que están en común
print(symmetric_difference_set) # {1, 2, 5, 6}

## issubset
one_set = {1, 2}
two_set = {1, 2, 3, 4}
print(one_set.issubset(two_set)) # True, nos retorna un booleano si el set 1 (el que usa el método) es subcojunto del set 2 (el que se pasa por los argumentos)
print(two_set.issubset(one_set)) # False

## issuperset
one_set = {1, 2}
two_set = {1, 2, 3, 4}
print(one_set.issuperset(two_set)) # False, nos retorna un booleano si el set 1 (el que usa el método) contiene al set 2 (el que se pasa por los argumentos)
print(two_set.issuperset(one_set)) # True