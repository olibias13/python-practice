import argparse

parser = argparse.ArgumentParser(description="Scanning Host in Port Range")
parser.add_argument("host", help="Type Host number")
parser.add_argument("--start", type=int, default=1, help="Give Start Port")
parser.add_argument("--ende", type=int, default=100, help="Give Endport")

args = parser.parse_args()

print(f"Scanne {args.host} von Port {args.start} bis {args.ende}")