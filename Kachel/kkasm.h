/***********************************************************************
 *
 *  PROJEKT:   Kachelkater 1.0 fuer FreeGEOS
 *  DATEI:     kkasm.h  -  kleine Assembler-Funktionen fuer Watcom
 *
 *  Sie fuellen und kopieren Speicher wortweise. Beim Zusammensetzen der
 *  Bilder steckt fast die ganze Rechenzeit in diesen Funktionen.
 *
 ***********************************************************************/

/* n Bytes ab d fuellen: abwechselnd unteres und oberes Byte von pair */
extern void FillPair(byte *d, word pair, word n);
#pragma aux FillPair =          \
    "shr cx,1"                  \
    "rep stosw"                 \
    "adc cx,cx"                 \
    "rep stosb"                 \
    parm [es di] [ax] [cx]      \
    modify exact [cx di];

/* n Bytes von s nach d kopieren, vorwaerts */
extern void CopyFwd(byte *d, const byte *s, word n);
#pragma aux CopyFwd =           \
    "push ds"                   \
    "mov ds,dx"                 \
    "shr cx,1"                  \
    "rep movsw"                 \
    "adc cx,cx"                 \
    "rep movsb"                 \
    "pop ds"                    \
    parm [es di] [dx si] [cx]   \
    modify exact [cx si di];

/* n Bytes ab d durch eine Tabelle mit 256 Eintraegen schicken (Schatten
 * und Leuchten) */
extern void MapBytes(byte *d, const byte *tab, word n);
#pragma aux MapBytes =          \
    "push ds"                   \
    "mov ds,dx"                 \
    "next: mov al,es:[di]"      \
    "xlatb"                     \
    "stosb"                     \
    "loop next"                 \
    "pop ds"                    \
    parm [es di] [dx bx] [cx]   \
    modify exact [ax cx di];
