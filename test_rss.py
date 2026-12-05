
import requests
import feedparser

RSS_URL = "https://www.tecnoempleo.com/alertas-empleo-rss.php?pr=263"


def obtener_ofertas():
    try:
        headers = {
            "User-Agent": "JobRadar/1.0 (Python RSS Reader)",
            "Accept": "application/rss+xml, application/xml, text/xml"
        }

        respuesta = requests.get(
            RSS_URL,
            headers=headers,
            timeout=20
        )

        respuesta.raise_for_status()

        feed = feedparser.parse(respuesta.content)

        print("Fuente:", feed.feed.get("title", "Sin título"))
        print("Total de ofertas:", len(feed.entries))

        # analizamos las primeras tres ofertas
        for oferta in feed.entries[:3]:

            print("\n================================")
            print("INFORMACIÓN DE LA OFERTA")

            
            print("Campos disponibles:", list(oferta.keys()))

            print("Título:", oferta.get("title", "Sin título"))
            print("ID:", oferta.get("id", "No disponible"))
            print("Fecha:", oferta.get("published", "Sin fecha"))
            print("Enlace:", oferta.get("link", "Sin enlace"))

            descripcion = oferta.get(
                "summary",
                oferta.get("description", "Sin descripción")
            )

            print("Descripción:", descripcion[:800])

            # muestra categorias si existen
            categorias = oferta.get("tags", [])

            print("Categorías:", [
                categoria.get("term")
                for categoria in categorias
            ])

    except requests.exceptions.RequestException as error:
        print("Error de conexión:", error)


if __name__ == "__main__":
    obtener_ofertas()
