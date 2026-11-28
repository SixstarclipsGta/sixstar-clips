# "Leaving my car behind? Never ✌️" (Zubair's pick 4 + caption c, 28 Nov). Full story of the red mission car from
# the 27 Nov raws 11 + 12 + 13 in order, boring parts removed (his ask): chase (11 0.5 to 21), stuck in the carport
# while the police block it (11 26.2 to end), runs through the bushes (12 0 to 3.5), comes out, takes the police car
# that blocks the garage and moves it (12 8.7 to 22.5), runs along the canal (12 23 to 26), swims back (13 0 to 3.5),
# climbs the ladder (13 7.8 to 11.2), walks to the red car, drives out past the police and away (13 14.2 to end).
# Skipped: sitting in the carport (11 21 to 26.2), dark bushes (12 3.5 to 8.7), walking (12 26 to end), dark
# swimming (13 3.5 to 7.8), under the house (13 11.2 to 14.2). 0.35 s dissolves. FULL frame, game sound, beat captions.
W = "/home/claude/work/r1127"
OUT = "/home/claude/work/out/car-back-game.mp4"
STYLE = "simple"
FULL = True
TITLE = "Leaving my car behind? Never ✌️"
CRF = 25
PRESET = "veryfast"
ENC_EXTRA = ["-maxrate", "3.5M", "-bufsize", "7M"]
B = "eq=brightness=0.03:contrast=1.06:saturation=1.14:gamma=1.05"
SEG = [
    ("11", 0.5, 20.5, 0, B, 0),     # 0 chase
    ("11", 26.2, 3.33, 0, B, 0),    # 1 police block the carport
    ("12", 0.0, 3.5, 0, B, 0),      # 2 runs through the bushes
    ("12", 8.7, 13.8, 0, B, 0),     # 3 takes the police car and moves it
    ("12", 23.0, 3.0, 0, B, 0),     # 4 runs along the canal
    ("13", 0.0, 3.5, 0, B, 0),      # 5 swims back
    ("13", 7.8, 3.4, 0, B, 0),      # 6 ladder
    ("13", 14.2, 15.65, 0, B, 2.0),  # 7 back in the red car, out past the police, away
]
SEG_HUD = None
CAP = [
    (0, 0.0, 8.0, "", "Police chase in my mission car 🚓", None),
    (0, 17.5, 20.5, "", "Hiding in this garage 🤫", None),
    (1, 0.4, 3.33, "", "…they found me 😳", None),
    (2, 0.0, 3.5, "", "Leave the car. RUN 🏃", None),
    (3, 1.5, 4.5, "", "Their car is blocking mine 👀", None),
    (3, 4.5, 11.0, "", "Borrowing this real quick 🚓", None),
    (3, 11.0, 13.8, "", "Moved it ✌️", None),
    (4, 0.0, 3.0, "", "Now around the block 🤫", None),
    (5, 0.0, 3.5, "", "Only way back: the water 🌊", None),
    (6, 0.0, 3.4, "", "Almost there… 👀", None),
    (7, 0.4, 4.6, "", "Hi again 😏", None),
    (7, 4.6, 8.6, "", "Surprise ✌️✌️", None),
    (7, 8.6, 15.65, "", "Mission car: secured ✌️", None),
]
HUD_SRC = None
HUD_SEG = None
