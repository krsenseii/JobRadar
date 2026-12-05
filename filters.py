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


def normalizar(texto):
    
    texto = texto.lower()

    texto = unicodedata.normalize("NFD", texto)

    texto = "".join(
        caracter
        for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )

    return texto


def es_tecnologica(oferta):

    texto = normalizar(
        oferta["titulo"] + " " + oferta["descripcion"]
    )

    for palabra in PALABRAS_TECNOLOGIA:
        if palabra in texto:
            return True

    return False



def es_junior(oferta):

    titulo = normalizar(oferta["titulo"])

    palabras_excluidas = [
        "senior",
        "lead",
        "director",
        "manager",
        "responsable",
        "jefe"
    ]

    palabras_junior = [
        "junior",
        "jr",
        "trainee",
        "practicas",
        "beca",
        "becario",
        "becaria",
        "graduate",
        "entry level"
    ]

    # descartamos puestos senior o con experiencia
    for palabra in palabras_excluidas:
        if palabra in titulo:
            return False

    for palabra in palabras_junior:
        if palabra in titulo:
            return True

    return False


#devolvemos solo las ofertas tecnologicas para juniors
def filtrar_ofertas(ofertas):

    ofertas_filtradas = []

    for oferta in ofertas:

        if es_tecnologica(oferta) and es_junior(oferta):
            ofertas_filtradas.append(oferta)

    return ofertas_filtradas
