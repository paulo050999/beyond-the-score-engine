import pandas as pd

from services.team_statistics_service import calculate_team_stats


if __name__ == "__main__":
    file_path = "data/processed/world_cup_2022_fixtures.csv"

    df = pd.read_csv(file_path)

    fixtures = df.to_dict(orient="records")

    team_stats = calculate_team_stats(fixtures)

    stats_df = pd.DataFrame.from_dict(team_stats, orient="index")
    stats_df.index.name = "team"
    stats_df = stats_df.reset_index()

    stats_df = stats_df.sort_values(
        by=["points", "goal_difference", "goals_for"],
        ascending=False,
    )

    output_path = "data/analysis/world_cup_2022_team_stats.csv"
    stats_df.to_csv(output_path, index=False)

    print(stats_df.head(10))
    print(f"Estatísticas geradas em: {output_path}")