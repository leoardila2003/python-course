students = {
  'ana': [8, 7, 9],
  'luis': [6, 5, 7],
  'sofía': [10, 9, 10]
}

# agregar nuevo estudiante
students['daniel'] = [3, 9, 6]
print(students)
# sacar el promedio de un estudiante existente
print(f"""
      Estudiantes disponibles para sacar el promedio:
      {", ".join(list(students.keys()))}
      """)
student_searched = input("Ingresa el nombre del estudiante: ").lower()

if student_searched in students:
  average_student = sum(students[student_searched]) / len(students[student_searched]) if len(students[student_searched]) > 0 else 0 # sacamos el promedio del estudiante buscado, sino tiene notas es 0
  print(f"El estudiante {student_searched} tiene de promedio {average_student}")
else:
  print(f"El estudiante {student_searched} no se encuentra registrado en el sistema")
# el promedio del estudiante nuevo
average_new_student = sum(students['daniel']) / len(students['daniel']) if len(students['daniel']) > 0 else 0
print(f"El promedio del nuevo estudiante es {average_new_student}")