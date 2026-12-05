
from sources import obtener_ofertas
from filters import filtrar_ofertas


# Obtenemos las ofertas de Tecnoempleo
ofertas = obtener_ofertas()

print("Ofertas originales:", len(ofertas))


# Aplicamos los filtros
ofertas_filtradas = filtrar_ofertas(ofertas)

print("Ofertas seleccionadas:", len(ofertas_filtradas))


# Mostramos los resultados
for oferta in ofertas_filtradas:

    print("\n================================")
    print("OFERTA ENCONTRADA")
    print("================================")

    print("Título:", oferta["titulo"])
    print("Ubicación:", oferta["descripcion"][:120])
    print("Fecha:", oferta["fecha"])
    print("Descripción:", oferta["descripcion"][:200])
    print("Enlace:", oferta["enlace"])
