from langchain_core.prompts import PromptTemplate

template = "Eres un experto en marketing. Sugiere un slogan para un producto {producto}"

prompt = PromptTemplate(
    template=template,
    input_variables=["producto"]
)   

prompt_lleno = prompt.format(producto="zapatos")

print(prompt_lleno)