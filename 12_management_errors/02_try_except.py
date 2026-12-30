# Try - Except

def divide_number(x: int, y: int) -> float:
  return x / y

try: # intentar
  x = int(input("Ingresa el numerador: "))
  y = int(input("Ingresa el denominador: "))
  
  print(divide_number(x, y))

except ZeroDivisionError: # a este bloque llegamos si sucede el error de que estamos dividiendo entre 0
  print("No se puede dividir entre 0")
except ValueError: # a este bloque llegamos si sucede el error de que ingresamos un valor invalido
  print("El valor ingresado no es coherente en la operación")
except Exception as e: # si al intentarlo da error entonces llegamos al bloque del except
  print(type(e))