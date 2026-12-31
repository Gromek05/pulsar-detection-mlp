# Pulsar Detection Using a Neural Network

## English Overview

An academic machine learning project focused on binary classification of pulsar candidates using a Multi-Layer Perceptron (MLP) implemented in PyTorch.

### Project Scope

- Astronomical data analysis
- Data preprocessing and feature standardization
- Imbalanced binary classification
- Neural network training
- Model evaluation and visualization
- Testing of supporting Python modules

### Technologies

Python, PyTorch, NumPy, pandas, scikit-learn, Matplotlib, seaborn, Jupyter Notebook and pytest.

### Validation Results

| Metric | Value |
|---|---:|
| Accuracy | 97.49% |
| Precision | 83.87% |
| Recall | 90.04% |
| F1-score | 86.85% |
| ROC-AUC | Approximately 0.977 |

These results were obtained during a subsequent execution of the original experiment with adapted data input. They represent validation performance, not independent test performance.

The original datasets are not included in this repository because redistribution rights have not been confirmed.

Full methodology, experimental results, reproducibility instructions and limitations are documented in Polish below.

---

# Wykrywanie pulsarów za pomocą sieci MLP

## Cel projektu
Akademicki projekt klasyfikacji binarnej wykorzystujący MLP (Multi-Layer Perceptron, wielowarstwowy perceptron) w bibliotece PyTorch do rozróżniania kandydatów na pulsary (1) i sygnałów niepochodzących od pulsarów (0). Oryginalny polski notebook i prezentacja zostały zachowane bez zmiany zawartości. Moduły pomocnicze w Pythonie uzupełniają eksperyment i umożliwiają ponowne wykorzystanie wybranych elementów.

## Sformułowanie problemu
Przeglądy radiowe dostarczają licznych sygnałów wymagających oceny. Automatyczne porządkowanie kandydatów może ograniczyć nakład pracy związany z ręczną analizą. Recall (czułość) określa udział wykrytych rzeczywistych pulsarów, a Precision (precyzja) — udział rzeczywistych pulsarów wśród wskazań modelu. Obie miary należy analizować łącznie, ponieważ fałszywe alarmy również wymagają weryfikacji.

## Dane astronomiczne

**Wersja publiczna nie zawiera plików CSV.** Dane otrzymano od prowadzącego ćwiczenia „Podstawy sztucznej inteligencji”; nie potwierdzono warunków ich redystrybucji. Oryginały pozostają lokalnie, a `.gitignore` wyklucza wszystkie CSV. Zestawienie poniżej opisuje dane użyte w eksperymencie, a nie pliki dostępne do pobrania z repozytorium. [Instrukcja danych lokalnych](data/README.md) wyjaśnia wymagania.
Dostarczone pliki CSV rozdzielane przecinkami zawierają osiem cech liczbowych: średnią, odchylenie standardowe, kurtozę nadmiarową i skośność zintegrowanego profilu oraz te same cztery statystyki krzywej DM-SNR (zależności stosunku sygnału do szumu od miary dyspersji). W oryginalnych nagłówkach zachowano początkowe spacje. Skróty `kurt_ip` i `kurt_dm` w notebooku oznaczają **kurtozę nadmiarową**.

| Plik | Liczba wierszy | Etykiety |
| --- | ---: | --- |
| `data/pulsar_data_train.csv` | 12,528 | 11,375 sygnałów niepochodzących od pulsarów; 1,153 pulsary (9.20%) |
| `data/pulsar_data_test.csv` | 5,370 | Brak wszystkich etykiet; możliwe wyłącznie predykcje |

Braki cech w zbiorze treningowym: kurtoza nadmiarowa zintegrowanego profilu — 1,735; odchylenie standardowe DM-SNR — 1,178; skośność DM-SNR — 625. W zbiorze testowym jest ich odpowiednio 767, 524 i 244. Pozostałe kolumny cech nie zawierają braków. Nie dostarczono informacji o pochodzeniu danych ani warunkach ich redystrybucji. Kolumny liczbowe nie zawierają oczywistych danych osobowych; właściciel musi jednak potwierdzić prawa do udostępniania zbioru.

## Metodyka i przygotowanie danych
Notebook stosuje warstwowy podział danych 80/20 (`random_state=42`), imputację średnią i standaryzację przez StandardScaler, dopasowane wyłącznie do części treningowej, a następnie uczenie w minipartiach. Waga klasy pozytywnej jest stosunkiem liczby przykładów negatywnych do pozytywnych w części treningowej. Optymalizator Adam wykorzystuje współczynnik uczenia 0.001, ważoną funkcję straty BCEWithLogitsLoss i partie po 64 przykłady. Uczenie trwa maksymalnie 100 epok; Early Stopping (wczesne zatrzymanie uczenia) ma parametr cierpliwości równy 10. Zbiór walidacyjny służy zarówno do zatrzymania uczenia, jak i obliczania raportowanych metryk. Dostarczony nieoznaczony zbiór testowy pozwala uzyskać predykcje, lecz nie końcowe metryki testowe.

## Architektura sieci neuronowej MLP
`8 → Linear(32) → BatchNorm1d(32) → ReLU → Dropout(0.25) → Linear(16) → ReLU → Dropout(0.15) → Linear(1)`.
Model ma 897 parametrów i zwraca logity. Batch Normalization normalizuje aktywacje, a Dropout losowo wyłącza część aktywacji podczas uczenia. W predykcji stosowana jest funkcja sigmoid i próg 0.5.

## Technologie
Python, PyTorch, NumPy, pandas, scikit-learn, Matplotlib i seaborn; Jupyter do obsługi notebooków oraz pytest do testowania modułów pomocniczych. Historyczne wersje bibliotek są nieznane. Metadane notebooka wskazują Python 3.13.5, ale nie stanowią kompletnego zapisu środowiska.

## Ocena modelu
Stosowane miary to Accuracy (dokładność), Precision, Recall, F1-score (średnia harmoniczna Precision i Recall) oraz ROC-AUC (pole pod krzywą ROC, opisujące zdolność rozróżniania klas przy różnych progach). Ocena obejmuje także raport klasyfikacji i macierz pomyłek. Wykresy przedstawiają liczebności klas, funkcję straty, macierz pomyłek i krzywą ROC. Testy sprawdzają moduły pomocnicze bez trenowania modelu.

## Wyniki klasyfikacji
Oryginalny notebook **nie zawiera zapisanych wyników wykonania**. Obrazy w prezentacji wskazują przybliżone ROC-AUC 0.96 oraz Precision 0.87, Recall 0.81 i F1-score 0.84 dla pulsarów. Są to historyczne wartości z prezentacji, których nie potwierdzają zapisane wyniki notebooka. Osobna kopia wykonawcza została uruchomiona w całości po dostosowaniu nazw plików wejściowych i separatorów CSV. Uzyskano następujące **nowe wyniki walidacyjne**, bez zmiany modelu ani parametrów uczenia:

| Metryka | Historyczna prezentacja | Ponowne uruchomienie — walidacja |
| --- | ---: | ---: |
| Precision dla pulsarów | 0.87 | 0.8387 |
| Recall dla pulsarów | 0.81 | 0.9004 |
| F1-score dla pulsarów | 0.84 | 0.8685 |
| ROC-AUC | ≈0.96 | ≈0.977 |

Ponowne uruchomienie zakończyło uczenie po 46 epokach, uzyskując Accuracy 0.9749 na zbiorze walidacyjnym. Wartość AUC jest zaokrąglona zgodnie z etykietą wygenerowanego wykresu. **Nie przeprowadzono niezależnej ewaluacji na oznaczonym zbiorze testowym**: walidacja służy także do Early Stopping, a dostarczony testowy CSV nie ma etykiet. Nadal obowiązuje opisane niżej ograniczenie zapisu stanu modelu. Szczegóły i ograniczenia znajdują się w [opisie wyników](docs/results.md) oraz [raporcie walidacji](results/validation.md).

## Struktura repozytorium
```text
.
├── README.md                       # Opis projektu i instrukcja uruchomienia
├── requirements.txt                # Lista wymaganych bibliotek Python
├── pyproject.toml                  # Konfiguracja projektu i pakietu Python
├── .gitignore                      # Pliki i foldery pomijane przez Git
│
├── notebooks/
│   └── detekcja_pulsarow_MLP_notebook.ipynb  # Oryginalny notebook z eksperymentem
│
├── data/
│   └── README.md                   # Opis danych i sposób ich przygotowania
│
├── presentation/
│   └── pulsar_presentation.pptx     # Prezentacja projektu i wyników
│
├── src/
│   └── pulsar_detection/
│       ├── __init__.py             # Inicjalizacja pakietu Python
│       ├── data_processing.py      # Wczytywanie i przetwarzanie danych
│       ├── model.py                # Architektura sieci neuronowej MLP
│       └── evaluation.py           # Obliczanie metryk i ocena modelu
│
├── tests/
│   ├── test_data_processing.py     # Testy przetwarzania danych
│   ├── test_model.py               # Testy architektury modelu
│   └── test_evaluation.py          # Testy metryk i ewaluacji
│
├── scripts/
│   └── validate_notebook.py        # Skrypt sprawdzający poprawność notebooka
│
├── results/                        # Wyniki testów i walidacji projektu
│
└── docs/                           # Dokumentacja techniczna i metodologia
```
Zakres odpowiedzialności katalogów opisano w [dokumentacji struktury](docs/project_structure.md). Nie dodano LICENSE do czasu weryfikacji praw; MIT jest propozycją wyłącznie dla kodu, do którego właściciel ma odpowiednie uprawnienia.

## Instalacja

Przed pełnym uruchomieniem testów należy dostarczyć oba lokalne CSV zgodnie z instrukcją w `data/README.md`. Bez nich test `test_supplied_data` zakończy się błędem braku plików; pozostałe testy można uruchomić poleceniem `python -m pytest -v -k "not test_supplied_data"`.
Poniższe polecenia należy wykonać w katalogu głównym repozytorium. Walidację przeprowadzono w Python 3.9.6; historycznego środowiska notebooka nie odtworzono.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
python -m pytest -v
```
`requirements.txt` obejmuje zależności potrzebne do działania projektu, notebooków i testów. Dodatkowe grupy zależności pakietu rozdzielają opcjonalne narzędzia notebooków i testów: `pip install -e '.[notebook,test]'`. Brak sztywnych wersji w wymaganiach zapobiega sugerowaniu, że odzyskano historyczne środowisko; stan środowiska walidacyjnego zapisano osobno.

## Uruchomienie

Wykonanie notebooka wymaga lokalnych danych, których nie zawiera publiczne repozytorium.
Oryginalny notebook oczekuje `train.csv`, `test.csv` i separatorów średnikowych, co nie odpowiada dostarczonym danym. Można go przeglądać bez zmian, jednak bezpośrednie wykonanie zakończy się błędem. Należy uruchomić **kopię wykonawczą**, dostosowując wyłącznie wejście:

```bash
python scripts/validate_notebook.py --adapt-inputs
```
Skrypt sprawdza format notebooka, korzysta z tymczasowego katalogu roboczego i zapisuje nowe wyniki wyłącznie w `results/runs/adapted/` (ignorowanym przez Git). Kopię można otworzyć do przeglądania poleceniem `jupyter lab results/runs/adapted/executed.ipynb`. Wygenerowana kopia zawiera bezwzględne ścieżki wejściowe właściwe dla komputera, na którym powstała; po przeniesieniu lub sklonowaniu repozytorium należy ponownie wygenerować ją skryptem. Interaktywne wykonanie opcjonalnej komórki predykcji może zapisać `predictions_test.csv` w katalogu roboczym notebooka; plik ten jest ignorowany przez Git. Oryginalny błąd można odtworzyć osobno: `python scripts/validate_notebook.py`.

Przykład wykorzystania modułów pomocniczych:

```python
from pulsar_detection.data_processing import load_data, make_preprocessor
from sklearn.model_selection import train_test_split
X, y = load_data("data/pulsar_data_train.csv")
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)
preprocessor = make_preprocessor()
X_train_scaled = preprocessor.fit_transform(X_train)
X_val_scaled = preprocessor.transform(X_val)
```

## Odtwarzalność
Ziarna losowości NumPy i PyTorch mają wartość 42. Jeśli CUDA jest dostępna, zostaje wybrana; w przeciwnym razie używany jest CPU. MPS nie jest wybierane. Nie skonfigurowano algorytmów deterministycznych ani ustawień deterministyczności CUDA, dlatego identyczne wyniki na różnych urządzeniach i wersjach bibliotek nie są gwarantowane. Nie dostarczono oryginalnego pliku blokującego wersje zależności ani zapisanego wytrenowanego modelu. Sumy kontrolne oryginałów można porównać z [manifestem](docs/original_sha256.json).

## Ograniczenia eksperymentu
Ten sam zbiór walidacyjny służy do wyboru momentu zatrzymania i oceny jakości, więc nie stanowi niezależnego zbioru do końcowej ewaluacji. `best_model_state = model.state_dict()` zapisuje referencje do tensorów zamiast ich niezmiennej kopii; odtworzenie może zatem przywrócić stan końcowy zamiast stanu z najlepszej epoki. Oryginał pozostaje niezmieniony. Brakuje niezależnej ewaluacji na oznaczonym zbiorze zewnętrznym, walidacji krzyżowej i przedziałów ufności. Warunki licencjonowania danych nie zostały ustalone.

## Proponowane kierunki rozwoju
Poniższe propozycje nie są zrealizowanymi eksperymentami: poprawienie kopiowania stanu modelu w osobno udokumentowanym eksperymencie, wykorzystanie niezależnego oznaczonego zbioru, walidacja krzyżowa, klasyfikatory bazowe, krzywe Precision–Recall, dobór progu decyzyjnego oraz porównanie metod obsługi niezbalansowanych klas.

## Licencja i publikacja

Grafiki w prezentacji `presentation/pulsar_presentation.pptx` zostały, zgodnie z oświadczeniem właściciela projektu, wygenerowane z wykorzystaniem AI (ChatGPT, OpenAI), a nie pobrane z zewnętrznych stron internetowych. Właściciel potwierdził zamiar publikacji oryginalnej prezentacji bez zmian. Informacja ta dokumentuje pochodzenie grafik wskazane przez właściciela; nie stanowi niezależnej weryfikacji praw do wszystkich elementów materiału.

Oba dostarczone CSV pozostają wyłącznie lokalnie i nie są przeznaczone do publikacji.

Właściciel potwierdził prawo do publicznego udostępnienia kodu oraz zamiar publikacji prezentacji z grafikami wygenerowanymi w ChatGPT. CSV pozostają lokalnie i nie są publikowane. Pierwsze wysłanie plików do GitHuba wymaga ostatecznego zatwierdzenia adresu i listy plików. Repozytorium nie udziela obecnie licencji. Szczegóły zawierają [instrukcja publikacji](docs/publication.md) i [rejestr zmian](docs/changes.md).
