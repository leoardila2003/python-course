# Abstracción

class CoffeMaker:
  def make_coffe(self): # método público para hacer el cafe -> simplificamos la lógica para el usuario, en vez de llamar varios métodos solo llama a uno
    self.__boil_water()
    self.__mix()
    print("Café listo")
  
  def __boil_water(self): # método privado para hervir agua
    print("Hirviendo agua...")
  
  def __mix(self): # método privado para mezclar
    print("Mezclando agua y café...")

coffe_maker = CoffeMaker()
coffe_maker.make_coffe()