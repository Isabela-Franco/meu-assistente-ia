from memoria import memoria, salvar_memoria
from conhecimento import informacoes, assuntos, intencoes
from ia import perguntar_ia

def processar_comando(comando):

    palavras = comando.split()

    intencao = None
    for nome, exemplos in intencoes.items():
        for exemplo in exemplos:
            if exemplo in comando:
                intencao = nome
                break

        if intencao:
            break

    if intencao == "conversar":

        if "tudo bem" in comando:
            print("Estou funcionando perfeitamente")

        else:
            print("Olá! Como posso ajudá-lo?")

        return

    elif comando == "seu nome":
        print("Ainda não tenho um nome.")
        return

    elif comando == "meu nome":
        nome = input("Qual é o seu nome? ")
        memoria["nome"] = nome
        salvar_memoria()
        print("Prazer em conhecer você,", nome)
        return

    elif intencao == "ensinar":
        informacao = comando.replace("aprenda que", "").strip()

        if "é" in informacao:
            chave, valor = informacao.split("é", 1)

        else:
            print("Formato inválido. Use 'aprenda que informação é valor'.")
            return

        memoria[chave.strip()] = valor.strip()
        salvar_memoria()

        print("Aprendi uma informação nova!")
        return

    for frase, chave in informacoes.items():
        if comando.startswith(frase):
            valor = comando.replace(frase, "", 1).strip()
            valor = valor.removeprefix("é ").strip()

            memoria[chave] = valor
            salvar_memoria()

            assunto = frase.replace("minha ", "")

            print(f"Aprendi! Vou lembrar que sua {assunto} é {valor}.")
            return

    if intencao == "consultar" or any(frase in comando for frase in [
        "meu animal favorito",
        "minha comida favorita",
        "minha cor favorita",
        "meu jogo favorito"
    ]):
        for palavra, chave in assuntos.items():
            if palavra in palavras:
                if chave in memoria:
                    assunto = chave.replace("_", " ").replace("meu ", "seu ").capitalize()
                    print(f"Eu sei! {assunto}: {memoria[chave]}.")    
                else:
                    print(f"Ainda não sei essa informação.")
                return

    print(perguntar_ia(comando))