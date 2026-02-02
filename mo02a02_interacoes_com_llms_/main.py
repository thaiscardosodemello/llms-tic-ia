import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv(dotenv_path=".env")

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=1.0,
    api_key=os.getenv("API_KEY")
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Traduza o texto a seguir para o idioma {idioma_destino}."),
    ("human", "{texto}")
])

messages = prompt.invoke({
    "idioma_destino": "Português",
    "texto": "Hello, how are you? :)"
})

response = llm.invoke(messages)

print("\nResposta do modelo:\n")
print(response.content)

print("\n\n--- Fim da resposta ---")
