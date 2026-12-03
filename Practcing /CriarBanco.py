import sqlite3

conexao = sqlite3.connect("cardapio.db")   # cria o arquivo do banco
cursor = conexao.cursor()

cursor.execute("PRAGMA foreign_keys = ON")  # no SQLite, as FKs vêm desligadas por padrão

cursor.execute("""
CREATE TABLE IF NOT EXISTS cafes (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    nome  TEXT NOT NULL,
    slug  TEXT NOT NULL UNIQUE
)
""")

#-------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS mesas (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    numero   INTEGER NOT NULL,
    cafe_id  INTEGER NOT NULL REFERENCES cafes (id),
    UNIQUE (cafe_id, numero)
)
""")

#-------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    nome  TEXT NOT NULL, 
    descricao TEXT,
    preco INTEGER NOT NULL ,
    cafe_id INTEGER NOT NULL REFERENCES cafes (id),
    UNIQUE (cafe_id, nome)
)
""")

#-------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS pedidos (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    mesa_id INTEGER NOT NULL REFERENCES mesas (id),
    status  TEXT NOT NULL DEFAULT 'recebido',
    criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
)
""")

#-------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS items_pedido (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    pedido_id INTEGER NOT NULL REFERENCES pedidos (id),
    produto_id INTEGER NOT NULL REFERENCES produtos (id),
    quantidade INTEGER NOT NULL,
    preco_unitario INTEGER NOT NULL
)
""")

#-------------------------------------------

conexao.commit()
conexao.close()
print("Banco criado!")