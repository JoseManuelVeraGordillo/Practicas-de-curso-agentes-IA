from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

plantilla_sistema= SystemMessagePromptTemplate.from_template("Eres un {rol} especializado en {especialidad}. Responde de manera {tono}.")

plantilla_humana= HumanMessagePromptTemplate.from_template("Mi pregunta sobre {tema} es: {pregunta}")

chat_prompt = ChatPromptTemplate.from_messages([plantilla_sistema, plantilla_humana])

mensaje = chat_prompt.format_messages(
    rol="nutricionista",
    especialidad="dietas veganas",
    tono="profesional pero accesible",
    tema="proteinas vegetales",
    pregunta="¿Cuáles son las mejores fuentes de proteína vegana para un atleta profesional?"
)

for m in mensaje:
    print(m.content)