from src.current.clients.football_data_uk_client import (
    FootballDataUkClient,
)
from src.current.services.historical_match_table_service import (
    HistoricalMatchTableService,
)


client = FootballDataUkClient()

matches = client.get_matches(
    competition_code="E1",
    season=2022,
)

table = HistoricalMatchTableService.build_table(
    matches=matches,
    season=2022,
)

print(table.to_string(index=False))

print()
print("Clubes:", len(table))
print("Partidas:", len(matches))