# Ejercicio:

"""
Crear un carrito de compras con las siguientes opciones:
- agregar producto
- eliminar producto
- mostrar la lista ordenada
- buscar producto
- contar productos del carrito
- vacíar carrito

Usar estas opciones y validarlas, usar una lista.
"""

print("""
      Bienvenido a tu carrito de compras, que deseas realizar:
      [1] -> Agregar producto
      [2] -> Eliminar producto
      [3] -> Mostrar los productos ordenados
      [4] -> Buscar producto
      [5] -> Contar productos del carrito
      [6] -> Vacíar el carrito
      [7] -> Salir
      """)

option_selected = int(input("Selecciona una opción del 1 al 6: "))
shopping_cart = ['manzana', 'pera']

while option_selected != 7:
  print("""
    Bienvenido a tu carrito de compras, que deseas realizar:
    [1] -> Agregar producto
    [2] -> Eliminar producto
    [3] -> Mostrar los productos ordenados
    [4] -> Buscar producto
    [5] -> Contar productos del carrito
    [6] -> Vacíar el carrito
    [7] -> Salir
  """)
  
  option_selected = int(input("Selecciona una opción del 1 al 6: "))
  shopping_cart = ['manzana', 'pera']
  
  if option_selected == 1:
    new_element = input("Ingresa el producto: ").lower()
    if new_element in shopping_cart:
      print("Este producto ya existe en el carrito, no se puede añadir")
    else:
      shopping_cart.append(new_element)
      print(f"Producto añadido con éxito {shopping_cart}")
  elif option_selected == 2:
    element_to_delete = input("Ingresa el producto a eliminar: ").lower()
    if element_to_delete not in shopping_cart:
      print("Este elemento no existe en el carrito, no se puede eliminar")
    else:
      shopping_cart.pop(shopping_cart.index(element_to_delete))
      print("Producto eliminado con éxito")
  elif option_selected == 3:
    print("Productos del carrito ordenados: ", sorted(shopping_cart))
  elif option_selected == 4:
    searched_element = input("Ingresa el producto que buscas: ").lower()
    if searched_element not in shopping_cart:
      print("El producto que buscas no está en el carrito")
    else:
      print(f"El elemeno {searched_element} se encuentra en el carrito")
  elif option_selected == 5:
    if len(shopping_cart) == 0:
      print("No hay elementos en tu carrito, puedes añadir un producto usando la opción 1")
    else:
      print(f"Tienes {len(shopping_cart)} productos en tu carrito")
  elif option_selected == 6:
    shopping_cart.clear()
    print("Tu carrito se vació de forma correcta")
else:
  print("Finalizado")