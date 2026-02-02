import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import START, MessagesState, StateGraph

load_dotenv(dotenv_path=".env")

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=1.0,
    api_key=os.getenv("API_KEY")
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Qual o seu nome?"),
    ("human", "{texto}")
])

# Um nó é uma função pura que: recebe o estado atual / faz algum processamento / retorna um novo estado (ou parte dele)
# Tudo que acontece dentro do nó >> faz parte do grafo
# Tudo que acontece fora do nó >> não faz parte do grafo
def traduzir(state: MessagesState):
    # recebe o estado atual
    texto_usuario = state["messages"][-1].content
 
    #faz algum processamento
    messages = prompt.invoke({
        "texto": texto_usuario
    })

    response = llm.invoke(messages)

    #retorna um novo estado (ou parte dele)
    return {
        "messages": state["messages"] + [response]
    }

workflow = StateGraph(MessagesState)        # Esse workflow vai trabalhar com um estado MessagesState.
workflow.add_node("traduzir", traduzir)     # Existe um node chamado traduzir e quando ele rodar, execute a função traduzir.
workflow.add_edge(START, "traduzir")        # Quando o workflow começar (START), vá para o node traduzir.

memory = MemorySaver()
app = workflow.compile(checkpointer=memory)

resultado = app.invoke(
    {
        "messages": [
            HumanMessage(content="Olá! Eu me chamo Thais. :)")
        ]
    },
    config={
        "configurable": {
            "thread_id": "chat-demo" # toda chamada a app.invoke() precisa de um thread_id.
        }
    }
)

print("\nAgente (system):", prompt.messages[0].prompt.template)

print("\nUsuário:")
print("Olá! Eu me chamo Thais. :)")

print("\nAgente (resposta):")
print(resultado["messages"][-1].content) # O -1 significa o último elemento da lista, não importa o tamanho.

print("\n--- Fim da resposta ---")
