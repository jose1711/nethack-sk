# NetHack po slovensky

Slovenský preklad hry [NetHack](https://www.nethack.org/) so skloňovaním: „3 dýky dopadli na padací poklop“, „Zasiahla si ľudskú zombie“. Vety sa prispôsobia aj rodu postavy.

![Mačiatko uhryzlo šakala. Šakal zahynul!](docs/snimky/boj.png)

> **Preložil to jazykový model.** Všetky texty preložila umelá inteligencia (LLM Claude) a s ňou vznikli aj úpravy kódu. Človek skontroloval len časť prekladu. Automatické kontroly strážia skloňovanie, rody a jednotnosť názvov, no kostrbatú či nevhodnú vetu nezachytia. **Ak nejakú nájdeš, [nahlás ju](../../issues/new/choose).** Opravy cez pull request sú tiež vítané.

Preložené sú hlášky, názvy príšer a predmetov, questy, encyklopédia, veštby, pomocník aj tutoriál. Želania sa dajú písať po slovensky, aj bez diakritiky. Pribudla ponuka príkazov na klávese Enter, takže netreba poznať všetky skratky.

Nie je to oficiálna verzia NetHacku. Vychádza z vývojovej vetvy `i18n-wip` (NetHack 5.0), takže môže obsahovať aj chyby samotnej hry.

| | |
|---|---|
| ![Úvodný príbeh](docs/snimky/uvod.png) | ![Ponuka príkazov na klávese Enter](docs/snimky/ponuka.png) |
| ![Inventár samurajky](docs/snimky/inventar.png) | ![Heslo bazilišok v encyklopédii](docs/snimky/encyklopedia.png) |

## Inštalácia (Linux)

Treba `git`, `make`, prekladač C, Python 3 a vývojové súbory knižnice `ncurses`:

- Debian, Ubuntu: `sudo apt install git build-essential python3 libncurses-dev`
- Arch Linux: `sudo pacman -S --needed git base-devel python ncurses`

```sh
git clone https://github.com/jose1711/nethack-sk.git
cd nethack-sk
./zostav.sh
./nethack-sk
```

`zostav.sh` stiahne NetHack v správnej verzii, pridá preklad a nainštaluje hru do priečinka `hra/`. Do systému nič nezapisuje. Terminál musí používať UTF-8. Na iných systémoch ako Linux to nie je vyskúšané.

## Ovládanie

- **Enter** otvorí ponuku: najprv veci naokolo (dvere, schody, predmety), potom všetky príkazy so skratkami.
- **?** je pomocník, **/** vysvetlí, čo je na mape, **S** hru uloží.
- V ponukách sa chodí šípkami, funguje aj myš.
- Vlastné nastavenia patria do `~/.nethackrc`. Pôvodné ovládanie vráti `OPTIONS=windowtype:tty,number_pad:0`.

## Ako nahlásiť chybu

[Založ hlásenie](../../issues/new/choose) a napíš, čo hra vypísala. Pomôže aj to, čo sa práve dialo a ako by to malo byť správne. Netreba poznať kód ani anglický originál.

## Ako opraviť preklad

Texty sú v priečinku `sk/`, jeden riadok je `originál=>preklad`. Po úprave spusti `./zostav.sh`, ktorý zároveň skontroluje značky a jednotnosť názvov. Formát opisuje [docs/VYVOJ.md](docs/VYVOJ.md).

## Prečo to nie je v oficiálnom NetHacku

Preklad vznikol preto, aby sa dalo občas zahrať si NetHack po slovensky, a je tu pre každého, komu sa to tiež hodí. Do oficiálneho projektu ho neponúkam: znamenalo by to dohadovať sa s autormi o úpravách kódu, ktoré si skloňovanie vyžiadalo, a preklad potom dlhodobo udržiavať. Do toho sa mi nechce.

Z rovnakého dôvodu nečakaj pravidelné aktualizácie na nové verzie NetHacku. Ak chce preklad niekto prevziať, rozvíjať alebo ponúknuť autorom, pokojne môže, licencia to dovoľuje.

## Koľko to stálo

Pri platbe cez API by to vyšlo približne na **155 $** (ceny z decembra 2026, bez DPH):

- asi 152 $ Claude Opus 5.6: preklad, úpravy kódu, testy, opravy aj zverejnenie, spolu vyše tisíc volaní modelu,
- odhadom 2 až 5 $ kontrola časti prekladu a kódu cez OpenAI Codex.

Z toho asi 124 $ padlo, kým bol preklad hotový, zvyšok stáli kontroly a opravy.

## Licencia

[NetHack General Public License](LICENSE), rovnako ako samotný NetHack. Zmenené súbory NetHacku sú vypísané na začiatku `patches/nethack-sk.patch`.

---

**In English:** an unofficial Slovak translation of NetHack 5.0 with full declension, built on the upstream `i18n-wip` branch. All texts were translated by an LLM (Claude) and only partly reviewed by a human. Please report mistakes in the issues.
