# Tic-Tac-Toe (Zwei Spieler)

Ein einfaches Tic-Tac-Toe Spiel für zwei Spieler in der Kommandozeile – gespielt mit Zahleneingabe.

---

## Voraussetzungen

- Python 3 installiert

---

## Starten

```bash
python tictactoe.py
```

---

## Spielregeln

- Zwei Spieler treten gegeneinander an.
- Spieler 1 setzt **X**, Spieler 2 setzt **O**.
- Die Spieler geben abwechselnd eine Zahl von **1 bis 9** ein, um ihr Feld zu wählen.
- Wer zuerst drei Felder in einer Reihe belegt (horizontal, vertikal oder diagonal), gewinnt.
- Sind alle 9 Felder belegt und kein Spieler hat gewonnen, endet das Spiel **unentschieden**.

---

## Spielfeld & Nummernbelegung

Die Felder sind wie folgt nummeriert:

```
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

Beispiel nach einigen Zügen:

```
 X | 2 | O
---+---+---
 4 | X | 6
---+---+---
 7 | 8 | O
```

---

## Gewinnkombinationen

| Typ        | Felder          |
|------------|-----------------|
| Zeile 1    | 1 – 2 – 3       |
| Zeile 2    | 4 – 5 – 6       |
| Zeile 3    | 7 – 8 – 9       |
| Spalte 1   | 1 – 4 – 7       |
| Spalte 2   | 2 – 5 – 8       |
| Spalte 3   | 3 – 6 – 9       |
| Diagonal   | 1 – 5 – 9       |
| Diagonal   | 3 – 5 – 7       |

---

## Steuerung

| Eingabe     | Aktion                        |
|-------------|-------------------------------|
| `1` – `9`   | Feld auswählen                |
| Buchstaben  | Ungültig – erneute Aufforderung |
| Belegtes Feld | Ungültig – erneute Aufforderung |

---

## Spielablauf

```
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9

Spieler 1 ist an der Reihe. Bitte wählen Sie ein Feld (1-9): 5
...
Spieler 1 hat gewonnen!
```
