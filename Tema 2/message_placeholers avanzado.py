from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

#Template para clasificacion de sentimiento con few-shot examples
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "Eres un experto en analisis de sentimientos, Clasifica cada texto como: POSITIVO, NEGATIVO o NEUTRO."),
    MessagesPlaceholder("ejemplos"),
    ("human", "Texto a analizar: {texto_usuario}"),
])

#Few-shot examples para analisis de sentimientos 
ejemplos_sentimientos = [
    HumanMessage(content="Texto a analizar: Me encanta este producto, es increible"),
    AIMessage(content="POSITIVO"),
    HumanMessage(content="Texto a analizar: No me gusta este producto, es terrible"),
    AIMessage(content="NEGATIVO"), 
    HumanMessage(content="Texto a analizar: Este producto está bien, pero podría ser mejor"),
    AIMessage(content="NEUTRO"),

]

#Generar el prompt con los ejemplos

mensajes = chat_prompt.format_messages(ejemplos=ejemplos_sentimientos, texto_usuario="Me encanta este producto, es increible")

#ver el resultado

for i, m in enumerate(mensajes):
    print(f"Mensaje {i+1} - {m.__class__.__name__}):")
    print(m.content)
    print("-"*40)