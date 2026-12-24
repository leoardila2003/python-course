# Conjuntos (set)

"""
Los sets son estruturas de datos mutables, o sea que permiten ser modificadas y además son el equivalente a los conjuntos en las 
matemáticas, ya que esta estructura contiene sus mismas operaciones, la caracteristica más importante de los sets es que sus valores 
no se pueden repetir.
- No tiene índices, o sea es desordenada
"""

my_set = {1, 2, 3, 4, 5, 4, 3, 2} # por más de que yo escriba varios datos repetidos, al mostrarlos o al usarlo no se van a tomar en cuenta y se va a usar uno de cada uno
# descarta los repetidos y toma la primera vez que aparece cada uno
print(my_set) # {1, 2, 3, 4, 5}

## Ejemplo con strings
usernames = {"ricardo123", "fernando123", "devi", "devi"}
print(usernames) # lo muestra limpio y sin repetidos