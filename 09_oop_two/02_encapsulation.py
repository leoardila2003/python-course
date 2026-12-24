# Encapsulación

class BankAccount:
  # protegemos datos sensibles y que el usuario solo tenga acceso a métodos que usan la propiedad crítica
  def __init__(self, balance):
    self.__balance = balance # creamos una propiedad privada
  
  def deposit(self, amount): # método público creado para no acceder directamente a la propiedad sino accedemos al método que si accede a la propiedad y la incrementa
    if amount > 0:
      self.__balance += amount
      return "Deposito agregado"
    else:
      return "El balance es menor o igual a 0, no se agregó nada a la cuenta"
  
  def get_balance(self): # métodp público que accede a la propiedad privada y la expone sin necesidad de usar la propiedad en sí
    return self.__balance

account = BankAccount(1000)
account.deposit(500) # agrego 500 dólares
print("Balance:", account.get_balance()) # accedemos al balance por el método