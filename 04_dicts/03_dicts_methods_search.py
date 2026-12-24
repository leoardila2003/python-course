user = {
  'name': "Leonardo",
  'age': 23,
  'greet': "Hola mundo",
  'numbers': [1, 2, 3]
}

# Métodos de búsqueda en los diccionarios

## get
### Esta es una forma segura de acceder a las llaves, porque cuando la llave existe retorna su valor pero cuando no existe la llave retorna None, también le podemos agregar un valor por defecto si no existe la llave
print(user.get('name')) # Leonardo
print(user.get('country')) # None, porque no existe la llave 'country'
print(user.get('skills', [])) # [], porque no existe la llave 'skills' pero por defecto nos la trae como []

## keys
### Esta es una forma de obtener todas las llaves del diccionario, trae un tipo dict_keys, lo que se hace es pasarlo a list para que se pueda manipular mejor la información
print(list(user.keys())) # ["name", "age", "greet", "numbers"]
print("name" in user.keys()) # True
print("name" in list(user.keys())) # True

## values
### Esta es una forma de obtener todos los valores del diccionario, trae un tipo dict_values, lo que se hace es pasarlo a list para que se pueda manipular mejor la información
print(list(user.values())) # ['Leonardo', 23, 'Hola mundo', [1, 2, 3]]
print(23 in user.values()) # True
print(23 in list(user.values())) # True

## items
### Este método es una forma de obtener todos los valores clave: valor en forma de dict_items, lo que se hace es pasarlo a list para que sea una lista de tuplas para manipular mejor la información
print(user.items())
print(list(user.items()))