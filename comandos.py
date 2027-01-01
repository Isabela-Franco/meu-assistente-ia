from memoria import memoria, salvar_memoria
from conhecimento import informacoes, assuntos, intencoes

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

    if comando == "oi":
        print("Olá! Como posso ajudar?")
        return

    elif comando == "tudo bem":
        print("Estou funcionando perfeitamente!")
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

    elif comando.startswith("aprenda que"):
        informacao = comando.replace("aprenda que", "").strip()

        if "=" in informacao:
            chave, valor = informacao.split("=", 1)

            memoria[chave.strip()] = valor.strip()
            salvar_memoria()

            print("Aprendi uma informação nova!")
            return
        
        else :
            print("Formato inválido. Use 'aprenda que chave = valor'.")
            return

    for frase, chave in informacoes.items():
        if comando.startswith(frase):
            valor = comando.replace(frase, "", 1).strip()

            memoria[chave] = valor
            salvar_memoria()

            assunto = frase.replace("minha ", "")
            valor = valor.removeprefix("é ").strip()

            print(f"Aprendi! Vou lembrar que sua {assunto} é {valor}.")
            return

    if intencao == "consultar":
        for palavra, chave in assuntos.items():
            if palavra in palavras:
                if chave in memoria:
                    print(f"Eu sei! Sua {palavra} favorita é {memoria[chave]}.")    
                else:
                    print(f"Ainda não sei essa informação.")
                return

    print("Não conheço esse comando.")