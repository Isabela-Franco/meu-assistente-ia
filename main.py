from memoria import carregar_memoria
from ia import perguntar_ia
from comandos import processar_comando
from ia import limpar_historico

def iniciar_assistente():

    print("Assistente iniciado!")

    while True:
        comando = input("O que você deseja? ").lower().strip()

        for simbolo in "?!.,;":
            comando = comando.replace(simbolo, "")
            
        comando = " ".join(comando.split())

        if comando == "sair":
            limpar_historico()
            print("Até logo!")
            break

        processar_comando(comando)

carregar_memoria()
iniciar_assistente()