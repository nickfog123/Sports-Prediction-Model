import json
from pathlib import Path
from nba_api.stats.library.parameters import Season

from src.ingestion.current_box_score import load_active_player_box_scores

output_folder = Path(__file__).resolve().parents[2] / "data" / "raw" / "game_logs"
output_folder.mkdir(parents=True, exist_ok=True)

# get current season so it can automatically update on its own
def get_current_season():
    current_season = Season.current_season
    return current_season

def update_current_season():
    current_season = get_current_season()

    all_box_scores, failed_requests = load_active_player_box_scores(
        current_season
    )
    with open(output_folder / f"{current_season}.txt", "w") as file:
        json.dump(all_box_scores, file)
    with open(output_folder / f"{current_season}_failed.txt", "w") as file:
        json.dump(failed_requests, file)


if __name__ == "__main__":
    update_current_season()
