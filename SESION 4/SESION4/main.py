from dataclasses import dataclass

from dependency_injector import containers, providers


# ---------- Getter y setter con @property + métodos mágicos ----------
class Libro:
    """Guarda título y precio de un libro."""

    def __init__(self, titulo: str, precio: float):
        self.titulo = titulo
        self.precio = precio

    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, nuevo_precio: float) -> None:
        if nuevo_precio <= 0:
            raise ValueError("El precio debe ser mayor a cero")
        self._precio = nuevo_precio

    def __str__(self) -> str:
        return f"Libro: {self.titulo} | ${self.precio:.2f}"

    def __repr__(self) -> str:
        return f"Libro(titulo={self.titulo!r}, precio={self.precio!r})"


libro = Libro("Cien años de soledad", 350.0)
print(libro)
libro.titulo = "El laberinto de la soledad"
libro.precio = 280.5
print(libro)
print(repr(libro))
print("=" * 60)


# ---------- Herencia múltiple con Mixin ----------
class RegistroMixin:
    def registrar(self, mensaje: str) -> None:
        print(f"[REGISTRO] {mensaje}")


class Estudiante(RegistroMixin):
    def inscribirse(self) -> None:
        self.registrar("El estudiante se inscribió")


class Docente(RegistroMixin):
    def calificar(self) -> None:
        self.registrar("El docente subió calificaciones")


Estudiante().inscribirse()
Docente().calificar()
print("=" * 60)


# ---------- Composición ----------
class Bateria:
    def __init__(self, capacidad_mah: int):
        self.capacidad_mah = capacidad_mah


class Pantalla:
    def __init__(self, pulgadas: float):
        self.pulgadas = pulgadas


class Celular:
    def __init__(self, bateria: Bateria, pantalla: Pantalla):
        self.bateria = bateria
        self.pantalla = pantalla

    def encender(self, señal: bool) -> None:
        print("Celular encendido" if señal else "Celular apagado")

    def ficha(self) -> str:
        return f"{self.pantalla.pulgadas}\" con batería de {self.bateria.capacidad_mah} mAh"


celular = Celular(Bateria(5000), Pantalla(6.5))
celular.encender(True)
print(celular.ficha())
print("=" * 60)


# ---------- Dataclass ----------
@dataclass
class Articulo:
    nombre: str
    precio: float


articulo = Articulo("Mouse", 249.9)
print(articulo)
print(articulo == Articulo("Mouse", 249.9))
print("=" * 60)


# ---------- Patrón Singleton ----------
class Configuracion:
    _instancia = None

    def __new__(cls, *args, **kwargs):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia


print(Configuracion() is Configuracion())
print("=" * 60)


# ---------- Patrón Decorator ----------
class Mensajero:
    def enviar(self, mensaje: str) -> str:
        return f"Enviando: {mensaje}"


class PorCorreo:
    def __init__(self, base):
        self.base = base

    def enviar(self, mensaje: str) -> str:
        return f"{self.base.enviar(mensaje)} | correo"


class PorWhatsApp:
    def __init__(self, base):
        self.base = base

    def enviar(self, mensaje: str) -> str:
        return f"{self.base.enviar(mensaje)} | WhatsApp"


print(PorWhatsApp(PorCorreo(Mensajero())).enviar("Tu pedido va en camino"))
print("=" * 60)


# ---------- Inyección de dependencias ----------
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


# 1) Contenedor manual
class ContenedorManual:
    def __init__(self):
        self._proveedores = {}

    def registrar(self, nombre: str, proveedor) -> None:
        self._proveedores[nombre] = proveedor

    def resolver(self, nombre: str):
        return self._proveedores[nombre]()


manual = ContenedorManual()
manual.registrar("bitacora", Bitacora)
manual.registrar("almacen", Almacen)
manual.registrar(
    "servicio",
    lambda: ServicioPedidos(manual.resolver("bitacora"), manual.resolver("almacen")),
)
manual.resolver("servicio").procesar()


# 2) Con la librería dependency_injector
class Contenedor(containers.DeclarativeContainer):
    bitacora = providers.Singleton(Bitacora)
    almacen = providers.Factory(Almacen)
    servicio = providers.Factory(ServicioPedidos, bitacora=bitacora, almacen=almacen)


Contenedor().servicio().procesar()
