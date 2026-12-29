COMMENT @%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

PROJEKT:	LED-Maschine 1.2.2 fuer FreeGEOS
DATEI:		lmwach.asm  -  Bildschirmschoner anhalten

	Solange die Leuchttafel den Bildschirm fuellt, soll sie nicht nach
	ein paar Minuten dunkel werden. Den Schoner schaltet der Eingabe-
	Thread des Systems (IM) mit zwei Nachrichten aus und ein. Dafuer
	gibt es keine C-Schnittstelle, darum dieses Stueck Assembler.

	SPDX-License-Identifier: Apache-2.0
	2026 (c) Johannes Moeller, Syhra

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%@

include	geos.def
include	geode.def
include	resource.def
include	object.def
UseLib	ui.def
include	Internal/im.def

WakeCode	segment	resource
SetGeosConvention

; void _pascal LMKeepAwake(Boolean on)
;   on = TRUE:  Schoner anhalten
;   on = FALSE: Schoner wieder erlauben
global	LMKEEPAWAKE:far
LMKEEPAWAKE	proc	far	on:word
	uses	si, di
	.enter
	mov	ax, MSG_IM_ENABLE_SCREEN_SAVER
	tst	on
	jz	send
	mov	ax, MSG_IM_DISABLE_SCREEN_SAVER
send:
	call	ImInfoInputProcess		; bx = Eingabe-Thread
	clr	di
	call	ObjMessage
	.leave
	ret
LMKEEPAWAKE	endp

WakeCode	ends
