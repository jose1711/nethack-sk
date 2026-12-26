# Pre prekladateľov a vývojárov

Cesty sú od koreňa repozitára. Testy potrebujú Python s balíkmi `pexpect` a `pyte`; `testy/mena_dvojako.py` aj `hunspell` so slovníkom `sk_SK`. Dočasné súbory idú do `$NHTMP` (inak `/tmp`). Dočasný priečinok musí existovať.

Úpravy C kódu sa robia v `src/`; po každej zmene spusti `./uloz-patch.sh`, ktorý ich uloží do `patches/nethack-sk.patch`. Verzia NetHacku je v `patches/UPSTREAM`.

- `./nethack-sk` – spustí hru po slovensky (`-D` = ladiaci režim)
- `./zostav.sh` – zo slovníka vygeneruje `src/dat/lang_sk.po` a nainštaluje hru do `hra/`
- `sk/podstatne_mena.txt` – podstatné mená so vzorom, `sk/tvary.py` z nich robí pády
- `sk/prisery.txt`, `predmety.txt`, `slova.txt`, `pojmy.txt` – názvy; `sk/hlasky_*.txt` – vety
- `src/` – NetHack, vetva `i18n-wip`; úpravy enginu v `src/i18n.c`, `src/i18n_obj.c`, `include/i18n.h`

`sk/hlasky_pomoc.txt` – pomocníky a ponuky, `sk/prikazy.txt` – popisy príkazov, `sk/hlasky_skladane.txt` – vety skladané v C.

`sk/subory/` – celé texty pomocníka (`?`), do hry idú ako `dat/<meno>.sk`, riadok najviac 79 znakov; `sk/hlasky_volby.txt` – zoznam volieb, kontakt, verzia. Licencia ostáva zámerne po anglicky (jej text sa nesmie meniť).

Tamže aj `rumors.tru`, `rumors.fal` (veštby: riadok = riadok originálu, žiadne komentáre ani prázdne riadky, značka `[cookie] ` ostáva), `oracles.txt` (rady Orákula, do 79 znakov), `engrave.txt` (náhodné nápisy; Elbereth, `Vlad was here` a `ad aerarium` sa neprekladajú, hra ich porovnáva), `epitaph.txt` (náhrobky). Rod hráča sa v nich nedá prispôsobiť, vety musia byť neutrálne.

`sk/encyklopedia.txt` – heslá encyklopédie (`/`), všetkých 515. Formát je v hlavičke súboru, zoznam hesiel vypíše `python3 sk/encyklopedia.py`, originál `python3 sk/encyklopedia.py kľúč`. `zostav.py` z toho urobí `dat/data.base.sk` so všetkými heslami a ku každému pridá slovenské názvy príšer, vecí a miest aj bez diakritiky, takže sa po slovensky dajú hľadať aj nepreložené heslá. Test: `python3 testy/encyklopedia.py [tty|curses]` (~30 s).

`sk/hlasky_ladenie.txt` – opisy hodnôt volieb (`m O`) a texty ladiaceho režimu; obrazovky na prečítanie vypíše `python3 testy/ladenie.py volby|prikazy`. Mená volieb a hodnoty, ktoré sa píšu do nastavení (`full`, `run`…), ostávajú anglicky, rovnako licencia.

`sk/zelania.txt` – čo smie hráč napísať po slovensky pri želaní, genocíde, premene a (v ladiacom režime) tvorbe príšer: vlastnosti, synonymá, spojenia ako „mŕtvola %s“. Názvy vecí, artefaktov a príšer vo všetkých pádoch pridá `sk/zelania.py` samo, na diakritike nezáleží, angličtina platí ďalej. V katalógu sú to kontexty `typed object|monster|word`, v C `i18n_typed_object()` a `i18n_typed_monster()`. Dvojznačné slová vypíše `python3 zostav.py -z`. Test: `python3 testy/zelania.py [vsetko]` (~15 s, so všetkými názvami ~1 min).

`sk/questy/<povolanie>.txt` – texty questov (`quest.lua`), pred každým riadok `#číslo`; očíslovaný originál vypíše `python3 sk/questy.py Rog`. Text spoločný pre viac povolaní je len v súbore prvého z nich a musí byť neutrálny (mená len cez kódy). Kódy hry: `%p` meno, `%c` povolanie, `%r`/`%R` hodnosť/potrebná hodnosť, `%a` presvedčenie, `%d`/`%D` boh – vždy 1. pád; `%xC` = veľké písmeno; `%{u:a|b}` rod hráča, `%{d:a|b}` rod boha, `%d{g}` boh v páde (g d a l i). Iné skratky (`{1g}`, `[u]`) tu neplatia. `zostav.py` kontroluje kódy, dĺžku riadkov (79) a chýbajúce texty.
`sk/bohovia.txt` – slovenské mená bohov. Testy: `python3 testy/questy.py [povolanie…]` (všetky texty, obe pohlavia, ~30 s, výstup v `$NHTMP/questy_*.txt`), `python3 testy/quest_hra.py Priest female lawful tty _l` (skutočný quest: vstup, vodca, zadanie, cieľ).

Skratky vo vetách: `{1}` 1. argument, `{^1}` s veľkým písmenom, `{1g/d/a/l/i}` pád,
`{s:1i}` predložka s vokalizáciou (s/so), `{svoj1a}`, `zabil[u]` rod hráča, `zahynul[1]` rod a číslo 1. argumentu.

Nepreložené vety: `cd sk; python3 chyba.py [-c] súbor.c…` ich očísluje, `python3 chyba.py -z preklad.txt hlasky_X.txt` pripíše riadky `číslo=>preklad`.

`sk/tutorial.txt`, `sk/uvod_legacy.txt` – tutoriál a úvodný príbeh, `sk/hodnosti.txt` – hodnosti povolaní (muž/žena).
Texty, ktoré upstream do katalógu nepúšťa, sú sprístupnené v `sounds.c`, `options.c`, `i18n_mon.c`, `wintty.c`, `topl.c`, `cursmain.c` a `dat/tut-*.lua`.

## Ovládanie

- **Enter** otvorí ponuku (`#cmdmenu`, `docmdmenu()` v `cmd.c`): najprv veci naokolo (dvere, príšery, pasce, predmety na zemi, schody), potom skupiny príkazov; pri každom je aj jeho skratka. ESC sa vráti o krok späť.
- V okne curses sa v ponukách chodí šípkami, Enter vyberie; pri výbere viacerých vecí medzera označí a Enter potvrdí. Ide aj klikanie.
- Myš na mape: ľavé tlačidlo = krok, útok alebo ponuka daného miesta (aj „Cestovať sem“), pravé = čo to je. Pri výbere miesta na mape (`_`) Enter potvrdí.
- Predvoľby sú v `sk/predvolby.txt` (`zostav.sh` ich pridá do `hra/nh/sysconf`): curses, myš, numerická klávesnica, výber vecí ponukou, zbieranie peňazí. Vlastné `~/.nethackrc` ich prebije, napr. `OPTIONS=windowtype:tty,number_pad:0` vráti pôvodné ovládanie (Enter je potom „bež na juh“).
- V rozhraní tty šípky nefungujú (spúšťajú iné príkazy), preto je predvolené curses.
- Texty: `sk/hlasky_ovladanie.txt`, písmená skupín `cmdmenu|…` v `sk/pojmy.txt`. Test: `python3 testy/ovladanie.py [-v]` (~10 s).

Testy: `testy/uvod.py n w h f n` (prejde začiatok hry po klávesoch), `python3 t3.py sk1 sk2` (skloňovanie), `python3 testy/boj.py Samurai male 1` (skutočný boj),
`python3 testy/pomoc.py` (všetky položky `?`),
`python3 testy/zaciatok.py Valkyrie female jedlo|elixiry|zvitky|prutiky|pasce|miesta|obchod` (hlášky z prvých úrovní), `python3 testy/vety.py výstup.txt [semienko] [skupina…]` (každá preložená hláška so skutočnými menami, 3 266 viet za 20 s), `python3 testy/zhoda.py výstup.txt` (kontrola rodov v tomto výstupe), `python3 testy/veci.py [female|male]` (zdvíhanie, nádoby, drez, schody, obliekanie, nástroje; EN = zvyšok angličtiny), `python3 testy/review.py` (miesta opravené po code review), `python3 testy/luce.py` (rod a pád lúčov a striel),
`testy/upstream.sh` a `testy/upstream.py base|sk test_lang_it …` (porovnanie s pôvodnou verziou).

**Jednotnosť výrazov:** `sk/jednotne.txt` určuje, čím sa prekladajú opakované pojmy (leash = vodidlo, sink = drez…). `zostav.sh` upozorní na vetu, ktorá sa odchýli, aj na dvojicu viet líšiacich sa len koncovým znamienkom s iným prekladom.

- `testy/veci2.py [female|male]` – kopanie, krádeže, zvádzanie, teleport, jazda, hudba, inventár v skutočnej hre (~40 s)
- `testy/veci3.py [female|male]` – trón, rozhovory, premeny, kúzla, krištáľová guľa, lampy, choroby, príšery s predmetmi v skutočnej hre (~1 min)
- `testy/veci4.py` – artefakty, zručnosti, zoznam objavov, prehľad podzemia, hádzané elixíry, kňaz a kúzla príšer, démoni, výbuchy, sliz v skutočnej hre (~1,5 min)
- `testy/veci5.py` – hádzanie, rytie, písanie zvitkov, padací most (`testy/most.lua`), výstroj príšer, pomenúvanie, prezeranie okolia a záver hry v skutočnej hre (~1 min)
- `testy/veci6.py [female|male]` – prehľad postavy, správanie, kronika, zoznam zabitých a vyhubených v skutočnej hre (~20 s)
- `testy/tabulka.py [-v]` – tabuľka výsledkov a náhrobok; `python3 t3.py smrti` – ~115 príčin smrti (`testy/smrti.lua`)
- `testy/veci7.py [female|male]` – halucinácie, pomenované zvieratá, duchovia a cudzí hrdinovia (~30 s)
- `testy/veci8.py [female|male]` – hlášky mimo pôvodného katalógu: varovania pri jedle, konzervy, tričká, odrazy (~40 s)
- `testy/vestby.py [-v]` – veštby, nápisy, náhrobky a rady Orákula sa ťahajú z hry a porovnajú so `sk/subory`, potom koláčik, hrob, vrece a poplatok v obchode (~5 s)
- `testy/zvysok.py -s` – percentá a zoznam nepreložených položiek; `testy/retazce.py [súbor.c…]` – vety v C, ktoré nemá ani jeden katalóg
- `testy/skladane.py súbor…` – vety, ktoré C skladá z kúskov a nie sú v žiadnom katalógu
- `testy/pojmy.py`, `testy/krizom.py`, `testy/quest_mena.py`, `testy/encyklopedia_mena.py`, `testy/mena_dvojako.py` – krížová kontrola pojmov, mien a encyklopédie; prvé tri a posledný vypisujú zoznam na posúdenie, nie chyby
- `testy/morf/` – kontrola voči morfologickému slovníku z LanguageTool (`Dump.java` z neho urobí `$NHTMP/morf/sk.tsv`)
- `testy/snimky.py [priečinok]` – vyrobí snímky obrazovky zo skutočnej hry (~1 min, treba Pillow a písmo DejaVu Sans Mono); hra je náhodná, najlepšie snímky treba vybrať ručne
