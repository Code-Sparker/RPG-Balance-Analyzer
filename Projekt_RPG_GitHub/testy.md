# Weryfikacja wymagań

Końcowy plik `rpg_numpy.py` został uruchomiony niezależnie w Pythonie z NumPy 2.3.5. Kod zakończenia: 0. Wszystkie wbudowane testy zakończyły się poprawnie. Obliczenia porównano z niezależnym przeliczeniem algorytmów wersji B dla oryginalnych danych. Wygenerowany CSV jest identyczny bajtowo z dostarczonym CSV, a wyjście konsoli jest zgodne z dostarczonym plikiem TXT.

| Wymaganie | Działa / nie działa | Dowód lub wynik testu |
| --- | --- | --- |
| Zachowanie danych | Działa | 8 postaci, 4 statystyki; porównano wszystkie wartości z A i B |
| NumPy i wektoryzacja | Działa | Tablice NumPy, iloczyn macierzowy @, broadcasting |
| Normalizacja i wagi | Działa | Wszystkie siły zgodne z obliczeniami B |
| Stałe kolumny | Działa | Wbudowany test jednej i dwóch stałych kolumn; zera, brak NaN/inf |
| Ranking | Działa | Berserker pierwszy, Druid ostatni; test remisu: [1, 2, 0, 4, 3] |
| Role | Działa | Zgodne role wszystkich 8 postaci; test pierwszeństwa Szturmowca |
| Filtrowanie | Działa | Berserker; test brzegowy A, E; pusty wynik Brak |
| Statystyki grupy | Działa | Minimum, średnia i maksimum wszystkich kolumn zgodne z B |
| Macierz pojedynków | Działa | 8 × 8 i 3 × 3, przekątna 0.5, P(i,j) + P(j,i) = 1; zgodność z przeliczeniem B |
| Średnie bez przekątnej | Działa | Wszystkie wartości zgodne z B; test niezależnej maski przekątnej |
| Walidacja | Działa | Wbudowane 15 przypadków (13 błędnych i 2 poprawne) |
| CSV | Działa | BOM UTF-8, średnik, 5 kolumn, 8 rekordów; wszystkie wartości zgodne z B |
| Raport końcowy | Działa | Cztery wymagane części; wyjście konsoli zgodne z załączonym TXT |
| Testy przed raportem | Działa | Niezależnie wymuszono AssertionError w uruchom_testy: brak wydruku i CSV w pustym katalogu |

## Wartości referencyjne (wersja B)

| Miejsce | Postać | Rola | Siła | Średnia szansa wygranej |
| ---: | --- | --- | ---: | ---: |
| 1 | Berserker | Szturmowiec | 0.5349 | 63.98% |
| 2 | Łotrzyk | Szturmowiec | 0.5106 | 58.78% |
| 3 | Paladyn | Obrońca | 0.4889 | 54.01% |
| 4 | Mag | Szturmowiec | 0.4750 | 50.91% |
| 5 | Łucznik | Wszechstronny | 0.4587 | 47.26% |
| 6 | Wojownik | Obrońca | 0.4538 | 46.20% |
| 7 | Strażnik | Obrońca | 0.4500 | 45.34% |
| 8 | Druid | Wszechstronny | 0.3950 | 33.53% |

| Parametr | Min | Średnia w raporcie | Max |
| --- | ---: | ---: | ---: |
| HP | 75.0 | 110.0 | 155.0 |
| Atak | 18.0 | 32.0 | 44.0 |
| Obrona | 6.0 | 14.0 | 26.0 |
| Szybkość | 5.0 | 12.2 | 21.0 |

Różnice nazw funkcji i układu tabel konsoli nie zmieniają zgodności funkcjonalnej.

## Ograniczenia

Testy wbudowane odnoszą się do dostarczonego zestawu ośmiu postaci (m.in. stała liczba wierszy CSV w teście). Po zmianie liczby postaci należałoby dostosować testy. Format konsoli i nazwy funkcji różnią się od B, lecz nie zmieniają wyników wymaganych przez zadanie.
