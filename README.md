# JobRadar

JobRadar es un programa desarrollado en Python que consulta ofertas de empleo de Tecnoempleo y selecciona aquellas relacionadas con informática y tecnología que están dirigidas a perfiles junior en Madrid o que permiten trabajar en remoto.

Cuando encuentra ofertas que cumplen los criterios, envía una notificación a través de un bot de Telegram. También guarda los identificadores de las ofertas enviadas para no volver a notificarlas en las siguientes ejecuciones.

## Funcionamiento

El programa sigue estos pasos:

1. Consulta el canal RSS de Tecnoempleo correspondiente a Madrid.
2. Obtiene las ofertas y extrae su título, fecha, enlace, empresa, provincia, población y descripción.
3. Comprueba si están relacionadas con tecnología mediante una lista de palabras clave.
4. Comprueba si el título identifica el puesto como junior y descarta los puestos que indican un nivel superior.
5. Consulta el campo de experiencia de la oferta y descarta aquellas que exigen tres o más años de experiencia.
6. Comprueba si la oferta está ubicada en Madrid o permite trabajar completamente en remoto.
7. Consulta el archivo `ofertas.txt` para comprobar si la oferta ya se había enviado.
8. Envía las ofertas nuevas a través de Telegram y guarda sus identificadores.
9. Muestra un resumen con las ofertas obtenidas, seleccionadas, descartadas, ya notificadas y enviadas, además de los posibles fallos de envío.

El programa puede ejecutarse manualmente o dejarse funcionando para que realice consultas periódicas.

## Archivos

| Archivo | Función |
|---|---|
| `sources.py` | Obtiene las ofertas del RSS y extrae sus datos. |
| `filters.py` | Filtra las ofertas según las palabras clave de tecnología, nivel junior, experiencia y ubicación. |
| `notifications.py` | Envía las ofertas a Telegram. |
| `main.py` | Ejecuta el proceso completo y muestra el resumen de cada ejecución. |
| `scheduler.py` | Programa las ejecuciones periódicas. |
| `get_chat_id.py` | Permite consultar el identificador del chat de Telegram. |
| `ofertas.txt` | Guarda los identificadores de las ofertas enviadas. |
| `requirements.txt` | Contiene las dependencias necesarias para ejecutar el proyecto. |
| `.env.example` | Plantilla para configurar las credenciales de Telegram. |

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

Después, hay que crear el archivo `.env` en la carpeta principal del proyecto a partir de `.env.example`:

```powershell
Copy-Item .env.example .env
```

El archivo `.env` debe contener las siguientes variables:

```env
TELEGRAM_BOT_TOKEN=token_del_bot
TELEGRAM_CHAT_ID=id_del_chat
```

El token se obtiene al crear el bot. El identificador del chat se puede consultar ejecutando:

```bash
python get_chat_id.py
```

Para comprobar que la configuración funciona, se puede ejecutar:

```bash
python test_telegram.py
```

El archivo `.env` contiene credenciales privadas y no debe compartirse ni subirse al repositorio. Para configurar el proyecto se utiliza `.env.example`, que no contiene los valores reales.

## Ejecución

Para realizar una consulta manual:

```bash
python main.py
```

Para iniciar las consultas automáticas:

```bash
python scheduler.py
```

El intervalo entre consultas se puede modificar en la variable `INTERVALO_MINUTOS` de `scheduler.py`. Mientras el programa esté funcionando, la ventana de terminal debe permanecer abierta.

## Filtrado de ofertas

JobRadar aplica varios criterios para seleccionar las ofertas:

- **Tecnología:** busca palabras relacionadas con informática, programación, sistemas, redes, ciberseguridad y otras áreas tecnológicas.
- **Nivel junior:** el título debe incluir algún indicador de puesto junior, como «junior», «jr», «trainee» o «beca». También se descartan títulos que indican puestos de nivel superior, como «senior», «lead» o «manager».
- **Experiencia:** se utiliza el campo de experiencia incluido en la descripción de Tecnoempleo. Se aceptan ofertas que exigen hasta dos años de experiencia y se descartan las que indican tres o más años.
- **Ubicación:** se aceptan ofertas completamente remotas y ofertas cuya ubicación corresponde a Madrid o a las localidades incluidas en el filtro.

Los criterios y las palabras clave se pueden modificar en `filters.py`.

## Ofertas ya enviadas

JobRadar guarda los identificadores de las ofertas notificadas en `ofertas.txt`. Antes de enviar una oferta, comprueba si su identificador ya aparece en ese archivo. Así evita enviar la misma oferta en ejecuciones posteriores.

## Pruebas

El proyecto incluye varios archivos para comprobar sus partes principales:

| Archivo | Comprobación |
|---|---|
| `test_rss.py` | Comprueba la consulta al canal RSS. |
| `test_sources.py` | Comprueba la obtención y extracción de los datos de las ofertas. |
| `test_filters.py` | Comprueba el filtrado de las ofertas. |
| `test_telegram.py` | Comprueba el envío de mensajes a Telegram. |
| `test_jobradar.py` | Comprueba el funcionamiento conjunto de JobRadar. |

Por ejemplo, para probar el filtrado:

```bash
python test_filters.py
```

## Limitaciones

El filtrado se basa en palabras clave y en los datos proporcionados por el RSS. Por ello, puede dejar fuera ofertas junior cuyo título no incluya los términos previstos o seleccionar alguna oferta que no encaje completamente con los criterios.

La ubicación se determina a partir de los campos del RSS y de las referencias geográficas encontradas en la descripción. Si una descripción menciona Madrid sin que sea la ubicación real del puesto, puede producirse una selección incorrecta. También puede haber ofertas válidas cuya ubicación no esté suficientemente indicada.

La comprobación de experiencia depende del formato del campo proporcionado por Tecnoempleo. Cuando no se encuentra un valor reconocible, la oferta no se descarta únicamente por ese motivo.

El historial de ofertas enviadas se guarda en un archivo de texto, por lo que no se utiliza una base de datos.
