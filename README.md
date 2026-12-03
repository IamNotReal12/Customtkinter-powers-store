# 🛒 Tienda de poderes

Tienda de escritorio en Python y CustomTkinter donde se compran poderes con un saldo virtual.

## Características

- Tres poderes con confirmación de compra.
- Saldo e historial de compras guardados en SQLite.
- Compra y descuento en una sola transacción.
- Reloj en formato de 12 horas.

## Instalación

```bash
git clone https://github.com/IamNotReal12/customtkinter-powers-store.git
cd customtkinter-powers-store
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecución

```bash
python TiendaPOO.py
```

La base de datos `tienda.db` se crea con 100$. Bórrala para reiniciar el saldo.

Las imágenes `Fuerza.png`, `Resistencia.png` y `Regeneracion.png` son opcionales: si faltan, la tienda abre sin ellas.

## Consulta de ejemplo

```sql
SELECT poder, COUNT(*) AS veces, SUM(precio) AS gastado
FROM compras
GROUP BY poder;
```

## Pruebas

```bash
pip install pytest
python -m pytest
```

## Licencia

[MIT](LICENSE)
