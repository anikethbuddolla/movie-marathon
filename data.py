# Test data. Don't change this file; check.py uses it.
# "O" is an open seat, "X" is taken. Row 1 is closest to the screen.
# Seat 1 is on the left.

CHART = [
    "XXOOXOOOX",   # row 1 (closest to the screen)
    "OOOXXOOOO",   # row 2
    "XOOOOXXOO",   # row 3
    "OOXXOOOOO",   # row 4
    "XXXOOOXXX",   # row 5 (back row)
]

# Level 4: what happened at the ticket counter, in order.
EVENTS = [
    ("book", "Ava", 4),
    ("book", "Ben", 2),
    ("book", "Cam", 3),
    ("book", "Dee", 4),
    ("book", "Eli", 2),
    ("cancel", "Ava"),
    ("book", "Fay", 3),
    ("cancel", "Ben"),
]

# Level 5: the same theater at each showing of the marathon, in order.
SHOWS = [
    ("7:00 PM", ["OOOOOOOOO", "XXXOOOOXX", "OOOXXXXXX", "XXXXXOOOO", "OOOOXXXXX"]),
    ("9:30 PM", ["XXXXOOOOO", "OOOOOXXXX", "OOOXXXXXX", "OOOXXOOOO", "XXXXXXXXX"]),
    ("12:00 AM", ["OOOOXXXXX", "OOOOXXOOO", "XXXXXXOOO", "XXXXXOOOO", "OOOXXXXXX"]),
    ("2:30 AM", ["XXXXXXOOO", "OOOOXXXXX", "XXXOOOXXX", "XXXXXXXXX", "OOOOOOOOO"]),
]
