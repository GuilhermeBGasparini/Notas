import sqlite3

DB_NAME = "notas.db"

def get_connection():
    con = sqlite3.connect(DB_NAME)
    con.row_factory = sqlite3.Row  # retorna dicionários ao invés de tuplas
    return con

def criar_tabelas():
    con = get_connection()
    cursor = con.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notas (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo    TEXT NOT NULL,
            conteudo  TEXT,
            favorita  INTEGER DEFAULT 0,
            criada_em TEXT DEFAULT (datetime('now', 'localtime'))
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tags (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT UNIQUE NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notas_tags (
            nota_id INTEGER REFERENCES notas(id) ON DELETE CASCADE,
            tag_id  INTEGER REFERENCES tags(id) ON DELETE CASCADE,
            PRIMARY KEY (nota_id, tag_id)
        )
    """)

    con.commit()
    con.close()