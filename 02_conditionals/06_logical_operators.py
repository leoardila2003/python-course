# Operadores lógicos

"""
Los operadores lógicos nos ayudan a evalúar condiciones, por ejemplo si necesitamos saber si esta condición y esta otra se cumplen.
Esto nos ayudará a ser más concretos al momento de crear nuestras condicionales, existen estos tres:
- and (si las dos se cumplen, entonces el resultado es True, sino es False)
- or (si alguna de las dos se cumple, entonces el resultado es True, si ninguna se cumple es False)
- not (devuelve la negación de condición, si es True devuelve False y si es False devuelve True)
Nos ayudarán a evalúar dos condiciones, el not solo una.
"""

# and (las dos condiciones deben se verdaderas)
print(True and True) # True
print(True and False) # False (con que al menos uno sea falso, el resultado es falso)
print(False and True) # False
print(False and False) # False

# or (alguna o las dos condiciones deben ser verdaderas)
print(True or True) # True
print(False or True) # True
print(True or False) # True
print(False or False) # False (ninguna de las condiciones fue verdadera)

# not
print(not True) # False
print(not False) # True

print(not (True and False)) # True (True and False) da False, pero al negarlo es True

# Ejemplo real
## and
age = 25
licensed = True

if age >= 18 and licensed:
  print("Puedes conducir")
  
## or
is_student = False
has_membership = True

if is_student or has_membership:
  print("Obtienes un descuento especial")
  
## not
is_admin = True

if not is_admin:
  print("Acceso denegado")
else:
  print("Acceso correcto")