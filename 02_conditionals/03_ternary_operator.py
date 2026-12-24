# Operador ternario
## Significa hacer un if - else en una sola línea

# Evaluación normal
is_student = True

if is_student:
  print("Puedes obtener licencia de estudiante")
else:
  print("No puedes obtener licencia de estudiante")

# Evaluación con ternarios
## value to if is True + if + condition + else + value to if is False
get_license = "Licencia de estudiante" if is_student else "No puedes obtener licencia de estudiante"
print(get_license)