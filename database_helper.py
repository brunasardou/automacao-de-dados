import mysql.connector
from config import DB_CONFIG 

def buscar_usuario(email):
    # Ele usa automaticamente o que estiver no config.py
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
    usuario = cursor.fetchone()
    
    cursor.close()
    conn.close()
    return usuario

def resetar_pedidos():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
    cursor.execute("TRUNCATE TABLE pedidos;")
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")
    conn.commit()
    cursor.close()
    conn.close()
    print(f"Banco {DB_CONFIG['database']} resetado com sucesso via config.py.")