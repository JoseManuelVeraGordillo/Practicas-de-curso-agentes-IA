from langchain_core.prompts import ChatPromptTemplate

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "Eres un traductor del español al ingles muy preciso."),
    ("human", "{texto}")
])

mensaje = chat_prompt.format_messages(texto="Hola, ¿cómo estás?")

for m in mensaje:
    print(f"{type(m)}: {m.content}")