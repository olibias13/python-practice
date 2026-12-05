class Spieler:
    def __init__ (self, name, alter, position):
        self.name = name
        self.alter = alter
        self.position = position

    def anzeigen(self):
            return (f"Name: {self.name}, ALter: {self.alter}, Position: {self.position}")

class Staff:
    def __init__ (self, name, alter, position):
          self.name = name 
          self.alter = alter
          self.position = position
    def anzeigen(self):
        return (f"Name: {self.name}, Alter: {self.alter}, Position: {self.position}")

spielerliste = []
staffliste =[]
    
auswahl = 0

try:
    with open ("spieler.txt", "r") as datei:
        for zeile in datei:
            teile = zeile.strip().split(";")
            spielerliste.append(Spieler(teile[0], int(teile[1]), teile[2]))
            print(teile)
except FileNotFoundError:
     print("Noch keine Spieler gespeichert, mit Option 2 kannst du einen anlegen..")

try:
    with open ("staff.txt", "r") as datei:
        for zeile in datei:
            teile = zeile.strip().split(";")
            staffliste.append(Staff(teile[0], int(teile[1]), teile[2]))
            print(teile)
except FileNotFoundError:
     print("Noch kein Staff gespeichert, mit Option 6 kannst du Staff hinzufügen.")
          
          
          

while auswahl != "7": 
    print("Was möchtest du machen?")
    print("1 für alle Spieler anzeigen")
    print("2 für Spieler hinzufügen:")
    print("3 für Spieler suchen:")
    print("4 um nach Spielerposition zu filtern")
    print("5 um Staff anzuzeigen")
    print("6 um Staff hinzuzufügen")
    print("7 zum beenden.")

    
    auswahl = input()
    if auswahl == "1":
            for x in spielerliste:
                print (x.anzeigen())
    elif auswahl == "2":
            print ("Was ist der name des Spielers?")
            name = input()
            print("Wie alt ist der Spieler?")
            try:
                alter = int(input())
                print ("welche Position spielst er?")
                position = input()
                spielerliste.append(Spieler(name, alter, position))
                with open ("spieler.txt", "w") as datei:
                    for x in spielerliste:
                        datei.write(f"{x.name};{x.alter};{x.position}\n")
            except ValueError:
                 print("Du hast keine Zahl eingegeben!")
    elif auswahl == "3":
        print ("Welchen Namen möchtest du suchen?")
        suchname = input()
        gefunden = False
        for x in spielerliste:
            if x.name == suchname:
                 gefunden = True
                 print(x.anzeigen())
        if gefunden == False:
             print("Dieser Name existiert nicht.")
    elif auswahl == "4":
        print(f"1 für Torwart, 2 für Abwehr, 3 für Mittelfeld, 4 für Angriff")
        wahl = input()
        if wahl == "1":
            gesucht = "Torwart"
        elif wahl == "2":
            gesucht = "Abwehr"
        elif wahl == "3":
            gesucht = "Mittelfeld"
        elif wahl == "4":
            gesucht = "Angriff"  
        else:
             gesucht = " "
             print("Falsche Eingabe!") 
        for x in spielerliste:
              if gesucht == x.position:
                print(x.anzeigen())            
    elif auswahl == "5":
        if len(staffliste) == 0:
            print("Noch kein Staff angelegt, mit Option 6 kannst du einen Staff-Member anlegen.")
        for x in staffliste:
                    print(x.anzeigen())
    elif auswahl =="6":
        print("Was ist der Name des Staff Members:")
        name = input()
        print("Wie alt ist der Staff Member?")
        try:
             alter = int(input())
             print("welche Position hat der Staff Memeber?")
             position = input()
             staffliste.append(Staff(name, alter, position))
             with open ("staff.txt", "w" ) as datei:
                  for x in staffliste:
                       datei.write(f"{x.name};{x.alter};{x.position}\n")
        except ValueError:
             print("Du hast keine Zahl eingegeben!")


    elif auswahl != "7":
         print("Falsche Eingabe!")
else:
    print("Programm beendet.")
         
       




     

