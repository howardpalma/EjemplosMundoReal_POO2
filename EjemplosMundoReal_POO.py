"""
Sistema de Reservas de Hotel Simple
Modela habitaciones, clientes y reservas con POO.
"""

class Habitacion:
    """Representa una habitación del hotel"""
    
    def __init__(self, numero: int, tipo: str, precio: float):
        self.numero = numero
        self.tipo = tipo
        self.precio = precio
        self.disponible = True
    
    def reservar(self):
        """Marca la habitación como reservada"""
        if self.disponible:
            self.disponible = False
            return True
        return False
    
    def liberar(self):
        """Libera la habitación para nueva reserva"""
        self.disponible = True
    
    def __str__(self):
        estado = "Disponible" if self.disponible else "Ocupada"
        return f"Habitación {self.numero} ({self.tipo}) - ${self.precio}/noche - {estado}"


class Cliente:
    """Representa un cliente del hotel"""
    
    def __init__(self, nombre: str, documento: str, email: str):
        self.nombre = nombre
        self.documento = documento
        self.email = email
        self.reservas = []
    
    def agregar_reserva(self, reserva_id: str):
        """Agrega una reserva al cliente"""
        self.reservas.append(reserva_id)
    
    def __str__(self):
        return f"{self.nombre} - {len(self.reservas)} reserva(s) activa(s)"


class Reserva:
    """Representa una reserva del hotel"""
    
    def __init__(self, id_reserva: str, cliente: Cliente, habitacion: Habitacion, noches: int):
        self.id = id_reserva
        self.cliente = cliente
        self.habitacion = habitacion
        self.noches = noches
        self.total = habitacion.precio * noches
    
    def __str__(self):
        return f"Reserva {self.id}: {self.cliente.nombre} - {self.habitacion.tipo} - {self.noches} noches - Total: ${self.total}"


class Hotel:
    """Sistema principal de gestión del hotel"""
    
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.habitaciones = []
        self.clientes = {}
        self.reservas = {}
        self.contador_reservas = 1
    
    def agregar_habitacion(self, habitacion: Habitacion):
        """Agrega una habitación al hotel"""
        self.habitaciones.append(habitacion)
    
    def registrar_cliente(self, cliente: Cliente):
        """Registra un nuevo cliente"""
        self.clientes[cliente.documento] = cliente
    
    def buscar_habitaciones_disponibles(self, tipo: str = None):
        """Busca habitaciones disponibles, opcionalmente por tipo"""
        disponibles = []
        for hab in self.habitaciones:
            if hab.disponible:
                if tipo is None or hab.tipo.lower() == tipo.lower():
                    disponibles.append(hab)
        return disponibles
    
    def hacer_reserva(self, documento: str, numero_hab: int, noches: int):
        """Realiza una nueva reserva"""
        # Verificar cliente
        if documento not in self.clientes:
            return "Cliente no registrado"
        
        # Buscar habitación
        habitacion = None
        for hab in self.habitaciones:
            if hab.numero == numero_hab:
                habitacion = hab
                break
        
        if not habitacion:
            return "Habitación no existe"
        
        if not habitacion.disponible:
            return "Habitación no disponible"
        
        # Crear reserva
        cliente = self.clientes[documento]
        reserva_id = f"RES-{self.contador_reservas}"
        reserva = Reserva(reserva_id, cliente, habitacion, noches)
        
        # Actualizar estados
        habitacion.reservar()
        cliente.agregar_reserva(reserva_id)
        self.reservas[reserva_id] = reserva
        self.contador_reservas += 1
        
        return f"Reserva exitosa: {reserva}"
    
    def cancelar_reserva(self, reserva_id: str):
        """Cancela una reserva existente"""
        if reserva_id not in self.reservas:
            return "Reserva no encontrada"
        
        reserva = self.reservas[reserva_id]
        reserva.habitacion.liberar()
        del self.reservas[reserva_id]
        
        return f"Reserva {reserva_id} cancelada exitosamente"
    
    def mostrar_estado(self):
        """Muestra el estado actual del hotel"""
        total_hab = len(self.habitaciones)
        disponibles = len([h for h in self.habitaciones if h.disponible])
        
        print(f"\n{'='*40}")
        print(f"HOTEL: {self.nombre}")
        print(f"{'='*40}")
        print(f"Habitaciones: {disponibles}/{total_hab} disponibles")
        print(f"Clientes registrados: {len(self.clientes)}")
        print(f"Reservas activas: {len(self.reservas)}")
        print(f"\nHabitaciones:")
        for hab in self.habitaciones:
            print(f"  {hab}")


# Ejemplo de uso
def main():
    # Crear hotel
    hotel = Hotel("Hotel Python")
    
    # Agregar habitaciones
    hotel.agregar_habitacion(Habitacion(101, "Individual", 50))
    hotel.agregar_habitacion(Habitacion(102, "Doble", 80))
    hotel.agregar_habitacion(Habitacion(201, "Suite", 150))
    
    # Registrar clientes
    hotel.registrar_cliente(Cliente("Ana López", "12345678A", "ana@email.com"))
    hotel.registrar_cliente(Cliente("Carlos Ruiz", "87654321B", "carlos@email.com"))
    
    # Mostrar estado inicial
    hotel.mostrar_estado()
    
    # Hacer reservas
    print("\n--- Realizando reservas ---")
    print(hotel.hacer_reserva("12345678A", 101, 3))
    print(hotel.hacer_reserva("87654321B", 102, 2))
    
    # Mostrar estado después de reservas
    hotel.mostrar_estado()
    
    # Buscar habitaciones disponibles
    print("\n--- Habitaciones disponibles ---")
    disponibles = hotel.buscar_habitaciones_disponibles()
    for hab in disponibles:
        print(f"  {hab}")
    
    # Cancelar reserva
    print("\n--- Cancelando reserva ---")
    print(hotel.cancelar_reserva("RES-1"))
    
    # Estado final
    hotel.mostrar_estado()


if __name__ == "__main__":
    main()