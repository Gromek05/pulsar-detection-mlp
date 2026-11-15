# Rejestr zmian

Cztery oryginały przeniesiono bez przepisywania: notebook → `notebooks/`, oba CSV → `data/`, prezentacja → `presentation/`. Sumy SHA-256 sprzed przeniesienia zapisano w `original_sha256.json`; końcowe sprawdzenie znajduje się w `results/integrity.txt`.

Dodano README, requirements, pyproject, gitignore; trzy merytoryczne moduły Python do ponownego wykorzystania i plik inicjalizacji pakietu; trzy pliki pytest; skrypt walidacji kopii wykonawczej; dokumentację metodyki, wyników, struktury, praw i publikacji oraz zmian; dowody walidacji i zapis środowiska w results.

Nie zmieniono parametrów eksperymentu, wartości danych, oryginalnych wyników ani slajdów. Dostosowanie wejścia w kopiach wykonawczych obejmuje nazwy plików i separator, ponieważ oba elementy są niezbędne do odczytu dostarczonych CSV. Błąd zapisu stanu modelu udokumentowano i zachowano. Nie dodano osobnego modułu wizualizacji ani LICENSE z powodów opisanych w project_structure.md. Przygotowano lokalne, odizolowane repozytorium Git w granicach uprawnień systemu plików; nie wymagano ani nie wykonano konfiguracji remote, commita, push ani tworzenia repozytorium GitHub.

Pliki potwierdzające wykonane kontrole: `results/pytest.txt`, `results/integrity.txt`, `results/environment.txt`, `results/notebook-original.txt`, `results/notebook-adapted.txt`, `results/install-build-tools.txt`, `results/install-jupyterlab.txt`, `results/install-package.txt` oraz `results/validation.md`. `docs/file_inventory.txt` wylicza przygotowane pliki źródłowe i dokumentacyjne. Lokalne środowisko wirtualne, pamięci podręczne Python, metadane budowania pakietu i wykonania notebooka są ignorowane.

Końcowa kontrola jakości: README porównuje historyczne metryki prezentacji z wynikami nowej walidacji, wskazuje brak niezależnej ewaluacji na oznaczonym zbiorze testowym oraz precyzuje polecenia uruchamiane z katalogu głównego i generowane ścieżki bezwzględne. Gitignore wyklucza teraz pliki tymczasowe edytorów, lokalne warianty środowiska, logi instalacji, szczegółowy ślad pierwotnego błędu i opcjonalne eksporty predykcji. Oryginalne artefakty eksperymentu i kod modelu nie zostały zmienione. Logi instalacji i pełny ślad błędu pozostają lokalnie; udostępniono zamiast niego przenośne podsumowanie nieudanego wykonania notebooka.

## Polska wersja dokumentacji

Przetłumaczono dokumentację, komentarze konfiguracyjne oraz docstringi nowych modułów i skryptu. Zachowano identyfikatory, komunikaty interfejsu, polecenia, ścieżki, wersje, metryki i historyczne zapisy wykonania. Testy nie zawierały komentarzy ani docstringów wymagających tłumaczenia. W publication.md zapisano polski opis do późniejszego wykorzystania na GitHubie. Nie przeprowadzono ponownego treningu ani publikacji. Wyniki kontroli tłumaczenia podano w końcowym raporcie.

## Aktualizacja: publikacja bez CSV

Na życzenie właściciela wykluczono wszystkie CSV z publikacji przez `.gitignore`. Oryginalne dane pozostają lokalnie bez zmian. Wcześniejsze opisy czterech oryginałów dotyczą lokalnego projektu; aktualna lista pierwszego commita nie obejmuje CSV. W `data/README.md` i głównym README opisano brak danych w publicznym repozytorium oraz wymóg ich dostarczenia do pełnych testów i wykonania notebooka. Prawa do kodu i grafik prezentacji nadal wymagają potwierdzenia. Nie publikowano projektu.

## Potwierdzenie pochodzenia grafik prezentacji

Grafiki w prezentacji `presentation/pulsar_presentation.pptx` zostały, zgodnie z oświadczeniem właściciela projektu, wygenerowane z wykorzystaniem AI (ChatGPT, OpenAI), a nie pobrane z zewnętrznych stron internetowych. Właściciel potwierdził zamiar publikacji oryginalnej prezentacji bez zmian. Informacja ta dokumentuje pochodzenie grafik wskazane przez właściciela; nie stanowi niezależnej weryfikacji praw do wszystkich elementów materiału.

Przed publikacją ponownie sprawdzono listę kandydatów do commita: nie zawiera plików CSV. Oryginalna prezentacja, notebook i oba CSV pozostają bez zmian. Nie konfigurowano remote i nie publikowano. Adres docelowy wymaga wskazania konta GitHub przez właściciela; uprawnienia do publikacji kodu nadal wymagają jego potwierdzenia.

## Potwierdzenie właściciela i docelowe konto

Właściciel projektu (konto GitHub `Gromek05`) potwierdził prawo do publicznego udostępnienia notebooka i pozostałego kodu. Projekt powstał na potrzeby akademickie; według jego oświadczenia nie są mu znane ograniczenia publikacji. Grafiki prezentacji wygenerowano w ChatGPT. CSV mają pozostać wyłącznie lokalnie. Docelowy adres nowego publicznego repozytorium: https://github.com/Gromek05/pulsar-detection-mlp. Jest to adres planowany; samo jego wskazanie nie oznacza utworzenia repozytorium. Pierwszy push wymaga osobnego ostatecznego zatwierdzenia adresu i listy plików przez właściciela. Nie dodano licencji.
