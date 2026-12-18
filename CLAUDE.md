# Notatki tradingowe: kontekst i zasady (aktualizacja 29.11.2026)

Odpowiadaj zawsze po polsku. Czas: polski (UTC+1).

## Zasady rysowania
- BTC rysuj na **OKX:BTCUSDC**, ETH na **OKX:ETHUSDC**.
- Zawsze rysuj **obie linie** trendu/kanału/trójkąta (górną i dolną), przedłużone w prawo (projekcja).
- Poziomy podpisuj po prawej stronie, bez nakładania się etykiet.
- Zaznacz zlecenia użytkownika i jego cenę likwidacji.
- Ciemny motyw, wykres jako obrazek PNG (Playwright, deviceScaleFactor 2).
- Skrypty do wykresów: `charts/` (raport dzienny, strefy BTC/ETH, trójkąt 4h).
- W TradingView na koncie użytkownika jest wskaźnik Pine „BTC trójkąt 4h (29.11)” (`charts/trojkat_btc.pine`).

## Checklista przy KAŻDEJ ocenie rynku / rysowaniu (BTC i ETH)
Sprawdzaj świeże dane, nie z pamięci:
1. **RSI 14 (Wilder) na 4h / 1D / 1W**, z oceną: <30 wyprzedanie, >70 wykupienie.
   Szukaj dywergencji: cena niżej, RSI wyżej = byczo, i odwrotnie.
   Skrypt: `charts/rsi.py`. Odniesienia: dna 2018/2022 miały RSI 1W ~25–30.
2. **Średnie tygodniowe**: 50W / 100W / 200W / 300W (BITSTAMP:BTCUSD, długa historia). Średnie dzienne 50D / 200D.
3. **Struktura**: wyższe/niższe dołki i szczyty, aktualne linie trendu (obie), trójkąty/kanały, Fibo.
4. **Wolumen** przy wybiciach; świece zamknięcia (4h / dzień 01:00 PL / tydzień pon. 01:00 PL).
5. **Funding** (OKX + Binance), Fear & Greed, ETF, wieloryby, USDT.D, ETH/BTC, NQ, VIX, DXY.
6. **Mapa / heatmapa likwidacji** (ZAWSZE): CoinGlass 1 tydz. + 24h (Binance), gdzie są klastry shortów nad ceną
   i longów pod ceną, ile mln $. To modele szacunkowe – podawać jako „magnes”, nie pewnik.
   Stan 28.11: shorty ~60,4–60,7k (24h), 61k (~536 mln $ intensywności), 62,2–62,5k i 64k (tydz.);
   longi ~57k; 24h Binance: ~349 mln $ shortów nad vs ~295 mln $ longów pod.
   Użytkownik (dłuższy interwał mapy, 1M/3M): nad 62k do ~75k DUŻO więcej płynności niż pod ceną.
   Nie mam podglądu mapy na żywo – prosić o zrzut CoinGlass z widocznym interwałem.
   Darmowe dane: `python3 charts/dane.py` (funding/OI/long-short z OKX, Fear & Greed z alternative.me).
   Binance API zablokowane (lokalizacja serwera). CoinGlass: klucz zapisany, ale brak planu API („Upgrade plan”).
7. **Pozycje użytkownika**: zapas do likwidacji BTC i ETH, które zlecenia są blisko.
Odczyty z 29.11.2026 ~08:00 PL: RSI BTC 4h 43,6 · 1D 26,6 · 1W 34,1 | ETH 4h 42,2 · 1D 27,9 · 1W 33,3.
RSI 1D przy dołku 21.11: BTC 17,4, ETH 19,2.

## Format raportu dziennego (obrazek)
Fear & Greed, RSI 4h/1D/1W z oceną, kupowanie spot, ETF (dni napływów/odpływów), wieloryby,
funding (zawsze, z oceną pozytywny/negatywny, też Binance), USDT.D, ETH/BTC, Nasdaq (NQ), VIX, DXY,
MVRV/realized price (BTC i ETH), STH-SOPR, heatmapa likwidacji. Ocena dnia −10…+10.

## Pozycje użytkownika (OKX, isolated margin), stan 25–28.11.2026
- **BTC**: 0,4637 BTC @ 71 098,7, dźwignia 4x, margin 16 304 USDC, likwidacja **36 191**.
  - **30.11 ~16:45 zamknięte 30% (~0,139 BTC) przy ~58 730** → zostaje ~0,3246 BTC, strata ~1 725 USDC.
    Dołożone 2 500 USDC.
  - **3–4.12 (krach „AI vs kryptografia”, BTC dołek ~50 000): wypełnione zlecenia 54/53/52/51/50 tys.** →
    ~0,4435 BTC, średnia ~66 000, **likwidacja 31 397** (4.12 rano, bez dopłat 250/zlecenie).
    Pozostałe zlecenia: 49/48/47/46/45 tys. Z dopłatą +1 250 likw. ~28,5k; po całej drabince z dopłatami ~27,5k.
  - **4–5.12: BTC dołek 44 521 (−16% pod realized 53k). Cała drabinka 54–45k wypełniona** → ~0,541 BTC, średnia ~62 600.
    Po dopłacie z wolnych 2 350 USDC (plan: ~700 BTC / ~1 650 ETH): **likwidacja BTC 29 700** (zrzut użytkownika).
    Bezpiecznik: tydzień (pon. 01:00) pod ~44k → redukcja. Brandt: cel prostokąta ~42–44k, duża formacja ~25–26k.
  - Każde +1 000 USDC depozytu obniża likwidację o ~2 170.
  - Drabinka zleceń kupna (wartość w USDC): 54k 1 398,6 · 53k 1 298,5 · 52k 1 248 · 51k 1 147,5 · 50k 1 100 ·
    49k 999,6 · 48k 945,6 · 47k 897,7 · 46k 897 · 45k 846 (razem ~0,2167 BTC).
    Po wypełnieniu wszystkich: średnia ~64 330, likwidacja ~36 700.
- **ETH**: 17,832 ETH @ 1 895,79, 5x, margin 12 970 USDC, likwidacja **1 177** (najsłabsze ogniwo).
  - **30.11 ~13:00 zamknięte 25% (~4,46 ETH) przy ~1 652** → zostaje ~13,37 ETH, strata ~1 085 USDC.
    Dołożone 1 400 USDC (reszta wolnego USDC zamrożona przez 10 zleceń drabinki BTC, ~2 700 USDC).
    **Stan 30.11 13:10: ~13,37 ETH @ 1 895,79, margin ~11 115 USDC, likwidacja 1 073.**
    Kolejne +1 000 USDC ≈ −75 $ likwidacji. BTC: margin 16 283,65, likwidacja 36 235,5 (funding zjada margin).
    **4.12 ~23:45 dołożone ~1 300 USDC → likwidacja ETH 974** (ETH ~1 496, wsparcie Cowena 1 500).
    Do 900 trzeba jeszcze ~1 000 USDC. Cowen: utrata 1 500 = kapitulacja do dołka cyklu (cele 1 340/1 180/1 055/955).
  - Każde +1 000 USDC obniża likwidację tylko o ~56,5.
  - Zamknięcie 30% (z ponownym dołożeniem marginu) → likwidacja ~970; zamknięcie 50% → ~690.
- Wzór (kalibrowany do OKX): likw ≈ (ilość·średnia − margin) / (ilość·0,993).
- Zrealizowana strata dotąd: BTC −2 057,62, ETH −688,15 USDC (razem ~−2 746 USDC ≈ 11 tys. zł).
- Rezerwa ~40 tys. zł. Cel: hossa / spłata hipoteki. Boi się scenariusza BTC < 40 tys.
- Plan: alarm ETH 1 550 → +2 000 USDC depozytu; ETH 1 400 → zamknąć 50%.
  Bezpiecznik: tydzień BTC pod ~44 tys. → zmniejszać, nie dokładać. Zamykać przez „Zamknij”/„Tylko redukcja”.

## STAN POZYCJI 5.12.2026 10:46 (zrzut OKX – źródło prawdy, NAJNOWSZY)
- ETH: zamknięte kolejne ~1,65 ETH (~20%) przy ~1 390, zwrot do depozytu → **~6,611 ETH @ 1 882,52, margin 7 252,2,
  likwidacja 790,9**, PnL −3 251. BTC bez zmian: likwidacja **19 789,4**, margin 19 737.
- 5.12 po południu nowe dołki: **BTC 40 787, ETH 1 242,5** (ok. 15:00 BTC 42 425 / ETH 1 301). Iran (Araqchi): powrót do dyplomacji warunkowo.
- Dniówka 5.12: BTC O 45 443 H 45 880 L 40 787 C 43 018; ETH C 1 328. 6.12 odbicie: BTC do 47 293 (~46 000), ETH do 1 453 (~1 425).
- Tydzień 30.11 zamknięty 46 400 (−22,6%) – nad bezpiecznikiem 44k. 8.12 ~21:40: BTC 47 700, ETH 1 437; wyższe dołki
  40 787 → 42 880 → 45 850 → 46 182; opór 48 745 / 50k / 52–54k. RSI BTC 4h 48 · 1D 26,6 · 1W 28,0 | ETH 46 · 28,6 · 28,9.
  F&G 6–13 od tygodnia, funding ~0, L/S kont ETH 3,15 (rośnie). Zapas: BTC −58%, ETH −45% do likwidacji. Ocena dnia −2.
- FOMC 9.12: świeca 20:00 knot 50 903 → 49 101, odrobione. Dniówka 9.12: BTC O 47 297 H 51 066 L 46 812 C 50 418 (+6,6%),
  ETH C 1 510 (H 1 541). 10.12 ~06:00: BTC 48 900, ETH 1 482.
  MCO 10.12 (1D): reakcja w niebieskiej strefie wewnątrz pomarańczowej 24 310–44 083; pomarańczowa (4) może trwać → możliwy
  jeszcze jeden dołek. Potwierdzenie dużego dołka dopiero po 5 falach w górę + 3 falach korekty. Opór: żółta linia ~55k.
  Czerwona strefa odbicia (Fibo): 38,2% 54 754 · 50% 59 844 · 61,8% 65 407 · 78,6% 74 232.
- 13.12 Vitalik: „jeśli Ethereum padnie przez apokalipsę AI w cyberbezpieczeństwie, mój majątek spadnie o ~90% – nie
  sprzedaję, przetrwamy”. = potwierdzenie, że narracja „AI łamie kryptografię/kontrakty” waży na ETH; ryzyko ogonowe ETH > BTC.
- 11.12 kolejka wyjścia ze stakingu ETH: 1,51 mln ETH (z 37 tys. 30.11, ×40 w 11 dni), czekanie ~27 dni, najwięcej od XI 2025
  (rekord 2,68 mln 12.09.2025). ~2,1 mld $ przy 1 386; ~56 tys. ETH/dzień do odblokowania do ~poł. I. Unstake ≠ sprzedaż
  (rotacje operatorów/LST, IX 2025 Kiln) – ale nawis podaży na okno słabości ETH; obserwować kolejkę wejścia i salda giełd.
- 6.12 Drake/EF: krzywa BN254 niebezpieczna (Tornado Cash ~492 mln $, RAILGUN/Privacy Pools ~100 mln $); ETH L1 i zwykłe portfele bez ryzyka; BTC nie dotyczy.
- OBA CELE OSIĄGNIĘTE (BTC < 24k, ETH < 850). Wolne USDC 0; rezerwa ~20 tys. zł poza giełdą (nie dokładać bez potrzeby).
- Od teraz: brak zakupów na dźwigni, uśrednianie tylko spot; co tydzień kontrola likwidacji (funding);
  przy odbiciu (BTC 58–63k / ETH ~1 900+) zmniejszać pozycje lub wycofywać depozyt.

- **PLAN SPOT (5.12)**: uśrednianie tylko na spocie (BTC/USDC, ETH/USDC), bez dźwigni. Podział ~70% BTC / 30% ETH.
  Stała kwota co tydzień + dodatkowe porcje przy poziomach: BTC ~40k, ~37–38k (balanced), ~35k, ~31,5k; ETH ~1 200, ~1 000, ~880.
  Część rezerwy (~10 tys. zł) nietykalna – nie na spot. Spot nie służy do ratowania futures.
  Harmonogram (8.12): start po FOMC (czw. 10.12), stała kwota ~120 USDC/tydz. (85 BTC / 35 ETH) do ~15.01.2027
  (koniec „okna słabości” Cowena); limity ~1 700 USDC: BTC 40k 300 · 37,5k 450 · 32k 450, ETH 1 200 250 · 1 000 250.
  ~15.01 bez nowego dołka pod 40,8k → niewypełnione limity podnieść / część kupić. Dzienne zamknięcie nad ~54k
  (realized) → nie czekać na głębokie poziomy. Na alarm ETH 1 100 (+1 000 USDC do depozytu) – z nietykalnej części.

## STAN POZYCJI 5.12.2026 10:42
- Zamknięte ~15% BTC i ~30% ETH przy BTC ~44,6k / ETH ~1 394; cały zwrot + rezerwa 2 370 dołożone do depozytów.
- **BTC**: ~0,4596 BTC (20 495 USDC przy 44 593), wejście **62 594,8**, margin **19 737**, likwidacja **19 789,4**, PnL −8 277.
- **ETH**: ~8,2635 ETH (11 519 USDC przy 1 394), wejście **1 882,52**, margin **8 066,79**, likwidacja **912,66**, PnL −4 036.
- Wolne USDC: **0**. Zrealizowany PnL (OKX, łącznie): −12 318,08. Użytkownik ma jeszcze ~20 tys. zł poza giełdą.
- BTC bezpieczny (pod całą strefą MCO 26,4k/24,3k). ETH: cel < ~850 → +1 000 USDC ≈ −122 $ likw. (do 800 ≈ 925 USDC).

## STAN POZYCJI 5.12.2026 07:46 (zrzut OKX – źródło prawdy)
- **BTC**: 0,5407 BTC (24 089 USDC przy 44 551), wejście **62 594,8**, margin **17 861,69**, likwidacja **29 768,7**, PnL −9 755.
- **ETH**: 11,805 ETH (16 539 USDC przy 1 401), wejście **1 882,52**, margin **10 801,31**, likwidacja **974,29**, PnL −5 684.
- Zleceń otwartych: 0 (drabinka BTC 54–45k wypełniona). Wolne USDC ~2 350. Na OKX brak auto-dokładania marginu (isolated).
- Dołek BTC 41 619 (5.12 noc, −21,5% pod realized 53k), ETH 1 323. Proponowane stopy „Tylko redukcja”:
  BTC 30% @38k (likw→~26,1k), kolejne 30% @34k (→~20,1k); ETH 33% @1 200 (→~859).

## STRATEGIA (5.12.2026, słowa użytkownika) – PRIORYTET: PRZETRWAĆ
- Cel od początku: uśredniać, nie łapać dołka. Błąd: uśrednianie NA DŹWIGNI (każdy zakup podnosił likwidację).
- Uważa, że dołek jest blisko, ale możliwy jeszcze jeden zrzut; dno może trwać miesiące. Najważniejsze: NIE DAĆ SIĘ ZLIKWIDOWAĆ.
- Zasady: likwidacja BTC < ~25k, ETH < ~850 (poza realnymi scenariuszami); żadnych nowych zakupów na dźwigni
  podnoszących likwidację – dalsze uśrednianie tylko spot albo z pełnym depozytem; rezerwa USDC na alarmy;
  funding przez miesiące zjada margin – sprawdzać likwidację co tydzień; przy odbiciach zmniejszać dźwignię.
- Propozycja 5.12: BTC −20% + dołożenie zwrotu (→ ~25,9k), ETH −25% + zwrot (→ ~830), 2 370 USDC rezerwy
  (alarmy BTC 38k / ETH 1 200). Alternatywa: limit TR 48,5k + stop TR 40,5k.
- PLAN 5.12 (sobota): częściowe TP/SL – BTC 0,1081 TP 48 500 / SL 40 500; ETH 2,95 TP 1 520 / SL 1 280.
  Po wykonaniu: anulować drugie, zwrot od razu do depozytu tej pozycji. Dniówka 6.12 pod ~43k lub tydzień 7.12 pod ~44k
  → redukcja po rynkowej. Bez wymuszonego zamykania przed FOMC 9.12 (podwyżka 0,25 wyceniona; ważne kropki/Powell) – chronią stopy.
- Dniówka 4.12: O 52 777 H 53 559 L 41 619 C 45 443 (−13,9%), długi knot, świeca kapitulacyjna 4h 21:00 (rekord wolumenu);
  potem wyższe dołki 43 019 / 43 939. RSI 1D 18,5, 4h 24,1 (5.12 ~09:00). Funding OKX ujemny/neutralny.

## Kluczowe poziomy BTC
- ATH 126 196 (−70% = 37 859, −75% = 31 549).
- Średnie tygodniowe (29.11): 50W ~73 830 · 100W ~88 010 · **200W ~68 350 (opór)** · **300W ~57 830 (wsparcie, rośnie ~50 $/tydz.)**.
- Strefa konfluencji **57,8–59,5 tys.**: 300W SMA, dołek bessy 57 773, Fibo 0,618 cyklu 57 770, dolna linia trójkąta, dół kanału log od 2017.
- **Balanced price ~36 700–38 000** (Bitbo 5.12: 36 731; Crypto Rover 38k; CoinGlass 20.11: 38 750; realized − transfer price; historycznie dna dotykały lub zbliżały się; 2022 dno tuż nad nią) – ~23–30% nad likwidacją BTC 29 770 (5.12).
- Realized price ~53 200–53 500 · CVDD ~47 450 · Fibo 0,65 ~54 230 · 0,786 ~39 170.
- Ext. fali C: 0,618 ~45 100, 100% ~40 030. FVG 1T 44–47 tys.
- Dołki: 55 090 (21.11), 57 224 (25.11), 58 733 (27.11) – wyższe dołki.
- Szczyty: 64 534 (23.11), 62 149 (27.11) – niższe szczyty.
- **Trójkąt 4h**: dolna linia przez 55 090 (21.11 01:00 PL) i 57 224 (25.11 09:00 PL), +~490 $/dzień;
  górna przez 64 534 (23.11 09:00 PL) i 62 149 (27.11 09:00 PL), −~620 $/dzień; wierzchołek ~30.11 23:00 PL.
- Opory: 62 700 i 66–67 tys. (likwidacje shortów).

## Kluczowe poziomy ETH
- Realized price ~2 300. Trójkąt 1 555–2 400; opory 1 930–1 950, 2 250.
- Linia 5-letnia ~1 575; dołki 1 505,8 (06.2026), 1 535,55 (21.11).
- Słaba strefa pod 1 385 do ~1 080; dalej ~1 000 i 880 (dołek 2022); 100% fali C ~850.
- ETH/BTC ~0,028: wsparcie 0,0272; byczo nad 0,029–0,032; niedźwiedzio pod 0,0255.

## Kontekst cyklu (29.11.2026)
- Tylko ~45% podaży BTC na plusie (jak przy FTX 2022); LTH-SOPR ~0,65 (kapitulacja).
- Wieloryby 1k–10k BTC: +121 tys. BTC w IV kw. 2026. UWAGA (analiza 10.12): Shark/Whale/Humpback razem w miesiącu
  +97 BTC przy 370 tys. BTC przesunięć (99,97% kompensacji) – to głównie przetasowanie adresów (giełdy, ETF, custody),
  nie akumulacja. Pojedynczej kohorty nie traktować jako sygnału; lepsze: salda giełd, przepływy ETF, podaż LTH.
- Cena pod kosztem prądu kopania (~61 tys.), kapitulacja górników.
- 500 dni do halvingu (11.04.2028) – historycznie strefa dna (2015, 2018, 2022), potem jeszcze 3–17% w dół.
- Afera WLFI/USD1 (28.11): depeg USD1 do 0,94; obserwować.
- MCO Global (29.11): realized price 52 993 – w tej bessie 0 zamknięć dziennych pod nią (wcześniej 4–10 mies. pod).
  ETF listopad −5,8 mld $ (rekord; poprzednie rekordy ≈ lokalne dołki). 418 dni od ATH (124 723 zamknięcie).
  Elliott MCO: najpierw odbicie (fala (2)) do ~66–73,5 tys. (Fibo 38,2–61,8%, linia ~70 760);
  wariant niedźwiedzi: (3) ~40,5–44 tys. ok. I–II 2027, (4) ~52–54 tys. ok. IV–V 2027,
  (5)/(c) strefa **41 748 (100%) – 35 054 (123,6%)** ok. VIII–IX 2027 (POD likwidacją BTC 36 191!);
  wariant byczy: c do ~95–100 tys. Opór 61–63 tys. (zielona linia MCO ~62,7–63 tys.).
  MCO „levels to watch” (28.11): opór od 65 995 (tylko po wybiciu nad 62 100); 62 100 = pierwszy test (odrzucony);
  **57 250 (dołek 25.11) = kluczowy poziom w dół → pęknięcie otwiera drogę do ~44 000**; realized 52 993.
  Alarm BTC 57 200 ≈ ETH ~1 550 → decyzja o ETH od razu, nie czekać na odbicie.
  Plan: redukcja 25% przy ~66 tys. + 25% przy ~69,3 tys. (ETH ~1 900 i ~1 980–2 000), odkup drabinką niżej;
  zwolniony margin dołożyć z powrotem, żeby likwidacja BTC była < ~30 tys.
- **MCO aktualizacja 5.12 (1D)**: megafon a–b wybity w dół; dołek 41,6k = pomarańczowe (3) LUB białe (1).
  Rozszerzenia: 100% 41 748 · 123,6% 35 054 · 138,2% 31 508 · 161,8% 26 417. Fibo cyklu: 50% 44 084 · 61,8% 34 485 · 78,6% 24 310 („estimate”).
  Wariant pomarańczowy: (4) ~44–45k, (5)=c/ii ~35k ok. I 2027. Wariant biały: (2) odbicie 58 189/62 903/67 998/75 974
  (38,2–78,6%), potem (3) ~35k, (4) ~44k, (5)=c/ii ~31,5k (ok. VII 2027), dół strefy 26,4k → cel likwidacji BTC < ~24k.
- **CST/eSTi 5.12 (1T, Murrey)**: 0/8 ultimate support 50 000 (przebite), −1/8 oversold 37 500, −2/8 extreme 25 000,
  −3/8 12 500; 1/8 62 500, 3/8 87 500. „Global support” (żółta linia od dołków 2018/2022) + VWAP ~30k ok. przełomu 2026/27
  – pytanie, czy tam dno. Fałszywa etykieta Satoshi (hack Arkham) 5.12 ~11:30 → knot 41 916; likwidacje 24h 3,84 mld $; F&G 6–9.
- **MCO ETH long-term 5.12**: fala C/y w strefie **1 062,57 (38,2%) – 663,94 (50%)**, 100% (C=A) **858,04**; długoterminowo 123,6% ~10 109.
  Likwidacja ETH 790,9 W ŚRODKU tej strefy → alarm ETH 1 100: dołożyć ~1 000 USDC z rezerwy zł (→ likw. ~640).
  MCO 16.12 (1W, ~05:00): ten sam scenariusz – dopóki ETH pod oporami 23,6% 1 507,52 / 38,2% 1 699,72 / 50% 1 872,83,
  cel strefa 1 062,57–663,94 (858 w środku). 16.12 ~05:30 ETH 1 406, BTC 45 008. Wcześniej (15.12 wieczorem)
  rekomendowałem opcję B: zamknąć ETH (zwrot ~4 000 USDC), BTC zostaje; użytkownik niezdecydowany, zmęczony psychicznie.
- Benjamin Cowen „Ethereum: Dubious Speculation” (28.11.2026): ETH/BTC krwawi przy zacieśnianiu; odbicie ETH/BTC
  ok. poł.–koniec XII do początku 2027, potem znowu w dół. ETH spada szybciej niż BTC. „Okno słabości” ETH jeszcze
  4–6 tyg. (do ~poł. I 2027), potem trudno być niedźwiedziem, bessa się kończy. Pytanie: niższy dołek (2018) czy
  wyższy dołek (2022) wobec dołka 1 505 z VI. Spadek ETH od ATH ~67%; −75% ≈ okolice dołka XI 2022 (~1 100–1 240)
  = przy likwidacji ETH 1 177! Długoterminowo BTC bezpieczniejszy niż ETH.
- Cowen „Bitcoin: Dubious Speculation” (XI 2026): wzorzec jak 2018 – dołek II, dołek lato, teraz „w drodze do dołka IV kw.”.
  Oczekiwany spadek od ATH 67–74% (= ~41,6k–32,8k; −71% ≈ 36,6k = LIKWIDACJA BTC!). Analogia podwyżki stóp: średnio −32%
  od dnia podwyżki (koniec IX, ~82–84k) → ~55–57k; dno średnio ~dzień 80–81 (teraz 72) → ok. 7–9 XII.
  FOMC 9.12.2026 (spodziewana podwyżka) = możliwa kapitulacja jak XII 2018 („dno na szczycie jastrzębiości”).
  Metale: niższe dołki, tydzień odbicia, potem niżej. Okno słabości do ~poł. I 2027; jeśli nie będzie niżej do tego
  czasu – raczej nie przez 8–10 mies. Bessa 59 tyg. (jak 2014) – w normie. Lekceważy dywergencje RSI/MACD.
- Cowen 10.12 (krótki termin): „niższy szczyt prawdopodobnie w ciągu tygodnia”. Ostatnie 3 odbicia: dołek na początku
  miesiąca, szczyt w połowie, reset do końca miesiąca; dołek XII = 5.12 (40 787). → szczyt ~poł. XII (51,1k z 9.12 lub
  trochę wyżej), potem spadek do końca XII / pocz. I (test dołka). CoinGlass 11.12: CVD spot −446 mln $ (spada od 51,1k),
  CVD futures +2,14 mld $ (longi na dźwigni łapią dołek) – niedźwiedzia rozbieżność; BTC ~46,8k.
- Cowen 15.12: słabość prawdopodobnie do końca roku (akcje ciągną w dół). W 2018 i 2022 cenowe dno przyszło 2–3 tyg.
  PO tygodniowej świecy kapitulacyjnej (u nas tydzień 30.11, dołek 40 787 5.12 → okno ~19–26.12). Wiatry przeciwne: DXY↑,
  długie rentowności↑, sezonowość roku midterm, korekta akcji. CPI ~3,6% (2018 ~2%). Im dłużej spadają akcje, tym
  większa szansa wycofania z wyceny ≥1 podwyżki → gdy BTC/metale „wywęszą” koniec podwyżek, wzrosty. 15.12 ~rano:
  BTC 44 270 (L24h 44 189), ETH 1 370 – zejście pod bezpiecznik tyg. 44k (liczy się zamknięcie pon. 21.12 01:00).
  15.12 ~12:50: dołek dnia BTC 43 646 / ETH 1 350 → odbicie do 45 380 / 1 386 (pula płynności 45–43k częściowo zebrana).
  Analityk PL 15.12: bias niedźwiedzi na tydzień (hedge-short), cena przy POC = NTZ, CVD – absorpcja popytu,
  MACD/RSI intraday spadkowe, pod EMA; wsparcia ~46k (słabe, już przebite) i ~41,5k (mocniejsze, knot/OB 4.12).
  Salomon CST 14.12: CVD perp przechodzi z longów na shorty, spot dalej sprzedaje → możliwy impuls w dół
  (15.12 zejście do 43,6k = częściowo zrealizowane). Kontra: dużo shortów przy wyprzedaniu = paliwo na short squeeze.
  Analityk PL 15.12 (makro, byczy sygnał): CapitalFlow – kapitał od rana do Tajwanu (półprzewodniki); Oracle (uważany
  za najsłabsze ogniwo AI) wyniki lepsze od oczekiwań; Truflation – inflacja spada (tania ropa); PPI 15.12 14:30 PL –
  niższe → szansa, że FED odpuści podwyżkę w I / gołębsze kropki 2027. BTC dołączy dopiero po trwałym trendzie akcji
  (opóźnienie). Spójne z Cowenem: koniec podwyżek = paliwo dla BTC, ale nie natychmiast.
  15.12 ~17:00 Nasdaq 100 death cross (50D < 200D), pierwszy od IV 2025 (tamten wypadł tuż PO dołku – sygnał opóźniony).
  Ocena: wskaźnik spóźniony, po ostrym spadku często blisko dna; potwierdza korektę akcji, nie przesądza dalszych spadków.
  17:16: BTC 44 911, ETH 1 381.
  Cowen 16.12 (żart „symulacja”): S&P 500 w 2. kadencji Trumpa idzie niemal 1:1 jak w 1. (2017–2018). Analogia:
  słabość IX–XII 2018, dno SPX 24.12.2018 (−20%), potem 2019 +29%; BTC dno 15.12.2018 (3,2k), w 2019 do 13,8k.
  Jeśli analogia trwa → dno akcji ~koniec XII 2026, potem mocny 2027.
  16–17.12: dołek BTC 42 464 / ETH 1 303 (wyższy niż 40 787 / 1 242), 17.12 ~03:35 odbicie do 45 194 / 1 439.
  STH-SOPR (CheckOnChain, Crypto Stasiak 17.12): najgłębszy spadek na wykresie, na poziomie/pod dołkiem III 2020 –
  krótkoterminowi sprzedają z rekordową stratą = kapitulacja. Historycznie takie wyrzuty ≈ lokalne dna (III 2020,
  VI i XI 2022), choć w bessie potrafiły się powtarzać. Spójne z oknem dna Cowena ~19–26.12.
  Takuri (@BearPigManDog, 17.12, 1W): wybity kanał wzrostowy → „T” (powrót do poziomu startu) = pozioma linia
  z 2022 ~17–18k (węzeł wolumenu), rysunek do ~2027. = POD likwidacją BTC 19 789! Ocena: znany niedźwiedź, wzór
  „za każdym razem” to wybiórczość; −86% od ATH (więcej niż 2018 −84%, wbrew malejącym spadkom). Szansa < 20k ~1–2%,
  ale to argument, by przy odbiciu obniżyć likwidację BTC (np. zwrot z ETH do depozytu BTC → ~11k).
  18.12 ~02:20: BTC 44 031 (L24h 43 838), ETH 1 430 (H 1 507).
- ETF cost basis (analiza 10.12, przepływy 11.01.2024–09.12.2026, 10 ETF bez GBTC): netto +50,26 mld $ (~572 tys. BTC);
  koszt FIFO 90 832 · WAC 79 412 · LIFO 69 084; IBIT ~80 800, FBTC ~75 100. Przy 48k pod wodą 77–98% (WAC ~909 tys. BTC,
  −31,5 mld $). Skupisko kosztów 65–75k = podaż „wyjść na zero” → opór (zgodny z 66–73k MCO i płynnością CoinGlass).
- F&G 7-dniowa średnia 6,1 (tydz. 7.12) = rekord strachu (poprzedni VI 2022: 7,4 przy ~20k; dno 5 mies. później,
  XI 2022 15,5k ≈ −22% od ceny / −12% od tygodniowego dołka). Analogia 1:1 → dno ~V 2027 przy ~36–38k (= balanced).
  Ale III 2020 skrajny strach = samo dno. Próba 1–2 przypadków. Tydzień 7.12: O 46 378 H 51 002 L 45 637 C ~48 000.
- Tydzień 7.12 zamknięty **47 582** (+2,5%), L 45 625 – nad bezpiecznikiem 44k. 14.12 rano BTC ~46 600, ETH ~1 435.
  Crypto Rover 14.12: „pękła 7-letnia linia trendu (1M, log od 2017)” – to ta sama linia co dół kanału log w strefie
  57,8–59,5k; pękła już 3–4.12. Potwierdzenie = zamknięcie miesiąca XII (31.12) pod nią. Teraz linia = opór ~58–60k
  (zgodny ze strefą redukcji 58–63k).
- Katalizatory 2027 (post z X, 14.12, niezweryfikowane poza EO 401(k) z 7.08.2025): 31.01.2027 szkice BIP odpornych
  na komputery kwantowe; 16.02.2027 wchodzą przepisy DoL o alternatywach w 401(k) (rynek ~10,8 bln $). Moja ocena:
  długoterminowo plus, krótkoterminowo mały wpływ (dostęp ≠ alokacja, adopcja latami; BIP = szkic, wdrożenie lata;
  spór o zamrożenie starych monet = możliwa zmienność). Terminy zbieżne z końcem „okna słabości” (poł. I).
- CryptoGoos 11.12: BTCUSD/USDT.D (1M) ~4 530 (dołek miesiąca 3 964), dna 2019/2020/2023 przy linii ~2 000 → „dno jeszcze
  nie”. Moja ocena: wskaźnik liczy spadek podwójnie (BTC↓ = USDT.D↑), dna ratio bywały PÓŹNIEJ niż dna ceny (2022/23);
  linia 2 000 ≈ BTC 20k przy USDT.D 10% / ~28–30k przy 14–15%. Sygnał słaby, ale spójny ze scenariuszem testu dołka.
- Moje szacunki (10.12, po FOMC): dołek 40 787 = dno ~45%; odbicie do ~55k najpierw ~50%, do 58–63k ~35%;
  nowy dołek < 40,8k (do ~lata 2027) ~55%; < 38k ~20%; < 32k ~8–10%; < 30k ~4%; likwidacja BTC (< 20k) ~1–2%;
  ETH < 1 100 (alarm) ~15–20%; likwidacja ETH (< 791) ~3–5%.
- Moje szacunki (5.12): balanced ~37–38k ~15–20%, BTC < 32k ~5–8%, < 30k (likw.) ~3–5%, < 20k ~1–3%; ETH < 1 000 ~10–15%.

## Bezpieczeństwo / prywatność
- Nie ujawniać danych osobowych użytkownika w zewnętrznych usługach.
- Nie używać forka pueschel88/Tradingview-MCP ani pakietu npm „tradingview-mcp”.
- Apify (scraping X) tylko za wyraźną zgodą użytkownika.
