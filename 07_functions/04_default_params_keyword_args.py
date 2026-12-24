# Parámetros por defecto y argumentos por palabra clave

"""
Esto es sencillo, lo que nos índican acá es que los parámetros pueden tener un valor por defecto si no les llegamos a pasar un 
valor al momento de llamar a la función y para los argumentos por palabra clave nos quieren decir que no estamos obligados a 
pasar los argumentos en orden, sino que llamamos a los parámetros con su nombre y les pasamos los argumentos.

def function_1(param_2, param_1="Hola"): # El parámetro "param_1" tiene un valor por defecto
  print(param_1, param_2)
  
function_1(param_2="Cómo vas") # Hola Cómo vas -> Usamos el parámetro por defecto ya que no pasamos el valor al param_1 y argumentos por palabra clave que usamos el nombre del parámetro para darle valor
function_1("Aló", "Qué tal") # Aló Qué tal -> Le pasamos otro valor a param_1 para que no use su valor por defecto y le pasamos valor a param_2 sin argumentos por palabra clave
function_1(param_1="Chao", param_2="Leonardo") # Chao Leonardo -> Usamos argumentos por palabra clave para los dos parámetros

Esto es funcional cuando tenemos funciones que reciben varios argumentos o cuando tenemos parámetros que ya tienen valor por 
defecto, entonces lo que hacemos es seccionar y saber que argumento estamos pasando a cada parámetro.
"""

def hello(name="Invitado", greet="Hola"): # greet es un parámetro con valor por defecto, al igual que name
  print(f"{greet}, {name}")

hello() # Hola, Invitado -> Usa los parámetros por defecto
hello(greet="Hello") # Hello, Invitado -> Usa el parámetro por defecto de name y usa el argumento por palabra clave en greet
  