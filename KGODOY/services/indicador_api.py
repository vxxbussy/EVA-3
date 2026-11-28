import requests
from requests.exceptions import HTTPError, RequestException, Timeout


class IndicadorAPI:
    def __init__(self):
        self.url_base = "https://findic.cl/api"
        self.indicadores_permitidos = [
            "dolar",
            "euro",
            "uf",
            "utm",
            "ipc"
        ]

    def consultar(self, codigo):
        codigo = codigo.strip().lower()

        if codigo not in self.indicadores_permitidos:
            raise ValueError("El indicador ingresado no está permitido.")

        try:
            respuesta = requests.get(
                f"{self.url_base}/{codigo}",
                timeout=5
            )
            respuesta.raise_for_status()

            datos = respuesta.json()
            registro = datos["serie"][0]

            return {
                "codigo_indicador": datos["codigo"],
                "nombre_indicador": datos["nombre"],
                "unidad_medida": datos["unidad_medida"],
                "valor": registro["valor"],
                "fecha_indicador": registro["fecha"]
            }

        except Timeout:
            raise ValueError("La API demoró demasiado en responder.")
        except HTTPError:
            raise ValueError("La API respondió con un error.")
        except (KeyError, IndexError, TypeError, ValueError):
            raise ValueError("La API no entregó los datos esperados.")
        except RequestException:
            raise ValueError("No fue posible conectarse con la API.")