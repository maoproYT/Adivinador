import random
class Juego():
    def __init__(self):
        self.vidas = 5
        self.numero = random.randint(1,100)
        self.historial = []

    def __str__(self):
        return( f"REGLAS DEL JUEGO TIENES {self.vidas} VIDAS Y DEBES ADIVINAR EL NÚMERO ALEATORIO")

    def bienvenida(self):
        print("Bienvenido a el adivinador del número")

jueguito = Juego()



        
        

