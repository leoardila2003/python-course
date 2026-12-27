# Mascara de la tarjeta de crédito

"""
Por lo general, al realizar una compra, se te pregunta si tu número de tarjeta de crédito, tu número de 
teléfono o la respuesta a tu pregunta de seguridad siguen siendo correctos. Sin embargo dado que alguien podría 
estar mirando por encima de tu hombro, no querrás que esa información aparezca en pantalla. Por eso la ocultamos.

Tu tarea consiste en escribir una función llamada maskify que reemplace todos los caracteres, excepto los 4 últimos, 
por el símbolo #
"""

def maskify(cc: str) -> str:
  if len(cc) > 4:
    chars_to_replace = cc[0:len(cc) - 4]
    return cc.replace(chars_to_replace, "#" * len(chars_to_replace))
  else:
    return cc

print(maskify("4556364607935616"))
print(maskify("Skippy"))
print(maskify("1"))
print(maskify("64607935616"))