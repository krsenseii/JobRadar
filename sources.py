
import requests
import feedparser
import re
from bs4 import BeautifulSoup


RSS_URL = "https://www.tecnoempleo.com/alertas-empleo-rss.php?pr=263"


def extraer_campo(texto, etiqueta, siguientes):

    if siguientes:
        etiquetas = "|".join(re.escape(e) for e in siguientes)
        final = rf"(?=\s*(?:{etiquetas}):|$)"
    else:
        final = r"$"

    patron = rf"(?:^|\s){re.escape(etiqueta)}:\s*(.*?){final}"

    coincidencia = re.search(
        patron,
        texto,
        flags=re.IGNORECASE | re.DOTALL
    )

    if coincidencia:
        return coincidencia.group(1).strip()

    return ""


def obtener_ofertas():

    headers = {
        "User-Agent": "JobRadar/1.0 (Python RSS Reader)",
        "Accept": "application/rss+xml, application/xml, text/xml"
    }

    # Petición HTTP
    respuesta = requests.get(
        RSS_URL,
        headers=headers,
        timeout=20
    )

    respuesta.raise_for_status()

    # Interpretamos el contenido RSS
    feed = feedparser.parse(respuesta.content)

    ofertas = []

    for entrada in feed.entries:

        # Convertimos el resumen HTML a texto legible
        resumen_html = entrada.get("summary", "")

        sopa = BeautifulSoup(resumen_html, "html.parser")
        texto_resumen = sopa.get_text(" ", strip=True)

        # Extraemos los campos del resumen
        empresa = extraer_campo(
            texto_resumen,
            "Empresa",
            ["Provincia", "Población", "Descripción"]
        )

        provincia = extraer_campo(
            texto_resumen,
            "Provincia",
            ["Población", "Descripción"]
        )

        poblacion = extraer_campo(
            texto_resumen,
            "Población",
            ["Descripción"]
        )

        descripcion = extraer_campo(
            texto_resumen,
            "Descripción",
            []
        )

        # Conservamos el resumen original si cambia su formato
        if not descripcion:
            descripcion = texto_resumen

        # Construimos una ubicación sin repetir valores
        partes_ubicacion = list(dict.fromkeys(
            valor for valor in [provincia, poblacion] if valor
        ))

        ubicacion = " - ".join(partes_ubicacion)

        oferta = {
            "id": entrada.get("id") or entrada.get("link"),
            "titulo": entrada.get("title", "Sin título"),
            "fecha": entrada.get("published", "Sin fecha"),
            "enlace": entrada.get("link", ""),
            "empresa": empresa,
            "provincia": provincia,
            "poblacion": poblacion,
            "ubicacion": ubicacion,
            "descripcion": descripcion
        }

        ofertas.append(oferta)

    return ofertas
