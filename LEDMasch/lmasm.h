/***********************************************************************
 *
 *  PROJEKT:   LED-Maschine 1.2.2 fuer FreeGEOS
 *  DATEI:     lmasm.h  -  kleine Assembler-Funktionen fuer Watcom
 *
 *  Beim Zusammensetzen der LEDs steckt fast die ganze Rechenzeit in
 *  CopyFwd. LMKeepAwake steht in lmwach.asm.
 *
 ***********************************************************************/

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

/* Zustand der Grafikkarte lesen: Bit 3 = der Monitor springt gerade vom
 * Ende eines Bildes zum Anfang des naechsten */
extern byte VgaStatus(void);
#pragma aux VgaStatus =         \
    "mov dx,3dah"               \
    "in al,dx"                  \
    value [al]                  \
    modify exact [al dx];
#define VGA_RETRACE 8

/* Bildschirmschoner anhalten (TRUE) oder wieder erlauben (FALSE) */
extern void _pascal LMKeepAwake(Boolean on);
