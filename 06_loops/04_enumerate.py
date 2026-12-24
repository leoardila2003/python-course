# Enumerables

"""
Nos ayuda a acceder a los índices de un string, lista, set o tupla, ya que cuando hacemos un for no tenemos acceso al índice solo al elemento.
Entonces lo que hace el enumerate es:

Nos devuelve un objeto de tipo enumerable, el cuál se puede convertir a una lista y nos retornaría esto:
print(list(enumerate('casa'))) # [(0, 'c'), (1, 'a'), (2, 's'), (3, 'a')]
"""

for i, char in enumerate('Devtalles'):
  print(i, char)
  
for i, fruit in enumerate(['manzana', 'fresa', 'uva', 'pera']):
  print(i, fruit)
  
for i, num in enumerate(list(range(0, 100))):
  print(i, num)
  if num == 30:
    print("Aquí estoy")