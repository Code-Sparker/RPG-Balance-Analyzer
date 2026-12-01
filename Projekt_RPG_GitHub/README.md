# Analizator balansu postaci RPG – NumPy

Projekt polega na przebudowie wersji A przy użyciu kolejnych promptów AI tak, aby uzyskać działanie zgodne z wersją B. Kod końcowy pochodzi z osobnej rozmowy z modelem AI.

## Uruchomienie

Wymagania: Python 3 i NumPy. W terminalu w katalogu projektu:

```bash
python -m pip install -r requirements.txt
python rpg_numpy.py
```

Program waliduje dane, wykonuje testy, generuje ranking, filtr, statystyki i plik `raport_postaci.csv`. Nie uruchamiać z opcją `-O`.

## Pliki

- `rpg_numpy.py` – końcowy kod uzyskany od AI.
- `prompty.md` – siedem poleceń, cele i dwa polecenia korygujące.
- `analiza.md` – porównanie A i B.
- `korekty.md` – opis dwóch wykonanych korekt.
- `testy.md` – tabela wymagań i weryfikacja zgodności z B.
- `raport_postaci.csv` – wynik eksportu.
- `rpg_wyniki.txt` – wynik uruchomienia programu.
- `requirements.txt` – zależności.

Program został niezależnie uruchomiony i sprawdzony z NumPy 2.3.5; CSV i wyniki konsoli są zgodne z przesłanymi plikami. Testy dotyczą oryginalnego zestawu ośmiu postaci.
