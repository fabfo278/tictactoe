spieler1 = []
spieler2 = []
felder = [1,2,3,4,5,6,7,8,9]

gewinner = None
gewinn = [[1,2,3], [4,5,6], [7,8,9], [1,4,7], [2,5,8], [3,6,9], [1,5,9], [3,5,7]]


def zeige_feld(spieler1, spieler2):
    def zelle(n):
        if n in spieler1: return "X"
        if n in spieler2: return "O"
        return str(n)
    print(f"\n {zelle(1)} | {zelle(2)} | {zelle(3)} ")
    print("---+---+---")
    print(f" {zelle(4)} | {zelle(5)} | {zelle(6)} ")
    print("---+---+---")
    print(f" {zelle(7)} | {zelle(8)} | {zelle(9)} \n")

zeige_feld(spieler1, spieler2)

while gewinner is None and len(felder) > 0:
    
    try: 
        zug = int(input("Spieler 1 ist an der Reihe. Bitte wählen Sie ein Feld: "))
    except ValueError:
        print("Ungültiger Zug. Bitte wählen Sie ein anderes Feld.")  
        continue

    if zug not in spieler1 and zug not in spieler2 and zug in felder:
            spieler1.append(zug)
            felder.remove(zug)
    else:
            print("Ungültiger Zug. Bitte wählen Sie ein anderes Feld.")

    for kombi in gewinn:
            if set(kombi).issubset(set(spieler1)):
                gewinner = spieler1
                break

    if len(felder) == 0 or gewinner is not None:
            break
    
    print("Spieler 1: ", spieler1)
    print("Felder: ", felder)
    zeige_feld(spieler1, spieler2)

    while len(spieler2) < len(spieler1) and gewinner is None and len(felder) > 0:
        try: 
            zug = int(input("Spieler 2 ist an der Reihe. Bitte wählen Sie ein Feld: "))

        except ValueError:
            print("Ungültiger Zug. Bitte wählen Sie ein anderes Feld.")  
            continue
        if zug not in spieler2 and zug not in spieler1 and zug in felder:
                spieler2.append(zug)
                felder.remove(zug)
        else:
                print("Ungültiger Zug. Bitte wählen Sie ein anderes Feld.")
     
        for kombi in gewinn:
                if set(kombi).issubset(set(spieler2)):
                    gewinner = spieler2
                    break

        if len(felder) == 0 or gewinner is not None:
                break
        
        print("Spieler 2: ", spieler2)
        print("Felder: ", felder)
        zeige_feld(spieler1, spieler2)

if gewinner == spieler1:
    print("Spieler 1 hat gewonnen!")    
elif gewinner == spieler2:
    print("Spieler 2 hat gewonnen!")
else:
    print("Unentschieden!")        