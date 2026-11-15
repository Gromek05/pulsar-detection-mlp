# Struktura projektu

- `notebooks/`: oryginalny eksperyment akademicki o identycznej zawartości, wraz z pierwotnymi założeniami dotyczącymi ścieżek.
- `data/`: publiczna instrukcja danych lokalnych w README.md. Oryginalne CSV — treningowy i testowy bez etykiet — pozostają na komputerze właściciela bez zmian i są ignorowane przez Git.
- `presentation/`: niezmieniona prezentacja; historyczne deklaracje nie stanowią dziennika wykonania.
- `src/pulsar_detection/data_processing.py`: ścisła walidacja kolejności nagłówków, wartości liczbowych i etykiet binarnych oraz potok imputacji i skalowania dopasowywany wyłącznie do części treningowej. Odczyt CSV i walidację dodano jawnie dla faktycznie dostarczonych danych.
- `src/pulsar_detection/model.py`: niezmieniona architektura MLP (wielowarstwowego perceptronu) z notebooka.
- `src/pulsar_detection/evaluation.py`: obliczanie metryk na podstawie prawdopodobieństw; dodaje kontrolę nieprawidłowych danych i wymaga dwóch klas do wyznaczenia ROC-AUC (pola pod krzywą ROC).
- `tests/`: sprawdzanie dostarczonych danych, nieprawidłowych wejść, izolacji przetwarzania, wymiarów i architektury modelu oraz znanych przykładów metryk; bez treningu modelu.
- `scripts/validate_notebook.py`: walidacja techniczna i wykonanie tymczasowych kopii, z opcjonalnym dostosowaniem wyłącznie wejścia.
- `results/`: dowody walidacji i zapis środowiska. Ignorowany `runs/` zawiera artefakty ponownego wykonania, a nie historyczne wyniki.
- `docs/`: metodyka, źródła historycznych wyników, kwestie praw i publikacji, rejestr zmian oraz manifest oryginalnych sum SHA-256.
- `pyproject.toml`: metadane pakietu, wykrywanie pakietów w src, opcjonalne grupy zależności i konfiguracja pytest.
- `requirements.txt`: wszystkie zależności udokumentowanej instalacji, w tym narzędzia notebooków i pytest; bez deklarowania historycznych wersji.

Nie dodano modułu wizualizacji: wykresy pozostają bezpośrednio w notebooku, bez istniejącej funkcji nadającej się do wydzielenia. Nie utworzono nowego programu treningowego; oryginalny notebook pozostaje eksperymentem. `__init__.py` jest poprawnym plikiem inicjalizacji pakietu Python (zamiast `init.py`). Nie utworzono LICENSE przy nieustalonych prawach do redystrybucji.
