# Cadenas de texto o string
sayhi = "Hola" # Se pueden escribir usando "" comillas dobles
sayhi2 = 'Holaaa' # O usando '' comillas simples
presentation = """
Esto es una presentación de mi persona, soy:

Leonardo, tengo 23 años. 
No estoy casado y soy programador
""" # Esto es un string multilíne, se puede escribir con comillas simples o dobles

print(sayhi)
print(sayhi2)
print(presentation)

# Concatenación
name = "Leonardo"
lastname = "De la cruz"

## Crear nombre completo usando la concatenación
full_name = name + lastname ### No es la mejor práctica

## Pero la mayor recomendación es usar el f de formatter
full_name = f"{name} {lastname}"
print(full_name)
