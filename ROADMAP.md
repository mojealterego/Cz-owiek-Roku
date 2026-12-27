# THE BETTER NARATIVE — MASTER ROADMAP

**Wersja:** 2.3  
**Data bazowa:** 2026-12-25  
**Repozytorium:** mojealterego/Cz-owiek-Roku  
**Gałąź wykonawcza:** main — jedyna dozwolona  
**Źródło prawdy:** ten plik.  
**Stan planu:** BASELINE USTALONY; PRODUKT NIEUKOŃCZONY.  
**Aktualny punkt:** SRC-003 — dwugłosowa oś czasu wydarzeń i rejestr scen wspólnych/rozbieżnych; SRC-002 zamknięty (140/140 rozdziałów głównych).

---

## 0. Reguły wykonania — bez wyjątków

1. **Praca wyłącznie na main.** Bez tworzenia gałęzi, bez równoległych roadmap i bez przenoszenia pracy do innego repozytorium. Każdy zamknięty punkt zapisujemy atomowym commitem na main.
2. **Kolejność jest blokująca.** W danym momencie istnieje dokładnie jeden punkt ACTIVE: pierwszy nieukończony punkt w kolejności tego pliku. Punkt N+1 nie może rozpocząć implementacji, dopóki N nie przejdzie wszystkich kryteriów akceptacji.
3. **Nie ma zaliczania na podstawie dokumentacji.** Indeks rozdziałów nie jest scenariuszem, greybox nie jest poziomem produkcyjnym, poprawny APK nie jest odbiorem gry, a zielony skrypt oceny nie oznacza gotowości produktu.
4. **Nie ma fikcyjnych danych ani pustych implementacji.** Bez placeholderów, pustych funkcji, udawanych assetów, sztucznych wysokości budynków, zmyślonych źródeł ani fałszywych statusów PASS.
5. **Testy są częścią punktu, nie dodatkiem na koniec.** Każdy punkt ma testy jednostkowe, integracyjne i — gdy dotyczy przepływu użytkownika — E2E. Krytyczna logika ma 100% pokrycia ścieżek i gałęzi. Testy deterministyczne mają stały seed, twarde asercje i raport z wynikami.
6. **Symulacja inżynieryjna zastępuje niedostępną infrastrukturę.** Dla Androida, GPU, pamięci, urządzeń, strumieniowania i opóźnień budujemy lokalne symulacje profili sprzętowych, ograniczeń, awarii I/O, offline i przeciążenia. Symulacja musi odwzorowywać kontrakt docelowego interfejsu; pusty mock nie zalicza testu. Fizyczny test urządzenia jest dodatkową walidacją, a nie jedynym sposobem zaliczenia.
7. **Audyt zewnętrzny nie jest warunkiem ukończenia.** Decyzje kanoniczne i artystyczne zatwierdza autor. Prawa do źródeł, wizerunków i mediów weryfikujemy na podstawie dokumentów, licencji, manifestów i dowodów przechowywanych lokalnie.
8. **Statusy mają ścisłe znaczenie.** DONE wyłącznie po zapisaniu artefaktu, przejściu wymaganych testów i odczytaniu commitu z GitHub. PARTIAL, INDEXED, GREYBOX i CODE_PRESENT nie są ukończeniem.
9. **Zamknięcie punktu kończy sesję wykonawczą.** Po zaliczeniu bieżącego punktu aktualizujemy wyłącznie jego status, zapisujemy commit, podajemy wynik testów i wskazujemy kolejny punkt. Nie zaczynamy następnego bez nowego polecenia.
10. **Nie kasujemy istniejących kontraktów bez migracji i testów.** Zmiana schematu, zapisu, ID lub formatu zasobów wymaga kompatybilności wstecznej albo jawnej migracji i testu odtworzenia.

### Statusy

| Status | Znaczenie |
|---|---|
| DONE | artefakt istnieje, testy przechodzą, commit zweryfikowany |
| ACTIVE | jedyny punkt aktualnie realizowany |
| NOT_STARTED | nie rozpoczęto |
| PARTIAL | istnieje część kodu lub danych, ale kryteria punktu nie są spełnione |
| INDEXED | istnieje spis/ID źródła, ale brak kompletnej adaptacji i implementacji |
| BLOCKED_INPUT | brakuje konkretnego materiału wejściowego; punkt pozostaje aktywny i nie wolno go ominąć |

### Standard dowodu ukończenia

Każdy punkt zamykamy wpisem zawierającym: identyfikator punktu, listę zmienionych plików, SHA commitu, uruchomione komendy, wynik testów, seed symulacji, testowane profile/ograniczenia, pokrycie krytycznej logiki oraz znane ryzyka. Raport nie może deklarować testu, którego faktycznie nie wykonano.

---

## 1. Zakres całego produktu

### 1.1. Produkt

The Better Narative to wielojęzyczny, realistyczny, filmowy dramat interaktywny 3D TPP na Androida. Kierunek rozgrywki i reżyserii: Heavy Rain / Detroit: Become Human — kamera filmowa, aktorstwo, mimika, dialogi, wybory, konsekwencje, eksploracja, QTE, ślady i fotografia. Są to referencje jakościowe, nie źródła do kopiowania kodu, scen, interfejsu, muzyki, postaci ani assetów.

**Podstawowa platforma:** Android, orientacja pozioma.  
**Języki bazowe:** polski i angielski; architektura umożliwia dodanie kolejnych pakietów językowych.  
**Tryb działania:** offline-first; sieć nie jest wymagana do uruchomienia gry, kampanii, zapisów ani galerii.  
**Silnik:** obecny projekt Godot 4.5.2 jest prototypem pionowego wycinka. Docelowy silnik nie jest jeszcze zamrożony — decyzję podejmujemy w punkcie ARCH-001 na podstawie porównywalnych testów mobilnych.

### 1.2. Kampanie kanoniczne

| Kampania | Źródło | Zakres fabularny | ID rozdziałów | Stan bazowy |
|---|---|---:|---|---|
| Andrzej | Człowiek Roku | 70 rozdziałów, 4 akty | AND-CH01…AND-CH70 | indeks 70 pozycji; CH01 greybox |
| Weronika | Oczami Alienatorki | 70 rozdziałów głównych + 3 bonusowe po ukończeniu kampanii | WER-CH01…WER-CH70 + WER-BONUS-01…03 | indeks 70 głównych; Akt Łaski 71–73 mapuje się na bonusy post-game |

**Zakres gry: 140 rozdziałów głównych (70 + 70) oraz 6 rozdziałów bonusowych (3 + 3), łącznie 146 rozdziałów grywalnych.** Trzy źródłowe rozdziały Aktu Łaski (WER-CH71–73) stanowią materiał trzech bonusów Weroniki i odblokowują się dopiero po ukończeniu jej 70-rozdziałowej kampanii. Trzy bonusy Andrzeja są osobnymi treściami gry, również odblokowywanymi po ukończeniu jego kampanii.

Kampanie mają oddzielne:
- grafy narracji i chronologie;
- dzienniki wyborów, flagi relacji i zadania;
- checkpointy, postęp, zapisy i identyfikatory przebiegu;
- kanoniczne finały właściwych książek;
- zestawy dialogów, perspektywy narratora i pakiety zasobów.

Nie wolno przenosić zdarzeń, finałów ani ocen narratora z jednej książki do drugiej. Wybory zmieniają perspektywę, relacje, ślady, komentarz i poboczne gałęzie zgodnie z kanonem. Nie mogą przypadkowo unieważniać kanonicznych zdarzeń.

### 1.3. Materiały dodatkowe zidentyfikowane w PDF Oczami Alienatorki

Materiały te wchodzą do pełnego inwentarza gry, ale **nie są dodatkowymi rozdziałami głównej kampanii**:

| Zasób dodatkowy | Liczba | Docelowa forma | Zasada |
|---|---:|---|---|
| Pionki na szachownicy | 55 jednostronicowych profili postaci | galeria / atlas postaci / odblokowania | osobne ID każdego profilu; nie traktować ich automatycznie jako 55 plików graficznych |
| Ten, który to pisał | 18 rozdziałów autorskich | osobna sekcja bonusowa / czytelnia narracyjna | nie mieszać z głosem Weroniki |
| List do Zuzi | osobny list, 12 stron | osobna czytelnia/list autorski | materiał uzupełniający poza 140 rozdziałami głównymi i 6 bonusami |
| List Otwarty | 9 ponumerowanych części autorskich | osobne archiwum / sekcja bonusowa | zachować autorstwo i odrębny kontekst; nie łączyć z Listem do Zuzi |
| Materiały końcowe innych tytułów | grafiki, opisy i porównania literackie | katalog paratekstu/promocji | nie włączać automatycznie do kampanii ani DLC |
| Akt Łaski | rozdziały źródłowe 71–73 | trzy bonusy post-game Weroniki | nie należą do 70 rozdziałów głównych; odblokowanie po ukończeniu kampanii |
| Bonusy kampanii | 3 rozdziały dla Andrzeja + 3 dla Weroniki | post-game; osobne odblokowanie po ukończeniu odpowiedniej kampanii | sześć slotów bonusowych; treści Andrzeja wymagają autorskiego opracowania; nie utożsamiać automatycznie z trzema DLC |

Dodatkowo inwentarz obejmuje prologi/teksty otwierające obu książek, zakończenia, galerię Bo to jest farsa, zdjęcia wykonywane przez gracza, odblokowania portretów oraz dwa oryginalne nagrania Zuzi, jeżeli ich użycie zostanie prawidłowo zatwierdzone. Nie syntetyzujemy głosu dziecka.

### 1.4. Mechaniki obowiązkowe

1. Filmowa kamera TPP i reżyserowane sekwencje.
2. Eksploracja scen, oględziny obiektów i kontekstowa interakcja.
3. Rozbudowane dialogi, wybory natychmiastowe i czasowe, reakcje postaci.
4. QTE z opcją ułatwień/dostępności i możliwością wyłączenia presji czasu.
5. Fotografia: wizjer, kadr, dowody, zapis zdjęcia, galeria i odblokowywanie treści.
6. Relacje postaci, questy, pamięć zdarzeń i konsekwencje wyborów.
7. Rozgałęzienia, które wracają do kanonicznych punktów, gdy wymaga tego książka.
8. Dwa niezależne postępy kampanii, checkpointy, wznowienie i bezpieczna migracja zapisów.
9. Odtwarzanie cinematic, pomijanie powtórzonych scen, pauza, napisy i regulacja sterowania.
10. Galeria i trzy DLC z bezpiecznym, idempotentnym odblokowaniem.

### 1.5. Bezwzględny wymóg świata 1:1

Jednostka świata gry = 1 metr. Odległości, drogi, budynki, place, mosty, ukształtowanie terenu i osie widokowe muszą zachować geometrię rzeczywistego miejsca. Wierność wizualna musi odpowiadać dacie zdarzenia z książki, a nie automatycznie stanowić obraz z roku pobrania danych.

Kandydaci wymienieni w obecnej specyfikacji: Cieszyn i Český Těšín jako jeden obszar transgraniczny; Bielsko-Biała, Żory, Warszawa, Lublin, Łęczna oraz Stonava/rejon ČSM. **Miasto lub lokacja przechodzi do produkcji wyłącznie po przypisaniu do konkretnej sceny, źródła i daty.** Nie zakładamy, że każda wymieniona miejscowość musi mieć pełny otwarty świat, jeśli książka wymaga tylko konkretnej scenografii.

---

## 2. Audyt stanu bazowego repozytorium

To jest inwentaryzacja istniejących artefaktów, nie lista ukończonych funkcji produktu.

| Obszar | Istniejący artefakt / dowód | Rzeczywisty stan |
|---|---|---|
| Repo i zasady | AGENTS.md, README.md, dokumenty architektury | kontrakty opisane; brak nadrzędnego ROADMAP.md przed niniejszym commitem |
| Aplikacja Android | godot/project.godot, godot/scenes/main.tscn, godot/scripts/main.gd | działający zakres greybox; nie produkt AAA |
| Kampania Andrzeja | data/chapter_index.json, moty_pipeline/chapters_manifest.json | 70 ID/aktów; adaptacja i produkcja rozdziałów oczekują |
| Kampania Weroniki | data/weronika_chapter_index.json, data/weronika_ch01.json | 73 ID; WER-CH01 źródłowo opisany i częściowo odzwierciedlony w kodzie |
| Stan kampanii | godot/scripts/narrative_state.gd | separacja kampanii i schemat zapisów w kodzie; runtime nowej rewizji wymaga weryfikacji |
| Wybory i interakcje | godot/tests/test_state.gd, godot/tests/test_e2e_ch01.gd | istnieją testy kontraktów i E2E w kodzie; nie uznawać za PASS bez uruchomienia |
| Paulina / Wiola | docs/PAULINA_BRANCHING.md, reference/MAN_OF_THE_YEAR_REFERENCYJNY_SILNIK_NARRACJI.py | model 16 kombinacji APPROACH/PASS; brak pełnych animacji i integracji 3D |
| Cinematic | moty_pipeline/CH01_shotlist.json, moty_pipeline/orchestrate.py | storyboard/planner; nie dowód wygenerowanych filmów, głosów ani animacji |
| Postacie | docs/CHARACTER_ART_BIBLE.md | kierunek artystyczny i kontrakty; brak zaakceptowanego pełnego zestawu modeli/rigów |
| GIS / OSM | geodata/, godot/data/world/ | 397 obrysów budynków, 145 obiektów drogowych, 13 sektorów 256 m z dwóch częściowych wycinków OSM; dane współczesne i niekompletne |
| Teren CZ | importer ČÚZK, testy i dokumentacja DMR5G | 4 sektory QA, 324 próbki, 512 trójkątów; publikacja, historyczność i pionowe uzgodnienie PL/CZ niezaliczone |
| Teren PL | sondy GUGiK WCS/NMT | metadane odczytane; pełne pobranie rastra nieukończone |
| Budynki 3D | parser CityGML LoD1 GUGiK 2024 | importer i testy kontraktowe; oryginalna paczka danych dla powiatu cieszyńskiego nie jest zaimportowana |
| Galeria / dodatki | wymagania README i dokumenty narracyjne | mechaniki i zakres opisane; brak kompletnej zawartości i odbioru |
| Release gate | release/e2e_gate.py, testy gate | schema 2 i 12 kryteriów; wymagania produkcyjne nie są spełnione |
| APK | godot/export_presets.cfg, workflow Android | konfiguracja eksportu; po zmianie nazwy nowy APK wymaga ponownego zbudowania i weryfikacji |
| CI | .github/workflows/ | istnieją workflowy; ostatni odczyt runu 51508223359 zakończył się failure, a API nie zwróciło kroków testu. Nie klasyfikować tego ani jako PASS kodu, ani jako dowodu błędu funkcjonalnego |

### Znane różnice i luki

- Obecna scena 3D jest proceduralnym greyboxem gali, nie rekonstrukcją miasta.
- Kampania Weroniki korzysta obecnie z tej samej sceny bazowej z innymi punktami interakcji; nie ma odrębnej produkcyjnej scenografii WER-CH01.
- Indeksy rozdziałów nie zawierają kompletnej adaptacji: beatów, dialogów, sekwencji, postaci, lokacji, decyzji, animacji i zasobów.
- W indeksie Weroniki trzeba jawnie rozdzielić numer strony drukowanej od numeru strony PDF. Dla głównej narracji wydania Katowice 2026 obowiązuje pdf_page = printed_page + 19 (druk 1–681 = PDF 20–700); materiał końcowy zawiera odrębne numeracje wewnętrzne, więc nie wolno stosować jednego offsetu do całego PDF.
- 280 sekwencji występuje w obecnej dokumentacji jako zakres projektowy pierwotnego planu; nie wolno automatycznie mnożyć go przez dwa. Liczbę sekwencji Weroniki ustala się po rozpisaniu źródła.
- Architektura wskazuje UE5 jako kandydata produkcyjnego, a ADR zatwierdza Godot 4.5.2 wyłącznie dla pionowego prototypu. Ostateczny wybór silnika pozostaje otwarty.
- Obecny release gate wymaga dostosowania do dowodów lokalnych i symulacyjnych; nie może uzależniać zaliczenia od zewnętrznego audytu ani niedostępnego URL.

---

## 3. Globalna Definition of Done

Punkt lub rozdział można zamknąć tylko, jeśli spełnia wszystkie właściwe warunki:

1. **Źródło:** ma stabilny ID, kampanię, akt, rozdział, odnośnik do wydania źródła, zakres stron drukowanych i PDF, datę, miejsce, postacie oraz status kanoniczności.
2. **Scenariusz:** ma zatwierdzony opis scen, beatów, dialogów, narratora, interakcji, wyborów i konwergencji. Nie zawiera wymyślonych faktów opisanych jako źródło.
3. **Projekt interakcji:** ma pełny graf wszystkich opcji, flag, konsekwencji, warunków wejścia/wyjścia i niezmienników kanonicznych.
4. **Scena 3D:** ma rzeczywiste zasoby produkcyjne, kolizje, kamery, oświetlenie, animacje i pełny przepływ od wejścia do checkpointu. Greybox nie zalicza tego kryterium.
5. **Postacie i media:** modele, rig, mimika, animacje, ubrania, rekwizyty, głosy, napisy i assety mają rejestr pochodzenia, skrót SHA-256 i status praw.
6. **PL/EN:** każda kwestia, plansza, menu i podpis w galerii ma równoległe wersje; testy długości, zawijania i synchronizacji napisów przechodzą.
7. **Stan i zapis:** wybór jest idempotentny, zapis atomowy, checkpoint odtwarzalny, migracja przetestowana, dane jednej kampanii nie nadpisują drugiej.
8. **Testy:** jednostkowe, integracyjne, E2E i symulacje brzegowe przechodzą; 100% gałęzi krytycznej logiki danego punktu jest pokryte testami.
9. **Wydajność:** scena mieści się w budżecie profilu urządzenia; mierzone są FPS, frametime p50/p95/p99, pamięć CPU/GPU, liczba draw calli, rozmiar tekstur, czasy streamingu i stabilność termiczna w symulacji.
10. **Bezpieczeństwo:** brak sekretów i prywatnych danych w repo; ścieżki plików, serializacja, wejścia gracza i zapisy odporne na błędy; logi redagują dane prywatne.
11. **Dokumentacja i commit:** stan roadmapy odpowiada rzeczywistości; testy, pliki i commit można odczytać i powtórzyć.

**Ważne:** SOURCE_INDEXED, STORYBOARD_DRAFT, GREYBOX, CODE_PRESENT, sam build APK ani przejście testu referencyjnego Pythonem nie spełniają globalnego DoD rozdziału produkcyjnego.

---

## 4. Etapy realizacji — kolejność blokująca

### P00 — Zarządzanie projektem i źródło prawdy

| ID | Zadanie | Status | Kryterium zamknięcia |
|---|---|---|---|
| GOV-001 | Utworzyć nadrzędny ROADMAP.md, określić wyłączne main, regułę jednego aktywnego punktu i kryteria DoD | DONE (niniejsza zmiana) | roadmapa zapisana na main, plik odczytany po commicie |
| GOV-002 | Utrzymać docs/DELIVERY_ROADMAP.md jako indeks do roadmapy głównej, bez drugiego źródła statusu | DONE (niniejsza zmiana) | brak sprzecznej, niezależnej tabeli statusów |
| GOV-003 | Każdy kolejny punkt zamykać commit + raport testów + aktualizacja statusu | NOT_STARTED | pierwszy wykonany punkt potwierdza procedurę |

### P01 — Pełna inwentaryzacja źródeł i kanonu

SRC-001 został zamknięty po jawnych decyzjach autora. P01 nadal trwa; tylko pierwszy nieukończony punkt ma status ACTIVE. Nie rozpoczynać projektowania scen, masowej produkcji ani migracji silnika przed zamknięciem całej P01.

| ID | Zadanie | Status | Kryterium zamknięcia |
|---|---|---|---|
| SRC-001 | Zidentyfikować tekstowe wydania kanoniczne obu książek, kompletność, wersje, SHA-256 i numerację stron; odróżnić tekst kanoniczny od wariantów graficznych. Autor zatwierdził `14Final` jako tekstowy kanon Człowieka Roku i potwierdził, że wariant Ultrarozszerzona nie jest potrzebny. Autor jawnie zatwierdził `OCZAMI ALIENATORKI SZACH MAT.pdf` (Katowice 2026, SHA-256 bee7d7...) jako kanoniczne wydanie tekstowe kampanii Weroniki; zweryfikowano integralność, 905 stron, numerację głównej narracji i klasyfikację dodatków. | **DONE** | manifest źródeł z identyfikatorami, rolami tekst/obraz, hashami, liczbą stron i rozdzieloną numeracją; obie decyzje kanoniczne zapisane; brak blokad wejściowych |
| SRC-002 | Odtworzyć tabelę 70 głównych rozdziałów każdej kampanii oraz oddzielny rejestr sześciu bonusów post-game; zachować mapowanie źródłowego Aktu Łaski 71–73 do bonusów Weroniki | **DONE** | 140/140 rozdziałów głównych ma streszczenie, obsadę, daty (lub jawny status braku daty), lokacje, źródło, zweryfikowane granice PDF i status przeglądu; 6 bonusów ma ID, warunek odblokowania i status źródła; WER-CH71–73 mapują się do WER-BONUS-01–03 |
| SRC-003 | Zbudować dwugłosową oś czasu wydarzeń i rejestr scen wspólnych/rozbieżnych | **ACTIVE** | każde zdarzenie ma własną perspektywę, źródło, datę i regułę kanoniczną; konflikty nie są automatycznie rozstrzygane |
| SRC-004 | Sporządzić atlas lokacji dla obu książek: adres/obszar, współrzędne, data, pora dnia, ujęcie i zakres geometryczny wymagany w scenie | NOT_STARTED | każda scena z lokacją ma wpis; brak lokacji nie jest zgadywany |
| SRC-005 | Sporządzić rejestr postaci, pseudonimów, aliasów, wieku kanonicznego, relacji i wyglądu | NOT_STARTED | wszystkie postacie obu książek i 55 profili postaci mają stabilne ID; aliasy nie łączą różnych osób automatycznie |
| SRC-006 | Oznaczyć cytaty, dialogi chronione, oryginalne nagrania, głos dziecka, prywatne materiały i prawa do assetów | NOT_STARTED | każdy materiał ma status źródła i publikacji; chronione teksty/media nie trafiają do publicznych katalogów |
| SRC-007 | Sklasyfikować dodatki PDF: 55 profili postaci, 18 rozdziałów „Ten, który to pisał”, „List do Zuzi”, 9 części „Listu Otwartego”, materiały końcowe innych tytułów, prologi, zakończenia, galerie i trzy DLC | NOT_STARTED | kompletna lista dodatkowych pozycji z określoną formą użycia; paratekst i promocja nie są mylone ze 140 rozdziałami głównymi, 6 bonusami post-game (146 slotów grywalnych), 143 rekordami indeksu źródłowego ani trzema DLC |
| SRC-008 | Wprowadzić walidator kompletności manifestu źródeł i testy pokrycia | NOT_STARTED | test wykrywa brak ID, stron, aktu, statusu źródła, duplikaty oraz pomieszanie kampanii |

**Gate P01:** 100% z 140 głównych rozdziałów ma źródło i metadane; sześć bonusów ma osobne ID, warunki odblokowania i status źródła; wszystkie dodatki są zinwentaryzowane. Wszystkie sprzeczności są zapisane jawnie. Dopiero wtedy aktywujemy P02.

### P02 — Architektura i wybór silnika

| ID | Zadanie | Status | Kryterium zamknięcia |
|---|---|---|---|
| ARCH-001 | Porównać Godot 4.5.2, Unreal Engine 5 i Unity URP na tym samym benchmarku Android: kamera, twarz, oświetlenie, scena dialogowa, QTE, streaming, zapis | NOT_STARTED | reprodukowalny raport p50/p95/p99, pamięci, czasu importu, jakości twarzy i stabilności; porównywalny seed/asset |
| ARCH-002 | Wybrać silnik i renderer produkcyjny; przygotować ADR migracji lub pozostania przy Godot | NOT_STARTED | jedna zatwierdzona decyzja z wynikami, kosztami migracji, budżetami i planem kompatybilności |
| ARCH-003 | Ustalić Clean Architecture: Domain, Application, Infrastructure, Presentation/Engine Adapter | NOT_STARTED | kontrakty modułów i zależności bez logiki kanonu w UI |
| ARCH-004 | Zdefiniować formaty manifestów kampanii, rozdziału, sceny, assetu, dowodu, lokalizacji i zapisu | NOT_STARTED | schematy wersjonowane, walidowane i objęte migracjami |
| ARCH-005 | Zbudować lokalny harness symulacji Android/GPU/Storage/Input/IO | NOT_STARTED | symulowane profile low/mid/high, limity, opóźnienia, offline i awarie; testy deterministyczne |
| ARCH-006 | Zdefiniować budżety wydajności i zasobów dla profili Android | NOT_STARTED | mierzalne limity frametime, RAM/VRAM, tekstur, draw calli, rozmiaru sceny i czasu ładowania |

**Gate P02:** silnik, moduły, schematy danych i profile testowe są zamrożone. Do tego czasu nie rozpoczynać masowej produkcji assetów zależnych od konkretnego silnika.

### P03 — Fundament aplikacji Android

| ID | Zadanie | Status | Kryterium zamknięcia |
|---|---|---|---|
| APP-001 | Uporządkować start, ekran tytułowy i wybór Andrzej/Weronika | PARTIAL — kod istnieje | pełne E2E PL/EN dla nowej gry, kontynuacji i powrotu do menu |
| APP-002 | Dodać stany UI Idle/Loading/Success/Empty/Error dla menu, zapisu, galerii, assetów i ładowania scen | NOT_STARTED | test każdej ścieżki i błędu; brak wiecznego spinnera lub pustego ekranu |
| APP-003 | Zrealizować dotykowe TPP: joystick, kamera, interakcja, aparat, pauza, gesty i gamepad | PARTIAL — podstawy prototypu | symulacja dotyku z wieloma palcami, przerwaniami, zmianą orientacji i utratą focusu |
| APP-004 | Dodać ustawienia obrazu, dźwięku, sterowania, napisów, QTE, dostępności i prywatności | NOT_STARTED | ustawienia trwale zapisane i odtwarzane po restarcie |
| APP-005 | Zrealizować kompletny system lokalizacji PL/EN | PARTIAL — część tekstów istnieje | walidacja brakujących kluczy, długości, znaków, dialogów, napisów i plansz w obu językach |
| APP-006 | Zbudować system wersjonowania, kopii ratunkowej, atomowego zapisu, migracji i odzyskiwania | PARTIAL — zapis kampanii w kodzie | test restartu, crash, brak miejsca, uszkodzony JSON, rollback kopii, stary schemat i równoległy zapis |
| APP-007 | Zrealizować działanie offline bez utraty kampanii, zdjęć, galerii i ustawień | NOT_STARTED | wszystkie podstawowe przepływy przechodzą przy całkowitym odcięciu sieci |
| APP-008 | Przygotować obsługę niskiego miejsca, przerwania aplikacji, uśpienia, wznowienia i aktualizacji APK | NOT_STARTED | deterministyczne testy awarii I/O i odtwarzania sesji |

### P04 — Silnik narracji i mechanik Heavy Rain / Detroit

| ID | Zadanie | Status | Kryterium zamknięcia |
|---|---|---|---|
| NAR-001 | Ukończyć CampaignRouter i izolację dwóch kampanii | PARTIAL — routing w kodzie | test pełnego cyklu start/continue/save/replay obu kampanii bez wycieku stanu |
| NAR-002 | Zrealizować NarrativeGraph i progresję 146 grywalnych rozdziałów (140 głównych + 6 bonusów post-game) | NOT_STARTED | brak przeskakiwania, duplikowania i wejścia do rozdziału bez spełnionych warunków; bonus bez ukończenia 70 rozdziałów właściwej kampanii pozostaje zablokowany |
| NAR-003 | Zrealizować niezmienny ChoiceLedger z idempotencją, replay i wersjonowaniem decyzji | PARTIAL — część kontraktu stanu | każda decyzja ma ID, kampanię, źródło, opcje, warunki, konsekwencje i konwergencję |
| NAR-004 | Zbudować dialogi: drzewo, wybór, timing, reakcje, napisy i synchronizacja audio | NOT_STARTED | wszystkie gałęzie i odmiany PL/EN testowane; żadna kwestia nie jest brakującym kluczem |
| NAR-005 | Zbudować QTE oraz alternatywy dostępności | NOT_STARTED | sukces, porażka, timeout, assist/no-time i pauza mają deterministyczne wyniki |
| NAR-006 | Zbudować system fotografii i CameraEvidence | PARTIAL — zapis zdjęcia w prototypie | kadrowanie, widoczność, identyfikatory dowodów, metadane, zapis, ponowne odczytanie i galeria |
| NAR-007 | Zbudować relacje, flagi pamięci, questy i konsekwencje poboczne | NOT_STARTED | testy konfliktów, kolejności zdarzeń, idempotencji i niezmienników kanonu |
| NAR-008 | Wdrożyć Paulina/Wiola: 4 okazje styczniowe, 16 kombinacji, CH59 zawsze obecne | PARTIAL — model referencyjny | 16/16 wariantów w grze, poprawna obecność Wioli w OP1, idempotencja, zapis i konwergencja |
| NAR-009 | Zrealizować galerię Bo to jest farsa i system odblokowań | NOT_STARTED | odnalezienie/wykonanie zdjęcia odblokowuje właściwy wpis; replay nie duplikuje nagród |
| NAR-010 | Zrealizować zakończenia kampanii i NG+/powtórki scen | NOT_STARTED | każdy finał zgodny z właściwą książką; wybory poboczne nie zmieniają kanonu poza wskazanymi wyjątkami |
| NAR-011 | Wdrożyć progresję i odblokowanie trzech DLC | NOT_STARTED | jasny warunek ukończenia, run_id, idempotentne odblokowanie i brak wielokrotnego przyznania |

### P05 — Świat 1:1 i geodata

| ID | Zadanie | Status | Kryterium zamknięcia |
|---|---|---|---|
| WORLD-001 | Powiązać sceny wszystkich 146 grywalnych rozdziałów (140 głównych + 6 bonusów) z mapą lokacji z SRC-004 | NOT_STARTED | każda scena ma miasto, zakres, współrzędne, datę i obszar gry; sloty bonusowe są mapowane oddzielnie od głównej progresji |
| WORLD-002 | Dokończyć rejestr licencji, proweniencji, epok i hashy źródeł PL/CZ | PARTIAL — OSM attribution istnieje | każda warstwa ma legalny status, źródło, datę, CRS i SHA-256 |
| WORLD-003 | Uzupełnić rzeczywiste dane OSM/BDOT10k/ČÚZK dla lokacji wykorzystywanych przez fabułę | PARTIAL — 397 budynków/145 dróg z częściowych wycinków | komplet geometrii potrzebnej do wszystkich scen, bez fikcyjnego domykania ulic |
| WORLD-004 | Pobrać i zaimportować oryginalne CityGML LoD1/LoD2 GUGiK dla obszarów fabularnych | PARTIAL — importer, bez pełnej paczki | rzeczywiste budynki, potwierdzony CRS, osie, wysokości i geometrię |
| WORLD-005 | Dokończyć NMT PL i CZ wraz z pionowym wyrównaniem datum | PARTIAL — CZ QA, PL brak pełnego rastra | źródłowe wysokości, jawny datum, maska NoData, zgodne krawędzie sektorów, test punktów kontrolnych |
| WORLD-006 | Zbudować budynki 3D, drogi, mosty, place i charakterystyczne punkty | NOT_STARTED | geometria 1 m = 1 m, brak wymyślonych wysokości i skracania odległości |
| WORLD-007 | Dodać elewacje, dachy, wnętrza publiczne i rekwizyty zgodne z datami 2023–2025 | NOT_STARTED | fotoreferencje, wersje historyczne, zgodność kadrów i brak danych prywatnych |
| WORLD-008 | Zrealizować HistoricVariantSystem | NOT_STARTED | ta sama lokacja ładowana zgodnie z datą sceny, bez mieszania epok |
| WORLD-009 | Rozwinąć streaming sektorów, LOD/HLOD, origin shifting i asynchroniczne przygotowanie danych | PARTIAL — 13 sektorów OSM; ograniczenia głównego wątku | stabilne p95/p99 i limity RAM/VRAM w symulacjach low/mid/high |
| WORLD-010 | Zbudować testy geodezyjne i foto-match wszystkich lokacji krytycznych | NOT_STARTED | odległości, położenie, krawędzie, wysokości i kadry mieszczą się w zatwierdzonych tolerancjach |
| WORLD-011 | Zatwierdzić każdą lokację w rejestrze miasta | NOT_STARTED | status CITY_1_TO_1_ACCEPTED wyłącznie z kompletem źródeł, pomiarów, epoki i raportu QA |

### P06 — Postacie, scenografia, animacja i cinematic

| ID | Zadanie | Status | Kryterium zamknięcia |
|---|---|---|---|
| ART-001 | Uzupełnić Character Art Bible o pełny roster obu kampanii i 55 portretów | PARTIAL — dokument kierunku istnieje | każdy model ma unikalne ID, źródło, wiek kanoniczny, wygląd i relacje |
| ART-002 | Wykonać modele głównych postaci: Andrzej, Weronika, Zuzia, Paulina, Wiola i postacie wspierające | NOT_STARTED | komplet modeli 3D, front/side/back, 360°, zgodność twarzy i proporcji |
| ART-003 | Wykonać mapy tatuaży, ubrania, włosy, materiały i rekwizyty | NOT_STARTED | poprawna anatomiczna lewo/prawo, tekstury, UV, brak lustrzanych napisów |
| ART-004 | Zbudować rig ciała, motion capture, retargeting i bibliotekę zachowań | NOT_STARTED | chodzenie, interakcje, dialog, gesty dłoni, siadanie, reakcje i QTE bez penetracji |
| ART-005 | Zbudować facial rig, blendshapes, spojrzenia, mikroekspresje i lipsync | NOT_STARTED | dialogi PL/EN zsynchronizowane z mimiką, stabilna jakość na profilu Android |
| ART-006 | Zrealizować środowiska wewnętrzne, rekwizyty, pojazdy i crowd system | NOT_STARTED | każda scena ma komplet zasobów, kolizje, oświetlenie i LOD |
| CIN-001 | Rozwinąć storyboard i animatik wszystkich sekwencji | PARTIAL — CH01 shotlist draft | wszystkie shoty mają ID, kamerę, czas, postacie, dialog, źródło i status |
| CIN-002 | Wykonać pełne cinematic z kamerami, przejściami i kontrolą skip/replay | NOT_STARTED | wszystkie sceny odtwarzają się deterministycznie i można je wznowić |
| CIN-003 | Wykonać motion/facial capture lub równoważne animacje aktorskie | NOT_STARTED | biblioteka aktorska i retargeting zaakceptowane dla wszystkich postaci |
| CIN-004 | Wykonać dialogi, narrację, efekty, muzykę i miks audio PL/EN | NOT_STARTED | brak zastępczych nagrań udających materiały autorskie; komplet napisów i miksu |
| CIN-005 | Zbudować pipeline assetów z hashami, wersjami, zależnościami i walidacją | PARTIAL — planner i walidator istnieją | każdy asset z manifestem, źródłem, licencją, SHA-256, profilem jakości i testem importu |

### P07 — Dwa produkcyjne vertical slices

| ID | Zadanie | Status | Kryterium zamknięcia |
|---|---|---|---|
| VSLICE-AND-001 | Doprowadzić AND-CH01 od greyboxu do jakości referencyjnej produkcyjnej | PARTIAL — obecny CH01 jest greyboxem | pełny prolog, kurtyna, scena, dialogi, interakcje, wybór, fotografia, konwergencja i zapis |
| VSLICE-WER-001 | Doprowadzić WER-CH01 do jakości referencyjnej produkcyjnej | PARTIAL — szkic w kodzie | foyer, widownia, gala, Zuzia, dialogi, wybory, animacje, kanon i osobny zapis |
| VSLICE-CROSS-001 | Zrealizować pełne przejście obu vertical slices w PL i EN | NOT_STARTED | 4 przebiegi: Andrzej PL/EN, Weronika PL/EN; start, wybór, zapis, restart, kontynuacja, koniec |
| VSLICE-CROSS-002 | Przetestować krzyżowe przełączanie kampanii | NOT_STARTED | zapis Andrzeja nie zmienia Weroniki; zapis Weroniki nie zmienia Andrzeja; migracja starych zapisów |
| VSLICE-MOBILE-001 | Wykonać symulacje docelowych profili Android | NOT_STARTED | 30 FPS jako bazowy cel rozgrywki; raport p50/p95/p99, RAM/VRAM, temperatury modelowane, czas ładowania i awarie |

**Gate P07:** oba rozdziały referencyjne spełniają standard DoD. Nie rozpoczynać masowej produkcji kolejnych rozdziałów przed zaliczeniem obu.

### P08 — Produkcja wszystkich 146 grywalnych rozdziałów (punkt po punkcie)

Zakres P08 obejmuje 140 rozdziałów głównych oraz 6 rozdziałów bonusowych post-game. Liczba 143 oznacza wyłącznie rekordy indeksu źródłowego (70 rozdziałów Andrzeja + 70 głównych rozdziałów Weroniki + 3 źródłowe rozdziały Aktu Łaski); nie jest liczbą wszystkich slotów grywalnych. Trzy bonusy Andrzeja są dodatkowymi treściami gry i nie tworzą nowych rozdziałów książki.

Każdy wiersz to osobny punkt realizowany sekwencyjnie. W obrębie rozdziału obowiązuje ten sam pełny pipeline: źródło → scenariusz → graf wyborów → lokacje → storyboard → modele/animacje → audio/napisy → implementacja → testy → profilowanie → zapis i odbiór. Nie rozpoczynać kolejnego rozdziału, dopóki aktualny nie spełni DoD.

#### 8A. Kampania Andrzeja — Człowiek Roku (70 rozdziałów)

| ID | Akt | Obecny artefakt | Status produkcji |
|---|---|---|---|
| AND-01 | I | CH01 greybox; niezaakceptowany produkcyjnie | NOT_ACCEPTED |
| AND-02 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-03 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-04 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-05 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-06 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-07 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-08 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-09 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-10 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-11 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-12 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-13 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-14 | I | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-15 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-16 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-17 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-18 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-19 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-20 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-21 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-22 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-23 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-24 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-25 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-26 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-27 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-28 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-29 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-30 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-31 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-32 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-33 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-34 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-35 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-36 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-37 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-38 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-39 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-40 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-41 | II | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-42 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-43 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-44 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-45 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-46 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-47 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-48 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-49 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-50 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-51 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-52 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-53 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-54 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-55 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-56 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-57 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-58 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-59 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-60 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-61 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-62 | III | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-63 | IV | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-64 | IV | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-65 | IV | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-66 | IV | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-67 | IV | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-68 | IV | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-69 | IV | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |
| AND-70 | IV | indeks ID/aktu; adaptacja i scena oczekują | NOT_ACCEPTED |

**Bonusy post-game Andrzeja — odblokowanie dopiero po ukończeniu AND-CH01–70:**

| ID | Warunek | Obecny artefakt | Status produkcji |
|---|---|---|---|
| AND-BONUS-01 | POST-GAME | autorska treść gry do opracowania; nie jest rozdziałem książki | NOT_ACCEPTED |
| AND-BONUS-02 | POST-GAME | autorska treść gry do opracowania; nie jest rozdziałem książki | NOT_ACCEPTED |
| AND-BONUS-03 | POST-GAME | autorska treść gry do opracowania; nie jest rozdziałem książki | NOT_ACCEPTED |

#### 8B. Kampania Weroniki — Oczami Alienatorki (70 rozdziałów głównych + 3 bonusowe post-game)

| ID | Akt | Obecny artefakt | Status produkcji |
|---|---|---|---|
| WER-01 | I | WER-CH01 greybox w kodzie; runtime niezweryfikowany | NOT_ACCEPTED |
| WER-02 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-03 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-04 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-05 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-06 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-07 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-08 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-09 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-10 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-11 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-12 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-13 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-14 | I | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-15 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-16 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-17 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-18 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-19 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-20 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-21 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-22 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-23 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-24 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-25 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-26 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-27 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-28 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-29 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-30 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-31 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-32 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-33 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-34 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-35 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-36 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-37 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-38 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-39 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-40 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-41 | II | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-42 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-43 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-44 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-45 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-46 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-47 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-48 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-49 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-50 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-51 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-52 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-53 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-54 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-55 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-56 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-57 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-58 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-59 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-60 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-61 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-62 | III | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-63 | IV | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-64 | IV | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-65 | IV | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-66 | IV | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-67 | IV | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-68 | IV | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-69 | IV | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-70 | IV | indeks rozdziału/strony; adaptacja i scena oczekują | NOT_ACCEPTED |
| WER-BONUS-01 | POST-GAME | źródłowy WER-CH71 / Akt Łaski; odblokowanie po ukończeniu WER-CH01–70 | NOT_ACCEPTED |
| WER-BONUS-02 | POST-GAME | źródłowy WER-CH72 / Akt Łaski; odblokowanie po ukończeniu WER-CH01–70 | NOT_ACCEPTED |
| WER-BONUS-03 | POST-GAME | źródłowy WER-CH73 / Akt Łaski; odblokowanie po ukończeniu WER-CH01–70 | NOT_ACCEPTED |

**Wymagany porządek produkcji:** AND-CH01 → AND-CH70, następnie WER-CH01 → WER-CH70. Bonusy AND-BONUS-01…03 i WER-BONUS-01…03 są osobnym etapem post-game i pozostają zablokowane do ukończenia odpowiedniej kampanii. Dla każdej pozycji tworzymy pełne dowody.

**Wymagane artefakty na jeden rozdział:**
1. chapter_source.json — źródło, wersja książki, strony drukowane/PDF, status kanonu.
2. chapter_design.md — sceny, beaty, chronologia, postacie, lokacje i kamera.
3. chapter_graph.json — wybory, flagi, warunki, konwergencje i inwarianty.
4. chapter_shots.json — shotlist i animatik z identyfikatorami.
5. Manifest assetów — postacie, otoczenie, rekwizyty, animacje, audio, napisy i hashe.
6. Sceny silnika — wszystkie zasoby i interakcje rzeczywiście wykonywalne.
7. Testy — jednostkowe, integracyjne, E2E, zapisu/wznowienia i wszystkich gałęzi.
8. Raport symulacji wydajności i bezpieczeństwa.
9. Status DONE dopiero po odczytaniu commitu i ponownym uruchomieniu testów.

### Gate P08

- 70/70 rozdziałów Andrzeja zaliczonych.
- 70/70 głównych rozdziałów Weroniki zaliczonych.
- 3/3 bonusy każdej kampanii dostępne dopiero po jej ukończeniu i objęte osobną walidacją.
- 100% decyzji i przejść krytycznych pokryte testami.
- Żaden rozdział nie ma brakującej wersji PL/EN, sceny, zapisu lub źródła.
- Zakończenia obu kampanii zachowują własny kanon.

### P09 — Dodatki, galerie, portrety i DLC

Materiały poniżej są osobnymi rekordami. Nie wliczają się do 140 rozdziałów głównych ani 6 slotów bonusowych post-game; pozostają zasobami dodatkowymi poza 146 grywalnymi rozdziałami. Liczba 143 dotyczy indeksu źródłowego, nie liczby rozdziałów głównych.

#### 9A. Pionki na szachownicy — 55 portretów Weroniki

| ID | Zakres | Obecny stan |
|---|---|---|
| WER-PORTRAIT-01 | Portret 1/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-02 | Portret 2/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-03 | Portret 3/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-04 | Portret 4/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-05 | Portret 5/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-06 | Portret 6/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-07 | Portret 7/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-08 | Portret 8/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-09 | Portret 9/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-10 | Portret 10/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-11 | Portret 11/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-12 | Portret 12/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-13 | Portret 13/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-14 | Portret 14/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-15 | Portret 15/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-16 | Portret 16/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-17 | Portret 17/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-18 | Portret 18/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-19 | Portret 19/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-20 | Portret 20/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-21 | Portret 21/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-22 | Portret 22/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-23 | Portret 23/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-24 | Portret 24/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-25 | Portret 25/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-26 | Portret 26/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-27 | Portret 27/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-28 | Portret 28/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-29 | Portret 29/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-30 | Portret 30/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-31 | Portret 31/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-32 | Portret 32/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-33 | Portret 33/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-34 | Portret 34/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-35 | Portret 35/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-36 | Portret 36/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-37 | Portret 37/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-38 | Portret 38/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-39 | Portret 39/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-40 | Portret 40/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-41 | Portret 41/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-42 | Portret 42/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-43 | Portret 43/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-44 | Portret 44/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-45 | Portret 45/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-46 | Portret 46/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-47 | Portret 47/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-48 | Portret 48/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-49 | Portret 49/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-50 | Portret 50/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-51 | Portret 51/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-52 | Portret 52/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-53 | Portret 53/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-54 | Portret 54/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |
| WER-PORTRAIT-55 | Portret 55/55 | Indeks sekcji „Pionki na szachownicy”; karta i asset niezaimplementowane | NOT_STARTED |

#### 9B. Ten, który to pisał — 18 rozdziałów autorskich

| ID | Zakres | Obecny stan |
|---|---|---|
| WER-AUTHOR-01 | „Ten, który to pisał” 1/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-02 | „Ten, który to pisał” 2/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-03 | „Ten, który to pisał” 3/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-04 | „Ten, który to pisał” 4/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-05 | „Ten, który to pisał” 5/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-06 | „Ten, który to pisał” 6/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-07 | „Ten, który to pisał” 7/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-08 | „Ten, który to pisał” 8/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-09 | „Ten, który to pisał” 9/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-10 | „Ten, który to pisał” 10/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-11 | „Ten, który to pisał” 11/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-12 | „Ten, który to pisał” 12/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-13 | „Ten, który to pisał” 13/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-14 | „Ten, który to pisał” 14/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-15 | „Ten, który to pisał” 15/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-16 | „Ten, który to pisał” 16/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-17 | „Ten, który to pisał” 17/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-AUTHOR-18 | „Ten, który to pisał” 18/18 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |

#### 9C. List otwarty — 9 rozdziałów

| ID | Zakres | Obecny stan |
|---|---|---|
| WER-OPEN-01 | „List otwarty” 1/9 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-OPEN-02 | „List otwarty” 2/9 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-OPEN-03 | „List otwarty” 3/9 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-OPEN-04 | „List otwarty” 4/9 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-OPEN-05 | „List otwarty” 5/9 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-OPEN-06 | „List otwarty” 6/9 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-OPEN-07 | „List otwarty” 7/9 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-OPEN-08 | „List otwarty” 8/9 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |
| WER-OPEN-09 | „List otwarty” 9/9 | Sekcja źródłowa zindeksowana; implementacja bonusowa nie rozpoczęta | NOT_STARTED |

#### 9D. DLC

| ID | Zakres | Status |
|---|---|---|
| DLC-01 | Pakiet dodatkowy 1 — treść do zdefiniowania na podstawie materiałów i decyzji autora | NOT_STARTED |
| DLC-02 | Pakiet dodatkowy 2 — treść do zdefiniowania na podstawie materiałów i decyzji autora | NOT_STARTED |
| DLC-03 | Pakiet dodatkowy 3 — treść do zdefiniowania na podstawie materiałów i decyzji autora | NOT_STARTED |

Dla każdego DLC wymagane są: źródło, zakres, lista scen/assetów, odrębny identyfikator pakietu, warunek odblokowania, zachowanie po reinstalacji, test idempotencji, lokalizacja PL/EN i test kompatybilności z ukończonymi zapisami. Nie wolno wymyślać tytułów ani fabuły DLC przed źródłowym określeniem zakresu.

### P10 — Lokalizacja, dostępność i UX końcowy

| ID | Zadanie | Status | Kryterium zamknięcia |
|---|---|---|---|
| UX-001 | Przejść wszystkie ekrany w poziomie na profilach proporcji 16:9–22:9 | NOT_STARTED | brak obciętych przycisków, tekstu, napisów i elementów QTE |
| UX-002 | Ujednolicić napisy, fonty, kontrast, skalowanie, kolory i czytelność | NOT_STARTED | test kontrastu, dynamicznej długości tekstu i czytnych plansz |
| UX-003 | Dodać opcje dostępności: QTE assist/no-time, czułość kamery, auto-skip powtórzeń, napisy i głośność | NOT_STARTED | wszystkie ustawienia przetestowane i zapisane |
| UX-004 | Ukończyć lokalizację PL/EN dla wszystkich kampanii i bonusów | NOT_STARTED | walidator wykrywa 0 brakujących kluczy; testy dialogów i plansz |
| UX-005 | Zbudować system dodatkowych locale bez przebudowy grafu narracji | NOT_STARTED | dodanie pakietu języka nie zmienia ID decyzji ani zapisów |

### P11 — Testy, bezpieczeństwo, wydajność i kompletność

| ID | Zadanie | Status | Kryterium zamknięcia |
|---|---|---|---|
| QA-001 | Zbudować pełną macierz testów funkcjonalnych 146 grywalnych rozdziałów oraz dodatków | NOT_STARTED | każdy content ID, w tym 6 bonusów post-game, ma test źródła/pochodzenia, wejścia, wyboru, zakończenia, blokady odblokowania i zapisu |
| QA-002 | Uzyskać 100% pokrycia gałęzi krytycznej logiki | NOT_STARTED | ChoiceLedger, NarrativeGraph, SaveStore, CampaignRouter, questy, galeria i DLC: 100% gałęzi |
| QA-003 | Testować wszystkie warianty wyborów i konwergencji | NOT_STARTED | żadna gałąź bez testu; replays i idempotencja sprawdzone |
| QA-004 | Dostosować release gate do lokalnych dowodów i symulacji | PARTIAL — schema 2 istnieje | lokalne testy/raporty/hash wystarczają; brak wymogu zewnętrznego audytu lub niedostępnego URL |
| QA-005 | Zasymulować awarie: offline, brak miejsca, opóźnione I/O, uszkodzone assety, crash podczas zapisu, restart i update | NOT_STARTED | deterministyczne testy fault-injection bez utraty postępu |
| QA-006 | Wykonać Blue Team: wejścia, path traversal, JSON, save tampering, injection, sekrety, logi, asset manifests | NOT_STARTED | wszystkie krytyczne przypadki testowane i naprawione; brak sekretów w historii repo |
| QA-007 | Zmierzyć p50/p95/p99 frametime, FPS, RAM/VRAM, loading, streaming, draw calls i rozmiary assetów | PARTIAL — instrumentacja referencyjna | raport dla low/mid/high profilu i każdej sceny krytycznej |
| QA-008 | Przetestować długie sesje, zmianę scen, temperaturę modelowaną i degradację zasobów | NOT_STARTED | brak narastającego wycieku; system quality scaler utrzymuje budżety |
| QA-009 | Sprawdzić całkowitą zgodność wersji, migracji, backupów i reinstalacji | NOT_STARTED | save upgrade matrix wszystkich poprzednich schematów i dwóch kampanii |
| QA-010 | Zbudować raport pokrycia wszystkich 146 grywalnych rozdziałów i wszystkich dodatków | NOT_STARTED | 0 pozycji bez statusu i 0 fałszywie zaakceptowanych pozycji; 143 rekordy źródłowe są raportowane osobno od 146 slotów grywalnych |
| QA-011 | Uruchomić cały zestaw testów lokalnie, deterministycznie i odtworzalnie | NOT_STARTED | komplet komend z exit code 0; GitHub Actions nie jest jedynym dowodem |
| QA-012 | Wykonać test aktualizacji APK, awarii i rollbacku | NOT_STARTED | aplikacja wraca do poprzedniego poprawnego stanu, zapisy obu kampanii zachowane |

### P12 — Android build, wydanie i utrzymanie

| ID | Zadanie | Status | Kryterium zamknięcia |
|---|---|---|---|
| REL-001 | Zbudować aktualny Android debug APK z commitowanej wersji | PARTIAL — stary build istnieje, nowy wymaga ponownego eksportu | APK ARM64 ma poprawny podpis debug, archiwum, manifest i SHA-256 |
| REL-002 | Zbudować produkcyjny APK/AAB z bezpiecznym podpisywaniem | NOT_STARTED | klucze nie trafiają do repo; podpis i certyfikat weryfikowane lokalnie |
| REL-003 | Sprawdzić upgrade applicationId, wersji i migracji zapisów | NOT_STARTED | instalacja aktualizacyjna zachowuje oba zapisy; test reinstalacji i backupu |
| REL-004 | Zbudować paczkę wydania: binaria, manifest assetów, licencje, changelog, hash | NOT_STARTED | kompletna, odtwarzalna dystrybucja w jednym archiwum |
| REL-005 | Przygotować privacy policy, informacje o danych offline i kontrolę zgód | NOT_STARTED | brak niejawnego transferu danych; logi bez danych wrażliwych |
| REL-006 | Przygotować procedurę rollbacku i odzyskania stanu użytkownika | NOT_STARTED | przetestowany rollback aplikacji i migracji zapisów |
| REL-007 | Zamknąć finalny raport produktu | NOT_STARTED | 146/146 grywalnych rozdziałów (140 głównych + 6 bonusów) oraz dodatki, testy, wydajność, geodata i build mają prawdziwe dowody |

---

## 5. Macierz pokrycia całości — wymagane 100%

| Domena | Zakres do pokrycia | Punkty roadmapy | Minimalny dowód 100% |
|---|---|---|---|
| Kanon i źródła | obie książki, 143 rekordy indeksu źródłowego (140 głównych + 3 źródłowe rozdziały Aktu Łaski), strony, cytaty i chronologia | SRC-001…SRC-008 | 100% rekordów źródłowych; trzy oryginalne bonusy Andrzeja oznaczone oddzielnie jako treści gry |
| Główna kampania Andrzeja | CH01–CH70, 4 akty, kanoniczny finał | P08 / AND-01…70 | 70/70 zaliczone; 3 bonusy post-game osobno |
| Główna kampania Weroniki | CH01–CH70 | P08 / WER-01…70 | 70/70 zaliczone; 3 bonusy post-game osobno |
| Dwugłos | zdarzenia wspólne, sprzeczności narracji, osobne perspektywy | SRC-003, NAR-001…010 | brak mieszania kampanii |
| Postacie | pełny roster, 55 portretów, tatuaże, stroje, mimika | SRC-005, ART-001…006, P09 | komplet modeli i portretów |
| Rozgrywka | TPP, eksploracja, dialogi, wybory, QTE, konsekwencje | NAR-001…011 | wszystkie gałęzie testowane |
| Fotografia / galeria | aparat, dowody, zdjęcia, 55 portretów, Bo to jest farsa | NAR-006, NAR-009, P09 | każdy unlock/replay przetestowany |
| Paulina / Wiola | 4 okazje, 16 wariantów, CH59 zawsze obecne | NAR-008 | 16/16 przebiegów |
| Miasta 1:1 | wszystkie sceny z atlasu źródeł, teren, budynki, mosty, epoki | WORLD-001…011 | każda lokacja zaakceptowana |
| Cinematic | shotlist, animatik, kamera, mocap, facial capture | CIN-001…005 | 100% sekwencji z manifestami |
| Audio | dialogi, narratorzy, muzyka, efekty, nagrania chronione | CIN-004, SRC-006 | 0 brakujących lub udawanych mediów |
| PL/EN | UI, scenariusze, dialogi, napisy, galeria, DLC | APP-005, UX-004 | 0 brakujących kluczy |
| Bonusy PDF | 55 portretów, 18 rozdziałów autorskich, 9 listów | P09 | 82/82 rekordy i assety |
| DLC | 3 osobne pakiety | NAR-011, P09 | 3/3 paczki, unlock i replay |
| Zapisy/offline | dwa save'y, migracje, backup, brak sieci | APP-006…008, NAR-008 | pełna macierz crash/offline |
| Android | input, UI, profile sprzętu, build, update | APP, ARCH, VSLICE, REL | symulacje low/mid/high i poprawny pakiet |
| Bezpieczeństwo | Blue Team, privacy, rights, secrets, path validation | SRC-006, QA-006, REL-005 | 0 otwartych problemów krytycznych |
| Wydajność | p50/p95/p99, FPS, RAM/VRAM, streaming, termika | ARCH-006, WORLD-009, QA-007/008 | raport ze wszystkich scen krytycznych |
| Release | podpis, hash, package, rollback, backup | REL-001…007 | kompletny raport i odtwarzalna paczka |

**Wynik końcowy 100%:** żaden wiersz macierzy nie może pozostać bez przypisanych zadań, testów i dowodów. Wszystkie ID rozdziałów oraz rekordów dodatkowych muszą mieć status DONE. Brak źródła, brak sceny, brak assetu lub brak testu oznacza, że dany rekord nie jest ukończony.

---

## 6. Zależności i blokady

Kolejność nadrzędna:

GOV → SRC → ARCH → APP → NAR → WORLD → ART/CIN → VSLICE → 146 PLAYABLE CHAPTERS (140 MAIN + 6 POST-GAME) → EXTRAS/DLC → QA → RELEASE

Zasady dodatkowe:
- P08 nie rozpoczyna się bez dwóch zaliczonych vertical slices P07.
- P09 nie rozpoczyna się, zanim podstawowe mechaniki galerii i odblokowań z NAR-006/NAR-009/NAR-011 nie są stabilne.
- Pełna produkcja miasta nie wyprzedza mapowania lokacji w SRC-004.
- Assety postaci nie przechodzą do produkcji masowej przed zamrożeniem Character Art Bible i decyzją silnika.
- Żaden cytat, prywatne nagranie, fotografia ani materiał dziecka nie trafia do publicznego repozytorium jako plik źródłowy.
- Warianty fabularne nie mogą być uznawane za kanoniczne tylko dlatego, że działają w kodzie.

---

## 7. Aktualny punkt wykonawczy

GOV-001 i GOV-002 są zamykane przez commit dodający ten plik i wskazanie go w README oraz docs/DELIVERY_ROADMAP.md.

Bieżący punkt wykonawczy: **SRC-003 — dwugłosowa oś czasu wydarzeń i rejestr scen wspólnych/rozbieżnych.**

SRC-002 pozostaje zamknięty: 140/140 rozdziałów głównych ma przegląd źródłowy, a 6 bonusów ma oddzielne identyfikatory i bramki post-game. Wskaźniki produktu pozostają rozdzielone: 143 rekordy indeksu źródłowego, 140 rozdziałów głównych, 146 grywalnych slotów.

Postęp SRC-003:
- 34 zdarzenia w `data/perspective_timeline.json`; każda pozycja zachowuje osobne perspektywy, ograniczenia wiedzy i referencje do rozdziałów/stron PDF.
- `data/perspective_timeline_coverage.json` mapuje 140 rozdziałów i rozróżnia częściowe powiązanie od braku przeglądu.
- Kandydaci datowi są tylko sygnałami do przeglądu; nie są automatycznie scalani.
- Walidator `reference/perspective_timeline.py` sprawdza zdarzenia, odnośniki do PDF oraz spójność indeksu pokrycia.
- Testy regresyjne `reference/test_perspective_timeline.py`: 15 przypadków. Testy są dodane; wykonania lokalnego interpretera nie oznaczono jako PASS.

SRC-003 pozostaje IN_PROGRESS — liczba zdarzeń nie jest równoznaczna z pełnym pokryciem wszystkich wydarzeń w obu kampaniach.

Zakres bieżący:
1. ręcznie rozstrzygać kandydatów datowych przez porównanie odpowiednich fragmentów obu książek;
2. uzupełniać zdarzenia wspólne i równoległe, nie scalać retrospekcji ani zdarzeń jedynie zbieżnych datą;
3. utrzymać pokrycie rozdział-po-rozdziale i oznaczać nieprzejrzane fragmenty;
4. rozszerzyć testy o integralność mapowania kandydatów, referencji i statusów;
5. zamknąć SRC-003 dopiero po przeglądzie wszystkich istotnych zdarzeń z obu perspektyw.

P02 pozostaje zablokowane. P01 trwa do ukończenia SRC-003…SRC-008 oraz spełnienia całej bramki P01.

## 8. Historia aktualizacji

| Wersja | Zmiana |
|---|---|
| 1.0 | Utworzenie nadrzędnej roadmapy; objęcie dwóch książek, 143 rekordów indeksu źródłowego, 140 rozdziałów głównych, sześciu bonusów post-game (146 slotów grywalnych), 82 rekordów dodatków i trzech DLC |
| 1.1 | Ujednolicenie liczby grywalnych rozdziałów i indeksu źródeł; doprecyzowanie kryteriów QA/release; aktualizacja postępu SRC-002 do 135/140 rozdziałów głównych po przeglądzie WER-CH36–65 |
| 1.2 | Zamknięcie SRC-002 po przeglądzie 140/140 rozdziałów głównych; walidacja sześciu slotów post-game; aktywacja SRC-003 jako jedynego bieżącego punktu P01 |
| 1.3 | Rozbudowa SRC-003 do 23 zdarzeń i 56 referencji źródłowych; dodanie walidatora oraz 11 testów regresyjnych; 9 scenariuszy mutacyjnych PASS; dalsza praca nad pełnym pokryciem obu kampanii |
| 1.4 | Rozszerzenie SRC-003 do 34 zdarzeń i aktualizacja raportu mapowania 140 rozdziałów; rozdzielenie scen wspólnych i zdarzeń równoległych; daty kandydatów bez auto-scalania |
| 1.5 | Rozszerzenie walidatora o kontrolę indeksu 140 rozdziałów; dodanie testów pokrycia, aktualności referencji i ochrony przed fałszywym scaleniem kandydatów; łącznie 15 przypadków testowych |
| 1.6 | Ręczne rozstrzygnięcie 14 kandydatów datowych: 1 powiązana sekwencja bez scalania i 13 przypadków bez wspólnej sceny; zachowanie 37 wcześniejszych potwierdzonych powiązań |
| 1.7 | Korekta AND-CH12/WER-CH13: wspólny powrót dotyczy AND-CH13/WER-CH13; indeks kandydatów waliduje teraz dokładną parę źródłową i rozróżnia statusy rozstrzygnięć |
| 1.8 | Dodanie czterech zdarzeń z lutego 2024 na podstawie porównania rozdziałów AND-CH03–05 i WER-CH03–05; pokrycie rozdziałów wzrosło do 77/140 |
| 1.9 | Uporządkowanie historii roadmapy bez duplikatów wersji i wskazanie kanonicznego rekordu powrotu dla pary AND-CH13/WER-CH13 |
| 2.0 | Dodanie dwóch scen z marca 2024: rekolekcje i spotkanie dziadków (relacja Andrzeja z drugiej ręki) oraz szkolny odbiór Zuzi z asymetryczną wiedzą obojga narratorów; pokrycie 81/140 |
| 2.1 | Naprawa budowania tabeli historii: usunięto powtórzony rekord 1.0; walidacja unikalności wersji po ponownym odczycie |
| 2.2 | Dodanie wspólnej sceny podziału miejsc do spania w mieszkaniu przy Konopnickiej (AND-CH08/WER-CH08); pokrycie 83/140 |
| 2.3 | Dodanie przekazania czekoladowego zająca 30 marca oraz osobnego wpisu o równoległych scenach nocy wielkanocnej 31 marca; pokrycie 87/140 |
