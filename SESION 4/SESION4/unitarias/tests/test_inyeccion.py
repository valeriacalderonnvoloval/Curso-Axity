from unittest.mock import MagicMock

import pytest

from Sesion4.unitarias.src.inyeccion import Almacen, Bitacora, Contenedor


@pytest.fixture
def contenedor():
    return Contenedor()


def test_bitacora_info(capsys):
    Bitacora().info("Hola")
    assert capsys.readouterr().out.strip() == "[INFO] Hola"


def test_almacen_guardar(capsys):
    Almacen().guardar("Pedido #7")
    assert capsys.readouterr().out.strip() == "Guardando en almacén: Pedido #7"


def test_singleton_y_factory(contenedor):
    assert contenedor.bitacora() is contenedor.bitacora()
    assert contenedor.almacen() is not contenedor.almacen()
    assert contenedor.servicio() is not contenedor.servicio()


def test_servicio_con_contenedor_real(contenedor, capsys):
    contenedor.servicio().procesar()
    salida = capsys.readouterr().out
    assert "[INFO] Procesando pedido..." in salida
    assert "Guardando en almacén: Pedido #1" in salida


def test_servicio_con_mocks_y_override(contenedor):
    bitacora = MagicMock(spec=Bitacora)
    almacen = MagicMock(spec=Almacen)

    with contenedor.bitacora.override(bitacora), contenedor.almacen.override(almacen):
        contenedor.servicio().procesar()

    bitacora.info.assert_called_once_with("Procesando pedido...")
    almacen.guardar.assert_called_once_with("Pedido #1")
