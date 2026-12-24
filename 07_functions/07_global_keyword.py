# Palabra clave global

"""
Esta palabra nos sirve para cambiar el valor de esta variable de manera global, ya que si no lo hacemos con esto solo cambieremos el valor de esta 
dentro del contexto que la estamos usando.
"""


tax = 0.16

def change_global():
  global tax # Antes de hacer el cambio de forma global ponemos el global var
  tax = 0.20
  
  # tax = 0.19 # Cambio de forma local
  print(20 * tax)
  # print(tax) # Se aplicó el cambio dentro de la función a 0.19 pero globalmente sigue del 0.16

print(tax) # 0.20 después del global, pero sin el global seguría en 0.16

change_global()