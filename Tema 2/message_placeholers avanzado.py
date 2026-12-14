# HumanMessage = mensaje del usuario; AIMessage = mensaje del modelo
from langchain_core.messages import HumanMessage, AIMessage
# MessagesPlaceholder: hueco que se rellena con una LISTA de mensajes (no con un solo texto)
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

#Template para clasificacion de sentimiento con few-shot examples
# "Few-shot" = enseñar al modelo con unos pocos ejemplos resueltos antes de la pregunta real
chat_prompt = ChatPromptTemplate.from_messages([
    # Instrucción: qué debe hacer y qué etiquetas puede usar
    ("system", "Eres un experto en analisis de sentimientos, Clasifica cada texto como: POSITIVO, NEGATIVO o NEUTRO."),
    # Aquí se insertarán los ejemplos (pares pregunta/respuesta)
    MessagesPlaceholder("ejemplos"),
    # El texto real que queremos clasificar
    ("human", "Texto a analizar: {texto_usuario}"),
])

#Few-shot examples para analisis de sentimientos
# Lista de ejemplos: cada HumanMessage (entrada) va seguido de su AIMessage (respuesta correcta)
ejemplos_sentimientos = [
    HumanMessage(content="Texto a analizar: Me encanta este producto, es increible"),
    AIMessage(content="POSITIVO"),
    HumanMessage(content="Texto a analizar: No me gusta este producto, es terrible"),
    AIMessage(content="NEGATIVO"),
    HumanMessage(content="Texto a analizar: Este producto está bien, pero podría ser mejor"),
    AIMessage(content="NEUTRO"),

]

#Generar el prompt con los ejemplos

# Rellenamos los dos huecos: la lista de ejemplos y el texto a analizar
mensajes = chat_prompt.format_messages(ejemplos=ejemplos_sentimientos, texto_usuario="Me encanta este producto, es increible")

#ver el resultado

# enumerate da el número de posición (i) junto a cada mensaje (m); empieza en 0, por eso mostramos i+1
for i, m in enumerate(mensajes):
    # __class__.__name__ es el nombre de la clase del mensaje (SystemMessage, HumanMessage, AIMessage)
    print(f"Mensaje {i+1} - {m.__class__.__name__}):")
    # Texto del mensaje
    print(m.content)
    # "-"*40 repite el guion 40 veces: una línea separadora
    print("-"*40)
