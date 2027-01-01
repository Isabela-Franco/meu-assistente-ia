from memoria import carregar_memoria
from comandos import processar_comando

def iniciar_assistente():

    print("Assistente iniciado!")

    while True:
        comando = input("O que você deseja? ").lower().strip()

        for simbolo in "?!.,;":
            comando = comando.replace(simbolo, "")
            
        comando = " ".join(comando.split())

        if comando == "sair":
            print("Até logo!")
            break

        processar_comando(comando)

carregar_memoria()
iniciar_assistente()