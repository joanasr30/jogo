import json
import os

def carregar_historia():
    if not os.path.exists("historia.json"):
        raise FileNotFoundError("O arquivo historia.json não foi encontrado.")
    with open("historia.json", "r", encoding="utf-8") as arq:
        return json.load(arq)

def exportar_historico(jogador, escolhas, pistas):
    dados = {
        "jogador": jogador,
        "quantidade_de_escolhas": len(escolhas),
        "escolhas": [
            {"cena": e[0], "escolha": e[1], "data": e[2]}
            for e in escolhas
        ],
        "pistas_encontradas": pistas
    }
    nome = f"historico_{jogador['id']}.json"
    with open(nome, "w", encoding="utf-8") as arq:
        json.dump(dados, arq, ensure_ascii=False, indent=4)
    return nome
