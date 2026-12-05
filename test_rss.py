import requests
import feedparser

#direccion del portal para madrid
RSS_URL = "https://www.tecnoempleo.com/alertas-empleo-rss.php?pr=263"


def obtener_ofertas():
    try:
       
        headers = {
            "User-Agent": "JobRadar/1.0 (Python RSS Reader)",
            "Accept": "application/rss+xml, application/xml, text/xml"
        }

        # peticion a servidor
        respuesta = requests.get(
            RSS_URL,
            headers=headers,
            timeout=20
        )

        
        respuesta.raise_for_status()

        print("Conexión HTTP correcta:", respuesta.status_code)

        
        feed = feedparser.parse(respuesta.content)

        if feed.bozo:
            print("Aviso al interpretar el RSS:", feed.bozo_exception)

        print("Fuente:", feed.feed.get("title", "Sin título"))
        print("Ofertas encontradas:", len(feed.entries))

        # de momento busca 10 para probar que funciona la busqueda
        for oferta in feed.entries[:10]:
            print("\n-----------------------------")
            print("Título:", oferta.get("title", "Sin título"))
            print("Fecha:", oferta.get("published", "Sin fecha"))
            print("Enlace:", oferta.get("link", "Sin enlace"))

    except requests.exceptions.RequestException as error:
        print("Error de conexión:", error)


if __name__ == "__main__":
    obtener_ofertas()
