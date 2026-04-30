# Google Maps Places API — Cloud Function en Python

Proyecto del laboratorio de programación que consulta la **API de Google Maps Places** desde una Cloud Function escrita en Python. La función recibe el nombre de un lugar y retorna sus datos geográficos (coordenadas, dirección, `place_id`).

## Estructura del proyecto

```
Google_API/
├── main.py                        # Cloud Function (entry point)
├── requirements.txt               # Dependencias para la Cloud Function
├── prototipo_maps_places.ipynb    # Prototipo en Jupyter Notebook
├── .env                           # API Key (NO se sube al repo)
├── .gitignore                     # Archivos excluidos del repositorio
└── README.md                      # Este archivo
```

## Requisitos previos

- Python 3.12
- Cuenta de Google Cloud Platform (GCP) con un proyecto creado
- API Key de Google Maps con **Places API** habilitada
- `gcloud` CLI instalado (solo para el deploy)

## Configuración inicial

### 1. Clonar el repositorio y crear el entorno virtual

```bash
cd Google_API_Algoritmos
python3 -m venv .venv
source .venv/bin/activate
pip install requests python-dotenv functions-framework
```

### 2. Configurar la API Key

Crear un archivo `.env` dentro de la carpeta `Google_API/` con tu key:

```
MAPS_KEY=TU_API_KEY_AQUI
```

> ⚠️ **IMPORTANTE:** Este archivo está en `.gitignore` y **nunca debe subirse al repositorio**. Cada integrante usa su propia key.

### 3. Configurar el proyecto en GCP

```bash
gcloud config set project TU_PROJECT_ID
gcloud services enable cloudfunctions.googleapis.com places-backend.googleapis.com
```

Luego en **GCP Console > APIs & Services > Credentials**:
- Crear una API Key
- Restringir la key a **Places API** únicamente
- (Recomendado) Restringir por IP

## Prototipo en Jupyter Notebook

El archivo `prototipo_maps_places.ipynb` contiene el prototipo funcional que valida la conexión con la API antes de desplegar la Cloud Function.

Para ejecutarlo:

```bash
source .venv/bin/activate
jupyter notebook Google_API/prototipo_maps_places.ipynb
```

Ejecutar las celdas en orden. Si todo está correcto, se obtiene una respuesta con `status: "OK"` y los datos del lugar buscado.

## Cloud Function

### Descripción

La función `maps_query` en `main.py` recibe un parámetro `place` via query string y consulta el endpoint **Find Place from Text** de Google Maps Places API.

**Ejemplo de petición:**
```
GET /?place=Torre+del+Reformador+Guatemala
```

**Ejemplo de respuesta:**
```json
{
  "candidates": [
    {
      "formatted_address": "y, 7A Avenida, Cdad. de Guatemala 01009",
      "geometry": {
        "location": {
          "lat": 14.6130084,
          "lng": -90.5165861
        }
      },
      "name": "Torre del Reformador",
      "place_id": "ChIJcyoRXi2iiYURjC2n6GwgCDo"
    }
  ],
  "status": "OK"
}
```

Si no se envía el parámetro `place`, retorna error 400:
```json
{"error": "parametro 'place' requerido"}
```

### Prueba local con el emulador

El emulador local permite probar la Cloud Function sin consumir cuota de GCP.

**1. Activar el entorno e ir a la carpeta del proyecto:**
```bash
cd ~/Desktop/Google_API_Algoritmos
source .venv/bin/activate
cd Google_API
```

**2. Exportar la API Key y levantar el emulador:**
```bash
export MAPS_KEY=$(grep MAPS_KEY .env | cut -d= -f2)
functions-framework --target=maps_query --port=8080
```

**3. Probar en otra terminal, Postman o navegador:**

Con curl:
```bash
curl "http://localhost:8080?place=Torre+del+Reformador+Guatemala"
```

Con Postman:
- Método: `GET`
- URL: `http://localhost:8080`
- Params: `place` = `Torre del Reformador Guatemala`

En el navegador:
```
http://localhost:8080?place=Torre+del+Reformador+Guatemala
```

**4. Para detener el emulador:** `Ctrl+C`

### Deploy a Google Cloud Functions

Desde la carpeta `Google_API/`:

```bash
gcloud functions deploy maps-query \
  --gen2 --runtime=python312 --region=us-central1 \
  --source=. --entry-point=maps_query \
  --trigger-http --allow-unauthenticated \
  --set-env-vars MAPS_KEY=TU_API_KEY_AQUI
```

Una vez desplegada, GCP proporciona una URL pública para invocar la función:

```bash
curl "https://us-central1-TU_PROJECT.cloudfunctions.net/maps-query?place=Torre+del+Reformador+Guatemala"
```

## Manejo seguro de la API Key

| Práctica | Implementación |
|---|---|
| No hardcodear la key en el código | Se usa `os.environ.get("MAPS_KEY")` |
| No subir la key al repositorio | `.env` está en `.gitignore` |
| Pasar la key en el deploy | Se usa `--set-env-vars` en el comando de deploy |
| Restringir la key en GCP | Limitada a Places API y por IP |

## Referencias

- [Places API — Find Place from Text](https://developers.google.com/maps/documentation/places/web-service/search-find-place)
- [Google Maps Platform — Get Started](https://developers.google.com/maps/get-started)
- [Cloud Functions — HTTP Functions en Python](https://cloud.google.com/functions/docs/writing/http)
- [Cloud Functions — Deploy](https://cloud.google.com/functions/docs/deploy)
- [GCP — Alertas de presupuesto](https://cloud.google.com/billing/docs/how-to/budgets)
