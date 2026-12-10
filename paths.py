from pathlib import Path

ordner = Path.cwd()
datei = Path("main.py")
neu = Path("gibtsnicht.txt")
print(datei.exists())
print(neu.exists())
print(ordner)

skript = Path(__file__)
print(skript)
print(skript.parent)

main_pfad = skript.parent / "main.py"
print(main_pfad.exists())