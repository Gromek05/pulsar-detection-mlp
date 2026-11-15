# Dane wejściowe — wyłącznie lokalnie

Pliki `pulsar_data_train.csv` i `pulsar_data_test.csv` nie są publikowane. Wszystkie CSV są wykluczone przez `.gitignore`; oryginały pozostają bez zmian na komputerze właściciela.

Dane otrzymano od prowadzącego ćwiczenia „Podstawy sztucznej inteligencji” jako zmodyfikowany zbiór do projektu. Dokument zadania nie podaje pierwotnego źródła ani licencji na redystrybucję. Nie wskazujemy niezweryfikowanego adresu pobrania.

Osoba mająca legalny dostęp do tych danych powinna umieścić lokalne kopie w tym katalogu pod nazwami `pulsar_data_train.csv` i `pulsar_data_test.csv`. Wymagane są pliki rozdzielane przecinkami z ośmioma cechami oraz kolumną `target_class`; etykiety treningowe muszą być kompletne i binarne, a testowe w dostarczonym zbiorze są puste. Szczegóły cech i braków opisano w głównym README.

Bez tych plików nie można wykonać treningu, predykcji dla dostarczonych danych ani całego zestawu testów: test `test_supplied_data` wymaga obu CSV. Nie należy zastępować ich przypadkowym zbiorem i przypisywać mu udokumentowanych wyników.
