# load_dotenv lee el archivo ".env" (donde guardamos secretos como la API key) y los carga como variables de entorno
from dotenv import load_dotenv
# Importamos la clase ChatOpenAI: es el "conector" de LangChain para hablar con los modelos de OpenAI (ChatGPT)
from langchain_openai import ChatOpenAI

# Cargamos el .env; así la OPENAI_API_KEY queda disponible sin escribirla en el código
load_dotenv()

# Creamos el modelo. "llm" significa Large Language Model (modelo de lenguaje grande)
# model: qué modelo concreto usamos (gpt-4o-mini es barato y rápido)
# temperature: creatividad de la respuesta (0 = muy precisa y repetible, 1 o más = más creativa/aleatoria)
llm=ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

# Guardamos la pregunta en una variable de texto (string)
pregunta = " ¿En que año llego el ser humano a la luna por primera vez?"

# Mostramos la pregunta por pantalla; el + concatena (une) dos textos
print("Pregunta: "+ pregunta)
# invoke() envía la pregunta al modelo y espera su respuesta completa
respuesta = llm.invoke(pregunta)

# respuesta es un objeto (AIMessage); .text nos da solo el texto de la contestación
print("Respuesta: "+ respuesta.text)
