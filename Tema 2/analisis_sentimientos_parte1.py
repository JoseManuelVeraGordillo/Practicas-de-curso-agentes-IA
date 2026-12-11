import json

from langchain_core.runnables import RunnableLambda, RunnableParallel
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Configuración del modelo
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# Preprocesamiento: limpia espacios y limita a 500 caracteres
def preprocesar_texto(texto):
    """Limpia espacios y limita la longitud"""
    return texto.strip()[:500]

preprocesar = RunnableLambda(preprocesar_texto)

# Generador de resumen
def generar_resumen(texto):
    """Genera un resumen conciso del texto"""
    prompt = f"Resume en una oración: {texto}"
    response = llm.invoke(prompt)
    return response.text

summary_branch = RunnableLambda(generar_resumen)

# Análisis de sentimientos con formato JSON
def analizar_sentimientos(texto):
    """Analiza el sentimiento del texto y devuelve el resultado estructurado"""
    prompt = f"""Analiza el sentimiento del siguiente texto.
Responde ÚNICAMENTE en formato JSON válido:
{{"sentimiento": "positivo|negativo|neutro", "razon": "justificación breve"}}

Texto: {texto}"""

    response = llm.invoke(prompt)
    contenido = response.text.strip()
    # El modelo a veces envuelve el JSON en ```json ... ```
    if contenido.startswith("```"):
        contenido = contenido.strip("`").removeprefix("json").strip()
    try:
        return json.loads(contenido)
    except json.JSONDecodeError:
        return {"sentimiento": "neutro", "razon": "Error en análisis"}

sentimientos_branch = RunnableLambda(analizar_sentimientos)

# Combinación de resultados
def combinar_resultados(data):
    """Combina el resumen y el análisis de sentimientos en un solo diccionario"""
    return {
        "resumen": data["resumen"],
        "sentimiento": data["sentimiento_data"]["sentimiento"],
        "razon": data["sentimiento_data"]["razon"],
    }

merger = RunnableLambda(combinar_resultados)

parallel_analisis = RunnableParallel({
    "resumen": summary_branch,
    "sentimiento_data": sentimientos_branch,
})

# Cadena completa
chain = preprocesar | parallel_analisis | merger

review_batch = [
    "Me encanta este producto, es realmente útil y de buena calidad.",
    "No me gustó, llegó tarde y en mal estado.",
    "Es aceptable, cumple con lo que promete pero nada más."
]

resultado_batch = chain.batch(review_batch)

print(resultado_batch)