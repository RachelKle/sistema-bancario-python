
import sqlite3

# =================================
# CONEXION Y CREACION DE BASE DE DATOS
# =================================

conexion = sqlite3.connect("banco.db")
cursor = conexion.cursor()

# Tabla de cuenta
cursor.execute("""
CREATE TABLE IF NOT EXISTS cuenta (
    id INTEGER PRIMARY KEY,
    saldo REAL NOT NULL
)
""")

# Tabla de movimientos
cursor.execute("""
CREATE TABLE IF NOT EXISTS movimientos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tipo TEXT NOT NULL,
    monto REAL NOT NULL
)
""")

# Crear saldo inicial solamente la primera vez
cursor.execute("SELECT saldo FROM cuenta WHERE id = 1")

if cursor.fetchone() is None:
    cursor.execute(
        "INSERT INTO cuenta (id, saldo) VALUES (1, 1000)"
    )

conexion.commit()


# =================================
# FUNCION: CONSULTAR SALDO
# =================================

def consultar_saldo():
    cursor.execute("SELECT saldo FROM cuenta WHERE id = 1")
    saldo = cursor.fetchone()[0]

    print(f"\nSaldo actual: ${saldo:.2f}")


# =================================
# FUNCION: DEPOSITAR
# =================================

def depositar():
    try:
        deposito = float(input("Ingrese el monto a depositar: "))

        if deposito <= 0:
            print("El monto debe ser mayor que cero.")
            return

        cursor.execute(
            "UPDATE cuenta SET saldo = saldo + ? WHERE id = 1",
            (deposito,)
        )

        cursor.execute(
            "INSERT INTO movimientos (tipo, monto) VALUES (?, ?)",
            ("Depósito", deposito)
        )

        conexion.commit()

        print("Depósito realizado correctamente.")
        consultar_saldo()

    except ValueError:
        print("Error: debe ingresar un número válido.")


# =================================
# FUNCION: RETIRAR
# =================================

def retirar():
    try:
        retiro = float(input("Ingrese el monto a retirar: "))

        if retiro <= 0:
            print("El monto debe ser mayor que cero.")
            return

        cursor.execute("SELECT saldo FROM cuenta WHERE id = 1")
        saldo = cursor.fetchone()[0]

        if retiro > saldo:
            print("Saldo insuficiente.")
            return

        cursor.execute(
            "UPDATE cuenta SET saldo = saldo - ? WHERE id = 1",
            (retiro,)
        )

        cursor.execute(
            "INSERT INTO movimientos (tipo, monto) VALUES (?, ?)",
            ("Retiro", retiro)
        )

        conexion.commit()

        print("Retiro realizado correctamente.")
        consultar_saldo()

    except ValueError:
        print("Error: debe ingresar un número válido.")


# =================================
# FUNCION: VER HISTORIAL
# =================================

def ver_historial():
    cursor.execute(
        "SELECT tipo, monto FROM movimientos ORDER BY id"
    )

    movimientos = cursor.fetchall()

    print("\n===== HISTORIAL DE MOVIMIENTOS =====")

    if len(movimientos) == 0:
        print("No hay movimientos registrados.")
    else:
        for movimiento in movimientos:
            tipo, monto = movimiento
            print(f"{tipo}: ${monto:.2f}")


# =================================
# FUNCION: VER RESUMEN
# =================================

def ver_resumen():
    cursor.execute("SELECT saldo FROM cuenta WHERE id = 1")
    saldo = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM movimientos")
    cantidad = cursor.fetchone()[0]

    print("\n===== RESUMEN BANCARIO =====")
    print(f"Saldo actual: ${saldo:.2f}")
    print(f"Cantidad de movimientos: {cantidad}")


# =================================
# MENU PRINCIPAL
# =================================

while True:

    print("\n===== SISTEMA BANCARIO =====")
    print("1. Consultar saldo")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Ver historial")
    print("5. Ver resumen")
    print("6. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        consultar_saldo()

    elif opcion == "2":
        depositar()

    elif opcion == "3":
        retirar()

    elif opcion == "4":
        ver_historial()

    elif opcion == "5":
        ver_resumen()

    elif opcion == "6":
        print("Gracias por utilizar nuestro sistema bancario.")
        break

    else:
        print("Opción incorrecta. Intente nuevamente.")

# Cerrar la conexión
conexion.close()
