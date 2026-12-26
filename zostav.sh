#!/bin/sh
# Zostaví slovenský katalóg aj hru a nainštaluje ju do ./hra
set -e
D=$(cd "$(dirname "$0")" && pwd)
if [ ! -d "$D/src" ]; then   # prvé spustenie: stiahne NetHack v presnej verzii a pridá úpravy
  U=$(cat "$D/patches/UPSTREAM"); T="$D/src.tmp"; rm -rf "$T"
  echo "Sťahujem NetHack ($U)…"
  git init -q "$T" && git -C "$T" remote add origin https://github.com/NetHack/NetHack.git
  git -C "$T" fetch -q --depth 1 origin "$U" && git -C "$T" checkout -q -b sk FETCH_HEAD
  git -C "$T" apply --whitespace=nowarn "$D/patches/nethack-sk.patch"
  (cd "$T/sys/unix" && sh setup.sh hints/linux.501)
  mv "$T" "$D/src"
fi
(cd "$D/sk" && python3 zostav.py)
cd "$D/src"
H="$D/hra/nh"
# „make install“ maže celý $H: nikdy nie pod bežiacou hrou, a uložené hry a výsledky treba zachovať
for p in /proc/[0-9]*; do
  case "$(readlink "$p/cwd" 2>/dev/null)" in
    "$H"|"$H (deleted)") echo "Hra beží (proces ${p#/proc/}), neinštalujem. Najprv ju ulož cez S." >&2; exit 2;;
  esac
done
Z="$D/hra-zaloha"
if [ -d "$H" ]; then
  rm -rf "$Z"; mkdir -p "$Z"   # len posledný stav, inak by sa vracali dohrané hry
  for f in save record logfile xlogfile livelog; do [ ! -e "$H/$f" ] || cp -a "$H/$f" "$Z/"; done
fi
vrat() { [ ! -d "$Z" ] || [ ! -d "$H" ] || cp -a "$Z/." "$H/"; }
trap vrat EXIT
# hacklib a makedefs najprv: pri paralelnom zostavení od nuly by hacklib.a vznikala dvakrát naraz a zostavenie by občas zlyhalo
{ make -C src WANT_WIN_TTY=1 WANT_WIN_CURSES=1 hacklib.a && make -C util WANT_WIN_TTY=1 WANT_WIN_CURSES=1 makedefs; } >"$D/build.log" 2>&1 || { tail -20 "$D/build.log"; exit 1; }
make -j"$(nproc)" WANT_WIN_TTY=1 WANT_WIN_CURSES=1 PREFIX="$D/hra" VARDIR="$H" HACKDIR="$H" SHELLDIR="$D/hra/bin" install >>"$D/build.log" 2>&1 || { tail -20 "$D/build.log"; exit 1; }
grep -E 'warning' "$D/build.log" | grep -v '^cc' || true
sed -i 's/^WIZARDS=.*/WIZARDS=*/' "$H/sysconf"   # súkromná inštalácia: ladiaci režim (-D) smie každý
# pohodlné ovládanie: predvoľby, ktoré prebije ~/.nethackrc aj NETHACKOPTIONS
grep -q '^# slovenské predvoľby' "$H/sysconf" || cat "$D/sk/predvolby.txt" >>"$H/sysconf"
