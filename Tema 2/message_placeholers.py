# HumanMessage = mensaje del usuario; AIMessage = mensaje del modelo
from langchain_core.messages import HumanMessage, AIMessage
# MessagesPlaceholder: hueco para insertar una lista de mensajes (por ejemplo, el historial)
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# Plantilla con tres partes: instrucciones, historial y pregunta actual
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "Eres un asistente útil que mantiene el contexto de la conversación."),
    # Aquí se insertará toda la conversación previa
    MessagesPlaceholder("historial"),
    # La nueva pregunta del usuario
    ("human", "{pregunta}"),
])

#simulamos un historial de conversación
# Lista alternando mensajes del usuario y respuestas del modelo, como si ya hubieran conversado
historial = [
    HumanMessage(content="Hola, ¿cómo estás?"),
    AIMessage(content="Estoy bien, gracias. ¿Y tú?"),
    HumanMessage(content="Cual es la capital de Francia?"),
    AIMessage(content="La capital de Francia es París."),
    HumanMessage(content="Cuantos habitantes tiene?"),
    AIMessage(content="La población de Francia es de aproximadamente 67 millones."),
    HumanMessage(content="Cuál es la capital de España?"),
    AIMessage(content="La capital de España es Madrid."),
    # Esta pregunta ("tiene") solo se entiende gracias al contexto anterior: por eso sirve el historial
    HumanMessage(content="Cuantos habitantes tiene?"),
    AIMessage(content="La población de España es de aproximadamente 47 millones."),

]

# Rellenamos la plantilla: historial (lista de mensajes) y pregunta (texto)
mensajes = chat_prompt.format_messages(historial=historial, pregunta="Cuál es la capital de Alemania?")

# Mostramos cada mensaje con su tipo (system, human, ai) y su contenido
for m in mensajes:
    print(f"{m.type}: {m.content}")
