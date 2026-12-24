# Operadores de membresia

"""
Estos los usamos para saber si cierto valor o valores pertencena a cierto grupo, por ejemplo sets, tuplas, listas, strings y diccionarios, cada uno 
con sus respectivos mátices.
Son:
- in (pertence)
- not in (no pertenece)
Estos siempre retornan valores booleanos.
"""

# in
print("lo" in "lost") # True, 'lo' si pertence a esta cadena
print("age" in {'age': 1}) # True, age es una llave del diccionario
print(11 in [1, 2, 3, 4, 5, 6, -1]) # False, 11 no pertenece a la lista

# not in
print("manzana" not in ("fresas", "maracuyá", "mango")) # True, manzana no está en la tupla
print(1 not in [1, 2, 3, 4, 5, 6]) # False, 1 si está en la lista
