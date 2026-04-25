import sqlite3
from tabulate import tabulate


def conectar_db():
    """Crea la conexión y la tabla si no existe."""
    conn = sqlite3.connect('presupuesto.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS articulos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            precio_unitario REAL NOT NULL,
            descripcion TEXT
        )
    ''')
    conn.commit()
    return conn


def validar_numero(mensaje, tipo=int):
    """Asegura que el usuario ingrese un número válido."""
    while True:
        try:
            valor = tipo(input(mensaje))
            if valor < 0: raise ValueError
            return valor
        except ValueError:
            print("❌ Error: Por favor ingrese un número válido y positivo.")


def registrar_articulo():
    nombre = input("Nombre del artículo: ").strip()
    categoria = input("Categoría: ").strip()
    cantidad = validar_numero("Cantidad: ", int)
    precio = validar_numero("Precio Unitario: ", float)
    descripcion = input("Descripción: ").strip()

    if not nombre or not categoria:
        print("⚠️ El nombre y la categoría no pueden estar vacíos.")
        return

    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO articulos (nombre, categoria, cantidad, precio_unitario, descripcion) VALUES (?, ?, ?, ?, ?)",
        (nombre, categoria, cantidad, precio, descripcion))
    conn.commit()
    conn.close()
    print("✅ Artículo registrado con éxito.")


def listar_articulos(filtro_nombre=None, filtro_cat=None):
    conn = conectar_db()
    cursor = conn.cursor()

    query = "SELECT * FROM articulos"
    params = []

    if filtro_nombre:
        query += " WHERE nombre LIKE ?"
        params.append(f"%{filtro_nombre}%")
    elif filtro_cat:
        query += " WHERE categoria LIKE ?"
        params.append(f"%{filtro_cat}%")

    cursor.execute(query, params)
    filas = cursor.fetchall()
    conn.close()

    if filas:
        headers = ["ID", "Nombre", "Categoría", "Cant.", "Precio U.", "Descripción"]
        print("\n" + tabulate(filas, headers=headers, tablefmt="grid"))
    else:
        print("\n📭 No se encontraron artículos.")


def eliminar_articulo():
    id_art = validar_numero("Ingrese el ID del artículo a eliminar: ", int)
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM articulos WHERE id = ?", (id_art,))
    if cursor.rowcount > 0:
        print(f"🗑️ Artículo con ID {id_art} eliminado.")
    else:
        print("❌ No se encontró ningún artículo con ese ID.")
    conn.commit()
    conn.close()


def menu():
    while True:
        print("\n--- 💰 SISTEMA DE PRESUPUESTO ---")
        print("1. Registrar Artículo")
        print("2. Listar Todos")
        print("3. Buscar por Nombre")
        print("4. Buscar por Categoría")
        print("5. Eliminar Artículo")
        print("6. Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == '1':
            registrar_articulo()
        elif opcion == '2':
            listar_articulos()
        elif opcion == '3':
            nom = input("Nombre a buscar: ")
            listar_articulos(filtro_nombre=nom)
        elif opcion == '4':
            cat = input("Categoría a buscar: ")
            listar_articulos(filtro_cat=cat)
        elif opcion == '5':
            eliminar_articulo()
        elif opcion == '6':
            break
        else:
            print("❌ Opción no válida.")


if __name__ == "__main__":
    menu()
