# Palabras break, continue, pass

"""
En Python estas palabras comúnmente se usan en los bucles y cada una sirve para:
- break, proporciona la oportunidad de cerrar el bucle cuando se activa una condición externa. Debe ponerse la instrucción break dentro del bloque de 
código bajo la instrucción de su bucle, generalmente despuès de una instrucción if condicional.
- continue, proporciona la oportunidad de omitir la parte de un bucle en la que se activa una condición externa, pero continuar para completar el resto del 
bucle. Es decir, la iteración actual del bucle se interrumpirá, pero el probrama volverá a la parte superior del bucle.
- pass, permite manejar una condición sin que el bucle se vea afectado; todo el bucle se continuará leyéndose.
"""

## pass
for item in [1, 2, 3, 4]:
  pass # lo que hacemos es saltarnos el bloque de código, o sea lo está ignorando

## break
for item in [1, 2, 3, 4]:
  print(item) # imprimimos primero el item
  if item % 2 == 0: # el item que sea par ingresa
    break # cuando encuentra el primer item que sea par, para la ejecución del bucle
  
## continue
num = 0
while num <= len([1, 2, 3, 4]):
  num += 1 # le va sumando al contador de 1 en 1 hasta que ya no sea menor o igual que la longitude de la lista
  if num == 3: continue # pero cuando el num es 3 lo ignora, o sea ese valor no llega a la instrucción de abajo
  print(num) # el 3 no llego a esta instrucción pero si las demás, el continue ignoró este valor