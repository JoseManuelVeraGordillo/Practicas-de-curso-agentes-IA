# Importamos la clase para crear plantillas de chat
from langchain_core.prompts import ChatPromptTemplate

# Creamos la plantilla con una lista de mensajes (rol, texto)
prompt = ChatPromptTemplate.from_messages([
    # Mensaje de sistema: le dice al modelo qué papel debe interpretar
    ("system", "Eres un experto en marketing."),
    # Mensaje humano con un hueco {producto} que rellenaremos después
    ("human", "Sugiere un slogan para un producto {producto}"),
])

# format_messages sustituye {producto} por "zapatos" y devuelve la lista de mensajes ya completos
# (aquí NO se llama a ningún modelo, solo se prepara el prompt)
mensajes = prompt.format_messages(producto="zapatos")

# Recorremos cada mensaje de la lista
for m in mensajes:
    # m.type es el rol ("system", "human"...) y m.content el texto; la f delante permite meter variables dentro de {}
    print(f"{m.type}: {m.content}")
