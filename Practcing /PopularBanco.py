import sqlite3

conexao = sqlite3.connect("cardapio.db")
cursor = conexao.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute("""
INSERT INTO cafes (nome, slug)
VALUES ('Café Aroma', 'cafe-aroma'),
       ('Café Doce', 'cafe-doce'),
       ('Café Forte', 'cafe-forte')
""")

#-------------------------------------------

cursor.execute("""
INSERT INTO mesas (numero, cafe_id)
VALUES (1, 1),
       (2, 1),
       (1, 2),
       (2, 2),
       (1, 3),
       (2, 3)
""")

#-------------------------------------------

cursor.execute("""
INSERT INTO produtos (nome, descricao, preco, cafe_id)
VALUES ('Produto 1', 'Descrição do Produto 1', 10.99, 1),
       ('Produto 2', 'Descrição do Produto 2', 15.50, 1)
""")

#-------------------------------------------

conexao.commit()
conexao.close()
print("Dados inseridos!")