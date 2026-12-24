# Bucle while

"""
Este bucle se usa para ejecutar un bloque de código mientras una condición sea verdadera, lo importante a tener en cuenta es 
fijarnos que de verdad en algún momento va a llegar a ser falsa porque si siempre es verdadera, armamos un bucle infinito y 
esto no es deseable, consume recursos y en ámbientes de producción el costo puede ser muy elevado.

Se utiliza es cuando no se sabe cuantas iteraciones se tienen que hacer hasta que la condición sea falsa.

Estructura:
while condition:
  # bloque que se ejecuta mientras la condición es verdadera
  
Además podemos agregarle un else para que usemos cuando termine el bucle:

num = 0
while num <= 10:
  print("contador en:", num)
  num += 1
else:
  print("Finalizó")
"""

## ejemplo de contador
num = 0
while num <= 10: # mientras num sea menor o igual que 10 entonces
  print("contador en:", num) # 0, 1, 2, 3, ..., 10 -> para
  num += 1
else:
  print("Finalizó")

## ejemplo, hasta que el usuario no ponga la opción que necesitamos no lo dejaremos avanzar
response = ''
while response.lower() != 'python':
  response = input("Escribe python para salir: ")
else:
  print("Terminamos")