# Ejercicio de conjuntos

python_course = {'ana', 'luis', 'maría', 'pedro'}
java_course = {'pepito', 'pedro', 'carlos', 'ricardo'}

## Estudiantes que están en ambos cursos
students_both_courses = python_course.intersection(java_course)
print("Estudiantes en ambos cursos:", students_both_courses)

## Estudiantes que únicamente están en el curso de Python
students_unique_python = python_course.difference(java_course)
print("Estudiantes únicamente en el curso de Python:", students_unique_python)

## Todos los estudiantes
all_students = python_course.union(java_course)
print("Todos los estudiantes:", all_students)
