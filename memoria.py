import json

memoria = {}

def carregar_memoria():
    memoria.clear()

    try:
        with open("memoria.json", "r", encoding="utf-8") as arquivo:
            memoria.update(json.load(arquivo))
    except FileNotFoundError:
        memoria.clear()

def salvar_memoria():
    with open("memoria.json", "w", encoding="utf-8") as arquivo:
        json.dump(memoria, arquivo, ensure_ascii=False, indent=4)