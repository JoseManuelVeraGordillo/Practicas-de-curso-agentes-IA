# Carga las variables del archivo .env (la API key de Google)
from dotenv import load_dotenv
# Conector con los modelos Gemini de Google
from langchain_google_genai import ChatGoogleGenerativeAI
# ChatPromptTemplate: permite crear plantillas de mensajes con huecos {variable} que rellenamos después
from langchain_core.prompts import ChatPromptTemplate

# Cargamos el .env
load_dotenv()

# Creamos el modelo (aquí lo llamamos "chat" en vez de "llm"; es solo el nombre de la variable)
chat =ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
# Creamos la plantilla a partir de una lista de mensajes (rol, texto)
plantilla = ChatPromptTemplate.from_messages([
    # "system": instrucciones generales que definen cómo se comporta el modelo
    ("system", "Saluda al usuario con su nombre."),
    # "human": lo que "dice" el usuario; {nombre} es un hueco que se rellenará al ejecutar
    ("human", "Nombre del usuario: {nombre}"),
])
#para usar la cadena con la plantilla y el modelo
# El símbolo | (pipe) encadena pasos: la salida de la plantilla entra en el modelo. Esto es una "cadena" (chain)
chain = plantilla | chat

# invoke recibe un diccionario con los valores de los huecos: {nombre} se sustituye por "Jefe Maestro"
resultado = chain.invoke({"nombre": "Jefe Maestro"})
# Mostramos solo el texto de la respuesta
print(resultado.text)
# Todo lo que sigue son líneas comentadas (con #): alternativas antiguas que NO se ejecutan
#(Opcional) Render manual primera version
# Rellenar la plantilla a mano, sin modelo, para ver cómo queda el texto
#rendered = plantilla.format(nombre="Jefe Maestro")
#print(rendered)

#(Opcional) Invocar el modelo con la plantilla renderizada
# Enviar ese texto ya relleno al modelo (habría que llamar al modelo "llm")
#respuesta = llm.invoke(rendered)
#print("Respuesta: " + respuesta.text)

#Cadena (sustituye a LLMChain): plantilla | modelo
# LLMChain era la forma antigua de LangChain; ahora se usa el pipe |
#chain = plantilla | llm
#respuesta = chain.invoke({"nombre": "Jefe Maestro"})
#print("Respuesta cadena: " + respuesta.text)
