from dependency_injector import containers, providers


class Bitacora:
    def info(self, mensaje: str) -> None:
        print(f"[INFO] {mensaje}")


class Almacen:
    def guardar(self, dato: str) -> None:
        print(f"Guardando en almacén: {dato}")


class ServicioPedidos:
    def __init__(self, bitacora, almacen):
        self.bitacora = bitacora
        self.almacen = almacen

    def procesar(self) -> None:
        self.bitacora.info("Procesando pedido...")
        self.almacen.guardar("Pedido #1")


class Contenedor(containers.DeclarativeContainer):
    bitacora = providers.Singleton(Bitacora)
    almacen = providers.Factory(Almacen)
    servicio = providers.Factory(ServicioPedidos, bitacora=bitacora, almacen=almacen)
