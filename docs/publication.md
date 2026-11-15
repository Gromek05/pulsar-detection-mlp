# Prawa do materiałów i decyzja o publikacji

MIT jest propozycją dla kodu dopiero po potwierdzeniu przez właściciela uprawnień do udzielenia licencji. Notebook wskazuje autora, ale nie dowodzi to praw do każdego składnika. Należy potwierdzić prawa związane z pracą akademicką i współautorstwem, źródło danych i licencję na ich redystrybucję oraz prawa do obrazów prezentacji. Do wyjaśnienia tych kwestii nie utworzono LICENSE. Praw do redystrybucji danych nie można wywnioskować z zawartości liczbowej ani znajomego schematu.

Kontrola wykazała osiem liczbowych deskryptorów sygnału oraz binarne lub puste etykiety, bez oczywistych imion i nazwisk, adresów e-mail, identyfikatorów lub innych kolumn osobowych. Jest to przegląd zawartości, a nie dowód pochodzenia. Oryginalny notebook zawiera także nazwisko autora; należy potwierdzić zamiar publicznego udostępnienia tego przypisania. Rozmiary oryginałów wynoszą od około 25 KB do 4.1 MB; nie zbliżają się do typowych progów dużych plików GitHub. W czterech plikach źródłowych nie wykryto sekretów; nie wprowadzono ich też do nowego kodu.

Git jest dostępny. Dostępność GitHub CLI i stan lokalnego repozytorium zapisano w końcowym raporcie walidacji. Niczego nie opublikowano; nie zmieniono zdalnych repozytoriów ani ustawień konta.

## Potwierdzenie pochodzenia grafik

Grafiki w prezentacji `presentation/pulsar_presentation.pptx` zostały, zgodnie z oświadczeniem właściciela projektu, wygenerowane z wykorzystaniem AI (ChatGPT, OpenAI), a nie pobrane z zewnętrznych stron internetowych. Właściciel potwierdził zamiar publikacji oryginalnej prezentacji bez zmian. Informacja ta dokumentuje pochodzenie grafik wskazane przez właściciela; nie stanowi niezależnej weryfikacji praw do wszystkich elementów materiału.

Wcześniejsze uwagi o nieustalonym pochodzeniu grafik opisują stan sprzed tego oświadczenia. Nadal oczekujemy na potwierdzenie uprawnień do publicznego udostępnienia kodu. CSV są wyłączone z publikacji niezależnie od dalszych ustaleń.

## Opis repozytorium przeznaczony na GitHub

Wykrywanie pulsarów z wykorzystaniem sieci neuronowej MLP — klasyfikacja sygnałów astronomicznych

Opis przygotowano lokalnie do późniejszego użycia; nie aktualizowano żadnego repozytorium ani konta GitHub.

## Publikacja bez danych CSV

Na życzenie właściciela wszystkie CSV są wykluczone z publikacji; oba oryginalne pliki pozostają lokalnie bez zmian. Ich brak oznacza, że osoba klonująca projekt musi samodzielnie uzyskać uprawniony dostęp do danych przed pełnymi testami i wykonaniem notebooka. Ta decyzja nie rozstrzyga praw do kodu ani grafik prezentacji.

## Instrukcja publikacji po uzyskaniu zgody

Po wyjaśnieniu praw, wyborze licencji i jednoznacznej decyzji o publikacji należy wykonać w katalogu projektu:

```bash
source .venv/bin/activate
python -m pytest -v
git status --short
git add README.md requirements.txt pyproject.toml .gitignore notebooks data presentation src tests scripts docs results
# Po utworzeniu zatwierdzonego pliku LICENSE:
# git add LICENSE
git diff --cached --stat
git diff --cached --check
git commit -m "Initial commit: Pulsar Detection MLP project"
```
Należy utworzyć w serwisie GitHub puste repozytorium `pulsar-detection-mlp` (bez inicjalizowania kolejnego README lub licencji). W poniższym adresie trzeba podstawić rzeczywistą nazwę konta:

```bash
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/pulsar-detection-mlp.git
git push -u origin main
```
Alternatywnie, jeśli GitHub CLI jest zainstalowane i uwierzytelnione, po tych samych kontrolach i utworzeniu commita:

```bash
gh repo create pulsar-detection-mlp --public --source=. --remote=origin
```
Przed wykonaniem `git push -u origin main` należy pokazać właścicielowi docelowy adres i listę plików oraz uzyskać jego ostateczne potwierdzenie. Utworzenie repozytorium poleceniem CLI powyżej nie wysyła plików.

Należy wybrać **jedną** metodę utworzenia zdalnego repozytorium. Polecenie CLI jawnie publikuje publicznie; jeśli zamierzona widoczność jest prywatna, należy użyć `--private`. Podczas przygotowania projektu nie wykonano poleceń publikacji.

Proponowane tematy repozytorium: `machine-learning`, `deep-learning`, `neural-networks`, `pulsar-detection`, `astronomy`, `python`, `mlp`, `classification`, `data-science`.

## Potwierdzenie właściciela i docelowe konto

Właściciel projektu (konto GitHub `Gromek05`) potwierdził prawo do publicznego udostępnienia notebooka i pozostałego kodu. Projekt powstał na potrzeby akademickie; według jego oświadczenia nie są mu znane ograniczenia publikacji. Grafiki prezentacji wygenerowano w ChatGPT. CSV mają pozostać wyłącznie lokalnie. Docelowy adres nowego publicznego repozytorium: https://github.com/Gromek05/pulsar-detection-mlp. Jest to adres planowany; samo jego wskazanie nie oznacza utworzenia repozytorium. Pierwszy push wymaga osobnego ostatecznego zatwierdzenia adresu i listy plików przez właściciela. Nie dodano licencji.
