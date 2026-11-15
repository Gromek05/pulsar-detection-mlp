# Raport walidacji — 2026-11-15

## Testy
Polecenie: `.venv/bin/python -m pytest -v` (równoważne `python -m pytest -v` po aktywowaniu środowiska wirtualnego).

**18 testów zaliczonych w 28.52 sekundy**, Python 3.9.6, pytest 8.4.2 na macOS ARM64. Pełny zapis: [pytest.txt](pytest.txt). Testy nie wymagają trenowania modelu.

## Notebook
Walidacja oryginalnego schematu nbformat: **zaliczona**. Niezmieniona kopia wykonawcza: **niepowodzenie**, `FileNotFoundError: [Errno 2] No such file or directory: 'train.csv'`. Sama poprawa nazwy pliku nie wystarcza, ponieważ kod źródłowy zakłada również separator średnikowy. Dostarczone pliki są rozdzielane przecinkami. Pierwsze wykonanie w sandboxie zostało zablokowane przez `Operation not permitted` przy uruchamianiu kernela; zatwierdzone wykonanie poza tym ograniczeniem ujawniło właściwy błąd pliku.

Dostosowana kopia wykonawcza: **poprawne wykonanie wszystkich 23 komórek kodu**, w tym opcjonalnej predykcji dla wszystkich 5,370 dostarczonych wierszy testowych. Zmieniono wyłącznie nazwy plików wejściowych i separatory CSV. Architektura, ziarna losowości, parametry uczenia, obsługa zapisu stanu modelu i ewaluacja pozostały bez zmian. Nowy wykonany notebook i predykcje są przechowywane lokalnie w ignorowanym `results/runs/adapted/`. Oryginalnego notebooka nie zapisano ponownie.

### Nowe uruchomienie walidacyjne — odrębne od historycznych slajdów

Część treningowa: 10,022 przykładów (9,100 negatywnych, 922 pozytywne); walidacyjna: 2,506 (2,275 negatywnych, 231 pozytywnych). Waga klasy pozytywnej w treningu: 9.869848251342773. Early Stopping (wczesne zatrzymanie uczenia) nastąpiło po 46. epoce.

| Metryka walidacyjna | Zaobserwowana wartość |
| --- | ---: |
| Accuracy | 0.9749 |
| Precision dla pulsarów | 0.8387 |
| Recall dla pulsarów | 0.9004 |
| F1-score dla pulsarów | 0.8685 |
| ROC-AUC | 0.977 (zaokrąglona etykieta wygenerowanego wykresu ROC) |

Accuracy oznacza dokładność, Precision — precyzję, Recall — czułość, F1-score — średnią harmoniczną precyzji i czułości, a ROC-AUC — pole pod krzywą ROC. Wartości Precision, Recall, F1-score i Accuracy pochodzą z tekstowych wyników notebooka. AUC odczytano z dokładnością widoczną na wykresie; nie jest to deklaracja eksportu pełnej precyzji liczbowej. Zbiór walidacyjny służy także do wyboru momentu zatrzymania, a błąd referencji zapisywanego stanu modelu pozostaje obecny; nie są to niezależne metryki testowe. Puste etykiety uniemożliwiają obliczenie metryk testowych. Nowe wykresy pozostają w notebooku kopii wykonawczej i nie zostały wyeksportowane do historycznych wyników.

## Środowisko
Oryginalne metadane wskazują Python 3.13.5, lecz historyczne wersje zależności są nieznane. W rzeczywistej walidacji użyto Python 3.9.6, NumPy 2.0.2, pandas 2.3.3, PyTorch 2.8.0, scikit-learn 1.6.1, Matplotlib 3.9.4, seaborn 0.13.2, nbformat 5.10.4, nbclient 0.10.2 i ipykernel 6.31.0. [environment.txt](environment.txt) zawiera zapis zainstalowanego środowiska, w tym opcjonalne narzędzia notebooków. Jest to nowe środowisko walidacyjne, a nie odzyskany historyczny plik blokujący wersje.

Dostarczony pip 21.2.4 początkowo odrzucił instalację edytowalną projektu opartego wyłącznie na pyproject. Instrukcja instalacji uwzględnia teraz najpierw aktualizację pip; narzędzia budowania zaktualizowano w lokalnym środowisku. Instalacja sieciowa i uruchomienie kernela wymagały jawnej zgody na wyjście poza ograniczenia sandboxa.

## Integralność i publikacja
Wszystkie cztery sumy SHA-256 odpowiadają manifestowi sprzed przeniesienia: [integrity.txt](integrity.txt). Oryginały mają 25,485 bajtów (notebook), 1,300,523 bajtów (treningowy CSV), 541,632 bajty (testowy CSV) i 4,073,838 bajtów (prezentacja).

Git jest zainstalowany; GitHub CLI (`gh`) jest niedostępne. Nowe lokalne repozytorium na gałęzi `main` odizolowuje ten folder od wcześniejszego repozytorium nadrzędnego. Nie skonfigurowano remote, nie utworzono commita ani nie publikowano. CSV zawierają liczbowe cechy sygnału i binarne lub puste etykiety, bez widocznych kolumn osobowych. Notebook zawiera przypisanie autorstwa. Decyzje o licencji i pochodzeniu materiałów pozostają nierozstrzygnięte; niniejszy raport nie stanowi zgody na publikację.

Końcowa weryfikacja pakietu: instalacja edytowalna powiodła się po aktualizacji narzędzi budowania; `pip check` zgłasza **No broken requirements found**. Import `pulsar_detection` wskazuje pakiet w `src/` tego projektu.
