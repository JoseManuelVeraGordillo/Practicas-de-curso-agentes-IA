# Importamos la plantilla de chat y dos clases para crear plantillas específicas de cada rol
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

# Plantilla para el mensaje de sistema, con tres huecos: {rol}, {especialidad} y {tono}
plantilla_sistema= SystemMessagePromptTemplate.from_template("Eres un {rol} especializado en {especialidad}. Responde de manera {tono}.")

# Plantilla para el mensaje del usuario, con dos huecos: {tema} y {pregunta}
plantilla_humana= HumanMessagePromptTemplate.from_template("Mi pregunta sobre {tema} es: {pregunta}")

# Unimos ambas plantillas en una sola plantilla de chat (el orden de la lista es el orden de los mensajes)
chat_prompt = ChatPromptTemplate.from_messages([plantilla_sistema, plantilla_humana])

# Rellenamos TODOS los huecos de las dos plantillas de una vez; el resultado es una lista de mensajes
mensaje = chat_prompt.format_messages(
    rol="nutricionista",
    especialidad="dietas veganas",
    tono="profesional pero accesible",
    tema="proteinas vegetales",
    pregunta="¿Cuáles son las mejores fuentes de proteína vegana para un atleta profesional?"
)

# Mostramos el texto de cada mensaje resultante
for m in mensaje:
    print(m.content)
