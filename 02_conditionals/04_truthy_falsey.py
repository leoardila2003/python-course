# El truthy y el falsey

"""
Son valores que sin ser explicitamente True o False, implicitamente se sabe que lo son, por ejemplo.
Truthy:
- True
- "O" (cadena no vacía es True)
- [1, 2] (lista con valores es True)
- {name: "Leonardo"} (objeto con valores es True)
- 1 (número entero con valor diferente de 0 es True)
- 20.4 (número decimal con valor diferente de 0 es True)
- (1, 2) (tupla con valores es True)
- {4, False} (set con valores es True)

Falsey:
- False
- 0 (número igual a 0 es False)
- Todos los demás pero sin valores dentro es False ("", {}, [], ())
- None (significa sin valor o vacío, es False)

Para rectificar, podemos saber si un valor es Truthy o Falsey es usando la función "bool()", esto 
nos devuelve si es True o False
"""

print(bool("")) # False
print(bool([1, 2])) # True
print(bool(-892)) # True
print(bool({})) # False
