# Importamos la plantilla de chat
from langchain_core.prompts import ChatPromptTemplate

# Plantilla con un mensaje de sistema fijo y un mensaje humano que es solo un hueco {texto}
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "Eres un traductor del español al ingles muy preciso."),
    ("human", "{texto}")
])

# Rellenamos el hueco {texto} y obtenemos la lista de mensajes (no se llama al modelo)
mensaje = chat_prompt.format_messages(texto="Hola, ¿cómo estás?")

# Recorremos los mensajes
for m in mensaje:
    # type(m) muestra la clase del mensaje (SystemMessage, HumanMessage...) y m.content su texto
    print(f"{type(m)}: {m.content}")
