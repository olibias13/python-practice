import argparse

parser = argparse.ArgumentParser(description="Begrüßt eine Person")
parser.add_argument("name", help="Name der Person")
parser.add_argument("--anzahl", type=int, default=1, help="Wie oft begrüßen")

args = parser.parse_args()

for _ in range(args.anzahl):
    print(f"Hallo {args.name}!")