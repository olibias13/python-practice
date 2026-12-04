# def punkte(siege, unentschieden):
#     ergebnis = siege * 3 + unentschieden * 1
#     return ergebnis 
# gesamt = punkte(5, 2)
# print(gesamt)
tore = [2, 0, 1, 3]

# def durchschnitt(tore):
#     ergebnis = sum(tore) / len(tore)
#     return ergebnis
# print(durchschnitt(tore))

# kader = [
#     {"name": "Oli", "position": "Mittelfeld"},
#     {"name": "Max", "position": "Abwehr"},
#     {"name": "Tom", "position": "Mittelfeld"},
#     {"name": "Leo", "position": "Sturm"},
# ]

# def suche_spieler(kader, name):
#     for x in kader:
#         if x["name"] == name:
#             return x
#     return None
# print(suche_spieler(kader, "Oli"))

def praemie(tore, vorlage):
    toregeld = tore * 500
    vorlagegeld = vorlage * 200
    ergebnis = toregeld + vorlagegeld
    return ergebnis
bonus = praemie(4, 3)

print(bonus)