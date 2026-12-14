# Importamos BaseModel de Pydantic: la clase base para definir modelos de datos con validación
from pydantic import BaseModel

# Definimos el modelo "Usuario" heredando de BaseModel
class Usuario(BaseModel):
    # Identificador del usuario: debe ser un entero
    id:int
    # Nombre del usuario: debe ser una cadena de texto
    nombre:str
    # Indica si el usuario está activo; si no se indica, vale True por defecto
    activo: bool= True

# Diccionario con los datos de ejemplo (no incluye "activo", se usará el valor por defecto)
data={"id": 123, "nombre": "Ana"}

# Creamos una instancia de Usuario desempaquetando el diccionario como argumentos con nombre (**)
# Pydantic valida los tipos automáticamente al crear el objeto
usuario = Usuario(**data)
# Mostramos el usuario serializado como cadena JSON
print(usuario.model_dump_json())
