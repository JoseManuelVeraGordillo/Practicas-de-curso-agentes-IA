# load_dotenv lee el archivo ".env" (donde guardamos secretos como la API key) y los carga como variables de entorno
from dotenv import load_dotenv
# Conector de LangChain para los modelos de Google (Gemini)
from langchain_google_genai import ChatGoogleGenerativeAI

# Ejecutamos la carga del .env; así la GOOGLE_API_KEY queda disponible sin escribirla en el código
load_dotenv()

# Creamos el modelo Gemini indicando cuál queremos usar (versión "flash-lite": rápida y barata)
llm=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# La pregunta que le haremos al modelo
pregunta = " ¿En que año llego el ser humano a la luna por primera vez?"

# Mostramos la pregunta en pantalla
print("Pregunta: "+ pregunta)
# Enviamos la pregunta al modelo y guardamos su respuesta
respuesta = llm.invoke(pregunta)

# .text extrae solo el texto de la respuesta
print("Respuesta: "+ respuesta.text)
