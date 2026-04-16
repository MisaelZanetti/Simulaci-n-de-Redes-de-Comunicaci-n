'''Implementación del código:
- Escribe el código necesario para crear la simulación de red. De un servidor y tres clientes.
- Crea la clase Nodo con sus métodos __init__, agregar_conexion, enviar_mensaje y recibir_mensaje.
- Crea instancias de la clase Nodo para representar el servidor y los clientes.
- Establece las conexiones entre el servidor y los clientes utilizando el método agregar_conexion.
- Simula el envío de un mensaje desde el servidor a todos los clientes conectados utilizando el método enviar_mensaje.'''

class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.conexiones = []
    
    def agregar_conexion(self, nodo):
        self.conexiones.append(nodo)
    
    def enviar_mensaje(self, mensaje):
        print(f"{self.nombre} envía el mensaje: '{mensaje}'")
        for nodo in self.conexiones:
            nodo.recibir_mensaje(self.nombre, mensaje)
    
    def recibir_mensaje(self, emisor, mensaje):
        print(f"{self.nombre} recibió el mensaje de {emisor}: '{mensaje}'")


servidor = Nodo("Servidor")
cliente1 = Nodo("Cliente 1")
cliente2 = Nodo("Cliente 2")
cliente3 = Nodo("Cliente 3")

servidor.agregar_conexion(cliente1)
servidor.agregar_conexion(cliente2)
servidor.agregar_conexion(cliente3)

servidor.enviar_mensaje("Hola a todos los clientes")