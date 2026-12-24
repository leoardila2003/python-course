# Instrucciones

"""
Crearás un programa de evaluación de candidatos potenciales con conocimientos en Python para RH.
Obtendrás el nombre, años de experiencia y habilidades.

Evalúar:
- Si el candidato sabe Python/Django, tiene +3 años de experiencia: Candidato óptimo
- Si el candidato sabe Python/Django, tiene +1 año de experiencia: Buen candidato
- Si el candidato sabe Python/Django: Posible candidato
- Si el candidato no sabe Python/Django: No óptimo, se guardará su CV
"""

name = input("Ingresa tu nombre: ")
years_experience = int(input("Ingresa tus años de experiencia: "))
languages = input("Ingresa los lenguajes o frameworks que manejas (escribirlas en formatos de lang1, lang2, lang3, ... y en minúsculas): ")

splited_languages = languages.lower().split(",")
know_languages_required = ("python" in splited_languages or "django" in splited_languages)

if know_languages_required and years_experience >= 3:
  print(f"{name} es un candidato óptimo")
elif know_languages_required and years_experience >= 1:
  print(f"{name} es un buen candidato")
elif know_languages_required and years_experience == 0:
  print(f"{name} es un posible candidato")
elif not know_languages_required:
  print(f"{name} no es óptimo, se guardará su CV")
  
