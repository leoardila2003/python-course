# Barra de bateria

"""
Tu teléfono muestra el nivel de bateria mediante una fila de 5 barras.
Cada barra completa representa representa un 20% de la bateria. Una barra solo se ilumina 
cuando se alcanza la totalidad del 20%.

Escribe una función battery_bars(percent) que devuelve el estado de la bateria como una cadena de 
texto: '#' para una barra iluminada y '.' para una vacía, todo ello encerrado en corchetes.
"""

def battery_bars(percent):
  if percent < 100:
    return f"[{"#" * (percent // 20)}{"." * (5 - (percent // 20))}]"
  else:
    return "[#####]"
  

print(battery_bars(70))

print(1 // 20)
