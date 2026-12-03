spieler = {"name": "Oli", "position": "Mittelfeld"}
spieler["verein"] = "One Taguig"
# print(spieler)
# for x in spieler:
#     print(x+":", spieler[x])

kader = [
    {"name": "Oli", "position": "Mittelfeld"},
    {"name": "Max", "position": "Abwehr"},
    {"name": "Tom", "position": "Mittelfeld"},
    {"name": "Leo", "position": "Sturm"},
]
for x in kader:
    print(f"{x["name"]} spielt {x["position"]}")