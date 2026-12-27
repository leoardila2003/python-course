# Unos y ceros

"""
Dada una lista de unos y ceros, convierte el valor binario equivalente a un número
"""

def binary_array_to_number(arr: list) -> int:
  return sum([n * (2 ** i) for i, n in enumerate(arr[::-1])])
  
print(binary_array_to_number([0, 0, 0, 1]))
print(binary_array_to_number([1, 0, 0, 1]))
print(binary_array_to_number([1, 1, 1, 1]))
print(binary_array_to_number([0, 1, 1, 0]))