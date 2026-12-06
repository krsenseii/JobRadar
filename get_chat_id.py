
import os
import requests
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("TELEGRAM_BOT_TOKEN")

if not token:
    print("ERROR: No se ha encontrado el token en .env")
    raise SystemExit

url = f"https://api.telegram.org/bot{token}/getUpdates"

respuesta = requests.get(url, timeout=20)

print("Código HTTP:", respuesta.status_code)

datos = respuesta.json()

print("Respuesta correcta:", datos.get("ok"))
print("Descripción:", datos.get("description", "Sin errores"))

actualizaciones = datos.get("result", [])

print("Mensajes recibidos:", len(actualizaciones))

for actualizacion in actualizaciones:
    mensaje = actualizacion.get("message")

    if mensaje:
        chat = mensaje["chat"]

        print("----------------------------")
        print("Tipo:", chat.get("type"))
        print("CHAT ID:", chat["id"])
