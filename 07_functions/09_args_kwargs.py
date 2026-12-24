# *args y **kwargs

# Esto es lo que usamos cuando no sabemos cuántos parámetros va a tener la función
def big_function(*args):
  print(args)
  return sum(args)

big_function(1, 2, 3, 4, 5, 6, 7) # (1, 2, 3, 4, 5, 6, 7) -> y puedo seguir pasándole más argumentos, todo lo que pasa por *args lo convierte a una tupla
print(big_function(1, 2, 3, 4, 5))

# Es cuando necesitamos construir un diccionario, vamos poniendo nombre: valor para cada argumento que pasamos
def other_big_function(**kwargs):
  print(kwargs)

other_big_function(num1=1, num2=2, num3=3) # {'num1': 1, 'num2': 2, 'num3': 3}
