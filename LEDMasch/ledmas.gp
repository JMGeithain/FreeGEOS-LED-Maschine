##############################################################################
#
#  PROJEKT:   LED-Maschine 1.2.2 fuer FreeGEOS
#  DATEI:     ledmas.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     ledmas.app
longname "LED-Maschine"

# Kennung LEDM mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "LEDM"
tokenid    16506

type   appl, process, single
class  LMProcessClass
appobj LMApp

heapspace 9000
stack     4000

library geos
library ui
library ansic

resource AppResource  ui-object
resource Interface    ui-object
# Eigener Block, damit das Bild in voller Groesse ueber allem liegt
resource FloatUI      ui-object
# Die Leuchttafeln laufen im UI-Thread
resource Content      ui-object
resource ICONRESOURCE ui-object
resource StringsUI    lmem read-only shared
resource PointerRes   lmem read-only shared
resource TextCode     code read-only shared
resource DrawCode     code read-only shared
resource RunCode      code read-only shared
resource WakeCode     code read-only shared

export LMContentClass
export LMSignClass
