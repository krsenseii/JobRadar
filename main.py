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


def mostrar_resumen(obtenidas, seleccionadas, descartadas,
                    ya_notificadas, nuevas, enviadas, fallidas):

    print("\n")
    print("========== RESUMEN JOBRADAR ==========")
    print()
    print(f"Ofertas obtenidas:        {obtenidas}")
    print(f"Ofertas seleccionadas:    {seleccionadas}")
    print(f"Ofertas descartadas:      {descartadas}")
    print(f"Ofertas ya notificadas:   {ya_notificadas}")
    print(f"Ofertas nuevas:           {nuevas}")
    print(f"Notificaciones enviadas:  {enviadas}")
    print(f"Notificaciones fallidas:  {fallidas}")
    print()
    print("======================================")

def main():

    print("       JOBRADAR INICIADO")
    print("================================\n")

    # Contadores de la ejecución
    total_obtenidas = 0
    total_seleccionadas = 0
    total_descartadas = 0
    total_ya_notificadas = 0
    total_nuevas = 0
    total_enviadas = 0
    total_fallidas = 0

    try:
        ofertas_enviadas = cargar_ofertas_enviadas()

        print("Consultando ofertas de empleo...")
        ofertas = obtener_ofertas()

        total_obtenidas = len(ofertas)
        print("Ofertas obtenidas:", total_obtenidas)

        print("\nFiltrando ofertas...")
        ofertas_filtradas = filtrar_ofertas(ofertas)

        total_seleccionadas = len(ofertas_filtradas)
        total_descartadas = total_obtenidas - total_seleccionadas

        print("Ofertas seleccionadas:", total_seleccionadas)

        nuevas_ofertas = []

        for oferta in ofertas_filtradas:

            identificador = oferta["id"]

            if identificador not in ofertas_enviadas:
                nuevas_ofertas.append(oferta)

                # Evitamos duplicados dentro de la misma ejecución.
                ofertas_enviadas.add(identificador)

            else:
                total_ya_notificadas += 1

        total_nuevas = len(nuevas_ofertas)

        print("Ofertas nuevas:", total_nuevas)

        # Enviamos las nuevas ofertas a Telegram.
        for oferta in nuevas_ofertas:

            print("\nEnviando:", oferta["titulo"])

            try:
                resultado = notificar_oferta(oferta)

                if resultado is False:
                    total_fallidas += 1
                    print("No se pudo enviar la notificación.")
                    continue

                guardar_oferta_enviada(oferta["id"])
                total_enviadas += 1

            except Exception as error:
                total_fallidas += 1
                print("Error al enviar la oferta:", error)

    except Exception as error:
        print("\nSe ha producido un error:")
        print(error)

    finally:
        mostrar_resumen(
            total_obtenidas,
            total_seleccionadas,
            total_descartadas,
            total_ya_notificadas,
            total_nuevas,
            total_enviadas,
            total_fallidas
        )


if __name__ == "__main__":
    main()
