nested_list = [
  [1, 2, 3],
  [4, 5, 6],
  [7, 8, 9]
]

for sublist in nested_list:
  print("sublista:", sublist)
  for i in sublist:
    print(f"cada item de cada sublista {sublist}:", i)

for sublist in nested_list:
  for i in sublist:
    print(i, end=" ")
  print("")