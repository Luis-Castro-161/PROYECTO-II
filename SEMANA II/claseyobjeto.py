class Celular:
     def __init__(self, marca, modelo):
       self.marca = marca
       self.modelo = modelo
       self.encendido = False
     def encender(self):
        self.encendido = True
        print("El celular", self.marca, "está encendido")
     def apagar(self):
        self.encendido = False
        print("El celular", self.marca, "está apagado")

# Creamos dos objetos de la misma clase
celular1 = Celular("Samsung", "A54")
celular2 = Celular("Xiaomi", "Redmi 12")

celular1.encender()
celular2.encender()
celular2.apagar()
