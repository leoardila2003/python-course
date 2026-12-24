user = {
  'name': "Leonardo",
  'age': 23,
  'greet': "Hola mundo",
  'numbers': [1, 2, 3]
}

# Métodos de agregación y eliminación en diccionarios (dicts)

## copy
### Generamos un nuevo diccionario a través de una copia del original
user_copy = user.copy()
print("user original", user)
print("copia de user", user_copy)

## pop
### Eliminamos un valor a través de su llave
user.pop("age")
print("user después del pop: ", user)

## popitem
### Elimina el último valor del diccionario
user.popitem()
print("user después de popitem: ", user)

## update
### Nos ayuda a actualizar un valor, le podemos pasar varios pares clave valor existentes o no y las actualiza, cuando no existen pues las crea
user.update({'name': "José", 'skills': ["python", "c#"]}) # actualizón name y creó skills
print(user)

## -----------
user['languages'] = user.get('languages', []) # usamos el get (usando la funcionalidad de valor por defecto) para crear la clave 'languages' con un valor
print(user)
## append
### Es el método de las listas, usado desde la perspectiva del valor de una clave
user['languages'].append('python')
print(user)
