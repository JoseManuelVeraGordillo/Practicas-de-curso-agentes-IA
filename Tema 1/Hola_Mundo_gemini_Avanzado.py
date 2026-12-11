from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

chat =ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
#plantilla = PromptTemplate(input_variables=["nombre"], template="Saluda al usuario con su nombre. \nNombre del usuario: {nombre}\nAsistente:")
plantilla=PromptTemplate(
    input_variables=["nombre"],
    template="Saluda al usuario con su nombre. \nNombre del usuario: {nombre}\nAsistente:"  
)   
#para usar la cadena con la plantilla y el modelo
chain = plantilla | chat

resultado = chain.invoke({"nombre": "Jefe Maestro"})
print(resultado.text)
#(Opcional) Render manual primera version
#rendered = plantilla.format(nombre="Jefe Maestro")
#print(rendered)

#(Opcional) Invocar el modelo con la plantilla renderizada
#respuesta = llm.invoke(rendered)
#print("Respuesta: " + respuesta.text)

#Cadena (sustituye a LLMChain): plantilla | modelo
#chain = plantilla | llm
#respuesta = chain.invoke({"nombre": "Jefe Maestro"})
#print("Respuesta cadena: " + respuesta.text)