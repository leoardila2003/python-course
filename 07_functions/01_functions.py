# Funciones

"""
Son módulos o bloques de código de una acción que se repite más de dos veces, por ejemplo si tenemos que recoger datos de usuarios, pacientes, 
doctores y demás datos, debemos normalizarlos, entonces en vez de repetir esta acción cuántas veces sea necesaria, lo que se hace es crear una 
función que normalice datos y solo la mandamos a llamar cuando la necesitemos, así centramos la lógica en un solo lado y la podemos usar cuando 
la necesitemos.

La idea es módular y reutilizar código, no se debe repetir la misma funcionalidad un montón de veces para que cuando necesitemos cambiar algo no 
lo debamos hacer en tantos lados, es mejor prevenir errores y solo hacer el cambio en un lado, en la función.

def name_function(params ...):
  # code to execute
  
def -> palabra reservada para crear funciones
name_function -> nombre de la función
params -> parámetros o datos que recibe la función (opcionales)
body -> código que va dentro de la función
"""

def hello():
  print("Hola mundo, desde función")
  
hello() # Hola mundo, desde función -> mando a llamar a la función

def bye():
  print("Adiós mundo, desde función")

bye()