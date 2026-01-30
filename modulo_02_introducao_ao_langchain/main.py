import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv(dotenv_path=".env")

print("Iniciando o cliente Groq (LangChain)...")

# Cria o cliente LLM usando o modelo da Groq
# - model: modelo de linguagem que será usado
# - temperature: controla o grau de criatividade da resposta
# - api_key: chave da API carregada do .env
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=1.0,
    api_key=os.getenv("API_KEY")
)

# Prompt de conversa
# - SystemMessage: define o comportamento do modelo
# - HumanMessage: representa a entrada do usuário
messages = [
    SystemMessage(content="Você é um especialista na história dos LLMs."),
    HumanMessage(content="Em um parágrafo, conte a história do primeiro LLM.")
]

print("\nResposta do modelo:\n")

# Executa a chamada ao modelo usando streaming
# O modelo retorna a resposta em blocos (tokens)
# Cada bloco é exibido imediatamente no terminal
for chunk in llm.stream(messages):
    print(chunk.content, end="", flush=True)

print("\n\n--- Fim da resposta ---")
