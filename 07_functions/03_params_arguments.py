# Parámetros y argumentos

"""
Los parámetros: son los que se definen dentro de los paréntesis al momento de crear la función
Los argumentos: son los datos que se pasan al momento de llamar a la función

Esto nos ayuda a darle mucha más funcionalidades y carácteristicas a nuestras funciones, ya que son más dinámicas 
a poder jugar y hacer operaciones con datos que va a recibir al momento de ejecutarse, claro esta que ya contiene 
las reglas y se debe saber el tipo de dato que estos parámetros van a tener.
"""

def hello(greet, name): # los parámetros son: greet, name
  print(f"{greet}, {name}")
  
hello("Hola", "Leonardo") # los argumentos son: "Hola", "Leonardo"
