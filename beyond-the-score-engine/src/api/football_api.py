import os

import requests
from dotenv import load_dotenv


load_dotenv()


class FootballAPI:
    BASE_URL = "https://v3.football.api-sports.io"

    def __init__(self):
        self.api_key = os.getenv("API_FOOTBALL_KEY")

        if not self.api_key:
            raise ValueError("API_FOOTBALL_KEY nao encontrada no arquivo .env")

        self.headers = {
            "x-apisports-key": self.api_key
        }

    def _get(self, endpoint, params=None):
        url = f"{self.BASE_URL}/{endpoint}"

        try:
            response = requests.get(
                url,
                headers=self.headers,
                params=params,
                timeout=20
            )
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.Timeout as exc:
            raise RuntimeError(f"Timeout ao consultar API-Football: {endpoint}") from exc
        except requests.exceptions.ConnectionError as exc:
            raise RuntimeError(f"Erro de conexao com a API-Football: {endpoint}") from exc
        except requests.exceptions.HTTPError as exc:
            status_code = (
                exc.response.status_code
                if exc.response is not None
                else "desconhecido"
            )
            raise RuntimeError(
                f"Erro HTTP da API-Football ({status_code}) em {endpoint}"
            ) from exc
        except requests.exceptions.RequestException as exc:
            raise RuntimeError(f"Erro ao consultar API-Football: {endpoint}") from exc
        except ValueError as exc:
            raise RuntimeError(f"Resposta invalida da API-Football em {endpoint}") from exc

        errors = data.get("errors")
        if errors:
            raise RuntimeError(f"Erro retornado pela API-Football: {errors}")

        return data

    def search_leagues(self, search_term):
        return self._get(
            "leagues",
            params={"search": search_term}
        )

    def get_fixtures(self, league_id, season):
        return self._get(
            "fixtures",
            params={
                "league": league_id,
                "season": season
            }
        )

    def get_teams(self, league_id, season):
        return self._get(
            "teams",
            params={
                "league": league_id,
                "season": season
            }
        )

    def get_players(self, team_id, season):
        return self._get(
            "players",
            params={
                "team": team_id,
                "season": season
            }
        )

    def get_statistics(self, fixture_id):
        return self._get(
            "fixtures/statistics",
            params={"fixture": fixture_id}
        )
