/***********************************************************************
 *  PROJEKT:   Kachelkater 1.0 fuer FreeGEOS
 *  DATEI:     tools/pruefen.c  -  die Spielregeln auf dem PC nachrechnen
 *
 *  Benutzt Kachel/kkregel.goh unveraendert. Der Tipp des Spiels spielt
 *  jede Aufgabe 60-mal; geprueft wird, dass sich die neuen Teile immer in
 *  einer Reihenfolge legen lassen. Aus der mittleren Zahl der Teile wird das
 *  Ziel fuer drei Sterne. Aufruf: tools/pruefen.sh
 *
 *  Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0
 ***********************************************************************/
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef uint8_t byte; typedef uint16_t word; typedef int16_t sword;
typedef uint32_t dword; typedef int32_t sdword; typedef word Boolean;
#define TRUE 1
#define FALSE 0
#define NUM_COLORS  7
#define NUM_MOTS    4
#define KIND_MOT    (NUM_COLORS + 1)
#define NUM_KINDS   (NUM_COLORS + NUM_MOTS)
static dword sSeed;
static word Rnd(word n) { sSeed = sSeed * 1103515245u + 12345; return (word) (sSeed >> 16) % n; }
#include "regel.h"

#define RUNS 60
static int cmp(const void *a, const void *b) { return *(const int *) a - *(const int *) b; }

/* Lassen sich die Teile im Regal alle legen (nach dem Tipp)? */
static int CanAll(void)
{
    int i, n = 0;
    for (i = 0; i < NUM_TRAY; i++) n += gm.tray[i].on;
    return FindTip() && tipDepth == n;
}
int main(void)
{
    int l, r, i, bad = 0, lost = 0, stuck = 0, n[RUNS];

    printf("/***********************************************************************\n *\n"
           " *  PROJEKT:   Kachelkater 1.0 fuer FreeGEOS\n"
           " *  DATEI:     kkziel.goh  -  mit so vielen Teilen gibt es drei Sterne\n *\n"
           " *  ERZEUGT von tools/pruefen.sh - nicht von Hand aendern.\n *\n"
           " ***********************************************************************/\n\n"
           "static const byte parTab[NUM_LEVELS] = {");
    for (l = 1; l <= NUM_LEVELS; l++) {
        for (r = 0; r < RUNS; r++) {
            sSeed = l * 1000 + r * 77 + 5;
            NewGame((word) l);
            while (!GoalsDone()) {
                if (!FindTip()) { lost++; break; }
                PutPiece(tipSlot, tipX, tipY);
                if (TrayEmpty()) { MakeTray(); if (!CanAll()) stuck++; }
                if (gm.pieces > 240) { bad++; break; }
            }
            n[r] = gm.pieces;
        }
        qsort(n, RUNS, sizeof(int), cmp);
        i = n[RUNS / 2] * 115 / 100 + 1;
        printf("%s%d%s", (l - 1) % 12 ? " " : "\n    ", i > 250 ? 250 : i, l < NUM_LEVELS ? "," : "\n};\n");
    }
    /* Endlos-Spiel */
    for (r = i = 0; r < 20; r++) {
        sSeed = 99 + r;
        NewGame(0);
        while (gm.pieces < 1500 && FindTip()) { PutPiece(tipSlot, tipX, tipY); if (TrayEmpty()) { MakeTray(); if (!CanAll()) stuck++; } }
        if (gm.pieces < 1500) i++;
    }
    fprintf(stderr, "%d Aufgaben x %d: %d verloren, %d zu lang; Nachschub ohne Weg im Tipp: %d; endlos verloren: %d von 20\n",
            NUM_LEVELS, RUNS, lost, bad, stuck, i);
    return 0;
}
