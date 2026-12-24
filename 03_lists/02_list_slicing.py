# Rebanar o cortar listas
shopping_cart = ['camisas', 'tenis', 'medias', 'pantalones']
print(shopping_cart) # imprimir lista

## Consultar valor por índice
print(shopping_cart[0]) # camisas
print(shopping_cart[1]) # tenis
print(shopping_cart[3]) # pantalones

## [start:end] lo mismo que en las cadenas
print(shopping_cart[0:2]) # ['camisas', 'tenis'] # el valor de end no se toma en cuenta o es end - 1
print(shopping_cart[1:3]) # ['tenis', 'medias'] # el recorte de listas crea listas nuevas, no modifican la actual
new_shopping_cart = shopping_cart[1:3]
print(new_shopping_cart) # creamos una lista nueva en base al recorte de la original

# Mutar listas
new_shopping_cart[0] = 'zapatos' # reemplazamos el valor de la posición 0: tenis a zapatos
new_shopping_cart[1] = 'collar' # posición 1 de medias a collar


# Ejercicio, copiar una lista
original_list = [1, 2, 3, 4, 5]

copy_list = original_list[:] # generamos copia con slicing
print(copy_list)

copy_list[0] = -1
print(original_list, "-> lista original")
print(copy_list, "-> copia de la lista")
