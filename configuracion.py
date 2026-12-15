import random
class Juego():
    def __init__(self):
        self.vidas = 5
        self.numero = random.randint(1,100)

    def __str__(self):
        return f"REGLAS DEL JUEGO TIENES {self.vidas} VIDAS Y DEBES ADIVINAR EL NÚMERO ALEATORIO"

    def intentos(self, respuesta):
        
        respuesta = int(input("digita el valor que imagenas que tiene el número"))
        if respuesta != self.numero and self.vidas >0 and respuesta > self.numero:
            self.vidas -= 1
            print(f"Te equivocaste, te quedan {self.vidas} vidas")
            print("El número es más pequeño")

        elif respuesta != self.numero and self.vidas >0 and respuesta < self.numero:
            ...


        
        

