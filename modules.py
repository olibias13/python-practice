from random import choice



def random_player(players):
        player = choice(players)
        return player

if __name__ == "__main__":
    players = ["Oliver", "Sato", "So", "Patrick", "Naoto"]
    print(random_player(players))
