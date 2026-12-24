nested_dict = {
  'person_1': {
    'name': "Leonardo",
    'age': 23,
    'city': "Bucaramanga"
  },
  'person_2': {
    'name': "Brenda",
    'age': 26,
    'city': "Bogotá"
  },
  'person_3': {
    'name': "Daniel",
    'age': 30,
    'city': "Medellín"
  }
}

print(nested_dict)

for k, v in nested_dict.items():
  print(k, v)
  for k_1, v_1 in v.items():
    print(k_1, v_1)

for k, v in nested_dict.items():
  print(f"{k}:")
  for k_1, v_1 in v.items():
    print(f"· {v_1}")