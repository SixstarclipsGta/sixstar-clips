# "Wait… why are there GIANT ducks in GTA 6?! 🦆" (6 Dec raw 11 = 1a23da43a4850): speedboat under the bridge, then
# through a field of giant inflatable ducks and hippos (15 to 29.7). Hook = the giant pink one up close.
import os
W = os.path.expanduser("~/mnt/GTA/sixstar-work/d1206/raw")
OUT = os.path.expanduser("~/mnt/GTA/sixstar-work/d1206/giant-ducks.mp4")
STYLE = "simple"
FULL = False
TITLE = "Wait… why are there GIANT ducks in GTA 6?! 🦆"
CRF = 19
PRESET = "veryfast"
B = "eq=brightness=0.02:contrast=1.05:saturation=1.15:gamma=1.03"
SEG = [
    ("11", 22.0, 1.8, 420, B, 0),    # hook: giant pink one up close
    ("11", 12.5, 17.2, 420, B, 1.0), # under the bridge, into the duck field
]
SEG_HUD = None
CAP = []
HUD_SRC = None
HUD_SEG = None
