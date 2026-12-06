

# Define function to read players from a file
def load_players():
    try:
        playerlist = []
        with open ("spieler.txt", "r") as file:
            for line in file:
                parts = line.strip().split(";")
                playerlist.append({"name": parts[0], "age": int(parts[1]), "position": parts[2]})
    except FileNotFoundError:
        print("File not found.")
    return(playerlist)

# Define how the players from the list will be printet out
def show_players(players):
    for player in players:
        print(f"{player["name"]} | {player["age"]} | {player["position"]}")
    
players = load_players()

# function to add players to the file
def add_players(players):
    print("What is the players name?")
    name = input()
    print("How old is the player?")
    try:
        age = int(input())
        print("What position does he play?")
        position = input()
        players.append({"name": name, "age": int(age), "position": position})
        with open ("spieler.txt", "a") as file:
                file.write(f"{name};{(age)};{position}\n")
    except ValueError:
        print("You didn't input a number.")

def find_players(players, name):
    for player in players:
        if name == player["name"]:
            return (player)
    # else:
    #     print("Player not found")
print("What is the players name?")
name = input()
result = find_players(players, name)
if result == None:
    print("Player not found.")
else:
    print(f"{result["name"]} | {result["age"]} | {result["position"]}")




add_players(players)
show_players(players)
# print(load_players())