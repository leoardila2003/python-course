# La condicional elif
is_old = False
is_licenced = False

"""
Esta condicional significa "pero si", cuando esta condicional se activa es porque la condición del if no pasó 
pero tenemos otra condición que evalúar, esta va entre el if y el else, no es obligatoria y puede ir cuantas 
veces quiera.
if condition_1:
  # code to execute for condition_1
elif condition_2:
  # code to execute for condition_2 and condition_1 is False
elif condition_3:
  # code to execute for condition_3 when condition_1 and condition_2 is False
else:
  # none is True
Como podemos ver, hay dos "elif" y los dos van entre el if y el else, esto son para evalúar demás condiciones si no pasa 
el if pero debemos seguir evalúando.
"""

if is_old:
  print("Es mayor")
elif is_licenced:
  print("Tiene licencia")
else:
  print("No es mayor y no tiene licencia")
