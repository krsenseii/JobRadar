
from sources import obtener_ofertas
from filters import filtrar_ofertas
from notifications import notificar_oferta


ARCHIVO_OFERTAS = "ofertas.txt"


def cargar_ofertas_enviadas():
    try:
        with open(ARCHIVO_OFERTAS, "r", encoding="utf-8") as archivo:
            return set(archivo.read().splitlines())

    except FileNotFoundError:
        return set()


def guardar_oferta_enviada(identificador):
    with open(ARCHIVO_OFERTAS, "a", encoding="utf-8") as archivo:
        archivo.write(identificador + "\n")


def main():

    print("       JOBRADAR INICIADO")
    print("================================\n")

    try:
        ofertas_enviadas = cargar_ofertas_enviadas()
        print("Consultando ofertas de empleo...")
        ofertas = obtener_ofertas()
        print("Ofertas obtenidas:", len(ofertas))
        print("\nFiltrando ofertas...")
        ofertas_filtradas = filtrar_ofertas(ofertas)
        print("Ofertas seleccionadas:", len(ofertas_filtradas))
        nuevas_ofertas = []

        for oferta in ofertas_filtradas:

            identificador = oferta["id"]

            if identificador not in ofertas_enviadas:
                nuevas_ofertas.append(oferta)

        print("Ofertas nuevas:", len(nuevas_ofertas))

            #las ofertas nuevas se mandan al telegram
        for oferta in nuevas_ofertas:

            print("Enviando:", oferta["titulo"])
            notificar_oferta(oferta)
            guardar_oferta_enviada(oferta["id"])

        print("\nProceso finalizado correctamente.")

    except Exception as error:
        print("\nSe ha producido un error:")
        print(error)


if __name__ == "__main__":
    main()
