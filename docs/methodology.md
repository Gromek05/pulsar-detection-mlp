# Audyt metodyki

Głównym źródłem informacji o implementacji jest notebook: 44 komórki kodu i Markdown, bez zapisanych wyników wykonania. Importowane są pandas, NumPy, torch/torch.nn, Dataset/DataLoader, Matplotlib, seaborn, narzędzia podziału danych, przetwarzania, imputacji i metryk scikit-learn oraz os z biblioteki standardowej. TensorFlow nie jest wykorzystywany. MLP oznacza wielowarstwowy perceptron.

## Dane wejściowe i przygotowanie
Notebook wczytuje `train.csv` z `sep=";"`, a następnie pozycyjnie zmienia nazwy dziewięciu kolumn. Dostarczone pliki CSV mają inne nazwy i separator przecinkowy. Nawet po poprawieniu nazw plików oryginalny parser utworzyłby jedną kolumnę, co uniemożliwiłoby zmianę nazw. Skrypt wykonawczy dostosowuje wyłącznie te dwie rozbieżności. Oryginalny testowy CSV ma dziewięć kolumn i wszystkie 5,370 wartości docelowych puste; nie umożliwia obliczenia metryk ewaluacji.

Zbiór treningowy obejmuje 12,528 wierszy i osiem cech; liczebności klas wynoszą 11,375/1,153. Imputacja średnią uzupełnia brakującą kurtozę nadmiarową profilu (1,735), odchylenie standardowe DM-SNR (1,178) i skośność DM-SNR (625). Skrócone nazwy w notebooku używają określenia kurtoza dla kolumn opisanych jako kurtoza nadmiarowa. Nagłówki źródłowe określają znaczenie cech; pochodzenie danych poza dostarczonymi plikami nie zostało zweryfikowane.

Podział warstwowy wykorzystuje test_size=0.2, random_state=42: 10,022 przykładów treningowych i 2,506 walidacyjnych. Imputer i StandardScaler są dopasowywane wyłącznie do części treningowej; walidacja i opcjonalny test podlegają tylko transformacji. Nie stwierdzono wycieku informacji w przygotowaniu danych. Eksploracyjne zliczenia dla całego zbioru nie służą dopasowaniu parametrów przetwarzania.

## Model i uczenie
Model ma architekturę 8→32→16→1, BatchNorm po pierwszej warstwie liniowej, ReLU po każdej ukrytej warstwie liniowej oraz dropout 0.25/0.15. Łącznie zawiera 897 parametrów, w tym uczone parametry skali i przesunięcia BatchNorm. Dataset zwraca cechy float32 i etykiety o kształcie (N,1). DataLoader korzysta z partii po 64 przykłady; mieszanie danych jest włączone dla treningu i wyłączone dla walidacji.

Funkcją straty jest BCEWithLogitsLoss z pos_weight równym stosunkowi liczby negatywnych do pozytywnych przykładów treningowych; współczynnik uczenia Adam wynosi 0.001. Uczenie trwa maksymalnie 100 epok i monitoruje ważoną stratę walidacyjną. Early Stopping (wczesne zatrzymanie uczenia) następuje po 10 epokach bez poprawy. Ocena wykorzystuje model.eval i torch.no_grad. Sigmoid przekształca logity w prawdopodobieństwa; >=0.5 oznacza klasę 1.

## Ewaluacja i ograniczenia metodyczne
Metryki obejmują Accuracy (dokładność), Precision (precyzję), Recall (czułość), F1-score (średnią harmoniczną precyzji i czułości), raport klasyfikacji, macierz pomyłek i ROC-AUC (pole pod krzywą ROC). Wszystkie metryki oparte na etykietach dotyczą zbioru walidacyjnego, który jednocześnie steruje zatrzymaniem. Nie wolno przedstawiać ich jako niezależnej oceny testowej. Opcjonalny blok testowy eksportuje tylko prawdopodobieństwa i predykcje, bez wykorzystania etykiet lub dopasowywania przetwarzania.

`best_model_state = model.state_dict()` nie wykonuje głębokiej kopii tensorów. Kolejne aktualizacje optymalizatora mogą zmieniać zapisany najlepszy stan. W przyszłym poprawionym eksperymencie należy zastosować `copy.deepcopy(model.state_dict())`; celowo nie wprowadzono tej poprawki do eksperymentu historycznego. Ograniczenie dotyczy także metryk ponownego uruchomienia.

Ziarna losowości: NumPy 42 i torch.manual_seed(42), bez deterministycznych ustawień CUDA i bez zapisu historycznych wersji zależności. Losowość, platforma i zmiany pakietów ograniczają dokładną odtwarzalność. Nie zaimplementowano ponownego próbkowania, walidacji krzyżowej, optymalizacji progu ani porównań z innymi modelami. Prezentacja stanowi materiał historyczny, a nie zapis wykonania kodu.
