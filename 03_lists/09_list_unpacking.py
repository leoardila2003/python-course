a = [1, 2, 3, 4, 5, 6]
print(a)

# Desempaquetar la lista en varias variables
x, y, z, *other, w = a # para hacer esto sí o sí la debe haber la misma cantidad de variables que de datos en la lista, pero si necesitamos usar las variables aunque 
# sean menos, usamos * + variable para almacenar el sobrante, y si le ponemos otra variable después de other entonces empieza de atras hacía delante
print(x) # 1
print(y) # 2
print(z) # 3
print(other) # [4, 5]
print(w) # 6