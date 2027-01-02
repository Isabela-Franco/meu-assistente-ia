# 🤖 Assistente de IA

Uma assistente virtual desenvolvida em Python, integrada ao Google Gemini, com memória própria, contexto de conversação e personalidade personalizada.

## ✨ Funcionalidades

- **Inteligência artificial:** integração com a API do Google Gemini.
- **Memória persistente:** armazena informações aprendidas em arquivo JSON.
- **Contexto de conversação:** consegue relacionar perguntas e respostas anteriores.
- **Histórico controlado:** limita a quantidade de mensagens armazenadas na conversa.
- **Personalidade própria:** respostas educadas, inteligentes e naturais.
- **Tratamento de erros:** mensagens amigáveis quando a comunicação com a IA falha.

## 🛠️ Tecnologias utilizadas

- Python
- Google Gemini API
- Google Gen AI SDK
- JSON
- python-dotenv

## 📁 Estrutura do projeto

```text
meu-assistente-ia/
│
├── main.py
├── comandos.py
├── conhecimento.py
├── memoria.py
├── ia.py
├── .gitignore
├── README.md
└── memoria.json (gerado localmente)
```

## ⚙️ Como executar

**1. Clone o repositório**

```bash
git clone https://github.com/Isabela-Franco/meu-assistente-ia.git
```

**2. Entre na pasta**

```bash
cd meu-assistente-ia
```

**3. Instale as dependências**

```bash
pip install google-genai python-dotenv
```

**4. Configure sua chave da API**

Crie um arquivo `.env` na raiz do projeto:

```env
GEMINI_API_KEY=sua_chave_aqui
```

**5. Execute a assistente**

```bash
python main.py
```

## 🔐 Segurança

A chave da API e os dados pessoais armazenados na memória são mantidos localmente e não devem ser publicados no GitHub.

## 🚀 Próximas melhorias

- Reconhecimento de voz.
- Respostas por voz.
- Interface gráfica.
- Rosto animado para a assistente.
- Integração com previsão do tempo.
- Personalização de voz e aparência.

## 👩‍💻 Desenvolvedora

Projeto desenvolvido por **Isabela Franco**, estudante de Engenharia de Software.

GitHub: [Isabela-Franco](https://github.com/Isabela-Franco)
