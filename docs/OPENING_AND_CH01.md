# The Better Narative — reżyseria otwarcia i CH01

**Pierwszeństwo: instrukcja autora, następnie książka (strony PDF 3 i 17–20).**

## SEQ-000 — THE BETTER NARATIVE / PL+EN
- Pełna czerń, brak HUD.
- Po ciszy dźwięk mechanicznej migawki fotograficznej; centralny napis `THE BETTER NARATIVE`.
- Po tytule osobny ekran wyboru kampanii: `ANDRZEJ — CZŁOWIEK ROKU` albo `WERONIKA — OCZAMI ALIENATORKI`. Wybór uruchamia odrębny prolog, stan narracji i zapis postępu.
- Minimalna typografia w kości słoniowej. Nie używaj UI Quantic Dream ani ich muzyki.

## SEQ-001 — PROLOG / „SŁOWO OD CZŁOWIEKA ROKU”
- Montaż filmowy bez sterowania: obiektyw i wizjer aparatu; reflektory gali; nagrody; pokój dziecka i pusty korytarz; zerwane połączenie telefoniczne.
- Lektor **czyta całe „Słowo od Człowieka Roku” ze strony 3 książki**; wersja polska zachowuje dokładne brzmienie, przekład EN wymaga autoryzacji. Do momentu otrzymania zatwierdzonego tekstu i voice-overu produkcyjny asset pozostaje niedostarczony; nie używaj fikcyjnego „oryginalnego” audio.
- Kamera: 24 fps w cinematics wyłącznie przy zaakceptowanym profilu urządzenia; runtime gameplay ma cel 30 fps. Żaden kadr nie może ujawnić finału.
- Dźwięk muzyki stopniowo zanika przed wejściem kurtyny.

## SEQ-002 — KURTYNA I AKT I
- Fizycznie animowana, ciężka, bordowo-czerwona aksamitna kurtyna zasłania pełny ekran.
- Na kurtynie: `AKT I — PĘKNIĘCIE`; poniżej cytat `Każde pęknięcie zaczyna się od milczenia.`
- Po 2–4 s (podlega reżyserii i opcji pominięcia po ukończeniu raz) poły kurtyny odsuwają się na lewą i prawą stronę z odgłosem ciężkiej tkaniny.
- Zamiast przejść od razu do gameplayu: pojawia się osobna karta `ROZDZIAŁ I`, cytat `Piekło to inni.` — Jean-Paul Sartre, następnie książkowy dopisek Andrzeja o Cieszynie. Autor nakazał w planszy datę `Cieszyn 2023 r.`; oznacz jako `USER_DIRECTED`.
- Wznowienie obrazu z perspektywy Andrzeja stojącego **za kurtyną gali**.

## CH01 — PIERWSZY POZIOM, CIESZYN / GRUDZIEŃ 2023

### Scena 01: za kulisami
Kamienny hol, drewniana scena, ciemnoczerwone kulisy, kurz oświetlony reflektorami, szmer widowni. Bohater poprawia okulary, dotyka aparatu. Kamera zza prawego ramienia. Sterowanie ruchem dopiero po zakończeniu karty rozdziału.

### Scena 02: fotografia kontra wizerunek
Opcjonalne badanie 3 przedmiotów: aparat, program gali, fotografia rodzinna. Wizjer jest interaktywny — wybór kadru powoduje zapis obserwacji, ale nie automatyczne uznanie interpretacji za fakt. HUD tylko w trybie interakcji. Obiekty mają stabilne `evidence_id`.

### Scena 03: decyzja
`CH01-CHOICE-01`:
- A: fotografuj pierwszy rząd widowni — otrzymujesz zapamiętany kadr i inny późniejszy komentarz narratora.
- B: opuść aparat i obserwuj ludzi — otrzymujesz ślad pamięci dźwiękowej i inny komentarz.
Obie decyzje muszą mieć odrębne animacje, dźwięk, wpis `choice_ledger` i dialogiczną reakcję. Nie zmieniają wręczenia nagrody ani kanonu.

### Scena 04: nieuchronna konwergencja
Andrzej wychodzi na scenę, otrzymuje wyróżnienie. Światła chwilowo prześwietlają kadr. Potem krótka cisza i przejście do CH02. Przy przejściu system zapisuje `CH01_COMPLETED`, `CH01-CHOICE-01`, ewentualny wpis do galerii oraz checkpoint.

## Kampania Weroniki — WER-CH01 / AKT I — PRÓBA GENERALNA

Źródło: *Oczami Alienatorki*, PDF, strony 20–28. Rozdział rozpoczyna się w Cieszynie w grudniu 2023 r., w Teatrze im. Adama Mickiewicza.

### Sekwencje źródłowe
1. Weronika przychodzi do teatru z Zuzią przed galą.
2. W foyer zatrzymuje się przy szybie i obserwuje reakcje otoczenia.
3. Zuzia chce zobaczyć ojca i pomachać mu ze swojego miejsca.
4. Obie zajmują miejsca w pierwszym rzędzie; perspektywa skupia się na spojrzeniu Weroniki i radości dziecka.
5. Prowadzący zapowiada Andrzeja i jego wcześniejsze wyróżnienia.
6. Andrzej odbiera nagrodę i dedykuje ją Weronice oraz Zuzi.
7. Po gali Zuzia biegnie do ojca w foyer.

### Interakcje WER-CH01
- `THEATER_GLASS`: oględziny szyby w foyer i wizerunku, który Weronika chce pokazać.
- `ZUZI_SEAT`: obserwacja miejsca Zuzi i jej oczekiwania na ojca.
- `STAGE_GALA`: obserwacja sceny, gali i reakcji widowni.
- `WER-CH01-CHOICE-01`: `OBSERVE_STAGE` albo `FOCUS_ON_ZUZIA`. Wybór zmienia zapis perspektywy i komentarz narratora; gala, wręczenie nagrody oraz dedykacja pozostają kanoniczne (`canonical_outcome_locked`). Jest to `PROPOSED_ADAPTATION`, nie cytat ani nowe zdarzenie z książki.

WER-CH01 ma osobny identyfikator i zapis kampanii. Indeks rozdziałów Weroniki obejmuje 70 rozdziałów głównych oraz trzy dodatkowe rozdziały Aktu Łaski. Pełny tekst PDF i prywatne nagrania nie trafiają do publicznego repozytorium.
## Kryteria odbioru pierwszego poziomu
- Prolog bez grywalności i prawidłowe otwieranie kurtyny; epigraf osobno.
- PL i EN, kontrast i czytelność tekstu na ekranach 16:9 do 22:9.
- Dwie realne reakcje na wybór; zapis stanu po ponownym uruchomieniu.
- Obsługa dotyku (lewy wirtualny joystick, prawa strefa kamery, kontekstowa interakcja, aparat, pauza).
- Brak ukończenia, dopóki nie istnieje rzeczywisty wykonywalny build na Androidzie.

## Projekt stycznia 2025 — celowo oddzielny
Szczegółowy projekt Pauliny należy osadzić w oknie czasowym CH54 i opcjonalnych sekwencjach `PAU-OP1..PAU-OP4`. Pierwsza okazja: Paulina (29) idzie z siostrą Wiolą (23). Gracz może podejść lub przejść obok, a przy kolejnych okazjach zapoczątkować znajomość. W CH59 Paulina **zawsze** pojawia się w lodziarni; wczesny kontakt otwiera poboczne questy, ale nie zmienia głównego finału. Dodatkowe spotkania są `PROPOSED_ADAPTATION` i nie wolno udawać, że pochodzą bezpośrednio z tekstu książki.
