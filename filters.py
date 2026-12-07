import re
import unicodedata

PALABRAS_TECNOLOGIA = [
    "python",
    "java",
    "javascript",
    "programador",
    "desarrollador",
    "developer",
    "software",
    "informatica",
    "sistemas",
    "telecomunicaciones",
    "redes",
    "ciberseguridad",
    "linux",
    "devops",
    "cloud",
    "aws",
    "azure",
    "sap",
    "murex",
    "mainframe",
    "sql",
    "base de datos",
    "electronica",
    "robotica"
]

PALABRAS_JUNIOR = [
    "junior",
    "jr",
    "trainee",
    "practicas",
    "beca",
    "becario",
    "becaria",
    "sin experiencia",
    "primer empleo",
    "graduate",
    "entry level",
    "recien titulado",
    "recien graduado"
]

PALABRAS_EXCLUIDAS = [
    "senior",
    "lead",
    "director",
    "manager",
    "responsable",
    "jefe"
]

UBICACIONES_MADRID = [
    "madrid",
    "las tablas",
    "tres cantos",
    "villaverde",
    "san sebastian de los reyes",
    "alcobendas",
    "getafe",
    "leganes",
    "pozuelo",
    "torrejon",
    "coslada",
    "rivas",
    "majadahonda",
    "alcorcon",
    "fuenlabrada",
    "mostoles",
    "las rozas",
    "boadilla"
]
MODALIDADES_REMOTAS = [
    "100% en remoto",
    "100% remoto",
    "remoto 100%",
    "teletrabajo al 100%",
    "teletrabajo 100%",
    "desde cualquier punto del territorio nacional",
    "remoto si resides en otra localizacion de espana"
]


def normalizar(texto):
    texto = str(texto or "").lower()
    texto = unicodedata.normalize("NFD", texto)

    texto = "".join(
        caracter
        for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )

    return texto


def contiene_palabra(texto, palabra):
    patron = r"\b" + re.escape(palabra) + r"\b"

    return re.search(patron, texto) is not None


def es_tecnologica(oferta):
    texto = normalizar(
        oferta.get("titulo", "") + " " +
        oferta.get("descripcion", "")
    )

    for palabra in PALABRAS_TECNOLOGIA:
        if palabra in texto:
            return True

    return False


def es_junior(oferta):

    titulo = normalizar(oferta.get("titulo", ""))

    # Descartamos puestos de nivel superior.
    for palabra in PALABRAS_EXCLUIDAS:
        if contiene_palabra(titulo, palabra):
            return False

    # Exigimos que el título indique claramente un perfil junior.
    for palabra in PALABRAS_JUNIOR:
        if contiene_palabra(titulo, palabra):
            return True

    return False

def es_ubicacion_aceptable(oferta):
    provincia = normalizar(oferta.get("provincia", ""))
    poblacion = normalizar(oferta.get("poblacion", ""))
    ubicacion = normalizar(oferta.get("ubicacion", ""))
    descripcion = normalizar(oferta.get("descripcion", ""))

    texto = " ".join([
        provincia,
        poblacion,
        ubicacion,
        descripcion
    ])

   
    if provincia in ["100% en remoto", "remoto"]:
        return True

    for modalidad in MODALIDADES_REMOTAS:
        if modalidad in texto:
            return True

    
    for lugar in UBICACIONES_MADRID:
        if lugar in texto:
            return True

    
    return False


def experiencia_aceptable(oferta):
    descripcion = normalizar(oferta.get("descripcion", ""))

    # Buscamos la última aparición del campo Experiencia.
    posicion = descripcion.rfind("experiencia:")

    # Si no encontramos el campo, no descartamos la oferta.
    if posicion == -1:
        return True

    valor = descripcion[posicion + len("experiencia:"):]

    # Nos quedamos únicamente con el valor del campo.
    valor = re.split(
        r"\s+(?:funciones|formacion minima|descubre mas):",
        valor,
        maxsplit=1
    )[0].strip()

    # Si el formato está vacío o no se reconoce, conservamos la oferta.
    if not valor:
        return True

    if "no requerida" in valor:
        return True

    # Menos de un año.
    if "menos de 1 ano" in valor:
        return True

    # Rangos como 3-5 años o 1-3 años.
    rango = re.search(r"\b(\d+)\s*-\s*(\d+)\s*anos?\b", valor)

    if rango:
        return int(rango.group(1)) < 3

    # Expresiones como Más de 5 años.
    mas_de = re.search(r"\bmas de\s+(\d+)\s*anos?\b", valor)

    if mas_de:
        return int(mas_de.group(1)) < 3

    # Valores como 1 año, 2 años o 3 años.
    exacta = re.search(r"\b(\d+)\s*anos?\b", valor)

    if exacta:
        return int(exacta.group(1)) < 3

    return True

def filtrar_ofertas(ofertas):
    ofertas_filtradas = []

    for oferta in ofertas:

        if (
            es_tecnologica(oferta)
            and es_junior(oferta)
            and es_ubicacion_aceptable(oferta)
            and experiencia_aceptable(oferta)
        ):
            ofertas_filtradas.append(oferta)

    return ofertas_filtradas