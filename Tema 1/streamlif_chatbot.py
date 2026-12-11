from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
from dotenv import load_dotenv

# Carga GOOGLE_API_KEY desde el archivo .env (busca hacia arriba desde el cwd)
load_dotenv()

# ---------- Configuración ----------
MODELOS = [
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash",
    "gemini-3.8-flash",
]
SYSTEM_POR_DEFECTO = "Eres un asistente útil. Responde en el idioma del usuario. Tu nombre es Jarvis"

PROMPT = ChatPromptTemplate.from_messages([
    ("system", "{system_prompt}"),
    MessagesPlaceholder("historial"),
    ("human", "{pregunta}"),
])


# ---------- Lógica ----------
def crear_cadena(modelo: str, temperatura: float):
    """Cadena LCEL: prompt | modelo | parser."""
    chat_model = ChatGoogleGenerativeAI(
        model=modelo, temperature=temperatura, max_retries=3  # reintenta ante 503/429
    )
    return PROMPT | chat_model | StrOutputParser()


# ---------- Interfaz ----------
def inicializar_estado():
    # Historial solo Human/AI; el system va en el prompt
    if "messages" not in st.session_state:
        st.session_state.messages = []


def render_sidebar():
    """Dibuja el sidebar y devuelve (modelo, temperatura, system_prompt)."""
    with st.sidebar:
        st.header("⚙️ Configuración")
        modelo = st.selectbox("Modelo", MODELOS)
        temperatura = st.slider(
            "Temperatura", 0.0, 2.0, 0.5, 0.1,
            help="Más baja = respuestas más precisas; más alta = más creativas. "
                 "Algunos modelos (p. ej. los 3.x) pueden ignorarla.",
        )
        system_prompt = st.text_area("Instrucciones del sistema", SYSTEM_POR_DEFECTO)

        st.divider()
        if st.button("🗑️ Nueva conversación", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
    return modelo, temperatura, system_prompt


def render_historial():
    for message in st.session_state.messages:
        role = "assistant" if isinstance(message, AIMessage) else "user"
        with st.chat_message(role):
            st.markdown(message.content)


def responder(chain, system_prompt: str, pregunta: str):
    """Muestra la pregunta, hace streaming de la respuesta y actualiza el historial."""
    with st.chat_message("user"):
        st.markdown(pregunta)

    try:
        with st.chat_message("assistant"):
            respuesta = st.write_stream(chain.stream({
                "system_prompt": system_prompt,
                "historial": st.session_state.messages,
                "pregunta": pregunta,
            }))
    except Exception as e:
        st.error(
            "No se pudo obtener la respuesta del modelo (puede ser saturación "
            "temporal de Google). Inténtalo de nuevo o elige otro modelo.\n\n"
            f"Detalle: {str(e)[:300]}"
        )
        st.stop()

    # Guardar en el historial solo cuando la respuesta se ha completado
    st.session_state.messages.append(HumanMessage(content=pregunta))
    st.session_state.messages.append(AIMessage(content=respuesta))


def main():
    st.set_page_config(page_title="Jarvis", page_icon="🤖", layout="centered")
    inicializar_estado()
    modelo, temperatura, system_prompt = render_sidebar()
    chain = crear_cadena(modelo, temperatura)

    st.title("Chatbot con LangChain y Google Generative AI")
    st.markdown("Bienvenido al chatbot que utiliza LangChain y Google Generative AI.")

    render_historial()

    pregunta = st.chat_input("Escribe tu pregunta aquí...")
    if pregunta:
        responder(chain, system_prompt, pregunta)


main()
