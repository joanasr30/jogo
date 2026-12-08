import sqlite3
from datetime import datetime

DB_NAME = "jogo.db"

def conectar():
    return sqlite3.connect(DB_NAME)

def criar_tabelas():
    with conectar() as con:
        cur = con.cursor()
        cur.execute("""CREATE TABLE IF NOT EXISTS jogadores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            data_criacao TEXT NOT NULL)""")
        cur.execute("""CREATE TABLE IF NOT EXISTS progresso (
            jogador_id INTEGER PRIMARY KEY,
            cena_atual TEXT NOT NULL,
            concluido INTEGER DEFAULT 0,
            FOREIGN KEY(jogador_id) REFERENCES jogadores(id))""")
        cur.execute("""CREATE TABLE IF NOT EXISTS escolhas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            jogador_id INTEGER NOT NULL,
            cena TEXT NOT NULL,
            escolha TEXT NOT NULL,
            data_escolha TEXT NOT NULL,
            FOREIGN KEY(jogador_id) REFERENCES jogadores(id))""")
        cur.execute("""CREATE TABLE IF NOT EXISTS pistas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            jogador_id INTEGER NOT NULL,
            nome_pista TEXT NOT NULL,
            UNIQUE(jogador_id, nome_pista),
            FOREIGN KEY(jogador_id) REFERENCES jogadores(id))""")
        con.commit()

def criar_jogador(nome):
    with conectar() as con:
        cur = con.cursor()
        cur.execute("INSERT INTO jogadores (nome, data_criacao) VALUES (?, ?)",
                    (nome, datetime.now().strftime("%d/%m/%Y %H:%M")))
        jogador_id = cur.lastrowid
        cur.execute("INSERT INTO progresso (jogador_id, cena_atual) VALUES (?, 'inicio')",
                    (jogador_id,))
        con.commit()
        return jogador_id

def listar_jogadores():
    with conectar() as con:
        return con.execute("""SELECT j.id, j.nome, p.cena_atual, p.concluido
            FROM jogadores j JOIN progresso p ON j.id=p.jogador_id
            ORDER BY j.id DESC""").fetchall()

def buscar_jogador(jogador_id):
    with conectar() as con:
        return con.execute("SELECT id, nome FROM jogadores WHERE id=?",
                           (jogador_id,)).fetchone()

def buscar_progresso(jogador_id):
    with conectar() as con:
        return con.execute("SELECT cena_atual, concluido FROM progresso WHERE jogador_id=?",
                           (jogador_id,)).fetchone()

def atualizar_progresso(jogador_id, cena, concluido=False):
    with conectar() as con:
        con.execute("UPDATE progresso SET cena_atual=?, concluido=? WHERE jogador_id=?",
                    (cena, int(concluido), jogador_id))
        con.commit()

def registrar_escolha(jogador_id, cena, escolha):
    with conectar() as con:
        con.execute("""INSERT INTO escolhas
            (jogador_id, cena, escolha, data_escolha) VALUES (?, ?, ?, ?)""",
            (jogador_id, cena, escolha, datetime.now().strftime("%d/%m/%Y %H:%M")))
        con.commit()

def registrar_pista(jogador_id, pista):
    if pista:
        with conectar() as con:
            con.execute("INSERT OR IGNORE INTO pistas (jogador_id, nome_pista) VALUES (?, ?)",
                        (jogador_id, pista))
            con.commit()

def buscar_pistas(jogador_id):
    with conectar() as con:
        return [x[0] for x in con.execute(
            "SELECT nome_pista FROM pistas WHERE jogador_id=?", (jogador_id,)).fetchall()]

def buscar_escolhas(jogador_id):
    with conectar() as con:
        return con.execute("""SELECT cena, escolha, data_escolha FROM escolhas
            WHERE jogador_id=? ORDER BY id""", (jogador_id,)).fetchall()
