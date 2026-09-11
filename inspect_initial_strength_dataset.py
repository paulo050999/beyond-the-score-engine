from src.current.services.initial_strength_dataset_service import (
    InitialStrengthDatasetService,
)


service = InitialStrengthDatasetService()

historical = service.load_historical()

team_history = service.build_team_history(
    historical
)

print(team_history.to_string(index=False))

print()
print("Clubes únicos:", len(team_history))

print()
print("Distribuição por quantidade de temporadas:")
print(
    team_history["seasons_available"]
    .value_counts()
    .sort_index(ascending=False)
)