from termostato import Termostato
from rich import print, inspect

def main():
    t = Termostato()
    try:
        t.temperatura = 25.2
    except Exception as e:
        print(e)

    inspect(t, private=True, methods=True)
    print(f"A temperatura atual é de [blue]{t.ftemperatura}[/]")

if __name__ == "__main__":
    main()