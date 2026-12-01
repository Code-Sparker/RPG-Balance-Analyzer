# Prompty – analizator balansu postaci RPG

W osobnej rozmowie model otrzymał kod początkowy (A), a następnie poniższe polecenia. Wersja B służyła do ustalenia wymagań i porównania wyników.

## Prompt 1 – Dane i obliczenia wektorowe
Cel: zastąpienie listy słowników tablicami NumPy i zachowanie pierwotnych obliczeń.

> Przebuduj przekazany kod, używając biblioteki NumPy. Zachowaj wszystkie osiem postaci, ich nazwy, kolejność i wartości statystyk. Nazwy przechowuj w jednowymiarowej tablicy, a statystyki w dwuwymiarowej tablicy typu float o czterech kolumnach: HP, atak, obrona, szybkość. Oddziel dane i funkcje od funkcji main(), uruchamianej tylko przy bezpośrednim uruchomieniu pliku. Na tym etapie zachowaj dotychczasowy wzór siły, lecz oblicz wyniki wszystkich postaci wektorowo, bez pętli po postaciach. Zwróć pełny zmodyfikowany kod.

## Prompt 2 – Normalizacja i wagi
Cel: normalizacja parametrów, zmiana wzoru siły i test stałej kolumny.

> Zmień sposób obliczania siły postaci. Znormalizuj każdą kolumnę statystyk osobno metodą min-max: odejmij minimum kolumny i podziel przez różnicę maksimum i minimum tej kolumny. Zastosuj wagi odpowiednio: HP 0.20, atak 0.40, obrona 0.25, szybkość 0.15. Oblicz wynik siły jako iloczyn macierzy znormalizowanych danych i wektora wag. Wykorzystaj operacje NumPy, bez pętli po postaciach. Wydziel normalizację i obliczanie siły do osobnych funkcji. Dla podstawowych danych wyniki muszą mieścić się w zakresie 0–1. Sprawdź również dane, w których jedna kolumna zawiera wyłącznie identyczne wartości; pokaż wynik tego testu. Zwróć pełny kod.

## Prompt 3 – Ranking i role
Cel: pełny ranking ze stabilnym sortowaniem oraz klasyfikacja postaci.

> Rozbuduj program o ranking wszystkich postaci, sortowany malejąco według obliczonej siły. W przypadku identycznych wyników zachowaj pierwotną kolejność postaci, stosując sortowanie stabilne NumPy.
>
> Dodaj automatyczne przypisywanie ról na podstawie statystyk przed normalizacją:
> - Szturmowiec: atak >= 35 oraz szybkość >= 12.
> - Obrońca: HP >= 120 oraz obrona >= 18.
> - Wszechstronny: pozostałe postacie.
>
> Jeżeli postać spełnia warunki obu ról, pierwszeństwo ma Szturmowiec. Wykorzystaj maski logiczne i np.select(), bez pętli przy przypisywaniu ról.
>
> Wyświetl ranking zawierający miejsce, nazwę postaci, rolę oraz siłę z dokładnością do trzech miejsc po przecinku. Zachowaj wcześniejsze funkcjonalności i testy. Zwróć pełny kod oraz wynik jego działania.

## Prompt 4 – Filtrowanie i statystyki
Cel: wybór postaci spełniających trzy warunki i statystyki kolumn.

> Rozbuduj program o filtrowanie postaci za pomocą masek logicznych NumPy. Wyświetl wyłącznie nazwy postaci, które jednocześnie spełniają trzy warunki: HP >= 100, szybkość >= 10 oraz obliczona siła >= 0.45. Zachowaj pierwotną kolejność postaci. Jeżeli żadna postać nie spełnia wymagań, wyświetl komunikat „Brak”.
>
> Dodaj statystyki całej grupy: minimum, średnią i maksimum osobno dla każdej z czterech kolumn oryginalnych danych. Wykorzystaj np.min(), np.mean() oraz np.max(). Wyświetl wyniki z dokładnością do jednego miejsca po przecinku.
>
> Nie zmieniaj wcześniejszych zasad obliczania siły, rankingu ani przypisywania ról. Zwróć pełny kod i wynik jego działania.

## Korekta 1 – po prompcie 4
Cel: zgodność formatu przy więcej niż jednej pasującej postaci.

> Popraw sposób wyświetlania wyników filtrowania. Jeżeli więcej niż jedna postać spełnia wymagania, ich nazwy powinny być wyświetlane w jednym wierszu, oddzielone przecinkiem i spacją. Zachowaj pierwotną kolejność oraz komunikat „Brak” dla pustego wyniku. Dodaj test sprawdzający, czy dla dwóch pasujących postaci A i E wyświetlany jest dokładnie tekst „A, E”. Zwróć poprawiony kod oraz wynik testu.

## Prompt 5 – Macierz pojedynków
Cel: obliczanie prawdopodobieństw i średnich szans wygranej.

> Rozbuduj program o macierz prawdopodobieństwa wygranej pojedynków pomiędzy wszystkimi postaciami. Wykorzystaj broadcasting NumPy do obliczenia różnic siły każdej pary postaci, bez zagnieżdżonych pętli. Prawdopodobieństwo wygranej postaci i z postacią j oblicz według wzoru P(i,j) = 1 / (1 + exp(-8 * (siła_i - siła_j))). Na przekątnej macierzy ustaw 0.5. Oblicz średnią szansę wygranej każdej postaci, pomijając pojedynek z samą sobą. Dodaj średnią szansę do rankingu, wyświetlając ją procentowo z dokładnością do jednego miejsca po przecinku. Dodaj automatyczne testy sprawdzające przekątną, sumę prawdopodobieństw przeciwnych pojedynków równą 1 oraz rozmiar macierzy 8 × 8. Zachowaj wszystkie wcześniejsze funkcjonalności, testy i wprowadzoną korektę filtrowania. Zwróć pełny kod programu, a nie tylko zmienione funkcje, oraz wynik jego działania.

## Prompt 6 – Walidacja i testy
Cel: odrzucanie niepoprawnych danych i kontrola przypadków brzegowych.

> Dodaj osobną funkcję walidacji danych wejściowych, wywoływaną przed rozpoczęciem obliczeń w funkcji main(). Funkcja powinna zgłaszać wyjątek ValueError, jeżeli:
> - tablica statystyk nie jest dwuwymiarowa;
> - liczba kolumn jest inna niż 4;
> - liczba wierszy nie odpowiada liczbie nazw postaci;
> - liczba postaci jest mniejsza niż 2;
> - nazwy postaci się powtarzają;
> - statystyki zawierają wartości ujemne, NaN lub nieskończoność.
>
> Wykorzystaj np.isfinite(), np.all(), np.any() oraz sprawdzanie wymiarów tablicy. Dodaj automatyczne testy każdego nieprawidłowego przypadku oraz poprawnych danych. Rozszerz test normalizacji o przypadek, w którym dwie kolumny mają stałe wartości. Sprawdź również działanie macierzy pojedynków dla trzech postaci o sile 0.1, 0.6 i 0.9. Zachowaj wszystkie wcześniejsze funkcjonalności i korektę filtrowania. Zwróć pełny kod programu oraz rzeczywiste wyniki testów.

## Prompt 7 – Eksport CSV
Cel: zapis wyników zgodnie z wymaganym formatem CSV.

> Rozbuduj program o eksport rankingu do pliku raport_postaci.csv. Wykorzystaj standardową bibliotekę csv oraz osobną funkcję zapisującą dane. Plik powinien mieć kodowanie UTF-8 z BOM (utf-8-sig), separator średnik i zawierać dokładnie pięć kolumn: Miejsce, Postać, Rola, Siła, Średnia szansa wygranej. Zapisuj postacie w kolejności rankingu, numerując miejsca od 1. Siłę zapisuj z dokładnością do czterech miejsc po przecinku, a średnią szansę wygranej jako procent z dwoma miejscami po przecinku. Plik powinien zawierać jeden nagłówek i osiem wierszy danych. Zapisuj plik automatycznie po uruchomieniu programu i wyświetl komunikat „Zapisano: raport_postaci.csv”. Zachowaj wszystkie wcześniejsze funkcjonalności i testy. Uruchom program, sprawdź zawartość CSV i udostępnij pełny plik Python oraz wygenerowany plik CSV.

## Korekta 2 – po prompcie 7
Cel: ograniczenie raportu do właściwych wyników i wykonywanie testów przed raportem.

> Uporządkuj końcowy raport programu. Testy automatyczne mają wykonywać się przed wygenerowaniem raportu i nie powinny wyświetlać informacji, jeżeli zakończyły się poprawnie. W przypadku niepowodzenia test ma zgłosić błąd. Podczas standardowego uruchomienia programu wyświetlaj wyłącznie ranking wszystkich postaci wraz z rolami, siłą i średnią szansą wygranej, następnie postacie spełniające wymagania filtrowania, statystyki grupy oraz komunikat o zapisaniu CSV. Nie wyświetlaj całej macierzy pojedynków, dodatkowych rankingów testowych ani osobnego podsumowania najsilniejszej postaci. Zachowaj wszystkie obliczenia, walidację, testy i eksport CSV. Uruchom poprawiony program i udostępnij kompletny kod Python, plik CSV oraz wynik działania.
