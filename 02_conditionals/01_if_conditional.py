# La condicional if
is_old = False

"""
Esta condicional significa "si", si cierta condición se cumple pasa esto, si no se cumple, no se ejecuta su bloque.
if condition:
  # code to execute...
  
Ahora, cuando la condición del if no se cumple, tenemos otra palabra llamada "else", que actúa como lo que va a pasar 
por defecto sino se cumple la condición evaluada.
if condition:
  # code to execute...
else:
  # if not True
La sentencia "else" no lleva condición y tampoco es obligatoria ponerla, pero si necesitamos que si no se cumple la condición 
pues que ocurra algo por defecto.
"""

if is_old: # Con esto condicionamos: si es mayor: pasa esto
  print("Puedes manejar")
else:
  print("No puedes manejar")
  

## Ejemplo, para cuando hay un programa de licencia de estudiantes
is_student = False

if is_student:
  print("Puedes acceder a la licencia de estudiante")
else:
  print("Lo siento, no eres estudiante. No puedes acceder a esta licencia")