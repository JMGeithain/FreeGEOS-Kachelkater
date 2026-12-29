##############################################################################
#
#  PROJEKT:   Kachelkater 1.0.2 fuer FreeGEOS
#  DATEI:     kachel.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     kachel.app
longname "Kachelkater"

# Kennung KACH mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "KACH"
tokenid    16506

type   appl, process, single
class  KKProcessClass
appobj KKApp

heapspace 9000
stack     4000

library geos
library ui
library ansic
library sound

resource AppResource  ui-object
resource Interface    ui-object
# Das Spielfeld laeuft im UI-Thread; der Prozess-Thread spielt die Klaenge.
resource Content      ui-object
resource ICONRESOURCE ui-object
resource StringsUI    lmem read-only shared
# Bilder, erzeugt von tools/make_sprites.py (Namen siehe kksprite.goh).
# Die Zeilen zwischen den Marken schreibt das Werkzeug selbst.
# >>> Bilder
resource Spr000       lmem read-only shared
resource Spr001       lmem read-only shared
resource Spr002       lmem read-only shared
resource Spr003       lmem read-only shared
resource Spr004       lmem read-only shared
resource Spr100       lmem read-only shared
resource Spr101       lmem read-only shared
resource Spr102       lmem read-only shared
resource Spr103       lmem read-only shared
resource Spr104       lmem read-only shared
resource Spr105       lmem read-only shared
resource Spr106       lmem read-only shared
resource Spr107       lmem read-only shared
resource Spr200       lmem read-only shared
resource Spr201       lmem read-only shared
resource Spr202       lmem read-only shared
resource Spr203       lmem read-only shared
resource Spr204       lmem read-only shared
resource Spr205       lmem read-only shared
resource Spr206       lmem read-only shared
resource Spr207       lmem read-only shared
resource Spr208       lmem read-only shared
resource Spr209       lmem read-only shared
resource Spr300       lmem read-only shared
resource Spr301       lmem read-only shared
resource Spr302       lmem read-only shared
resource Spr303       lmem read-only shared
resource Spr304       lmem read-only shared
resource Spr305       lmem read-only shared
resource Spr306       lmem read-only shared
resource Spr307       lmem read-only shared
resource Spr308       lmem read-only shared
resource Spr309       lmem read-only shared
resource Spr310       lmem read-only shared
resource Spr311       lmem read-only shared
resource SprTexWood   lmem read-only shared
# <<< Bilder
resource RuleCode     code read-only shared
resource DrawCode     code read-only shared
resource HudCode      code read-only shared
resource MoveCode     code read-only shared
resource LogicCode    code read-only shared

export KKContentClass
export KKFieldClass
