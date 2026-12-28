# Simetría del alfabeto

"""
Considera la palabra 'abode'. Podemos observar que la letra 'a' se encuentra en la posición 1 y la 'b' en la posición 2. En el alfabeto, la 
'a' y la 'b' ocupan, precisamente, las posiciones 1 y 2. Asimismo, nota que la 'd' y la 'e' en 'abode' ocupan las mismas posiciones que tendrían 
en el alfabeto: la 4 y la 5, respectivamente.

Dada una lista de palabras, devuelve una lista que indique, para cada palabra cuántas letras ocupan su posición correspondiente en el alfabeto.

Por ejemplo:

solve(['abode', 'ABc', 'xyzD']) # [4, 3, 1]
"""

from string import ascii_lowercase

def solve(strings: list[str]) -> list[int]:
  words: list[int] = []
  for word in strings:
    counter = 0 # el counter es por palabra
    for i, letter in enumerate(word):
      if i < len(ascii_lowercase) and letter.lower() == ascii_lowercase[i]: # se valida si el índice aparece en el abcedario
        counter += 1 # cada vez que encuentra una igualdad suma
    words.append(counter)
  return words

print(solve(["abode", "ABc", "xyzD"]))
