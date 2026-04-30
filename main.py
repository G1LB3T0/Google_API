# main.py
import os
import requests
import functions_framework


@functions_framework.http
def maps_query(request):
    # Consulta la API de Google Maps Places
    # Recibe ?place=... y retorna los datos geográficos
    place = request.args.get("place", "")
    if not place:
        return {"error": "parametro 'place' requerido"}, 400

    api_key = os.environ.get("MAPS_KEY")
    if not api_key:
        return {"error": "MAPS_KEY no configurada en el entorno"}, 500

    resp = requests.get(
        "https://maps.googleapis.com/maps/api/place/findplacefromtext/json",
        params={
            "input": place,
            "inputtype": "textquery",
            "fields": "place_id,name,geometry,formatted_address",
            "key": api_key,
        },
        timeout=10,
    )

    return resp.json()
