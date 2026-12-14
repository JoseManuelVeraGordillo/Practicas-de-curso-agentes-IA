# RunnableLambda convierte una función en un paso encadenable de LangChain
from langchain_core.runnables import RunnableLambda

# Primer paso: una función lambda (función corta sin nombre) que recibe x y devuelve "Número x"
paso1= RunnableLambda(lambda x: f"Número {x}")

# Segundo paso: función normal con nombre
def duplicar_texto(texto):
    # [texto] * 2 crea una lista con el texto repetido dos veces
    return [texto] * 2

# La convertimos también en Runnable
paso2 = RunnableLambda(duplicar_texto)

# Con | encadenamos: la salida de paso1 es la entrada de paso2
cadena = paso1 | paso2
# Ejecutamos con "43": paso1 -> "Número 43"; paso2 -> ["Número 43", "Número 43"]
resultado = cadena.invoke("43")
# Muestra: ['Número 43', 'Número 43']
print(resultado)
