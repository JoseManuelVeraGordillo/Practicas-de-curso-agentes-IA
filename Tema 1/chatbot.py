# Conector con los modelos Gemini de Google
from langchain_google_genai import ChatGoogleGenerativeAI
# Tipos de mensaje: HumanMessage = lo que escribe el usuario, AIMessage = lo que responde el modelo
from langchain_core.messages import HumanMessage, AIMessage
# ChatPromptTemplate: plantilla de mensajes; MessagesPlaceholder: hueco donde se insertará una lista de mensajes (el historial)
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
# StrOutputParser: convierte la respuesta del modelo en un string (texto simple)
from langchain_core.output_parsers import StrOutputParser
# Streamlit: librería para crear páginas web interactivas solo con Python
import streamlit as st
# Para leer el archivo .env con la API key
from dotenv import load_dotenv

# Carga GOOGLE_API_KEY desde el archivo .env (busca hacia arriba desde el cwd)
load_dotenv()

# ---------- Configuración ----------
# Lista de modelos entre los que el usuario podrá elegir en el desplegable
MODELOS = [
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash",
    "gemini-3.8-flash",
]
# Instrucción inicial por defecto: define la personalidad del chatbot
SYSTEM_POR_DEFECTO = "Eres un asistente útil. Responde en el idioma del usuario. Tu nombre es Jarvis"

# Plantilla del prompt: se construye una sola vez y se reutiliza en cada pregunta
PROMPT = ChatPromptTemplate.from_messages([
    # Mensaje de sistema: su contenido llega desde la variable {system_prompt}
    ("system", "{system_prompt}"),
    # Aquí se insertan todos los mensajes anteriores de la conversación (la "memoria")
    MessagesPlaceholder("historial"),
    # La pregunta actual del usuario
    ("human", "{pregunta}"),
])


# ---------- Lógica ----------
# Función que construye la cadena; recibe el modelo elegido y la temperatura (: str y : float indican el tipo esperado)
def crear_cadena(modelo: str, temperatura: float):
    """Cadena LCEL: prompt | modelo | parser."""
    # Creamos el modelo con los ajustes elegidos por el usuario
    chat_model = ChatGoogleGenerativeAI(
        model=modelo, temperature=temperatura, max_retries=3  # reintenta ante 503/429
        # max_retries=3: si Google falla por saturación (error 503) o límite de uso (429), lo intenta hasta 3 veces
    )
    # Encadenamos: plantilla -> modelo -> conversión a texto. LCEL = LangChain Expression Language
    return PROMPT | chat_model | StrOutputParser()


# ---------- Interfaz ----------
def inicializar_estado():
    # Historial solo Human/AI; el system va en el prompt
    # Streamlit vuelve a ejecutar TODO el script en cada interacción, así que usamos session_state para que los datos sobrevivan
    if "messages" not in st.session_state:
        # Primera vez: creamos la lista de mensajes vacía
        st.session_state.messages = []


def render_sidebar():
    """Dibuja el sidebar y devuelve (modelo, temperatura, system_prompt)."""
    # Todo lo que va dentro del "with" se pinta en la barra lateral
    with st.sidebar:
        # Título de la barra lateral
        st.header("⚙️ Configuración")
        # Desplegable para elegir modelo; devuelve la opción seleccionada
        modelo = st.selectbox("Modelo", MODELOS)
        # Deslizador: mínimo 0.0, máximo 2.0, valor inicial 0.5, paso 0.1
        temperatura = st.slider(
            "Temperatura", 0.0, 2.0, 0.5, 0.1,
            # Texto de ayuda que aparece al pasar el ratón por el icono (?)
            help="Más baja = respuestas más precisas; más alta = más creativas. "
                 "Algunos modelos (p. ej. los 3.x) pueden ignorarla.",
        )
        # Caja de texto grande para editar las instrucciones del sistema (valor inicial: SYSTEM_POR_DEFECTO)
        system_prompt = st.text_area("Instrucciones del sistema", SYSTEM_POR_DEFECTO)

        # Línea separadora visual
        st.divider()
        # Botón: devuelve True solo en el momento en que se pulsa
        if st.button("🗑️ Nueva conversación", use_container_width=True):
            # Borramos el historial
            st.session_state.messages = []
            # Relanzamos la app para que se vea la pantalla limpia
            st.rerun()
    # Devolvemos los tres valores elegidos para usarlos fuera de la función
    return modelo, temperatura, system_prompt


def render_historial():
    # Recorremos todos los mensajes guardados para volver a pintarlos (Streamlit redibuja todo cada vez)
    for message in st.session_state.messages:
        # Si el mensaje es del modelo, rol "assistant"; si no, "user"
        role = "assistant" if isinstance(message, AIMessage) else "user"
        # Crea una "burbuja" de chat con el rol correspondiente
        with st.chat_message(role):
            # Escribe el contenido en formato markdown
            st.markdown(message.content)


def responder(chain, system_prompt: str, pregunta: str):
    """Muestra la pregunta, hace streaming de la respuesta y actualiza el historial."""
    # Pintamos la burbuja del usuario con su pregunta
    with st.chat_message("user"):
        st.markdown(pregunta)

    # try/except: si algo falla dentro del try, se ejecuta el except en lugar de romper la app
    try:
        # Burbuja del asistente
        with st.chat_message("assistant"):
            # chain.stream devuelve la respuesta por trozos; write_stream los va mostrando en directo (efecto "escribiendo")
            # y al terminar devuelve el texto completo
            respuesta = st.write_stream(chain.stream({
                # Estos tres valores rellenan los huecos de la plantilla PROMPT
                "system_prompt": system_prompt,
                "historial": st.session_state.messages,
                "pregunta": pregunta,
            }))
    # Capturamos cualquier error (e contiene el detalle)
    except Exception as e:
        # Mostramos un mensaje de error rojo, con los primeros 300 caracteres del detalle técnico
        st.error(
            "No se pudo obtener la respuesta del modelo (puede ser saturación "
            "temporal de Google). Inténtalo de nuevo o elige otro modelo.\n\n"
            f"Detalle: {str(e)[:300]}"
        )
        # Detenemos la ejecución para no guardar nada en el historial
        st.stop()

    # Guardar en el historial solo cuando la respuesta se ha completado
    # Guardamos la pregunta como mensaje humano
    st.session_state.messages.append(HumanMessage(content=pregunta))
    # Y la respuesta como mensaje de la IA
    st.session_state.messages.append(AIMessage(content=respuesta))


def main():
    # Configuración de la pestaña del navegador: título, icono y diseño centrado (debe ir lo primero)
    st.set_page_config(page_title="Jarvis", page_icon="🤖", layout="centered")
    # Preparamos la memoria de la conversación
    inicializar_estado()
    # Dibujamos la barra lateral y recogemos los ajustes del usuario
    modelo, temperatura, system_prompt = render_sidebar()
    # Creamos la cadena con esos ajustes
    chain = crear_cadena(modelo, temperatura)

    # Título principal de la página
    st.title("Chatbot con LangChain y Google Generative AI")
    # Texto de bienvenida
    st.markdown("Bienvenido al chatbot que utiliza LangChain y Google Generative AI.")

    # Pintamos los mensajes anteriores
    render_historial()

    # Caja de entrada de chat al pie de la página; devuelve el texto al pulsar Enter (o None si no hay nada)
    pregunta = st.chat_input("Escribe tu pregunta aquí...")
    # Si el usuario escribió algo, generamos la respuesta
    if pregunta:
        responder(chain, system_prompt, pregunta)


# Arrancamos la aplicación (se ejecuta con: streamlit run chatbot.py)
main()
