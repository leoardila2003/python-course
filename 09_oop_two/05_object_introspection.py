# Introspección de objetos

"""
Es la capacidad del lenguaje de evaluar los atributos y métodos del objeto en tiempo de ejecución
"""

x = [1, 2, 3]

print(type(x)) # ver el tipo de un objeto
print(dir(x)) # traer la lista de atributos y métodos de un objeto
print(hasattr(x, "__len__")) # verificamos si cierto atributo o método existe dentro del objeto
print(getattr(x, "append")) # nos da la referecncia del método
print(callable(x.append)) # se puede llamar?
print(id(x)) # saber la dirección de memoria del objeto
