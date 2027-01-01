# Calculadora de presupuesto mensual

"""
Desarrolla un programa que solicite al usuario:
- Salario mensual
- Ingresos adicionales
- Gastos de vivienda
- Gastos de alimentación
- Gastos de transporte
- Gastos en educación
- Otros gastos

El programa debe calcular y mostrar:
- Ingresos totales
- Gastos totales
- Dinero disponible
- Porcentaje de ingresos gastados
- Porcentaje de ingresos disponibles
"""

print("""
      Bienvenido al programa para calcular tu presupuesto mensual

      Importante:
      - Si no tiene valor, ingresar 0 no dejar vacío
      - Los valores no se pueden ingresar con separadores\n
      """)

# incomes inputs
monthly_income = int(input("Ingresa tu salario mensual: "))
additional_income = int(input("Ingresa el total de tu ingreso mensual adicional: "))

# bills input
dwelling_spent = int(input("Ingresan tu gasto mensual en vivienda: "))
food_spent = int(input("Ingresa tu gasto mensual en alimentación: "))
transport_spent = int(input("Ingresa tu gasto mensual en transporte: "))
education_spent = int(input("Ingresa tu gasto mensual en educación: "))
other_spent = int(input("Ingresa tu gasto total en otras cosas: "))

incomes = monthly_income + additional_income
spents = sum(list([dwelling_spent, food_spent, transport_spent, education_spent, other_spent]))

print(f""" 
      =================== RESUMEN FINANCIERO ====================
      Ingresos: {incomes}
      Gastos: {spents}
      Saldo disponible: {incomes - spents}
      Porcentaje de ingresos gastados: {round((spents / incomes) * 100)}%
      Porcentaje de ingresos disponibles: {100 - round((spents / incomes) * 100)}%
      """)

