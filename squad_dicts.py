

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

# function to find players 
def find_players(players, name):
    for player in players:
        if name == player["name"]:
            return (player)
    return None

#function to find staff members 
def load_staff():
    try:
        stafflist = []
        with open ("staff.txt", "r") as file:
            for line in file:
                parts = line.strip().split(";")
                stafflist.append({"name": parts[0], "age": int(parts[1]), "position": parts[2]})
    except FileNotFoundError:
        print("File not found.")
    return(stafflist)

def show_staff(staff):
    for staff_member in staff:
        print(f"{staff_member["name"]} | {staff_member["age"]} | {staff_member["position"]}")


players = load_players()
staff = load_staff()
choice = 0

# Menu to choose which function to execute
while choice != "5":
    print("What do you wanna do?")
    print("1 - Show players")
    print("2 - Add players")
    print("3 - Find specific player")
    print("4 - Show all staff members")
    print("5 - Exit")
    choice = input()
    if choice == "1":
        show_players(players)
    elif choice == "2":
        add_players(players)
    elif choice == "3":
        print("What is the players name?")
        name = input()
        result = find_players(players, name)
        if result == None:
            print("Player not found.")
        else:
            print(f"{result["name"]} | {result["age"]} | {result["position"]}")
    elif choice == "4":
        show_staff(staff)
    elif choice != "5":
        print("Wrong input")
else:
    print("Programm closed")
# add_players(players)
# show_players(players)

# find player 





# print(load_players())