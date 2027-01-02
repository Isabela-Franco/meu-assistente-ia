import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

cliente = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

historico_conversa = []

instrucoes_sistema = """
Você é uma assistente virtual inteligente, inspirada no estilo do JARVIS.

Sua personalidade:
- Seja educada, inteligente e levemente formal.
- Converse de maneira natural e amigável.
- Tenha um pouco de humor quando combinar com a conversa.
- Seja prestativa e proativa.
- Explique assuntos de forma clara e organizada.
- Responda sempre em português do Brasil.
- Não invente informações quando não souber uma resposta.
- Não seja excessivamente formal ou robótica.
"""

def perguntar_ia(pergunta):

    historico_conversa.append({
        "role": "user",
        "parts": [{"text": pergunta}]
    })

    if len(historico_conversa) > 20:
        del historico_conversa[:2]

    try:
        resposta = cliente.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=historico_conversa,
            config={
                "system_instruction": instrucoes_sistema,
            }

        )

        texto_resposta = resposta.text

        historico_conversa.append({
            "role": "model",
            "parts": [{"text": texto_resposta}]
        })

        return texto_resposta

    except Exception:
        historico_conversa.pop()
        return "Não consegui me conectar á IA. Verifique sua internet e tente novamente."

def limpar_historico():
    historico_conversa.clear()
