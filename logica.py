from configuracion import Juego
jueguito = Juego()
class Logica():   
    def intentos(self):
        while jueguito.vidas >0:
            respuesta = int(input("digita el valor que imaginas que tiene el número:"))
            if respuesta != jueguito.numero:
                jueguito.vidas -= 1
                print(f"Te equivocaste, te quedan {jueguito.vidas} vidas")
                
                if jueguito.numero > respuesta:
                    print(f"el {respuesta} es muy pequeño")

                elif jueguito.numero < respuesta:
                    print(f"el {respuesta} es muy grande")
            elif respuesta == jueguito.numero:
                print(f"Lo lograste, el número {respuesta} que escogiste es igual al de {jueguito.numero}")


        