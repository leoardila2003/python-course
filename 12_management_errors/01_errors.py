# Errores

# print("Hola mundo" -> SyntaxError, falta un paréntesis
# print(x) -> NameError, la variable no está definida

x = "5"
y = 7
# print(x + y) -> TypeError, no se puede sumar un entero con un str
# int("Holaaa") -> ValueError, el str no se puede convertir a un entero

lista = [1, 2, 3]
# print(lista[9]) -> IndexError, el índice no existe en la lista

my_dict = {
  "a": 1
}

# print(my_dict["b"]) -> KeyError, no existe la llave b