# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#   Level 1: loop over every row and every seat, keep the "O"s.
#   Level 2: slide a window of `size` seats along each row; keep the windows
#            that are all "O".
#   Level 3: keep only the Level 2 windows that have space on both sides,
#            score each one by its distance from the middle, pick the lowest.
#   Level 4: keep the chart as a grid I can change, and reuse Level 3 for
#            every booking. Remember each group's size so I can free seats.
#   Level 5: greedy (best spot every show) moves too much, so instead walk
#            through the shows keeping the cheapest plan that ends at each spot.

from data import CHART, EVENTS, SHOWS

OPEN = "O"
TAKEN = "X"


# -------- Level 1 --------
# Every open seat, as a list of (row, seat).
def open_seats(chart):
    seats = []
    for row_index, row in enumerate(chart):
        for seat_index, mark in enumerate(row):
            if mark == OPEN:
                # The chart counts from 0, people count from 1.
                seats.append((row_index + 1, seat_index + 1))
    return seats


# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    spots = []
    if size < 1:
        return spots
    for row_index, row in enumerate(chart):
        # The last window starts `size` seats before the end of the row.
        for start in range(len(row) - size + 1):
            window = row[start:start + size]
            if window == OPEN * size:
                spot = []
                for seat_index in range(start, start + size):
                    spot.append((row_index + 1, seat_index + 1))
                spots.append(spot)
    return spots


# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spot(chart, size):
    return None


# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    return None


# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
