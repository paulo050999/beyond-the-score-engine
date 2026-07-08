import csv
from pathlib import Path


FIXTURE_COLUMNS = [
    "fixture_id",
    "date",
    "timezone",
    "season",
    "league_id",
    "league_name",
    "country",
    "round",
    "status",
    "elapsed",
    "referee",
    "venue_id",
    "venue_name",
    "venue_city",
    "home_team_id",
    "home_team",
    "away_team_id",
    "away_team",
    "home_goals",
    "away_goals",
    "halftime_home_goals",
    "halftime_away_goals",
    "fulltime_home_goals",
    "fulltime_away_goals",
    "winner",
    "home_xg",
    "away_xg",
]


DEFAULT_FIXTURES_CSV_PATH = Path("data/raw/fixtures.csv")


def _extract_xg(fixture_data, team_key):
    statistics = fixture_data.get("statistics") or []
    team = (fixture_data.get("teams") or {}).get(team_key) or {}
    team_id = team.get("id")
    team_name = team.get("name")

    for item in statistics:
        stats_team = item.get("team") or {}
        stats_team_id = stats_team.get("id")
        stats_team_name = stats_team.get("name")

        if stats_team_id is not None and stats_team_id != team_id:
            continue
        if (
            stats_team_id is None
            and stats_team_name is not None
            and stats_team_name != team_name
        ):
            continue

        for stat in item.get("statistics") or []:
            stat_type = (stat.get("type") or "").lower()
            if stat_type in {"expected goals", "xg"}:
                return stat.get("value")

    return None


def _get_winner(teams):
    home_winner = (teams.get("home") or {}).get("winner")
    away_winner = (teams.get("away") or {}).get("winner")

    if home_winner is True:
        return "home"
    if away_winner is True:
        return "away"
    if home_winner is False and away_winner is False:
        return "draw"

    return None


def normalize_fixture(fixture_data):
    fixture = fixture_data.get("fixture") or {}
    league = fixture_data.get("league") or {}
    teams = fixture_data.get("teams") or {}
    goals = fixture_data.get("goals") or {}
    score = fixture_data.get("score") or {}

    status = fixture.get("status") or {}
    venue = fixture.get("venue") or {}
    home_team = teams.get("home") or {}
    away_team = teams.get("away") or {}
    halftime = score.get("halftime") or {}
    fulltime = score.get("fulltime") or {}

    return {
        "fixture_id": fixture.get("id"),
        "date": fixture.get("date"),
        "timezone": fixture.get("timezone"),
        "season": league.get("season"),
        "league_id": league.get("id"),
        "league_name": league.get("name"),
        "country": league.get("country"),
        "round": league.get("round"),
        "status": status.get("short") or status.get("long"),
        "elapsed": status.get("elapsed"),
        "referee": fixture.get("referee"),
        "venue_id": venue.get("id"),
        "venue_name": venue.get("name"),
        "venue_city": venue.get("city"),
        "home_team_id": home_team.get("id"),
        "home_team": home_team.get("name"),
        "away_team_id": away_team.get("id"),
        "away_team": away_team.get("name"),
        "home_goals": goals.get("home"),
        "away_goals": goals.get("away"),
        "halftime_home_goals": halftime.get("home"),
        "halftime_away_goals": halftime.get("away"),
        "fulltime_home_goals": fulltime.get("home"),
        "fulltime_away_goals": fulltime.get("away"),
        "winner": _get_winner(teams),
        "home_xg": _extract_xg(fixture_data, "home"),
        "away_xg": _extract_xg(fixture_data, "away"),
    }


def normalize_fixtures(fixtures_data):
    if isinstance(fixtures_data, dict):
        fixtures = fixtures_data.get("response") or []
    else:
        fixtures = fixtures_data or []

    return [normalize_fixture(item or {}) for item in fixtures]


def export_fixtures_to_csv(records, output_path=DEFAULT_FIXTURES_CSV_PATH):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIXTURE_COLUMNS)
        writer.writeheader()
        for record in records:
            writer.writerow({column: record.get(column) for column in FIXTURE_COLUMNS})

    return path


def fetch_fixtures_dataset(football_api, league_id, season):
    fixtures_data = football_api.get_fixtures(league_id, season)
    return normalize_fixtures(fixtures_data)
