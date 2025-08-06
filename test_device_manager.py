import unittest
from unittest.mock import patch, Mock
import requests

URL = "https://jsonplaceholder.typicode.com/posts"

class PruebasDispositivos(unittest.TestCase):

    @patch("requests.post")
    def test_crear_dispositivo(self, mock_post):
        print("\n Prueba: Crear dispositivo (POST)")
        respuesta_simulada = Mock()
        respuesta_simulada.status_code = 201
        respuesta_simulada.json.return_value = {
            "id": 101,
            "title": "Router1",
            "body": "Switch de núcleo"
        }
        mock_post.return_value = respuesta_simulada

        datos = {
            "title": "Router1",
            "body": "Switch de núcleo",
            "userId": 1
        }
        respuesta = requests.post(URL, json=datos)

        print("Código de estado:", respuesta.status_code)
        print("Respuesta:", respuesta.json())
        self.assertEqual(respuesta.status_code, 201)

    @patch("requests.get")
    def test_listar_dispositivos(self, mock_get):
        print("\n Prueba: Listar dispositivos (GET)")
        respuesta_simulada = Mock()
        respuesta_simulada.status_code = 200
        respuesta_simulada.json.return_value = [
            {"id": 1, "title": "Router A"},
            {"id": 2, "title": "Switch B"}
        ]
        mock_get.return_value = respuesta_simulada

        respuesta = requests.get(URL)
        print("Código de estado:", respuesta.status_code)
        for d in respuesta.json():
            print("ID:", d["id"], "- Título:", d["title"])
        self.assertEqual(respuesta.status_code, 200)

if __name__ == "__main__":
    unittest.main()
