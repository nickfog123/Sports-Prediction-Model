from nba_api.stats.static import players
from nba_api.stats.endpoints import playergamelog
import time
import json
from pathlib import Path


output_folder = Path(__file__).resolve().parents[2] / "data" / "raw" / "game_logs"
def load_active_player_box_scores(specified_season):
    columns = [
    "Player_ID",  # 0
    "Game_ID",    # 1
    "GAME_DATE",  # 2
    "MATCHUP",    # 3
    "WL",        # 4
    "MIN",       # 5
    "PTS",       # 6
    "REB",       # 7
    "AST",       # 8
    "STL",       # 9
    "BLK",       # 10
    "TOV",       # 11
    "PF",        # 12
    "FGM",       # 13
    "FGA",       # 14
    "FG_PCT",    # 15
    "FG3M",      # 16
    "FG3A",      # 17
    "FG3_PCT",   # 18
    "FTM",       # 19
    "FTA",       # 20
    "FT_PCT",    # 21
    "OREB",      # 22
    "DREB",      # 23
    "PLUS_MINUS" # 24
]
    nba_players = players.get_active_players()
    all_box_scores = {}
    failed_requests = []

    for i in range(len(nba_players)):
        current_player = nba_players[i]
        player_id = current_player["id"]
        player_name = current_player["full_name"]
        try:
            gamelog = playergamelog.PlayerGameLog(player_id=player_id, season=specified_season)
            data_frames = gamelog.get_data_frames()[0]
            box_scores = data_frames[columns].to_dict("records")
            all_box_scores[player_id] = {
            "name": player_name,
            "box_scores": box_scores
            }
        except Exception as error:
            failed_requests.append({
                "player_id": player_id,
                "error": str(error), 
            })
        time.sleep(0.6)
    return all_box_scores, failed_requests


if __name__ == "__main__":
    seasons = [
        "2020-21",
        "2021-22",
        "2022-23",
        "2023-24",
        "2024-25",
        "2025-26",
    ]

    output_folder.mkdir(parents=True, exist_ok=True)

    for season in seasons:
        all_box_scores, failed_requests = load_active_player_box_scores(season)

        with open(output_folder / f"{season}.txt", "w") as file:
            json.dump(all_box_scores, file)

        with open(output_folder / f"{season}_failed.txt", "w") as file:
            json.dump(failed_requests, file)




        

        