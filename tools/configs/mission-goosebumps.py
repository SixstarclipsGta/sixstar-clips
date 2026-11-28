# "Mission which gave goosebumps 🤩" + caption d "GTA 6 missions hit different 🤯" (Zubair, 28 Nov). 28 Nov raws
# (r1128): 01 briefing, 02 = 01 from 20.02, 03 chase, 04 = 03 from 8.008, 05 = 04 from 6.506, 06 on foot.
# Hook = the truck flying over the broken bridge (05 20.4), then: runs to the Vapid pickup and drives off (02 4.5 to
# 12.5), passenger shoots, bikers go down (03 2.5 to 11), broken old bridge, jump, landing (05 8 to 26, held 2 s).
# Cut: the briefing talk, empty driving. 06 not used (ending unclear). FULL frame, game sound, beat captions.
W = "/home/claude/work/r1128"
OUT = "/home/claude/work/out/mission-goosebumps-game.mp4"
STYLE = "simple"
FULL = True
TITLE = "Mission which gave goosebumps 🤩"
CRF = 25
PRESET = "veryfast"
B = "eq=brightness=0.02:contrast=1.05:saturation=1.12:gamma=1.03"
SEG = [
    ("05", 20.4, 2.0, 0, B, 0),     # 0 hook: truck in the air
    ("02", 4.5, 8.0, 0, B, 0),      # 1 runs to the pickup, drives off
    ("03", 2.5, 8.5, 0, B, 0),      # 2 shooting, bikers down
    ("05", 8.0, 18.0, 0, B, 2.0),   # 3 bridge, jump, landing
]
SEG_HUD = None
CAP = [
    (1, 0.3, 4.0, "", "Mission started 🚙", None),
    (1, 4.0, 8.0, "", "Get in. DRIVE 😤", None),
    (2, 0.0, 8.5, "", "Clear the road 💥", None),
    (3, 0.0, 5.5, "", "Wait… the bridge is broken 👀", None),
    (3, 5.5, 11.8, "", "Full send 😤", None),
    (3, 11.8, 18.0, "", "GOOSEBUMPS 🤩", None),
]
HUD_SRC = None
HUD_SEG = None
