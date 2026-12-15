from configuracion import Reglas
jueguito = Reglas()
class Logica():   
    def intentos(self):
        while jueguito.vidas >0:
            try:
                respuesta = int(input("digita el valor que imaginas que tiene el número:"))

            except ValueError:
                print("No escogiste un número entero, dale otra vez")
                continue
            if respuesta != jueguito.numero:
                jueguito.vidas -= 1
                print(f"Te equivocaste, te quedan {jueguito.vidas} vidas")
                    
                if jueguito.numero > respuesta:
                    print(f"el {respuesta} es muy pequeño")

                elif jueguito.numero < respuesta:
                    print(f"el {respuesta} es muy grande")
                if jueguito.vidas == 0:
                    print(f"Perdiste, la cantidad de vidas llegó a {jueguito.vidas}")
                    print(f"El numero era {jueguito.numero}")
                    
            else:
                print(f"Lo lograste, el número {respuesta} que escogiste es igual al de {jueguito.numero}")
                break
        print("Terminó el juego")

    def bienvenida(self):
        print(jueguito) 
        

        