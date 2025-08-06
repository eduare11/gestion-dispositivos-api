import requests
import json
url_base = "https://jsonplaceholder.typicode.com/posts"

## (POST)
nuevo_dispositivo = {
    "title": "Router1",
    "body": "Switch de núcleo",
    "userId": 1
}

respuesta_post = requests.post(url_base, json=nuevo_dispositivo)
print("CREAR dispositivo (POST):")
print("Código de estado:", respuesta_post.status_code)
print(json.dumps(respuesta_post.json(), indent=2))
print()

#(GET)
respuesta_get = requests.get(url_base)
print("CONSULTAR dispositivos (GET):")
print("Código de estado:", respuesta_get.status_code)
dispositivos = respuesta_get.json()
for dispositivo in dispositivos[:3]: 
    print("ID:", dispositivo["id"])
    print("Nombre (título):", dispositivo["title"])
print()

#(PUT)
dispositivo_actualizado = {
    "id": 1,
    "title": "Router1-actualizado",
    "body": "Switch de capa 3",
    "userId": 1
}

respuesta_put = requests.put(url_base + "/1", json=dispositivo_actualizado)
print("ACTUALIZAR dispositivo (PUT):")
print("Código de estado:", respuesta_put.status_code)
print(json.dumps(respuesta_put.json(), indent=2))
print()

#(DELETE)
respuesta_delete = requests.delete(url_base + "/1")
print("ELIMINAR dispositivo (DELETE):")
print("Código de estado:", respuesta_delete.status_code)
if respuesta_delete.status_code == 200:
    print("Eliminación exitosa (simulada).")
else:
    print("Error al eliminar.")
