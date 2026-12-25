# Inwentaryzacja źródeł — SRC-001

**Projekt:** The Better Narative  
**Repozytorium:** `mojealterego/Cz-owiek-Roku`  
**Gałąź:** `main`  
**Stan:** ACTIVE — gate pozostaje BLOCKED_INPUT  
**Data inspekcji:** 2026-12-25

## Cel

Zidentyfikować konkretne egzemplarze źródeł, potwierdzić ich integralność, liczbę stron i numerację. Ten dokument zapisuje wyłącznie metadane, skróty SHA-256 i ustalenia strukturalne. Treść książek, scenariusza, nagrania i prywatne materiały nie są kopiowane do publicznego repozytorium.

Pełne dane maszynowe znajdują się w [source_inventory.json](source_inventory.json).

## Wyniki

### Kampania Andrzeja — „Człowiek Roku”

Znaleziono dwie kopie pliku `Czlowiek_roku_ebook 14Final.pdf` (jedna nazwana `14Final(1).pdf`). Obie są identyczne bajtowo.

- 6 136 480 B; 409 stron PDF; SHA-256: `a166e24b3cb5e7ef39d9688fe6a449394628d27d90229635ed4ed0b7e5ddc2f6`.
- Strona tytułowa: „CZŁOWIEK ROKU — Andrzej Mikulski — Cieszyn 2025”.
- Cztery akty i 70 rozdziałów głównej kampanii.
- Strony PDF 1, 15 i 409 są puste; treść kończy się na stronie PDF 408.
- Wyrenderowany spis treści nie daje stabilnej numeracji stron drukowanych. Do czasu potwierdzenia wydania należy posługiwać się fizycznymi numerami stron PDF.
- Spis treści wskazuje również sześć sekcji dodatkowych; nie wolno automatycznie traktować ich jako rozdziałów kampanii.

**Rozstrzygnięcie autora (2026-12-25):** wersja `Ultrarozszerzona` jest rozszerzona wyłącznie o grafiki. W konsekwencji `Czlowiek_roku_ebook 14Final.pdf` jest kanonicznym źródłem tekstu, a `Czlowiek_roku_ebook Ultrarozszerzona.pdf` pełni rolę rozszerzonego źródła wizualnego. Nie są to dwa konkurencyjne teksty. Plik Ultrarozszerzona nie został jeszcze odnaleziony ani zahashowany, więc jego zasoby graficzne wymagają osobnej inwentaryzacji. To nie blokuje ustalenia tekstowego kanonu Andrzeja.

### Kampania Weroniki — „Oczami Alienatorki”

Ponownie dostarczony plik `OCZAMI ALIENATORKI SZACH MAT.pdf` jest binarnie identyczny z wcześniej zbadanym kandydatem.

- 34 791 605 B; **905 fizycznych stron PDF**; SHA-256: `bee7d7b33a51751e77c4425de4fbd916db25702c75828cca00e3c88dd27fcf2e`.
- Strona 1: okładka graficzna; strona 2: karta tytułowa „ANDRZEJ MIKULSKI — OCZAMI ALIENATORKI — KATOWICE · 2026”; strona 4: znak wydawniczy; strona 19: wizualnie pusta; strona 905: tylna okładka.
- Sprawdzono liczbę stron trzema narzędziami: `pdfinfo`, PyMuPDF i pypdf — wszystkie zwracają 905. Podgląd tekstowy narzędzia plików pokazywał 904, ale strona fizyczna 905 istnieje i zawiera tylną okładkę.
- Spis treści: PDF 5–18. Główna narracja: 70 rozdziałów oraz Akt Łaski, rozdziały 71–73.
- Główna narracja drukowana 1–681 odpowiada PDF 20–700; reguła w tym zakresie: `pdf_page = printed_page + 19`. Nie stosować tej reguły automatycznie do wszystkich materiałów końcowych.
- Puste według ekstrakcji tekstu strony: PDF 1, 4, 19, 905. Po inspekcji obrazu tylko PDF 19 jest rzeczywiście wizualnie pusty; pozostałe zawierają odpowiednio okładkę, znak wydawniczy i tylną okładkę.
- Struktura dodatków została potwierdzona bez sprzeczności z roadmapą:
  - „Pionki na szachownicy”: 55 jednostronicowych profili postaci (PDF 711–765; spis treści: 691–746). Są to profile tekstowo-wektorowe, nie 55 samodzielnych plików portretowych.
  - „Ten, który to pisał”: 18 rozdziałów autorskich (PDF 768–803; karta sekcji i spis: PDF 766–767).
  - „List do Zuzi”: osobny materiał listowy, 12 stron PDF 805–816 (spis treści: 786–797).
  - „List Otwarty”: 9 jawnie ponumerowanych rozdziałów autorskich (PDF 819–836; sekcja PDF 817–838). To nie jest niepodzielony ciągły tekst.
- Spis treści wymienia również grafiki, opisy i porównania innych tytułów: „Raport z piekła”, „Czysta anatomia władzy”, „Bóg umarł w Cieszynie”, „Światło, które zostało”, „Czas jest kulą”, „Czas nie płynie — oddycha” i „Nie wolno mu czuć — Baśń o Pornlandii”. Są to materiały końcowe/paratekst i promocja innych utworów; nie są automatycznie rozdziałami kampanii Weroniki ani DLC.
- W pliku jest 151 odnośników nawigacyjnych `/Annots`, wszystkie wewnętrzne, na stronach spisu treści PDF 5–18. Kontrola `get_links()` potwierdziła ich typ i cele; wcześniejsza rozbieżność wynikała z traktowania linków jak zwykłych adnotacji.
- Wykryto 28 unikalnych osadzonych obrazów rastrowych na 29 stronach. Liczba nie obejmuje wektorów ani elementów rysowanych bezpośrednio w PDF.
- Materiały końcowe używają kilku systemów numeracji wewnętrznej. Stabilną współrzędną dla inwentarza i produkcji pozostaje fizyczny numer strony PDF.

**Status kanoniczności:** autor ponownie dostarczył ten sam egzemplarz, co potwierdza jego tożsamość i integralność. Sam upload nie jest jednak zapisywany jako jawna decyzja, że jest to kanoniczne tekstowe wydanie kampanii. Metadane PDF nie zawierają identyfikatora wersji bibliotecznej ani dat utworzenia/modyfikacji.

### Materiał pomocniczy — scenariusz „Człowiek Roku”

Znaleziono `Człowiek Roku Scenariusz.PDF`: 136 stron, 1 570 666 B, SHA-256 `b038eee799cbec23a949313567bac826945344fed3f7d0f695841d7700a632db`. Tytuł metadanych: `Człowiek Roku Scenariusz.docx`.

Klasyfikacja: materiał scenariuszowy pomocniczy, nie kanoniczna powieść. Nie może nadpisywać treści książki ani indeksu kampanii bez jawnej decyzji autora.

## Decyzja SRC-001

**SRC-001 pozostaje ACTIVE.** Kanon tekstowy „Człowieka Roku” jest rozstrzygnięty: `14Final` to tekst, a `Ultrarozszerzona` jest wariantem graficznym. W „Oczami Alienatorki” zidentyfikowano i ponownie zweryfikowano dokładny egzemplarz Katowice 2026; upload ma ten sam hash co wcześniejszy kandydat. Potwierdzono 70 rozdziałów + 3 rozdziały Aktu Łaski, 55 profili postaci, 18 rozdziałów „Ten, który to pisał”, 12-stronicowy „List do Zuzi” i 9 ponumerowanych części „Listu Otwartego”. Poprzednia rozbieżność 18/9 wynikała z błędnego przypisania dziewięciu nagłówków do innej sekcji. Materiały o pozostałych tytułach sklasyfikowano jako paratekst/promocję, nie kampanię ani DLC.

Pozostają dwa niezależne wejścia:
1. Jawne potwierdzenie autora, że `OCZAMI ALIENATORKI SZACH MAT.pdf` (karta tytułowa Katowice 2026, SHA-256 `bee7d7...`) jest kanonicznym tekstowym wydaniem kampanii Weroniki.
2. Plik `Czlowiek_roku_ebook Ultrarozszerzona.pdf` do oddzielnej inwentaryzacji grafik. Jego brak nie zmienia ani nie blokuje tekstowego kanonu `14Final`.

Nie uruchamiam SRC-002 ani etapu produkcyjnego przed jawnym rozstrzygnięciem kanoniczności wydania Weroniki.
