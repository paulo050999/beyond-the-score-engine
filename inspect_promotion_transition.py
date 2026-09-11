from pathlib import Path

from dotenv import load_dotenv

from src.current.clients.football_data_client import (
    FootballDataClient,
)
from src.current.clients.football_data_uk_client import (
    FootballDataUkClient,
)
from src.current.services.historical_match_table_service import (
    HistoricalMatchTableService,
)
from src.current.services.historical_standings_service import (
    HistoricalStandingsService,
)
from src.current.services.promotion_calibration_service import (
    PromotionCalibrationService,
)


env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)


# Championship 2022/23 via football-data.co.uk
uk_client = FootballDataUkClient()

elc_matches = uk_client.get_matches(
    competition_code="E1",
    season=2022,
)

elc_table = HistoricalMatchTableService.build_table(
    matches=elc_matches,
    season=2022,
)


# Premier League 2023/24 via football-data.org
fd_client = FootballDataClient()

standings_service = HistoricalStandingsService(
    client=fd_client,
)

pl_data = standings_service.fetch_season(
    competition="PL",
    season=2023,
)

pl_table_raw = standings_service.extract_total_table(
    pl_data
)

pl_table = standings_service.build_dataframe(
    table=pl_table_raw,
    season=2023,
)


# Championship -> Premier League
transition = (
    PromotionCalibrationService
    .build_transition_dataset(
        championship=elc_table,
        premier_league=pl_table,
        championship_season=2022,
    )
)


print(
    transition.to_string(index=False)
)

print()
print(
    "Promovidos detectados:",
    len(transition),
)