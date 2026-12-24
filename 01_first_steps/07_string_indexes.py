# String indexados
name = "Leonardo"

"""
Como ya sabemos que el tipo string es una cadena eso nos lleva a saber que es una colección de caracteres los cuales están indexados por índices posicionales desde el 0
hasta N, y eso nos permite manipularlos usando los índices.

Usando los índices para acceder a las letras podemos usarlos de esta forma:
string_var = "Value string"
print(string_var[1]) # a
print(string_var[0]) # V

Para acceder a la última letra de la cadena usamos el -1, ya que desde atrás hacía delante usamos -1, -2, -3 y así
print(string_var[-1]) # g
print(string_var[-3]) # i

Usando los índices también podemos cortar (slicing) usando el método [start:stop].
El primer valor (start) es el índice desde dónde comienza, el valor de esta posición lo toma en cuenta y el último valor (stop) es el índice donde termina, el valor de este 
índice no lo toma encuenta.
print(string_var[0:3]) # Val -> el valor del índice 3 no lo tiene encuenta

Importante el stop no es obligatorio, o sea que podemos empezar desde cualquier índice hasta que acabe la cadena al igual que el start tampoco es obligatorio, entonces podemos 
decir hasta donde termina el corte.
print(string_var[4:]) # e string -> cortamos desde la 4ta posición
print(string_var[:6]) # Value  -> cortamos hasta la 6ta posición que no se toma encuenta

Además en el start:stop también existe algo llamado stepover, entonces la combinación sería [start:stop:stepover].
Significa, en cuantos pasos el string cortado se van a coger las letras, por ejemplo de 2 en 2:
print(string_var[0:4:2]) # Vl -> cortamos hasta la 4ta posición de 2 en 2

Tip, para dar el revés a un string usa: string[::-1], esto lo pondrá de atrás hacía delante.
print(string_var[::-1]) # gnirts eulaV

Esto pasa porque al hacer esto [::-1] vemos que no hay inicio y no hay final, entonces nos da la cadena completa y tenemos en pasos 
de -1 en -1, entonces como el índice del último caracter es -1 y los steps o pasos son incrementales vamos así: -1, -2, -3, ... hasta 
que acabe.
"""

## 0 -> L, 1 -> e, 2 -> o, ...

# Índices posicionales
print(name[1]) # e
print(name[0]) # L
print(name[-1]) # o
print(name[-3]) # r

# Método empieza:termina
print(name[0:3]) # Leo
print(name[:4]) # Leon -> hasta la posición 4
print(name[6:]) # do -> desde la 6ta posición

# y pasos
print([name[0:4:2]]) # Lo

# String al revés
print(name[::-1]) # odranoeL