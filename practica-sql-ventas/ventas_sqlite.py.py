
import sqlite3


def crear_base():
    conexion = sqlite3.connect("ventas.db")
    cursor = conexion.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ventas (
        id INTEGER PRIMARY KEY,
        vendedor TEXT,
        producto TEXT,
        cantidad INTEGER,
        precio_unitario INTEGER
    )
    """)

    conexion.commit()
    conexion.close()


def insertar_datos():
    conexion = sqlite3.connect("ventas.db")
    cursor = conexion.cursor()

    datos = [
        (1,'Juan','Notebook',3,250000),
        (2,'María','Mouse',10,4500),
        (3,'Juan','Teclado',5,12000),
        (4,'Lucas','Monitor',2,98000),
        (5,'María','Impresora',1,75000)
    ]

    cursor.executemany("INSERT INTO ventas VALUES (?,?,?,?,?)", datos)

    conexion.commit()
    conexion.close()


def consultas():
    conexion = sqlite3.connect("ventas.db")
    cursor = conexion.cursor()

    print("\n1) Mostrar todos los registros")
    cursor.execute("SELECT * FROM ventas")
    print(cursor.fetchall())

    print("\n2) Ventas del vendedor Juan")
    cursor.execute("SELECT * FROM ventas WHERE vendedor='Juan'")
    print(cursor.fetchall())

    print("\n3) Ordenar por precio_unitario DESC")
    cursor.execute("SELECT * FROM ventas ORDER BY precio_unitario DESC")
    print(cursor.fetchall())

    print("\n4) SUM(cantidad)")
    cursor.execute("SELECT SUM(cantidad) FROM ventas")
    print(cursor.fetchall())

    print("\n5) AVG(precio_unitario)")
    cursor.execute("SELECT AVG(precio_unitario) FROM ventas")
    print(cursor.fetchall())

    print("\n6) MAX y MIN precio_unitario")
    cursor.execute("SELECT MAX(precio_unitario), MIN(precio_unitario) FROM ventas")
    print(cursor.fetchall())

    print("\n7) Cantidad total vendida por vendedor")
    cursor.execute("""
    SELECT vendedor, SUM(cantidad)
    FROM ventas
    GROUP BY vendedor
    """)
    print(cursor.fetchall())

    print("\n8) Vendedores que vendieron más de 20 unidades")
    cursor.execute("""
    SELECT vendedor, SUM(cantidad)
    FROM ventas
    GROUP BY vendedor
    HAVING SUM(cantidad) > 20
    """)
    print(cursor.fetchall())

    print("\n9) Total vendido por vendedor")
    cursor.execute("""
    SELECT vendedor, SUM(cantidad * precio_unitario)
    FROM ventas
    GROUP BY vendedor
    ORDER BY SUM(cantidad * precio_unitario) DESC
    """)
    print(cursor.fetchall())

    conexion.close()


def main():
    crear_base()
    insertar_datos()
    consultas()


if __name__ == "__main__":
    main()