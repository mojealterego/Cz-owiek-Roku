# Roadmap THE BETTER NARATIVE — stan oparty na dowodach

| ID | Zakres | Status | Kryterium zakończenia |
| --- | --- | --- | --- |
| G0.1 | Połączenie repo GitHub i zapis na main | DONE | SHA commitu oraz odczyt GitHub |
| G0.2 | Manifest 4 aktów / 70 identyfikatorów | DONE (indeks) | 70 wpisów, bez oznaczenia jako gotowe poziomy |
| G0.3 | Referencyjny model Pauliny / CH59 / DLC | DONE (Python) | 8 testów + 16 ścieżek |
| G0.4 | Dokument reżyserii otwarcia CH01 | DRAFT | źródłowa rewizja reżyserska i akceptacja autora |
| G0.5 | Character Art Bible dla obu perspektyw | DRAFT | komplet QA i zatwierdzone visual refs |
| G0.6 | Routing dwóch kampanii, niezależne zapisy i migracja zapisu CH01 | CODE COMMITTED; RUNTIME TEST UNVERIFIED | wybór bohatera, izolacja stanów, PL/EN, restart i wznowienie obu kampanii |
| G0.7 | Indeks Weroniki i źródłowy WER-CH01 | SOURCE INDEXED; GREYBOX SLICE IN CODE | 70 rozdziałów + Akt Łaski 71–73; 7 beatów WER-CH01; odbiór runtime nadal wymagany |
| G1 | Godot 4.5.2: projekt Android, ruch TPP, kamera, zapisy | PREVIOUS BASELINE CI VERIFIED; DUAL-CAMPAIGN REVALIDATION PENDING RUNNER | źródła Godot + runtime smoke dla obu kampanii + profilowanie na telefonie |
| G2 | Prolog/kurtyna/CH01 mobile greybox | ANDRZEJ BASELINE IMPLEMENTED; WERONIKA GREYBOX SLICE IN CODE; UPDATED APK PENDING | potwierdzić oba wejścia i interakcje w runtime/na urządzeniu; prolog audio nieobecny |
| WORLD.01 | WORLD 1:1 — specyfikacja i manifest geograficzny | SPECIFICATION WRITTEN | kontrakt, 8 rejestrów lokacji, walidacja |
| WORLD.02 | Dopasowanie scen książki do miast i lokalizacji | NOT STARTED | każda użyta lokacja ma rozdział/stronę/datę |
| WORLD.03 | Geospatial ETL EPSG PL/CZ + import bieżących danych OSM | PARTIAL REAL SOURCE IMPORT, CI VERIFIED | OSM: 397 budynków, 145 dróg, 13 sektorów; run 39466656392 i 39467589299 |
| WORLD.03b | Walidowany runtime płaskich obrysów Godot | DONE FOR CURRENT 2D SUBSETS | 2 osobne warstwy, 13 sektorów, test ID; Godot run 39525476547 |
| WORLD.03c | Kontrola OSM height i building:levels PL/CZ | CI VERIFIED, NO MEASURED HEIGHT VALUES | 397 budynków; 0 jawnych height, 225 levels; run 39524348026 |
| WORLD.03d | Importer prawdziwej geometrii GUGiK CityGML LoD1 2024 | SOURCE IMPORTER VERIFIED, REAL ARCHIVE PENDING | walidacja 3D posList, CRS, measuredHeight; run 39524991042 |
| WORLD.03e | DEM/NMT GeoTIFF → metryczne sektory 256 m PL/CZ | IMPLEMENTED AND QA TESTED; CZ REAL RASTER INTERNALLY SAMPLED | źródło + datum wysokościowy + identyczność krawędzi + NoData |
| WORLD.03f | Rzeczywisty czeski raster DMR5G z ČÚZK | REAL CZ GEO TIFF QA VERIFIED; RIGHTS AND VERTICAL REGISTRATION PENDING | EPSG:5514 / CZ-BPV; 4 kafle; 324 źródłowe próbki; run 39570793520; niepublikowane |
| WORLD.03g | Polska NMT GUGiK WCS i punktowe QA | METADATA VERIFIED; DOWNLOAD BLOCKED | ID DTM_PL-KRON86-NH_TIFF, osi WCS y,x; GetCoverage disconnected; po korekcie GetHByXY HTTP 502 |
| WORLD.03h | Rzeczywisty czeski DMR5G → siatka 3D Godot | INTERNAL QA VERIFIED, NOT DISTRIBUTED | 4 sektory, 324 źródłowe próbki, 512 trójkątów, 266,220–273,622m; run 39574730353 |
| WORLD.04 | Pełne historyczne miasta 1:1: Cieszyn/Český Těšín i pozostałe | NOT STARTED (ONLY 2D PARTIAL BASEMAP) | komplet miasta, źródłowe wysokości, teren, fotogrametria i foto-match |
| WORLD.05 | Historyczne warianty i produkcyjny streaming Android | PARTIAL (CURRENT OSM ONLY); HISTORY & PERF PENDING | prototyp streamer zweryfikowany CI; wymagane LOD/FPS/RAM, dane 3D i historia |
| WORLD.05a | Streamer bieżących sektorów OSM, indeks 256 m | GODOT CI VERIFIED, DEVICE UNTESTED | 13 sektorów indeksowanych, max 6/miasto, max 2 ładowania/klatkę/miasto, eviction; run 39586189163 |
| WORLD.06 | Debugowy podgląd metrycznych 2 ratuszy i 13 kafli OSM PL/CZ na Android | BUILD VERIFIED; DEVICE UNTESTED | strict Godot runtime run 39525476547; APK run 39525476347 |
| E2E.01 | Kontrakt testów CH01 PL/EN: menu, wybór kampanii, zapis i wznowienie | PREVIOUS ANDRZEJ BASELINE CI VERIFIED; DUAL-CAMPAIGN RUN PENDING RUNNER | Andrzej i Weronika × PL/EN; izolacja zapisów i migracja schematu |
| E2E.02 | Lokalna telemetria Godot: FPS/p95/statyczna pamięć/sektory | IMPLEMENTED, SYNTHETIC QA VERIFIED | telemetry tests run 39592458464; urządzenie nierozstrzygnięte |
| E2E.03 | Bramka produkcyjna dwóch kampanii i 12 kryteriów | DUAL-CAMPAIGN GATE IMPLEMENTED; RUNTIME CI UNVERIFIED; STATUS NOT_READY | 70 rozdziałów Andrzeja + 73 pozycje Weroniki; osobne sceny i dowody akceptacji; 12 blokad do odbioru |
| G3 | Modele 3D, facial rig, animacje, tatuaże | NOT STARTED | zatwierdzone modele z wydajnością LOD |
| G4 | Pełne kampanie: 70 rozdziałów Andrzeja + 70 rozdziałów i 3 rozdziały Aktu Łaski Weroniki | NOT STARTED | scenariusze, 143 sceny, decyzje, aktorstwo, testy i oddzielny odbiór obu kampanii |
| G5 | Galeria, 3 DLC, lokalizacje PL/EN i kolejne pakiety językowe, audio source-lock | NOT STARTED | komplet treści w obu kampaniach, pozytywne testy i zatwierdzenia mediów |
| G6 | Eksport The Better Narative APK, testy urządzeń, podpis produkcyjny | PREVIOUS DEBUG APK VERIFIED; RENAMED APK BUILD PENDING; RELEASE NOT STARTED | aktualny build ARM64, instalacja aktualizacyjna z zachowaniem applicationId, test dotyku/FPS/RAM i podpis release |

## Zakres gry po zmianie nazwy

- Nazwa produktu: **The Better Narative**. Android applicationId pozostaje niezmieniony w celu zachowania zgodności aktualizacji i lokalnych zapisów.
- Kampania **Andrzej**: adaptacja *Człowieka Roku*, 70 rozdziałów. Dotychczasowy CH01 i jego mechaniki pozostają punktem wyjścia.
- Kampania **Weronika**: adaptacja *Oczami Alienatorki*, 70 rozdziałów głównych oraz 3 rozdziały Aktu Łaski. WER-CH01 ma manifest źródłowy oparty na PDF, strony 20–28.
- Kampanie mają oddzielne zapisy, stany decyzji i punkty wznowienia. Wersje bazowe interfejsu: PL/EN; architektura dopuszcza kolejne pakiety językowe, które nie są jeszcze dostarczone.
- Stan implementacji po commitach `cd263224`, `d5907523`, `b033edbf`: routing i stan obu kampanii zapisane w kodzie; WER-CH01 jest slice'em greybox; nie oznacza to ukończenia 143 produkcyjnych scen.
## Reguła statusów
`DONE` tylko dla faktycznie zapisanych i sprawdzonych artefaktów. `DRAFT` nie oznacza akceptacji. `NOT STARTED` nie jest równoznaczne z niemożliwością. Poprzedni baseline Godot CI uruchamiał scenę i eksportował debug APK. Po zmianie na dwie kampanie nowe runy kończą się przed pierwszym krokiem: GitHub API zwraca `runner_id=0`, `steps=[]`, bez logów. Nie stanowi to wyniku testów kodu; runtime nowej rewizji pozostaje niezweryfikowany. Żaden z tych statusów nie jest benchmarkiem telefonu, testem dotyku ani dowodem osiągnięcia jakości AAA.

**Nowy dowód zmiany zakresu:** routing i niezależne zapisy obu postaci są w kodzie; indeks Weroniki zawiera 73 wpisy (70 głównych + Akt Łaski), a WER-CH01 ma siedem beatów źródłowych z PDF stron 20–28. Nie traktować tego jako gotowych poziomów produkcyjnych ani jako potwierdzenia działania Godot runtime. **Nowy dowód WORLD.03h:** Ciąg pobieranie ČÚZK → kontrola GeoTIFF → metryczny ETL → 4 prawdziwe siatki 3D w Godot został ukończony w CI (run 39574730353). Dane pozostają prywatne, w APK nie ma jeszcze rzeczywistego NMT. Pobranie PL NMT wymaga powtórnej próby GUGiK lub importu oficjalnego arkusza plikowego z jawnym pionowym datum. Nie wolno zgadywać transformacji KRON86 ↔ Bpv.

## Następny etap
Priorytet: etap WORLD.02 — mapowanie scen **obu książek** na konkretne miejsca i daty. Pierwsze źródłowo potwierdzone miejsce kampanii Weroniki to Teatr im. Adama Mickiewicza w Cieszynie (WER-CH01, grudzień 2023). Następnie WORLD.03 — pozyskanie rzeczywistych warstw dróg, obrysów budynków, NMT i rekonstrukcji historycznych z GUGiK/ČÚZK. Działający ETL pozyskał dwa bieżące wycinki OSM (397 obrysów budynków, 145 dróg) i sprawdził znaczniki wysokości: 0 height w metrach, 225 budynków z liczbą kondygnacji. Powstał testowany importer oficjalnego CityGML LoD1 2024; rzeczywista paczka powiatowa GUGiK, LiDAR, NMT i historyczne warianty nadal nie zostały zaimportowane. Demo Godot renderuje obrysy bez zmyślonych kondygnacji. Równolegle: rzeczywisty test istniejącego APK na telefonie (instalacja, klatki, interfejs, zapis, zdjęcia i powrót do gry). Potem wymiana scenografii testowej na modele produkcyjne. Równolegle odseparować chronione zasoby, skorygować scenariusze obu kampanii na podstawie wersji książek zatwierdzonych do ekranizacji i ukończyć pipeline modeli.

## Najnowszy dowód E2E
`release/e2e_gate.py` wymaga 143 pozycji produkcyjnych: 70 Andrzeja i 73 Weroniki. Bramka raportuje `NOT_READY`, dopóki obie kampanie nie mają kompletnych scen i indywidualnych zatwierdzeń. Historyczne CI #39593418298, #39592458464 i #39592458307 potwierdzają wyłącznie poprzedni baseline. Nowe runy po commitach dual-campaign (`cd263224`–`568acc39`) nie uruchomiły kroków: `runner_id=0`, `steps=[]`, logi niedostępne. **Brak wykonania testu nie jest PASS ani FAIL kodu.** Nowy runtime i APK pozostają niezweryfikowane.
