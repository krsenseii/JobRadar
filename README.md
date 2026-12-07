# JobRadar

JobRadar es un programa desarrollado en Python que consulta ofertas de empleo de Tecnoempleo y selecciona aquellas relacionadas con informática y tecnología que están dirigidas a perfiles junior.

Cuando encuentra ofertas que cumplen los criterios, envía una notificación a través de un bot de Telegram. También guarda los identificadores de las ofertas enviadas para no volver a notificarlas en las siguientes ejecuciones.

## Funcionamiento

El programa sigue estos pasos:

1. Consulta el canal RSS de Tecnoempleo correspondiente a Madrid.
2. Obtiene las ofertas y extrae su título, fecha, enlace y descripción.
3. Comprueba si están relacionadas con tecnología y si incluyen referencias a puestos junior.
4. Consulta el archivo `ofertas.txt` para comprobar si ya se habían enviado.
5. Envía las ofertas nuevas a través de Telegram y guarda sus identificadores.

El programa puede ejecutarse manualmente o dejarse funcionando para que realice consultas periódicas.

## Archivos

| Archivo | Función |
|---|---|
| `sources.py` | Obtiene las ofertas del RSS y extrae sus datos. |
| `filters.py` | Filtra las ofertas según las palabras clave establecidas. |
| `notifications.py` | Envía las ofertas a Telegram. |
| `main.py` | Ejecuta el proceso completo. |
| `scheduler.py` | Programa las ejecuciones periódicas. |
| `ofertas.txt` | Guarda los identificadores de las ofertas enviadas. |

## Instalación

Se necesita Python y un entorno virtual. Desde la carpeta del proyecto:

```bash
python -m venv .venv
```

Activar el entorno virtual en Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Configuración de Telegram

Para recibir notificaciones es necesario crear un bot mediante [BotFather](https://t.me/BotFather).

Después, hay que crear un archivo `.env` en la carpeta principal del proyecto con las siguientes variables:

```env
TELEGRAM_BOT_TOKEN=token_del_bot
TELEGRAM_CHAT_ID=id_del_chat
```

El token se obtiene al crear el bot. El identificador del chat se puede consultar ejecutando:

```bash
python get_chat_id.py
```

## Ejecución

Para realizar una consulta manual:

```bash
python main.py
```

Para iniciar las consultas automáticas:

```bash
python scheduler.py
```

El intervalo entre consultas se puede modificar en la variable `INTERVALO_MINUTOS` de `scheduler.py`.
