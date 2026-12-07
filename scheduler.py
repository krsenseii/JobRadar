
from apscheduler.schedulers.blocking import BlockingScheduler
from main import main



INTERVALO_MINUTOS = 1


def iniciar_scheduler():

    print("     JOBRADAR AUTOMATIZADO")
    scheduler = BlockingScheduler()

    #usamos un blocking porque no tenemos ninguna otra tarea que ejecutar
    scheduler.add_job(
        main,
        trigger="interval",
        minutes=INTERVALO_MINUTOS
    )
    main()

    print(
        f"\nJobRadar se ejecutará cada "
        f"{INTERVALO_MINUTOS} minuto(s)."
    )

    try:
        scheduler.start()

    except (KeyboardInterrupt, SystemExit):
        print("\nJobRadar se ha detenido.")


if __name__ == "__main__":
    iniciar_scheduler()
