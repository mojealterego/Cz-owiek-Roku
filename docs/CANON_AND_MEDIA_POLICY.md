# Kanon dwóch kampanii, pochodzenie źródeł i bezpieczeństwo wydania

## Hierarchia
1. Ostatnia zatwierdzona dyrektywa autora.
2. Książka przypisana do wybranej kampanii:
   - **Andrzej:** „Człowiek Roku” (409 stron; 4 akty, 70 rozdziałów).
   - **Weronika:** „Oczami Alienatorki” (70 rozdziałów w czterech aktach oraz dodatkowy Akt Łaski: rozdziały 71–73).
3. Indeks źródłowy właściwej książki; służy do mapowania rozdziałów i stron, nie zastępuje tekstu.
4. Materiały dodatkowe danej książki — tylko po potwierdzeniu, że należą do jej kampanii.
5. Starsze opracowania techniczne — **materiał pomocniczy**, mogą opisywać inną wersję lub perspektywę fabuły.

## Fakty kanoniczne vs adaptacja
Każda pozycja produkcyjna wymaga statusu `SOURCE_VERIFIED`, `USER_DIRECTED` lub `PROPOSED_ADAPTATION`, identyfikatora kampanii i wskazania strony właściwej książki. Nie wolno używać strony z jednej książki jako źródła dla drugiej kampanii. Zdarzenia dodane do gry (np. opcjonalne styczniowe spotkania Pauliny) mają status `PROPOSED_ADAPTATION`, dopóki autor nie zatwierdzi ostatecznej inscenizacji. Sam wpis w indeksie nie dowodzi, że rozdział został zaadaptowany lub zaimplementowany.

## Niezmienne warunki
- **ANDRZEJ:** rozdziały 1–70 i cztery akty w kolejności „Człowieka Roku”.
- **WERONIKA:** rozdziały 1–70 i cztery akty „Oczami Alienatorki”; rozdziały 71–73 tworzą dodatkowy Akt Łaski i nie mogą zostać po cichu pominięte w zakresie tej kampanii.
- Identyfikatory są odrębne: `AND-CHNN` oraz `WER-CHNN`. Zapis, wybory, dowody i postęp są partycjonowane według kampanii.
- Każdy akt i rozdział otwierany cytatem **pobranym ze źródła i sprawdzonym prawnie**; nie zamieszczaj pełnej książki w tym repo.
- **Tylko kampania Andrzeja:** dialog CH14 i rozprawa o Jeepa CH60 mają `VERBATIM_LOCK`; nie dopisuj alternatywnych wypowiedzi w obrębie chronionych bloków.
- Dwa oryginalne nagrania Zuzi: `AWAITING_APPROVED_MEDIA`, wymagana weryfikacja praw, zgód, integralności plików, wersji napisów; nie syntetyzuj głosu dziecka.
- Postać określana w książce imieniem „Adrian” występuje w grze jako „Kierowca”; zachowaj kontrolowany rejestr aliasów poza buildem.
- **Tylko kampania Andrzeja:** CH59 — Paulina pojawia się w lodziarni przy każdej ścieżce; wariant relacji zmienia reakcję, nie samo zdarzenie.
- Każda książka zachowuje własny kanoniczny finał i kolejność zdarzeń. Wybory mogą zmieniać perspektywę, relacje, ślady, komentarz narratora i dostępność pobocznych zadań, ale nie mogą przenosić zdarzeń ani finału z jednej kampanii do drugiej.
- W WER-CH01 wybory mają status `PROPOSED_ADAPTATION` i zbiegają się przed kanonicznym wręczeniem nagrody/dedykacją; nie zmieniają tych zdarzeń źródłowych.
- Galeria „Bo to jest farsa”: odblokowania na podstawie odnalezienia lub wykonania zdjęcia; teksty narratorów są subiektywną opowieścią, nie potwierdzonymi ustaleniami o realnych osobach.

## Zasady publikacji w repo publicznym
Nie zamieszczaj żadnej z książek PDF, prywatnych zapisów dzieci, pełnych nagrań, prywatnej korespondencji, danych osobowych i oskarżeń wobec rozpoznawalnych osób bez zatwierdzenia prawno-redakcyjnego. Przechowuj oryginały obu książek i chronione media w kontrolowanym, prywatnym repozytorium zasobów, osobno od kodu; stosuj SHA-256, listy dostępu i manifest uprawnień. Dane pochodzące z książek można wykorzystać w gotowej grze tylko po przeglądzie uprawnień oraz bezpieczeństwa osób.
