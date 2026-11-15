# Wyniki i ich źródła

## Historyczny notebook
Żadna komórka kodu nie zawiera zapisanych wyników wykonania. Brakuje zapisanego dziennika uczenia, raportu liczbowego, stanu wytrenowanego modelu i osadzonych wykresów eksperymentalnych, które można byłoby odzyskać. Wnioski opisowe przedstawiają zamierzone działanie; nie potwierdzają poprawnego wykonania kodu.

## Historyczna prezentacja
Slajdy są obrazami rastrowymi osadzonymi w PPTX, dlatego samo wydobycie tekstu XML nie ujawnia ich treści. Wizualna analiza osadzonych obrazów metryk i krzywej ROC wskazuje:

| Metryka | Sygnał niepochodzący od pulsara | Pulsar | Średnia ważona |
| --- | ---: | ---: | ---: |
| Precision | 0.97 | 0.87 | 0.95 |
| Recall | 0.99 | 0.81 | 0.97 |
| F1 | 0.98 | 0.84 | 0.95 |

Precision oznacza precyzję, Recall — czułość, a F1-score — ich średnią harmoniczną. Obraz ROC podaje około AUC=0.96; ROC-AUC to pole pod krzywą ROC. Obraz rozkładu klas pokazuje 90.6%/9.4%, co różni się od 90.80%/9.20% w dostarczonym treningowym CSV. Liczebności ocenianych klas, predykcje i dokładne pochodzenie liczb z prezentacji są niedostępne; nie należy przypisywać ich obecnemu podziałowi CSV ani rekonstruować na ich podstawie macierzy pomyłek. Niektóre zaokrąglone średnie ważone mogą być niespójne z dostarczonymi proporcjami klas. Krzywe straty są ilustracyjnym materiałem historycznym; nie dostarczono odpowiadających im tablic wartości.

Recall dla pulsarów równe 0.81 oznaczałoby wykrycie około 81% rzeczywistych pulsarów w ocenianej populacji i pominięcie około 19%. Precision dotyczy poprawności wskazań i należy je interpretować łącznie z Recall. ROC-AUC opisuje porządkowanie przykładów przy różnych progach; nie określa Recall dla progu 0.5 ani niezależnej jakości testowej.

## Ponowne uruchomienie i walidacja
Szczegóły zawiera [raport wykonania i testów](../results/validation.md). Poprawne wykonanie dostosowanej kopii stanowi **nowe uruchomienie walidacyjne**, odrębne od historycznych wartości ze slajdów. Zachowuje oryginalną architekturę, ziarna losowości, funkcję straty, parametry uczenia i ograniczenie zapisu stanu modelu. Nieoznaczony plik testowy nie umożliwia zweryfikowania testowej Accuracy ani ROC-AUC. Wygenerowane artefakty są przechowywane w ignorowanym `results/runs/`, nigdy w oryginalnym notebooku lub prezentacji.

Dostosowana kopia została poprawnie wykonana 2026-11-15: Accuracy 0.9749, Precision dla pulsarów 0.8387, Recall 0.9004, F1-score 0.8685 i ROC-AUC około 0.977 (etykieta wykresu), z zatrzymaniem po 46. epoce. Są to metryki walidacyjne z ponownie wykonanej kopii, a nie wyniki slajdów lub niezależnej oceny na oznaczonym zbiorze testowym.
