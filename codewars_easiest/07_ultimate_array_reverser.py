# Inversor definitivo de arreglos

"""
Imagina que las palabras son cajas de cierto tamaño. Hay que sacar todas las letras, ponerlas al revés y volver a meterlas en las mismas cajas, sin cambiar 
el tamaño de ninguna.
"""

def reverse(a: list[str]):
  texto = "".join(a)[::-1] # todas las palabras las juntamos y las ponemos al revés  
  resultado = []
  inicio = 0

  for palabra in a:
    fin = inicio + len(palabra) # el inicio + longitud de la palabra
    resultado.append(texto[inicio:fin]) # corta las letras con el inicio y fin de la palabra recorrida para saber el tamaño del recorte
    inicio = fin

  return resultado

print(reverse(["I", "like", "big", "butts", "and", "I", "cannot", "lie!"]))
print(reverse(["?kn", "ipnr", "utotst", "ra", "tsn", "iksr", "uo", "yer", "ofebta", "eote", "vahu", "oyodpm", "ir", "hsyn", "amwoH"]))