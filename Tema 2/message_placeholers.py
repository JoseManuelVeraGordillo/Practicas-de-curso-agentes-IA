from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "Eres un asistente útil que mantiene el contexto de la conversación."),
    MessagesPlaceholder("historial"),
    ("human", "{pregunta}"),
])

#simulamos un historial de conversación
historial = [
    HumanMessage(content="Hola, ¿cómo estás?"),
    AIMessage(content="Estoy bien, gracias. ¿Y tú?"),
    HumanMessage(content="Cual es la capital de Francia?"),
    AIMessage(content="La capital de Francia es París."),
    HumanMessage(content="Cuantos habitantes tiene?"),
    AIMessage(content="La población de Francia es de aproximadamente 67 millones."),
    HumanMessage(content="Cuál es la capital de España?"),
    AIMessage(content="La capital de España es Madrid."),
    HumanMessage(content="Cuantos habitantes tiene?"),
    AIMessage(content="La población de España es de aproximadamente 47 millones."), 

]

mensajes = chat_prompt.format_messages(historial=historial, pregunta="Cuál es la capital de Alemania?")

for m in mensajes:
    print(f"{m.type}: {m.content}")