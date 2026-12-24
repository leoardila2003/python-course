# Control de flujo
edad = int(input("Ingresa tu edad: "))

## Evalúamos si es un niño, adolescente, adulto o adulto mayor
if edad < 0:
  print("La edad no puede ser negativa")
elif edad < 12:
  print("Eres un niño")
elif edad >= 12 and edad < 18:
  print("Eres un adolescente")
elif edad <= 60:
  print("Eres un adulto")
else:
  print("Eres un adulto mayor")