class Cola:
    def __init__(self):
        self.items = []

    def esta_vacia(self):
        return len(self.items) == 0

    def encolar(self, elemento):
        self.items.append(elemento)

    def desencolar(self):
        if not self.esta_vacia():
            return self.items.pop(0)
        else:
            return None

    def tamaño(self):
        return len(self.items)


def main():
    colas = {}      
    contador = {}   

    while True:
        print("\n===== MENÚ DEL SISTEMA DE COLAS =====")
        print("1. Llegada de cliente (C)")
        print("2. Atender cliente (A)")
        print("3. Mostrar colas actuales")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            servicio = input("Ingrese número de servicio: ")
            if servicio not in colas:
                colas[servicio] = Cola()
                contador[servicio] = 0

            contador[servicio] += 1
            turno = contador[servicio]
            colas[servicio].encolar(turno)
            print(f"Cliente agregado al servicio {servicio} con número {turno}")

        elif opcion == "2":
            servicio = input("Ingrese número de servicio a atender: ")
            if servicio in colas and not colas[servicio].esta_vacia():
                cliente = colas[servicio].desencolar()
                print(f"Atendiendo al cliente número {cliente} del servicio {servicio}")
            else:
                print(f"No hay clientes en la cola del servicio {servicio}")

        elif opcion == "3":
            if not colas:
                print("No hay colas registradas aún.")
            else:
                print("\nEstado actual de las colas:")
                for serv, cola in colas.items():
                    print(f"Servicio {serv}: {cola.items}")

        elif opcion == "4":
            print("Saliendo del sistema... 👋")
            break

        else:
            print("Opción inválida, intenta de nuevo.")


if __name__ == "__main__":
    main()
