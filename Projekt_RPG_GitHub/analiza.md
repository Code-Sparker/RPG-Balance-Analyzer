# Analiza wersji A i B

| Element | Wersja A | Wersja B |
| --- | --- | --- |
| Dane | Lista słowników | Tablica nazw i macierz statystyk float (8 × 4) |
| Obliczenia | Pętla po postaciach | Operacje wektorowe NumPy |
| Normalizacja | Brak | Min-max osobno dla każdej kolumny |
| Wzór siły | HP × 0.1 + atak × 2 + obrona × 1.5 + szybkość | Iloczyn znormalizowanych danych i wag [0.20, 0.40, 0.25, 0.15] |
| Stałe kolumny | Brak obsługi | Zera po normalizacji, bez dzielenia przez zero |
| Ranking | Najsilniejsza postać | Pełny ranking malejący, stabilny przy remisie |
| Role | Brak | Szturmowiec, Obrońca, Wszechstronny; pierwszeństwo Szturmowca |
| Filtrowanie | Brak | HP ≥ 100, szybkość ≥ 10, siła ≥ 0.45; warunki jednoczesne |
| Wynik filtrowania | Brak | Nazwy oddzielone przecinkiem i spacją lub „Brak” |
| Statystyki | Średnia siła | Minimum, średnia i maksimum dla każdej kolumny danych |
| Pojedynki | Brak | Macierz n × n z funkcją logistyczną i współczynnikiem 8 |
| Średnia szansa | Brak | Średnia prawdopodobieństw z pominięciem przekątnej |
| Walidacja | Brak | Kształt danych, co najmniej 2 postacie, unikatowe nazwy, nieujemne i skończone statystyki |
| Testy | Brak | Automatyczne testy normalizacji i macierzy pojedynków |
| Eksport | Brak | CSV z BOM, średnik, 5 kolumn, kolejność rankingu |
| Struktura | Kod wykonywany bezpośrednio | Funkcje, main() i warunek __name__ == "__main__" |

Dane wszystkich ośmiu postaci pozostają bez zmian. Najważniejsza zmiana algorytmiczna to przejście od prostego sumowania ważonych statystyk do normalizacji i iloczynu macierzowego. Macierz pojedynków powstaje wektorowo przez broadcasting.
