# Alcance (scopes)

"""
Contexto en el que la variable es reconocida por el programa y dependiendo de esto podemos utilizar en cierta parte o no
"""

global_variable = "Soy global" # Es una variable de alcance global, puede ser accedida por todo el programa
# print(enclosing_variable) # No puede ser accedida desde acá ya que en este contexto no existe, solo existe en outer_function -> inner_function (en estas dos funciones)

def outer_function():
  enclosing_variable = "Soy encerrada" # Es una variable de alcance local en la función, solo puede ser accedida dentro de esta función
  print(global_variable, enclosing_variable) # global_variable puede ser accedida desde acá ya que es global
  # print(local_variable) # No puede ser accedida desde acá ya que en este contexto no existe, solo existe en inner_function
  
  def inner_function(): # podemos tener funciones dentro de otras funciones
    local_variable = "Soy local" # Es una variable de alcance local dentro de esta función, no se puede usar fuera de esta
    print(global_variable) # Puede ser accedida porque es global
    print(enclosing_variable) # Puede ser accedida porque está definida dentro de la función que encapsula esta
    print(local_variable) # Puede ser accedida desde acá porque está definida dentro de esta función
    
  inner_function() # La llamamos desde outer_function
    

outer_function()
