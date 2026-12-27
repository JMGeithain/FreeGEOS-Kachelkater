#!/bin/sh
# Spielregeln nachrechnen und Kachel/kkziel.goh schreiben (braucht gcc)
cd "$(dirname "$0")/.." || exit 1
t=$(mktemp -d)
grep -v '^@include\|^#pragma code_seg' Kachel/kkregel.goh > "$t/regel.h"
gcc -O2 -w -I"$t" -o "$t/pruefen" tools/pruefen.c && "$t/pruefen" > "$t/ziel" && cp "$t/ziel" Kachel/kkziel.goh
rm -r "$t"
