import os
from abc import ABC, abstractmethod
from datetime import datetime

# =====================================================================
# 1. ARCHIVO DE LOGS (Registro de errores)
# =====================================================================
def registrar_error_en_log(mensaje_error):
    """Escribe de forma automática los errores en un archivo de texto."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("errores.log", "a", encoding="utf-8") as archivo_log:
        archivo_log.write(f"[{timestamp}] ERROR: {mensaje_error}\n")

# =====================================================================
# 2. EXCEPCIONES PERSONALIZADAS
# =====================================================================
class ClienteInvalidoError(Exception):
    """Se lanza cuando los datos del cliente no cumplen las validaciones."""
    pass

class ServicioNoDisponibleError(Exception):
    """Se lanza cuando el servicio solicitado tiene parámetros incorrectos."""
    pass

class ReservaIncorrectaError(Exception):
    """Se lanza cuando la reserva no se puede procesar por datos inconsistentes."""
    pass

# =====================================================================
# 3. CLASES DEL SISTEMA (POO)
# =====================================================================

class EntidadSistema(ABC):
    """Clase abstracta que representa entidades generales del sistema."""
    @abstractmethod
    def obtener_detalles(self):
        pass

class Cliente(EntidadSistema):
    """Clase Cliente con encapsulación y validaciones robustas."""
    def __init__(self, id_cliente, nombre, correo):
        # Validaciones estrictas antes de asignar atributos
        if not str(id_cliente).isdigit():
            raise ClienteInvalidoError(f"El ID del cliente '{id_cliente}' debe ser puramente numérico.")
        if "@" not in correo:
            raise ClienteInvalidoError(f"El correo '{correo}' no tiene un formato válido.")
        
        self.__id_cliente = id_cliente  # Atributo privado (Encapsulación)
        self.nombre = nombre
        self.correo = correo

    def obtener_detalles(self):
        return f"Cliente: {self.nombre} (ID: {self.__id_cliente})"

    @property
    def id_cliente(self):
        return self.__id_cliente


class Servicio(ABC):
    """Clase abstracta Servicio."""
    def __init__(self, nombre_servicio, costo_base):
        self.nombre_servicio = nombre_servicio
        self.costo_base = costo_base

    @abstractmethod
    def calcular_costo(self, *args, **kwargs):
        """Método abstracto para implementar polimorfismo en las clases hijas."""
        pass

    @abstractmethod
    def describir_servicio(self):
        """Método abstracto para describir las características del servicio."""
        pass


# --- TRES SERVICIOS ESPECIALIZADOS (HERENCIA Y POLIMORFISMO) ---

class ReservaSala(Servicio):
    """Servicio 1: Reservas de salas."""
    def calcular_costo(self, horas):
        if horas <= 0:
            raise ServicioNoDisponibleError("Las horas de reserva de sala deben ser mayores a cero.")
        return self.costo_base * horas

    def describir_servicio(self):
        return f"Servicio: {self.nombre_servicio} - Espacio físico para reuniones corporativas."


class AlquilerEquipos(Servicio):
    """Servicio 2: Alquiler de equipos."""
    def calcular_costo(self, dias, tiene_descuento=False):
        if dias <= 0:
            raise ServicioNoDisponibleError("Los días de alquiler de equipos deben ser mayores a cero.")
        
        costo_total = self.costo_base * dias
        if tiene_descuento:
            costo_total *= 0.90  # Aplica 10% de descuento
        return costo_total

    def describir_servicio(self):
        return f"Servicio: {self.nombre_servicio} - Computadores y servidores de alto rendimiento."


class AsesoriaEspecializada(Servicio):
    """Servicio 3: Asesorías especializadas."""
    def calcular_costo(self, sesiones, con_impuesto=True):
        if sesiones <= 0:
            raise ServicioNoDisponibleError("El número de sesiones de asesoría debe ser mayor a cero.")
        
        costo_total = self.costo_base * sesiones
        if con_impuesto:
            costo_total *= 1.19  # Aplica IVA del 19%
        return costo_total

    def describir_servicio(self):
        return f"Servicio: {self.nombre_servicio} - Consultoría avanzada en desarrollo de software."


class Reserva:
    """Clase Reserva que integra Cliente, Servicio, duración y estado."""
    def __init__(self, cliente, servicio, duracion, estado="Pendiente"):
        if not isinstance(cliente, Cliente):
            raise ReservaIncorrectaError("La reserva requiere un objeto Cliente válido.")
        if not isinstance(servicio, Servicio):
            raise ReservaIncorrectaError("La reserva requiere un objeto Servicio válido.")
        
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = estado

    def procesar_reserva(self):
        """Procesa la reserva calculando su costo con manejo interno de excepciones."""
        try:
            costo = self.servicio.calcular_costo(self.duracion)
            self.estado = "Confirmada"
            print(f"✅ RESERVA EXITOSA -> {self.cliente.nombre} | {self.servicio.nombre_servicio} | Total: ${costo:.2f}")
        except ServicioNoDisponibleError as e:
            self.estado = "Fallida"
            registrar_error_en_log(f"Fallo al procesar reserva de {self.cliente.nombre}: {str(e)}")
            raise ReservaIncorrectaError("No se pudo confirmar la reserva debido a un problema con el servicio.") from e


# =====================================================================
# 4. SIMULACIÓN DE 10 OPERACIONES COMPLETAS
# =====================================================================
def ejecutar_simulaciones():
    print("=== INICIANDO SIMULACIÓN DE OPERACIONES (SOFTWARE FJ) ===\n")
    
    inventario_servicios = {
        "sala": ReservaSala("Reserva de Sala de Juntas", 50000),
        "equipos": AlquilerEquipos("Alquiler de Laptops Core i7", 30000),
        "asesoria": AsesoriaEspecializada("Asesoría en Arquitectura Cloud", 120000)
    }

    operaciones = [
        {"tipo": "cliente", "id": "1015001", "nombre": "Carlos Mendoza", "correo": "carlos@mail.com"},
        {"tipo": "cliente", "id": "ABC123_Error", "nombre": "Ana Gómez", "correo": "ana@mail.com"},
        {"tipo": "cliente", "id": "1015002", "nombre": "Luis Pérez", "correo": "luis_error_com"},
        {"tipo": "cliente", "id": "1015003", "nombre": "Martha Rey", "correo": "martha@mail.com"},
        {"tipo": "reserva", "cliente_index": 0, "servicio_key": "sala", "duracion": 4},
        {"tipo": "reserva", "cliente_index": 0, "servicio_key": "sala", "duracion": -2},
        {"tipo": "reserva", "cliente_index": 1, "servicio_key": "equipos", "duracion": 5},
        {"tipo": "reserva", "cliente_index": 1, "servicio_key": "equipos", "duracion": 0},
        {"tipo": "reserva", "cliente_index": 0, "servicio_key": "asesoria", "duracion": 2},
        {"tipo": "reserva_corrupta"}
    ]

    clientes_registrados = []

    for i, op in enumerate(operaciones, 1):
        print(f"Operación #{i}: ", end="")
        
        try:
            if op["tipo"] == "cliente":
                nuevo_cliente = Cliente(op["id"], op["nombre"], op["correo"])
                clientes_registrados.append(nuevo_cliente)
                print(f"👤 CLIENTE REGISTRADO -> {nuevo_cliente.obtener_detalles()}")
                
            elif op["tipo"] == "reserva":
                if not clientes_registrados:
                    raise ReservaIncorrectaError("No hay clientes válidos disponibles para la reserva.")
                
                cliente_assigned = clientes_registrados[op["cliente_index"]]
                servicio_assigned = inventario_servicios[op["servicio_key"]]
                
                nueva_reserva = Reserva(cliente_assigned, servicio_assigned, op["duracion"])
                nueva_reserva.procesar_reserva()
                
            elif op["tipo"] == "reserva_corrupta":
                reserva_invalida = Reserva("Soy un String, no un Objeto Cliente", inventario_servicios["sala"], 3)
                reserva_invalida.procesar_reserva()

        except (ClienteInvalidoError, ReservaIncorrectaError) as error_controlado:
            print(f"❌ ERROR DETECTADO (Programa Estable) -> {error_controlado}")
            registrar_error_en_log(str(error_controlado))
            
        else:
            pass
            
        finally:
            print("-" * 70)

    print("\n=== SIMULACIÓN FINALIZADA CON ÉXITO ===")
    print(f"Verifica tu carpeta para ver el archivo generado: '{os.path.abspath('errores.log')}'")

if __name__ == "__main__":
    if os.path.exists("errores.log"):
        os.remove("errores.log")
        
    ejecutar_simulaciones()