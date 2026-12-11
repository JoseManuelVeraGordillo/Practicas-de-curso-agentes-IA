from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "Eres un experto en marketing."),
    ("human", "Sugiere un slogan para un producto {producto}"),
])

mensajes = prompt.format_messages(producto="zapatos")

for m in mensajes:
    print(f"{m.type}: {m.content}")
