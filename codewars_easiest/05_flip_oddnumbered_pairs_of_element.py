# Intercambiar los pares de elementos en posiciones impares

"""
Se te proporcionará una lista de números, y tu tarea consiste en devolver una lista en la que cada par de elementos 
en una posición impar aparezca con sus elementos intercambiados
"""

def flip_pairs(nums: list[int]) -> list[int]:
  result = []
  for i, v in enumerate(nums):
    if i % 4 == 1: # el patrón se repite cada 4 elementos
      result.insert(i - 1, v)
    else:
      result.append(v)
  return result

print(flip_pairs([15, 6, 3, 19, 4, 2, 103])) # [6, 15, 3, 19, 2, 4, 103]