"""System porównywania postaci RPG z wykorzystaniem NumPy."""

import csv
import numpy as np
from io import StringIO
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory


nazwy = np.array([
    "Wojownik", "Mag", "Łucznik", "Paladyn",
    "Łotrzyk", "Berserker", "Druid", "Strażnik"
])

# Kolumny: HP, atak, obrona, szybkość
statystyki = np.array([
    [120, 28, 18, 9],
    [75, 44, 6, 13],
    [95, 34, 10, 17],
    [140, 25, 22, 7],
    [80, 39, 8, 21],
    [110, 42, 7, 12],
    [105, 26, 15, 14],
    [155, 18, 26, 5]
], dtype=float)

wagi = np.array([0.20, 0.40, 0.25, 0.15], dtype=float)
kolumny = np.array(["HP", "Atak", "Obrona", "Szybkość"])


def waliduj_dane(nazwy, dane):
    """Sprawdza poprawność danych przed obliczeniami."""
    if dane.ndim != 2:
        raise ValueError("Statystyki muszą być dwuwymiarowe.")
    if dane.shape[1] != 4:
        raise ValueError("Statystyki muszą mieć dokładnie 4 kolumny.")
    if nazwy.ndim != 1:
        raise ValueError("Nazwy muszą być jednowymiarowe.")
    if dane.shape[0] != nazwy.size:
        raise ValueError("Liczba wierszy nie odpowiada liczbie nazw.")
    if nazwy.size < 2:
        raise ValueError("Potrzebne są co najmniej dwie postacie.")
    if np.unique(nazwy).size != nazwy.size:
        raise ValueError("Nazwy postaci nie mogą się powtarzać.")
    if not np.all(np.isfinite(dane)):
        raise ValueError("Statystyki nie mogą zawierać NaN ani nieskończoności.")
    if np.any(dane < 0):
        raise ValueError("Statystyki nie mogą być ujemne.")


def normalizuj_min_max(dane):
    minimum = np.min(dane, axis=0)
    maksimum = np.max(dane, axis=0)
    zakres = maksimum - minimum
    return np.divide(
        dane - minimum, zakres,
        out=np.zeros_like(dane, dtype=float),
        where=zakres != 0
    )


def oblicz_sile(dane, wagi):
    return normalizuj_min_max(dane) @ wagi


def przypisz_role(dane):
    hp, atak, obrona, szybkosc = dane.T
    szturmowiec = (atak >= 35) & (szybkosc >= 12)
    obronca = (hp >= 120) & (obrona >= 18)
    return np.select(
        [szturmowiec, obronca],
        ["Szturmowiec", "Obrońca"],
        default="Wszechstronny"
    )


def utworz_ranking(sily):
    return np.argsort(-sily, kind="stable")


def oblicz_macierz_pojedynkow(sily):
    roznice = sily[:, np.newaxis] - sily[np.newaxis, :]
    macierz = 1.0 / (1.0 + np.exp(-8.0 * roznice))
    np.fill_diagonal(macierz, 0.5)
    return macierz


def oblicz_srednie_szanse(macierz):
    n = macierz.shape[0]
    if n < 2:
        raise ValueError("Potrzebne są co najmniej dwie postacie.")
    return (np.sum(macierz, axis=1) - np.diag(macierz)) / (n - 1)


def wyswietl_wyniki(nazwy, sily):
    wyniki = np.char.add(
        np.char.add(nazwy, ": "), np.char.mod("%.4f", sily)
    )
    print("\n".join(wyniki))
    print(f"\nNajsilniejsza postać: {nazwy[np.argmax(sily)]}")
    print(f"Średnia siła: {np.mean(sily):.4f}")


def wyswietl_ranking(nazwy, role, sily, srednie_szanse):
    indeksy = utworz_ranking(sily)
    miejsca = np.arange(1, len(sily) + 1)
    ranking = np.char.add(np.char.mod("%d. ", miejsca), nazwy[indeksy])
    ranking = np.char.add(np.char.add(ranking, " | "), role[indeksy])
    ranking = np.char.add(np.char.add(ranking, " | "),
                          np.char.mod("%.3f", sily[indeksy]))
    ranking = np.char.add(np.char.add(ranking, " | "),
                          np.char.mod("%.1f%%", srednie_szanse[indeksy] * 100))
    print("=== RANKING POSTACI ===")
    print("Miejsce. Nazwa | Rola | Siła | Średnia szansa wygranej")
    print("-" * 60)
    print("\n".join(ranking))


def zapisz_ranking_csv(nazwy, role, sily, srednie_szanse,
                       plik="raport_postaci.csv"):
    """Zapisuje ranking do CSV w kodowaniu UTF-8 z BOM."""
    indeksy = utworz_ranking(sily)
    with open(plik, "w", encoding="utf-8-sig", newline="") as uchwyt:
        writer = csv.writer(uchwyt, delimiter=";")
        writer.writerow([
            "Miejsce", "Postać", "Rola", "Siła", "Średnia szansa wygranej"
        ])
        writer.writerows(zip(
            np.arange(1, len(indeksy) + 1),
            nazwy[indeksy],
            role[indeksy],
            np.char.mod("%.4f", sily[indeksy]),
            np.char.mod("%.2f%%", srednie_szanse[indeksy] * 100)
        ))


def test_eksportu_csv(plik, nazwy, role, sily, srednie_szanse):
    """Sprawdza kodowanie, strukturę i zawartość zapisanego raportu."""
    with open(plik, "rb") as uchwyt:
        assert uchwyt.read(3) == b"\xef\xbb\xbf"

    with open(plik, encoding="utf-8-sig", newline="") as uchwyt:
        wiersze = list(csv.reader(uchwyt, delimiter=";"))

    assert len(wiersze) == len(nazwy) + 1 == 9
    assert all(len(wiersz) == 5 for wiersz in wiersze)
    assert wiersze[0] == [
        "Miejsce", "Postać", "Rola", "Siła", "Średnia szansa wygranej"
    ]

    # Niezależne, stabilne sortowanie na potrzeby testu.
    indeksy = sorted(range(len(sily)), key=lambda i: -sily[i])
    oczekiwane = [
        [str(miejsce), str(nazwy[i]), str(role[i]),
         f"{sily[i]:.4f}", f"{srednie_szanse[i] * 100:.2f}%"]
        for miejsce, i in enumerate(indeksy, start=1)
    ]
    assert wiersze[1:] == oczekiwane


def wyswietl_macierz(nazwy, macierz):
    print("\n=== MACIERZ PRAWDOPODOBIEŃSTWA WYGRANEJ ===")
    print("Kolejność wierszy i kolumn: " + ", ".join(nazwy))
    print(np.array2string(macierz,
          formatter={"float_kind": lambda x: f"{x:.3f}"},
          max_line_width=120))


def filtruj_postacie(nazwy, dane, sily):
    maska = ((dane[:, 0] >= 100) & (dane[:, 3] >= 10) & (sily >= 0.45))
    return nazwy[maska]


def wyswietl_filtr(nazwy, dane, sily):
    wybrane = filtruj_postacie(nazwy, dane, sily)
    print("\n=== FILTROWANIE POSTACI ===")
    print(", ".join(wybrane) if wybrane.size > 0 else "Brak")


def oblicz_statystyki_grupy(dane):
    return np.min(dane, axis=0), np.mean(dane, axis=0), np.max(dane, axis=0)


def wyswietl_statystyki_grupy(dane):
    minimum, srednia, maksimum = oblicz_statystyki_grupy(dane)
    wiersze = np.char.ljust(kolumny, 12)
    wiersze = np.char.add(wiersze, np.char.mod("%10.1f", minimum))
    wiersze = np.char.add(wiersze, np.char.mod("%10.1f", srednia))
    wiersze = np.char.add(wiersze, np.char.mod("%10.1f", maksimum))
    print("\n=== STATYSTYKI GRUPY ===")
    print(f"{'Statystyka':<12}{'Minimum':>10}{'Średnia':>10}{'Maksimum':>10}")
    print("-" * 42)
    print("\n".join(wiersze))


def oczekuj_value_error(opis, nazwy_testowe, dane_testowe, komunikat):
    try:
        waliduj_dane(nazwy_testowe, dane_testowe)
    except ValueError as blad:
        assert str(blad) == komunikat, str(blad)
    else:
        raise AssertionError(f"{opis}: nie zgłoszono ValueError")


def test_walidacji():
    waliduj_dane(nazwy, statystyki)
    waliduj_dane(nazwy[:2], np.zeros((2, 4), dtype=float))

    oczekuj_value_error("Tablica 1D", nazwy, statystyki.ravel(),
                        "Statystyki muszą być dwuwymiarowe.")
    oczekuj_value_error("Tablica 3D", nazwy, statystyki[:, :, None],
                        "Statystyki muszą być dwuwymiarowe.")
    oczekuj_value_error("Trzy kolumny", nazwy, statystyki[:, :3],
                        "Statystyki muszą mieć dokładnie 4 kolumny.")
    oczekuj_value_error("Pięć kolumn", nazwy, np.zeros((8, 5)),
                        "Statystyki muszą mieć dokładnie 4 kolumny.")
    oczekuj_value_error("Nazwy 2D", nazwy[:, None], statystyki,
                        "Nazwy muszą być jednowymiarowe.")
    oczekuj_value_error("Niezgodna liczba wierszy", nazwy, statystyki[:-1],
                        "Liczba wierszy nie odpowiada liczbie nazw.")
    oczekuj_value_error("Zero postaci", nazwy[:0], statystyki[:0],
                        "Potrzebne są co najmniej dwie postacie.")
    oczekuj_value_error("Jedna postać", nazwy[:1], statystyki[:1],
                        "Potrzebne są co najmniej dwie postacie.")
    duplikaty = nazwy.copy()
    duplikaty[1] = duplikaty[0]
    oczekuj_value_error("Powtarzające się nazwy", duplikaty, statystyki,
                        "Nazwy postaci nie mogą się powtarzać.")
    # Każda nieprawidłowa wartość jest badana osobno.
    for wartosc, opis, komunikat in [
        (-1.0, "Wartość ujemna", "Statystyki nie mogą być ujemne."),
        (np.nan, "NaN", "Statystyki nie mogą zawierać NaN ani nieskończoności."),
        (np.inf, "+inf", "Statystyki nie mogą zawierać NaN ani nieskończoności."),
        (-np.inf, "-inf", "Statystyki nie mogą zawierać NaN ani nieskończoności.")
    ]:
        dane_testowe = statystyki.copy()
        dane_testowe[0, 0] = wartosc
        oczekuj_value_error(opis, nazwy, dane_testowe, komunikat)


def test_stalej_kolumny():
    dane = statystyki.copy()
    dane[:, 0] = 100.0
    znormalizowane = normalizuj_min_max(dane)
    sily = oblicz_sile(dane, wagi)
    role = przypisz_role(dane)
    macierz = oblicz_macierz_pojedynkow(sily)
    sprawdz_macierz(macierz, oblicz_srednie_szanse(macierz), len(nazwy))
    assert np.all(np.isin(role, ["Szturmowiec", "Wszechstronny"]))
    assert np.all(znormalizowane[:, 0] == 0)
    assert np.all(np.isfinite(sily))
    assert np.all((sily >= 0) & (sily <= 1))

    dane[:, 2] = 15.0
    wynik = normalizuj_min_max(dane)
    sily = oblicz_sile(dane, wagi)
    assert np.all(wynik[:, [0, 2]] == 0)
    assert np.all(np.isfinite(wynik))
    assert np.all(np.isfinite(sily))
    assert np.all((sily >= 0) & (sily <= 1))
    assert np.allclose(wynik[:, [1, 3]], normalizuj_min_max(statystyki)[:, [1, 3]])
    assert np.allclose(sily, wynik[:, 1] * 0.40 + wynik[:, 3] * 0.15)


def test_sortowania_stabilnego():
    sily = np.array([0.5, 0.8, 0.8, 0.3, 0.5])
    indeksy = utworz_ranking(sily)
    assert np.array_equal(indeksy, np.array([1, 2, 0, 4, 3]))


def test_priorytetu_rol():
    dane = np.array([[130, 40, 20, 15], [130, 25, 20, 8],
                     [90, 30, 10, 10]], dtype=float)
    role = przypisz_role(dane)
    assert np.array_equal(role, np.array(["Szturmowiec", "Obrońca", "Wszechstronny"]))


def test_filtrowania():
    nazwy_testowe = np.array(["A", "B", "C", "D", "E"])
    dane = np.array([[100, 30, 10, 10], [99, 30, 10, 10],
                     [100, 30, 10, 9], [100, 30, 10, 10],
                     [120, 30, 10, 15]], dtype=float)
    sily = np.array([0.45, 0.7, 0.7, 0.44, 0.8])
    wybrane = filtruj_postacie(nazwy_testowe, dane, sily)
    assert np.array_equal(wybrane, np.array(["A", "E"]))
    bufor = StringIO()
    with redirect_stdout(bufor):
        wyswietl_filtr(nazwy_testowe, dane, sily)
    assert bufor.getvalue() == "\n=== FILTROWANIE POSTACI ===\nA, E\n"
    brak_sily = np.zeros_like(sily)
    assert filtruj_postacie(nazwy_testowe, dane, brak_sily).size == 0
    bufor_brak = StringIO()
    with redirect_stdout(bufor_brak):
        wyswietl_filtr(nazwy_testowe, dane, brak_sily)
    assert bufor_brak.getvalue() == "\n=== FILTROWANIE POSTACI ===\nBrak\n"


def sprawdz_macierz(macierz, srednie, n):
    assert macierz.shape == (n, n)
    assert np.all(np.diag(macierz) == 0.5)
    assert np.allclose(macierz + macierz.T, 1.0, rtol=0, atol=1e-12)
    assert np.all(np.isfinite(macierz))
    assert np.all((macierz >= 0) & (macierz <= 1))
    maska = ~np.eye(n, dtype=bool)
    oczekiwane = np.mean(macierz[maska].reshape(n, n - 1), axis=1)
    assert np.allclose(srednie, oczekiwane, rtol=0, atol=1e-12)


def test_macierzy_pojedynkow():
    macierz = oblicz_macierz_pojedynkow(oblicz_sile(statystyki, wagi))
    sprawdz_macierz(macierz, oblicz_srednie_szanse(macierz), 8)

    sily = np.array([0.1, 0.6, 0.9])
    macierz = oblicz_macierz_pojedynkow(sily)
    srednie = oblicz_srednie_szanse(macierz)
    sprawdz_macierz(macierz, srednie, 3)
    oczekiwana = np.array([
        [0.5, 0.01798621, 0.00165880],
        [0.98201379, 0.5, 0.08317270],
        [0.99834120, 0.91682730, 0.5]
    ])
    assert np.allclose(macierz, oczekiwana, rtol=0, atol=1e-8)
    assert np.allclose(srednie, [0.00982250, 0.53259324, 0.95758425], rtol=0, atol=1e-8)


def uruchom_testy(nazwy, role, sily, srednie):
    """Wykonuje wszystkie testy bez komunikatów o sukcesie."""
    if not __debug__:
        raise RuntimeError("Uruchom program bez opcji -O, aby wykonać testy assert.")

    assert np.all(np.isfinite(sily)), "Siły muszą być skończone."
    assert np.all((sily >= 0) & (sily <= 1)), "Siły poza zakresem 0–1."

    test_walidacji()
    test_stalej_kolumny()
    test_sortowania_stabilnego()
    test_priorytetu_rol()
    test_filtrowania()
    test_macierzy_pojedynkow()

    # Test eksportu nie tworzy ani nie nadpisuje właściwego raportu.
    with TemporaryDirectory() as katalog:
        plik_testowy = Path(katalog) / "raport_postaci.csv"
        zapisz_ranking_csv(nazwy, role, sily, srednie, plik_testowy)
        test_eksportu_csv(plik_testowy, nazwy, role, sily, srednie)


def main():
    waliduj_dane(nazwy, statystyki)
    sily = oblicz_sile(statystyki, wagi)
    role = przypisz_role(statystyki)
    macierz = oblicz_macierz_pojedynkow(sily)
    srednie = oblicz_srednie_szanse(macierz)

    # Nie generuj raportu, jeśli którykolwiek test zgłosi błąd.
    uruchom_testy(nazwy, role, sily, srednie)

    wyswietl_ranking(nazwy, role, sily, srednie)
    wyswietl_filtr(nazwy, statystyki, sily)
    wyswietl_statystyki_grupy(statystyki)

    plik = "raport_postaci.csv"
    zapisz_ranking_csv(nazwy, role, sily, srednie, plik)
    print(f"\nZapisano: {plik}")


if __name__ == "__main__":
    main()
