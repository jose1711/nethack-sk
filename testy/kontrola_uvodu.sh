#!/bin/sh
# Prejde naraz viac úvodov a vypíše riadky, v ktorých ostala angličtina.
cd "$(dirname "$0")/.." && T=$(mktemp -d -p "${NHTMP:-/tmp}"); i=0
while read -r keys; do i=$((i+1)); timeout 50 python3 testy/uvod.py $keys >"$T/$i" 2>&1 & done <<'K'
n w h f n y \r \r n \x18 \x1b ; \r \r . \x1b : i \x1b
n p e m \r \r \r n #quit\r y n n n n \r
y \r \r \r y \r \r \r h h h j j k \r #quit\r y \r \r i
n t m n \r \r \r n i \x1b d a w a 1 q * \x1b \x1b s s s s s , \x1b
n v h \r \r \r n #pray\r n o h k h z \x1b E \x1b
K
wait; cat "$T"/* > "${1:-/dev/stdout}"; rm -rf "$T"
