
from sources import obtener_ofertas
from filters import filtrar_ofertas
from notifications import notificar_oferta


print("Iniciando JobRadar...")

try:
    
    ofertas = obtener_ofertas()

    print("Ofertas obtenidas:", len(ofertas))

    
    ofertas_filtradas = filtrar_ofertas(ofertas)

    print("Ofertas seleccionadas:", len(ofertas_filtradas))

    if ofertas_filtradas:

        oferta = ofertas_filtradas[0]

        print("Enviando oferta:", oferta["titulo"])

        notificar_oferta(oferta)

        print("Notificacion enviada correctamente.")

    else:
        print("No se han encontrado ofertas interesantes.")

except Exception as error:
    print("Se ha producido un error:", error)
