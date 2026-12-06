
import os
import requests
from dotenv import load_dotenv

load_dotenv()


BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def enviar_mensaje(mensaje):

    #configuracion de credenciales
    if not BOT_TOKEN:
        raise ValueError(
            "Falta configurar TELEGRAM_BOT_TOKEN en el archivo .env"
        )

    if not CHAT_ID:
        raise ValueError(
            "Falta configurar TELEGRAM_CHAT_ID en el archivo .env"
        )

    #api de telegram
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    
    datos = {
        "chat_id": CHAT_ID,
        "text": mensaje
    }

    try:
        
        respuesta = requests.post(
            url,
            data=datos,
            timeout=20
        )

        resultado = respuesta.json()

    except requests.exceptions.RequestException:
        raise RuntimeError(
            "No se pudo conectar con Telegram."
        ) from None

    except ValueError:
        raise RuntimeError(
            "Telegram devolvió una respuesta no válida."
        ) from None

    # comprobacion de recepcion
    if not resultado.get("ok"):
        raise RuntimeError(
            "Telegram no pudo enviar el mensaje: "
            + resultado.get("description", "Error desconocido")
        )

    return True


def notificar_oferta(oferta):

    mensaje = (
        "NUEVA OFERTA EN JOBRADAR\n\n"
        f"{oferta['titulo']}\n\n"
        f"{oferta['fecha']}\n\n"
        f"{oferta['enlace']}"
    )

    return enviar_mensaje(mensaje)
