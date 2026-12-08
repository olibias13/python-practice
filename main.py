from modules import random_player
import squad_dicts


staffliste = ["Kaye", "Scott", "Edsa"]

# print(random_player(staffliste))

players = squad_dicts.load_players()

result = squad_dicts.count_positions(players)

for position, count in result.items():
    print(f"{position}: {count}")
