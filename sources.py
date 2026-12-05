
import requests
import feedparser
from bs4 import BeautifulSoup


RSS_URL = "https://www.tecnoempleo.com/alertas-empleo-rss.php?pr=263"


def obtener_ofertas():
    """
    Consulta el RSS de Tecnoempleo y devuelve
    una lista con las ofertas encontradas.
    """

    headers = {
        "User-Agent": "JobRadar/1.0 (Python RSS Reader)",
        "Accept": "application/rss+xml, application/xml, text/xml"
    }

    # peticion http
    respuesta = requests.get(
        RSS_URL,
        headers=headers,
        timeout=20
    )

    respuesta.raise_for_status()

    # interpretamos el contenido RSS
    feed = feedparser.parse(respuesta.content)

    ofertas = []

    for entrada in feed.entries:

        # descripcion html
        resumen_html = entrada.get("summary", "")

        # conversion del html a texto legible
        sopa = BeautifulSoup(resumen_html, "html.parser")
        descripcion = sopa.get_text(" ", strip=True)

        oferta = {
            "id": entrada.get("id") or entrada.get("link"),
            "titulo": entrada.get("title", "Sin título"),
            "fecha": entrada.get("published", "Sin fecha"),
            "enlace": entrada.get("link", ""),
            "descripcion": descripcion
        }

        ofertas.append(oferta)

    return ofertas
