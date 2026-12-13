alter = [17, 22, 25, 31, 19]

alter_naechstes_jahr = [a + 1 for a in alter]
alter_u21 = [a for a in alter if a<21]
# print(alter_naechstes_jahr)
# print(alter_u21)

kader = [
    {"name": "Oli", "age": 25, "position": "RM"},
    {"name": "Max", "age": 19, "position": "ST"},
    {"name": "Leon", "age": 22, "position": "IV"},
    {"name": "Tim", "age": 18, "position": "ST"},
]

namen = [spieler["name"] for spieler in kader ]
stuermer = [spieler["name"] for spieler in kader if spieler["position"] == "ST"]

print(namen)
print(stuermer)