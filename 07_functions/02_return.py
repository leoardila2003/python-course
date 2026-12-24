# Return

"""
Es una palabra reservada que nos ayuda como su nombre lo dice a que una función retorne un valor, puede ser de cualquier tipo este retorno 
esto nos puede servir si queremos imprimir en otro lado el valor de una operación de la función, si deseamos guardar el valor resultado de 
esa función en una variable y para muchas otras cosas más.

def subs_2_1():
  return 2 - 1
  
print(subs_2_1()) # 1
"""

def hello():
  print("Hola mundo, desd función")
  return "Hola desde RETURN"

print(hello()) # Hola mundo, desd función -> print en la función
# Hola desde RETURN -> return en la función

def sum_2_2():
  return 2 + 2

print(sum_2_2())
