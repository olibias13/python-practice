from pathlib import Path 

# Build file paths from the script's folder,
# so the program works no matter which directory it is started from.
skript = Path(__file__)
skript_spieler = skript.parent / "spieler.txt"
skript_staff = skript.parent / "staff.txt"

# Define function to read players from a file
def load_players():
    try:
        playerlist = []
        with open (skript_spieler, "r") as file:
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
        with open (skript_spieler, "a") as file:
                file.write(f"{name};{(age)};{position}\n")
    except ValueError:
        print("You didn't input a number.")

# function to find players 
def find_players(players, name):
    for player in players:
        if name == player["name"]:
            return (player)
    return None

#function to load staff file
def load_staff():
    try:
        stafflist = []
        with open (skript_staff, "r") as file:
            for line in file:
                parts = line.strip().split(";")
                stafflist.append({"name": parts[0], "age": int(parts[1]), "position": parts[2]})
    except FileNotFoundError:
        print("File not found.")
    return(stafflist)

#function to show staff members in file
def show_staff(staff):
    for staff_member in staff:
        print(f"{staff_member["name"]} | {staff_member["age"]} | {staff_member["position"]}")

#add staff members
def add_staff(staff):
    print("What is his/her name?")
    name = input()
    print("How old is he/she?")
    try:
        age = int(input())
        print("What is his/her position?")
        position = input()
        staff.append({"name": name, "age": int(age), "position": position})
        with open (skript_staff, "a") as file:
            file.write(f"{name};{age};{position}\n")
    except ValueError:
        print("You did not input a number")

def count_positions(players):
    count = {}
    for player in players:
        if player["position"] in count:
            count[player["position"]] += 1
        else:
            count[player["position"]] = 1
    return(count)

def get_names(players):
    names = [player["name"] for player in players]
    return names


if __name__ == "__main__":
    players = load_players()
    print(get_names(players))
    staff = load_staff()
    choice = 0
    # Menu to choose which function to execute
    while choice != "7":
        print("What do you wanna do?")
        print("1 - Show players")
        print("2 - Add players")
        print("3 - Find specific player")
        print("4 - Show all Staff-members")
        print("5 - Add Staff-Member")
        print("6 - Count players per postion")
        print("7 - Exit")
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
        elif choice == "5":
            add_staff(staff)
        elif choice == "6":
            result = count_positions(players)
            for position, count in result.items():
                print(f"{position}: {count}")
        elif choice != "7":
            print("Wrong input")
    else:
        print("Programm closed")
    # add_players(players)
    # show_players(players)

    # find player 





    # print(load_players())