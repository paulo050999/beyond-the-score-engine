import os
import requests
from dotenv import load_dotenv


load_dotenv()


class FootballAPI:
    BASE_URL = "https://v3.football.api-sports.io"

    def __init__(self):
        self.api_key = os.getenv("API_FOOTBALL_KEY")

        if not self.api_key:
            raise ValueError("API_FOOTBALL_KEY não encontrada no arquivo .env")

        self.headers = {
            "x-apisports-key": self.api_key
        }

    def _get(self, endpoint, params=None):
        response = requests.get(
            f"{self.BASE_URL}/{endpoint}",
            headers=self.headers,
            params=params,
            timeout=20
        )

        data = response.json()

        print("Status:", response.status_code)
        print("Erros:", data.get("errors"))
        print("Resultados:", data.get("results"))

        response.raise_for_status()

        if data.get("errors"):
            raise Exception(f"Erro retornado pela API: {data.get('errors')}")

        return data

    def search_leagues(self, search_term):
        return self._get(
            "leagues",
            params={
                "search": search_term
            }
        )