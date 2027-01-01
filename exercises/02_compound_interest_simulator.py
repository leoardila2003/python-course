# Simulador de interés compuesto

"""
Solicita un capital inicial, una tasa de interés efectiva anual y un plazo en años.

Calcula:
- Capital final
- Intereses generados
- Rentabilidad acumulada
"""

print("""
      Bienvenido al simulador de interés compuesto
      
      Importante:
      - El plazo de años debe ser mayor o igual a 1
      - Los valores deben ser de números enteros, la tasa de interés E.A si puede ser decimal
      """)

init_capital = int(input("Ingresa el capital inicial: "))
annual_rate = int(input("Ingresa la tasa de interés E.A.: "))
deadlines = int(input("Ingresa los años de durabilidad: "))

final_capital = init_capital * (1 + (annual_rate / 100)) ** deadlines
interest_earned = final_capital - init_capital
accumulated_return = (interest_earned / init_capital) * 100

print(f"""
      Resultados:
      
      - Capital final: {round(final_capital)}
      - Intereses generados: {round(interest_earned)} en {deadlines} año/s
      - Rentabilidad acumulada: {round(accumulated_return)}%
      """)