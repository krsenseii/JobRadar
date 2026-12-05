
from sources import obtener_ofertas


ofertas = obtener_ofertas()

print("Ofertas obtenidas:", len(ofertas))

for oferta in ofertas[:5]:

    print("\n-----------------------------")
    print("Título:", oferta["titulo"])
    print("ID:", oferta["id"])
    print("Fecha:", oferta["fecha"])
    print("Enlace:", oferta["enlace"])
    print("Descripción:", oferta["descripcion"][:300])
