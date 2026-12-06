
from notifications import enviar_mensaje


# Mensaje de prueba
mensaje = (
    "¡Hola! Soy JobRadar.\n\n"
    "La conexión con Telegram funciona correctamente."
)


try:
    enviar_mensaje(mensaje)
    print("Mensaje enviado correctamente.")

except (ValueError, RuntimeError) as error:
    print("No se pudo enviar el mensaje:")
    print(error)
