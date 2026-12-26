#!/bin/sh
# Zostaví (bez DLB) pôvodnú aj upravenú vetvu vedľa seba, na porovnanie upstream testov.
D=$(cd "$(dirname "$0")/.." && pwd); T="$D/testbuild"; mkdir -p "$T"
b() { v=$1; S="$T/$v/src"; H="$T/$v/hra/nh"
  [ -d "$S" ] || { mkdir -p "$T/$v"; cp -r "$D/src" "$S"; [ "$v" = base ] && git -C "$S" checkout -q -- . ; rm -f "$S/dat/lang_sk.po"; find "$S/src" "$S/util" -name '*.o' -delete; }
  [ "$v" = sk ] && (cd "$D/src" && git diff --name-only -- "*.c" "*.h" "*.lua" | while read -r f; do cmp -s "$f" "$S/$f" || cp "$f" "$S/$f"; done) && cp "$D/src/dat/lang_sk.po" "$S/dat/"
  sed -i 's/^NHCFLAGS+=-DDLB$/#&/' "$S/Makefile" "$S/src/Makefile" "$S/util/Makefile" "$S/dat/Makefile" 2>/dev/null
  (cd "$S" && make -j6 WANT_WIN_CURSES=1 WANT_WIN_TTY=1 PREFIX="$T/$v/hra" VARDIR="$H" HACKDIR="$H" SHELLDIR="$T/$v/hra/bin" install) >"$T/$v.log" 2>&1 || { echo "$v: zostavenie zlyhalo"; tail -5 "$T/$v.log"; exit 1; }
  cp "$S"/test/*.lua "$S"/test/*.po "$H/"; sed -i 's/^WIZARDS=.*/WIZARDS=*/' "$H/sysconf"; echo "$v: ok"; }
b base & b sk & wait
