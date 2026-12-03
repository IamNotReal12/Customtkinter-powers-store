from database import BaseDatos


def test_compra_descuenta_y_registra(tmp_path):
    db = BaseDatos(str(tmp_path / "t.db"))
    assert db.comprar("Super Fuerza", 10)
    assert db.saldo() == 90
    assert db.historial() == [("Super Fuerza", 10)]


def test_sin_saldo_no_registra_nada(tmp_path):
    db = BaseDatos(str(tmp_path / "t.db"), saldo_inicial=5)
    assert not db.comprar("Super Fuerza", 10)
    assert db.saldo() == 5
    assert db.historial() == []


def test_el_saldo_persiste(tmp_path):
    ruta = str(tmp_path / "t.db")
    BaseDatos(ruta).comprar("Super Resistencia", 10)
    assert BaseDatos(ruta).saldo() == 90
