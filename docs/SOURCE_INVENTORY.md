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

**Blokada:** manifest `moty_pipeline/chapters_manifest.json` wskazuje `Czlowiek_roku_ebook Ultrarozszerzona.pdf`. Dostępny plik `14Final` nie potwierdza, że jest to to samo wydanie. Nie znaleziono pliku o nazwie z manifestu. Do potwierdzenia autora `14Final` pozostaje kandydatem, nie zamrożonym kanonem.

### Kampania Weroniki — „Oczami Alienatorki”

Znaleziono plik `OCZAMI ALIENATORKI SZACH MAT.pdf`.

- 34 791 605 B; 905 stron PDF; SHA-256: `bee7d7b33a51751e77c4425de4fbd916db25702c75828cca00e3c88dd27fcf2e`.
- Strona tytułowa: „ANDRZEJ MIKULSKI — OCZAMI ALIENATORKI — KATOWICE · 2026”.
- Spis treści wskazuje 70 rozdziałów głównych oraz dodatkowy Akt Łaski, rozdziały 71–73.
- Główna narracja: strony drukowane 1–681 odpowiadają fizycznym stronom PDF 20–700. Zweryfikowane punkty kontrolne: PDF 21 = druk 2; PDF 600 = druk 581; PDF 700 = druk 681. Reguła dla tego zakresu: `pdf_page = printed_page + 19`.
- Puste strony PDF: 1, 4, 19 i 905.
- Spis treści wykazuje 55 portretów. W części autorskiej wykryto dziewięć nagłówków „ROZDZIAŁ AUTORSKI”; „List Otwarty” jest prezentowany jako ciągły tekst z kolejnymi stronami kontynuacji. To wymaga uzgodnienia z obecną roadmapą, która opisuje 18 rozdziałów autorskich i 9 rozdziałów listu.
- W tym samym pliku występują również materiały dotyczące innych tytułów. Nie są automatycznie częścią kampanii ani DLC.
- `pdfinfo` zgłasza 151 adnotacji, których drugi parser nie udostępnił jako standardowych obiektów adnotacji. Wymaga to osobnej inspekcji przed uznaniem pliku za czysty wzorzec produkcyjny.

**Blokada:** tytuł strony tytułowej jest jednoznaczny, ale plik nie ma dostępnego identyfikatora wersji bibliotecznej ani daty utworzenia PDF. Potrzebne jest potwierdzenie autora, że egzemplarz Katowice 2026 jest wydaniem kanonicznym dla kampanii.

### Materiał pomocniczy — scenariusz „Człowiek Roku”

Znaleziono `Człowiek Roku Scenariusz.PDF`: 136 stron, 1 570 666 B, SHA-256 `b038eee799cbec23a949313567bac826945344fed3f7d0f695841d7700a632db`. Tytuł metadanych: `Człowiek Roku Scenariusz.docx`.

Klasyfikacja: materiał scenariuszowy pomocniczy, nie kanoniczna powieść. Nie może nadpisywać treści książki ani indeksu kampanii bez jawnej decyzji autora.

## Decyzja SRC-001

**Nie zamykam SRC-001.** Integralność trzech znalezionych plików została sprawdzona, ale nie można zamrozić kanonu przy nierozstrzygniętej różnicy `14Final` vs `Ultrarozszerzona`, niepotwierdzonym egzemplarzu Weroniki i nieuzgodnionej klasyfikacji dodatków.

Wymagane potwierdzenie:
1. Czy `Czlowiek_roku_ebook 14Final.pdf` jest docelowym wydaniem, czy istnieje osobny plik `Ultrarozszerzona`?
2. Czy `OCZAMI ALIENATORKI SZACH MAT.pdf` z kartą tytułową Katowice 2026 jest kanonicznym wydaniem kampanii Weroniki?
3. Czy wliczać dziewięć rozdziałów autorskich i ciągły „List Otwarty” jako osobne jednostki dodatków, czy obowiązuje inny podział?

Do czasu rozstrzygnięcia nie uruchamiam SRC-002 ani żadnego etapu produkcyjnego.
