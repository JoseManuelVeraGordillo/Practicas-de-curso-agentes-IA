# json: librería estándar de Python para convertir texto JSON en diccionarios
import json

# RunnableLambda: convierte una función normal en un "paso" encadenable de LangChain
# RunnableParallel: ejecuta varios pasos a la vez con la misma entrada
from langchain_core.runnables import RunnableLambda, RunnableParallel
# Para cargar la API key desde el .env
from dotenv import load_dotenv
# Conector con Gemini
from langchain_google_genai import ChatGoogleGenerativeAI

# Cargamos las variables del .env
load_dotenv()

# Configuración del modelo
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# Preprocesamiento: limpia espacios y limita a 500 caracteres
def preprocesar_texto(texto):
    """Limpia espacios y limita la longitud"""
    # strip() quita espacios y saltos de línea al principio y al final; [:500] se queda con los primeros 500 caracteres
    return texto.strip()[:500]

# Envolvemos la función como Runnable para poder usarla en una cadena con |
preprocesar = RunnableLambda(preprocesar_texto)

# Generador de resumen
def generar_resumen(texto):
    """Genera un resumen conciso del texto"""
    # f-string: mete el texto dentro del prompt
    prompt = f"Resume en una oración: {texto}"
    # Llamamos al modelo
    response = llm.invoke(prompt)
    # Devolvemos solo el texto de la respuesta
    return response.text

# Convertimos la función en un paso de la cadena (rama "resumen")
summary_branch = RunnableLambda(generar_resumen)

# Análisis de sentimientos con formato JSON
def analizar_sentimientos(texto):
    """Analiza el sentimiento del texto y devuelve el resultado estructurado"""
    # Prompt de varias líneas (triple comilla). Las llaves dobles {{ }} se escriben así para que Python
    # no las confunda con un hueco de f-string: en el texto final aparecen como { }
    prompt = f"""Analiza el sentimiento del siguiente texto.
Responde ÚNICAMENTE en formato JSON válido:
{{"sentimiento": "positivo|negativo|neutro", "razon": "justificación breve"}}

Texto: {texto}"""

    # Enviamos el prompt al modelo
    response = llm.invoke(prompt)
    # Cogemos el texto y quitamos espacios sobrantes
    contenido = response.text.strip()
    # El modelo a veces envuelve el JSON en ```json ... ```
    # Si empieza por ```, quitamos los acentos graves y la palabra "json" para quedarnos solo con el JSON puro
    if contenido.startswith("```"):
        contenido = contenido.strip("`").removeprefix("json").strip()
    # Intentamos convertir el texto en un diccionario de Python
    try:
        return json.loads(contenido)
    # Si el texto no era JSON válido, devolvemos un resultado por defecto para que el programa no se rompa
    except json.JSONDecodeError:
        return {"sentimiento": "neutro", "razon": "Error en análisis"}

# Paso de la cadena para el análisis de sentimientos
sentimientos_branch = RunnableLambda(analizar_sentimientos)

# Combinación de resultados
def combinar_resultados(data):
    """Combina el resumen y el análisis de sentimientos en un solo diccionario"""
    # data es el diccionario que produce RunnableParallel; lo reorganizamos en un formato más limpio y plano
    return {
        "resumen": data["resumen"],
        "sentimiento": data["sentimiento_data"]["sentimiento"],
        "razon": data["sentimiento_data"]["razon"],
    }

# Paso final de la cadena
merger = RunnableLambda(combinar_resultados)

# Ejecuta las dos ramas a la vez con el mismo texto de entrada; el resultado es un diccionario
# con una clave por rama: {"resumen": ..., "sentimiento_data": ...}
parallel_analisis = RunnableParallel({
    "resumen": summary_branch,
    "sentimiento_data": sentimientos_branch,
})

# Cadena completa
# Flujo: limpiar texto -> (resumen y sentimiento en paralelo) -> combinar en un solo diccionario
chain = preprocesar | parallel_analisis | merger

# Lista de reseñas de ejemplo (positiva, negativa y neutra)
review_batch = [
    "Me encanta este producto, es realmente útil y de buena calidad.",
    "No me gustó, llegó tarde y en mal estado.",
    "Es aceptable, cumple con lo que promete pero nada más."
]

# batch procesa varias entradas de una vez (en paralelo) y devuelve una lista con un resultado por reseña
resultado_batch = chain.batch(review_batch)

# Mostramos la lista de resultados
print(resultado_batch)
