# Końcowa kontrola jakości — 2026-11-15

Wszystkie dziesięć wymaganych kontroli wykonano lokalnie; nie publikowano ani nie dodawano plików do indeksu Git.

1. README jest odpowiedni do portfolio ML: zawiera konkretny zakres, zweryfikowaną architekturę, odtwarzalne polecenia, rzetelne źródła wyników i ograniczenia. Dodano bezpośrednie porównanie historycznych metryk slajdów z nowymi metrykami walidacyjnymi. ML oznacza uczenie maszynowe.
2. Względne linki README i dokumentacji działają. Polecenia instalacji i użycia odnoszą się do katalogu głównego repozytorium. Środowisko nie ma niespójnych zależności. Sprawdzono przykład modułu pomocniczego i pomoc walidatora. Nie powtarzano wcześniej zweryfikowanego pełnego wykonania notebooka, ponieważ kontrola nie zmienia kodu eksperymentu ani danych wejściowych. Wygenerowany notebook zawiera ścieżki bezwzględne właściwe dla komputera; README wyjaśnia odtworzenie kopii po sklonowaniu lub przeniesieniu.
3. Reguły ignorowania sprawdzono poleceniem git check-ignore: .DS_Store w katalogu głównym i podkatalogach, środowisko wirtualne, pamięci podręczne Python, pliki tymczasowe edytorów, lokalne pliki środowiska, nowe wykonania eksperymentów, logi instalacji, szczegółowy ślad błędu i eksporty predykcji są wykluczone. Cztery oryginalne pliki źródłowe są uwzględnione.
4. Przejrzano pliki kandydujące do commita. Podstawowe skanowanie tekstu nie wykryło wzorców danych uwierzytelniających; walidacja liczbowa obu CSV wykazała wyłącznie wartości liczbowe lub puste. Przypisanie autorstwa w notebooku jest częścią źródła wymagającą świadomości właściciela. Lokalne logi diagnostyczne zawierają lokalne ścieżki, lecz bez wykrytych danych uwierzytelniających; szczegółowe artefakty instalacji i ślady błędów są wykluczone. Kontrola nie ustala praw do obrazów ani danych osób trzecich.
5. Cztery sumy SHA-256 oryginałów odpowiadają manifestowi sprzed przeniesienia, obejmując niezmieniony notebook, prezentację i oba CSV.
6. python -m pytest -v w .venv: **18 testów zaliczonych w 2.20s**. pip check: **No broken requirements found**.
7. README jawnie porównuje wartości z prezentacji z nową walidacją kopii wykonawczej i identyfikuje je jako odrębne wyniki.
8. README oraz dokumentacja metodyki i wyników wyraźnie stwierdzają, że walidacja steruje także Early Stopping (wczesnym zatrzymaniem uczenia) i nie ma niezależnej ewaluacji na oznaczonym zbiorze testowym. Etykiety dostarczonego testu są puste.
9. git rev-parse --show-toplevel wskazuje katalog projektu. .git jest samodzielnym katalogiem, bez remote, commondir, alternatywnych magazynów obiektów i konfiguracji submodułów. Lokalna konfiguracja Git zawiera wyłącznie ustawienia core. Podczas kontroli nie wykonano zapisów w Git.
10. Dokładna lista kandydatów do pierwszego commita znajduje się w first_commit_files.txt; wygenerowano ją przez git ls-files --cached --others --exclude-standard, bez dodawania plików do indeksu.

Wniosek techniczny: projekt jest gotowy do przeglądu przed publikacją, z uwzględnieniem udokumentowanych ograniczeń naukowych. Oryginalny model, dane i wyniki eksperymentu nie zostały zmienione. Poprawiono jedynie README, reguły ignorowania i dokumentację kontroli.

Decyzje właściciela przed publikacją: potwierdzenie praw do kodu, pracy akademickiej i wkładu współautorów; ustalenie pochodzenia danych i zasad redystrybucji; potwierdzenie praw do grafik prezentacji i zamierzonego przypisania autorstwa; następnie wybór licencji (MIT proponowana tylko dla kodu z potwierdzonymi prawami), widoczności repozytorium i jednoznaczna zgoda na publikację. Nie utworzono fikcyjnego oświadczenia licencyjnego.

## Kontrola polskiej wersji dokumentacji

Po tłumaczeniu ponownie sprawdzono odnośniki i sumy SHA-256: wszystkie linki działają, a 4/4 oryginały są identyczne. Porównanie składni Python bez docstringów potwierdziło brak zmian logiki. `python -m pytest -v` w .venv: **18 testów zaliczonych w 2.37s**. Nie powtarzano treningu. Pełna lista zmienionych plików i zakres kontroli znajdują się w [raporcie końcowym](final_report.md).

## Aktualizacja: publikacja bez CSV

Na życzenie właściciela wykluczono wszystkie CSV z publikacji przez `.gitignore`. Oryginalne dane pozostają lokalnie bez zmian. Wcześniejsze opisy czterech oryginałów dotyczą lokalnego projektu; aktualna lista pierwszego commita nie obejmuje CSV. W `data/README.md` i głównym README opisano brak danych w publicznym repozytorium oraz wymóg ich dostarczenia do pełnych testów i wykonania notebooka. Prawa do kodu i grafik prezentacji nadal wymagają potwierdzenia. Nie publikowano projektu.
