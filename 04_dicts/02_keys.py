# Llaves de diccionarios (keys)

user = {
  'name': "Leonardo",
  'age': 23,
  'email': "notiene@mail.com"
}

## cambiar valores o agregar valores por las llaves
user['email'] = "leonardo@mail.com" # hacemos referencia a la llave existente y sobreescribimos la llave
print(user)

user['country'] = "Colombia" # agregamos una nueva llave con su valor
print(user)