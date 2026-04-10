import sqlite3

def conectar():
    return sqlite3.connect("datos.db")

def crear_tabla():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS historial (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            operacion TEXT,
            resultado TEXT
        )
    """)
    conn.commit()
    conn.close()

def guardar(operacion, resultado):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO historial (operacion, resultado) VALUES (?, ?)", (operacion, resultado))
    conn.commit()
    conn.close()

def mostrar_historial():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM historial")
    datos = cursor.fetchall()
    conn.close()
    return datos