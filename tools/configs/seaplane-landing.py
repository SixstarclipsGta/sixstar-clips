# "POV: your first seaplane landing in GTA 6 👀" (Zubair's pick 3, 1 Dec). Caption and tags his (from a reference
# screenshot): "Thug life, kinda😅😭". 1 Dec raws (r1201) 04 + 05. 28 Nov rule: big square window, frame 0 = action.
# Hook: seaplane rolling upside down (04 4.0), approach low over the water and touch down (04 18.5 to 29.5),
# on the water, hits the shore, sinks, red screen, FAILED (05 1.0 to 16.0, held 1.5 s).
W = "/home/claude/work/r1201"
OUT = "/home/claude/work/out/seaplane-landing-game.mp4"
STYLE = "simple"
FULL = False
TITLE = "POV: your first seaplane landing in GTA 6 👀"
CRF = 19
PRESET = "veryfast"
B = "eq=brightness=0.03:contrast=1.06:saturation=1.12:gamma=1.05"
D = "curves=all='0/0 0.10/0.24 0.40/0.62 1/1',eq=saturation=1.12:contrast=1.05"
SEG = [  # v2 (Zubair): start on raw 01 from 15.25 to the end (climb into the sun, rolling, low over the refinery)
    ("01", 15.25, 14.4, 420, B, 0),   # 0 rolling
    ("04", 20.5, 9.0, 420, B, 0),     # 1 approach, touch down
    ("05", 1.0, 15.0, 420, D, 1.5),   # 2 on the water ... FAILED
]
SEG_HUD = None
CAP = []
HUD_SRC = None
HUD_SEG = None
