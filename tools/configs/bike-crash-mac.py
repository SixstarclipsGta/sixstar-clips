# "GTA 6 bike physics are insane 🤯" (6 Dec raws in Desktop/GTA/iCloud Photos, rendered on Zubair's Mac).
# 04 = 1a23da1696e22: grabs a motorbike, rides through traffic, hits a blue van (crash cam 20 to 22), flies, lies on
# the road with the red screen (24 to 29.5). Hook = the crash, then the ride from 4.0. Square window, game sound.
import os
W = os.path.expanduser("~/mnt/GTA/sixstar-work/d1206/raw")
OUT = os.path.expanduser("~/mnt/GTA/sixstar-work/d1206/bike-crash.mp4")
STYLE = "simple"
FULL = False
TITLE = "GTA 6 bike physics are insane 🤯"
CRF = 19
PRESET = "veryfast"
B = "eq=brightness=0.02:contrast=1.05:saturation=1.12:gamma=1.03"
SEG = [
    ("04", 20.2, 2.0, 420, B, 0),    # hook: the crash
    ("04", 4.0, 25.5, 420, B, 2.0),  # the ride, crash, on the road
]
SEG_HUD = None
CAP = []
HUD_SRC = None
HUD_SEG = None
