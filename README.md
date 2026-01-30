# Introdução a LLMs com LangChain e Groq

Este repositório faz parte da **Formação TIC IA**.

O objetivo do projeto é aprender, na prática, como utilizar **Modelos de Linguagem de Grande Escala (LLMs)** em aplicações Python, usando **LangChain** e a API compatível com OpenAI.  
Neste projeto, foi utilizada a **Groq** como provedora do modelo.

---

## Instalação do projeto (etapas comuns)

As etapas abaixo são **obrigatórias para qualquer pessoa**, seja para apenas executar o projeto ou para desenvolver novas funcionalidades.

---

### 1. Pré-requisitos

Antes de começar, certifique-se de ter instalado:

- **Python 3.10 ou superior**
- **Git**
- Conta criada na **Groq** com uma API Key válida
- (Opcional, mas recomendado) **VS Code**

Verifique a versão do Python:

```bash
python --version
```

---

### 2. Clonando o repositório

```bash
git clone https://github.com/thaiscardosodemello/llms-tic-ia.git
cd llms-tic-ia
```

---

### 3. Criando e ativando o ambiente virtual

Crie o ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual:

**Windows**
```bash
.venv\Scripts\Activate
```

Após a ativação, o terminal exibirá algo como:

```text
(.venv)
```

---

## Próximos passos

A partir daqui, escolha o fluxo de acordo com o seu objetivo.

---

## Para quem vai apenas executar o projeto

<details>
<summary><strong>4. Instalando as dependências</strong></summary>

Instale as dependências diretamente no ambiente virtual:

```bash
pip install langchain langchain-groq langgraph streamlit python-dotenv chromadb
```

</details>

<details>
<summary><strong>5. Configurando variáveis de ambiente</strong></summary>

Renomeie o arquivo `.env.example` para `.env` e configure sua chave:

```env
GROQ_API_KEY=coloque_sua_chave_aqui
BASE_URL=https://api.groq.com/openai/v1
```

O arquivo `.env` não deve ser versionado e já está listado no `.gitignore`.

</details>

<details>
<summary><strong>6. Executando o primeiro script</strong></summary>

```bash
python modulo_02_introducao_ao_langchain/main.py
```

</details>

---

## Para quem vai desenvolver ou manter o projeto

<details>
<summary><strong>4. Instalando as dependências do projeto</strong></summary>

Com o ambiente virtual ativado, instale todas as dependências usando o arquivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

Esse comando instalará automaticamente todas as dependências do projeto.

</details>

<details>
<summary><strong>5. Configurando variáveis de ambiente</strong></summary>

Renomeie o arquivo `.env.example` para `.env`:

```env
GROQ_API_KEY=coloque_sua_chave_aqui
BASE_URL=https://api.groq.com/openai/v1
```

O arquivo `.env` não deve ser versionado e já está listado no `.gitignore`.

</details>

<details>
<summary><strong>6. Executando o primeiro script</strong></summary>

```bash
python modulo_02_introducao_ao_langchain/main.py
```

</details>

---

## Estrutura atual do projeto

```text
LLMS-TIC-IA/
├── .venv/
├── modulo_02_introducao_ao_langchain/
│   └── main.py
├── .env
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Créditos

Explicação original do conteúdo didático: [**Lucas Vinhas**](https://github.com/lcsvinhas). <br>
Implementação prática, organização do projeto e adaptações por **Thais**.
