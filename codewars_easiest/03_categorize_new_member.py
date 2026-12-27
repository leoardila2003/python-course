# Categorizar nuevo miembro

"""
El Western Suburbs Croquet Club cuenta con dos categorías de membresía: Senior (para personas mayores) y Open. El 
club solicita ayuda para diseñar un formulario de inscripción que determine, para cada posible miembro, en que 
categoría debe ser incluido.

Para pertenecer a la categoría Senior, el miembro debe tener al menos 55 años de edad y un hándicap superior a 7. En 
este club de croquet, los hándicaps oscilan entre -2 y 26; cuanto mejor sea el jugador, menor será su hándicap.

Entrada:
La entrada consiste en una lista de pares, cada par contiene información sobre un posible miembro: un número entero 
que represente su edad y otro que represente sun hándicap.

Salida:
La salida consiste en una lista de valores de tipo cadena que indica su categoría Senior o Open en la que debe ser clasificado 
cada miembro.
"""

def open_or_senior(data: list):
  classifcations = []
  
  for e in data:
    if e[0] >= 55 and e[1] > 7:
        classifcations.append("Senior")
    else:
      classifcations.append("Open")

  return classifcations

## Solución con list comprehension
"""
def openOrSenior(data):
  return ["Senior" if age >= 55 and handicap >= 8 else "Open" for (age, handicap) in data]

Se recorre cada dato de la lista, y se evalúa por desestructuración de la tupla, un poco más legible
"""


print(open_or_senior([[18, 20], [45, 2], [61, 12], [37, 6], [21, 21], [78, 9]]))
print(open_or_senior([(16, 23), (73, 1), (56, 20), (1, -1)]))
