# Else - Finally

def divide_number(x: int, y: int) -> float:
  return x / y

try: # intentar
  x = int(input("Ingresa el numerador: "))
  y = int(input("Ingresa el denominador: "))

except ZeroDivisionError: # a este bloque llegamos si sucede el error de que estamos dividiendo entre 0
  print("No se puede dividir entre 0")
except ValueError: # a este bloque llegamos si sucede el error de que ingresamos un valor invalido
  print("El valor ingresado no es coherente en la operación")
except Exception as e: # si al intentarlo da error entonces llegamos al bloque del except
  print(type(e))
else: # cuando no haya ningún error el else se encarga de la respuesta, mientras el try de la lógica
  print(divide_number(x, y))
finally: # este bloque se ejecuta sin importar que haya error o no, se puede usar por ejemplo para cerrar conexiones a la db después de ejecutar una query
  print("Gracias por usar nuestra calculadora")