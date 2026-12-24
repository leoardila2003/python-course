# El operador is vs equal (==)

print(True == 1) # True
print("" == 1) # False
print([] == 1) # False
print(10 == 10.0) # True

## is
new_list = []
other_list = []

print(new_list == other_list) # True
print(new_list is other_list) # False, no estoy comparando valores ahora comparo si la nueva lista es la misma que la otra lista

# Lo que sucede es que 'is' compara en memoría como tal e igual (==) compara valores, por eso es que dos listas vacías con == es True 
# pero con is son diferentes porque no hacen referencia a la misma lista

list_1 = []
list_2 = list_1

print(list_1 is list_2) # True, porque list_1 y list_2 hacen referencia a la misma lista
