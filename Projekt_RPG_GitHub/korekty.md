# Dokumentacja korekt promptów

## Korekta 1 – format filtrowania (po prompcie 4)

W kodzie otrzymanym po prompcie 4 funkcja wyświetlająca filtr wykorzystywała `"\n".join(wybrane)`. Przy dwóch pasujących postaciach A i E oznaczało to wyświetlenie nazw w dwóch wierszach. Wersja B wymaga jednego wiersza z przecinkiem i spacją. Poprzedni test sprawdzał tablicę wynikową i pusty wynik, ale nie sprawdzał formatu dwóch nazw.

Dodatkowy prompt: Popraw sposób wyświetlania wyników filtrowania. Jeżeli więcej niż jedna postać spełnia wymagania, ich nazwy powinny być wyświetlane w jednym wierszu, oddzielone przecinkiem i spacją. Zachowaj pierwotną kolejność oraz komunikat „Brak” dla pustego wyniku. Dodaj test sprawdzający, czy dla dwóch pasujących postaci A i E wyświetlany jest dokładnie tekst „A, E”. Zwróć poprawiony kod oraz wynik testu.

Po korekcie model użył `", ".join(wybrane)` oraz testu z `StringIO` i `redirect_stdout`, który porównuje dokładny tekst konsoli. Przedstawiony wynik testu:

```text
=== FILTROWANIE POSTACI ===
A, E

=== FILTROWANIE POSTACI ===
Brak
Test filtrowania zakończony pomyślnie.
```

## Korekta 2 – raport końcowy (po prompcie 7)

Program przed korektą wyświetlał dodatkową sekcję siły, macierz pojedynków oraz wyniki testów (w tym rankingi testowe). Wersja B oblicza macierz i wykonuje testy, ale nie wyświetla ich szczegółów. Dodatkowo testy były wywoływane po wyświetleniu części raportu.

Dodatkowy prompt: Uporządkuj końcowy raport programu. Testy automatyczne mają wykonywać się przed wygenerowaniem raportu i nie powinny wyświetlać informacji, jeżeli zakończyły się poprawnie. W przypadku niepowodzenia test ma zgłosić błąd. Podczas standardowego uruchomienia programu wyświetlaj wyłącznie ranking wszystkich postaci wraz z rolami, siłą i średnią szansą wygranej, następnie postacie spełniające wymagania filtrowania, statystyki grupy oraz komunikat o zapisaniu CSV. Nie wyświetlaj całej macierzy pojedynków, dodatkowych rankingów testowych ani osobnego podsumowania najsilniejszej postaci. Zachowaj wszystkie obliczenia, walidację, testy i eksport CSV. Uruchom poprawiony program i udostępnij kompletny kod Python, plik CSV oraz wynik działania.

Po korekcie przesłana funkcja main() uruchamia testy przed wyświetleniem rankingu. Przedstawiony raport końcowy zawiera wyłącznie ranking, filtrowanie, statystyki i komunikat `Zapisano: raport_postaci.csv`. Model podał również wynik próby celowego błędu testu: przerwanie działania przed raportem i utworzeniem CSV.

Dowody pochodzą z odpowiedzi modelu w rozmowie, w której wykonywano kolejne prompty. Ostateczny plik Python i jego samodzielne uruchomienie należy zachować razem z projektem.

## Weryfikacja końcowa

Końcowy plik Python został uruchomiony niezależnie, wszystkie testy przeszły. Potwierdzono poprawny format A, E i Brak w testach programu oraz brak dodatkowych wydruków w rzeczywistym raporcie. Wymuszony błąd testu zatrzymał program przed raportem i eksportem w pustym katalogu.
