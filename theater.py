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
def has_space(row, first, last):
    """True if the seats just outside first..last (1-based) are open or a wall."""
    left_ok = first == 1 or row[first - 2] == OPEN       # seat first-1
    right_ok = last == len(row) or row[last] == OPEN     # seat last+1
    return left_ok and right_ok


def good_spots(chart, size):
    """Leftmost (row, seat) of every Level 2 spot that also follows the space rule."""
    spots = []
    for spot in all_spots(chart, size):
        row_number, first = spot[0]
        last = spot[-1][1]
        if has_space(chart[row_number - 1], first, last):
            spots.append((row_number, first))
    return spots


def distance(chart, row_number, first, size):
    """Rows from the middle row plus seats from the middle of the row."""
    middle_row = (len(chart) + 1) / 2                   # 5 rows -> 3, 4 rows -> 2.5
    middle_seat = (len(chart[row_number - 1]) + 1) / 2  # 9 seats -> 5
    group_middle = first + (size - 1) / 2               # seats 3,4 -> 3.5
    return abs(row_number - middle_row) + abs(group_middle - middle_seat)


def best_spot(chart, size):
    best = None
    best_key = None
    for row_number, first in good_spots(chart, size):
        # Smaller key wins: closest first, then further back (-row),
        # then further left (seat).
        key = (distance(chart, row_number, first, size), -row_number, first)
        if best_key is None or key < best_key:
            best_key = key
            best = (row_number, first)
    return best


# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def mark_seats(chart, row_number, first, size, mark):
    """Write `mark` ("X" or "O") over `size` seats starting at (row_number, first)."""
    row = chart[row_number - 1]
    start = first - 1
    chart[row_number - 1] = row[:start] + mark * size + row[start + size:]


def seat_group(chart, seated, name, size):
    """Give the group its best spot. Returns True if they got seats."""
    spot = best_spot(chart, size)
    if spot is None:
        return False
    mark_seats(chart, spot[0], spot[1], size, TAKEN)
    seated[name] = spot
    return True


def run_night(chart, events):
    chart = list(chart)   # a new list, so the chart we were given never changes
    seated = {}           # name -> (row, seat)
    waitlist = []         # names, in the order they started waiting
    sizes = {}            # name -> group size, needed to free seats on a cancel

    for event in events:
        if event[0] == "book":
            name, size = event[1], event[2]
            sizes[name] = size
            if not seat_group(chart, seated, name, size):
                waitlist.append(name)

        elif event[0] == "cancel":
            name = event[1]
            if name in waitlist:
                waitlist.remove(name)
            elif name in seated:
                row_number, first = seated.pop(name)
                mark_seats(chart, row_number, first, sizes[name], OPEN)
                # Seats opened up: one pass through the waitlist, in order.
                still_waiting = []
                for waiting in waitlist:
                    if not seat_group(chart, seated, waiting, sizes[waiting]):
                        still_waiting.append(waiting)
                waitlist = still_waiting

    return chart, seated, waitlist


# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
# Picking the best spot at every show (greedy) can make the group move more
# than it needs to. Instead, after each show I keep, for EVERY spot the group
# could be in, the cheapest plan that ends there. Cheapest means fewest moves,
# then smallest total distance. The next show only needs those plans, so this
# checks every possible plan without listing them all one by one.
def marathon_plan(shows, size):
    plans = {}   # spot -> (moves, total distance, list of spots so far)
    for show_number, show in enumerate(shows):
        chart = show[1]   # show is (time, chart); only the chart matters here
        spots = good_spots(chart, size)
        if not spots:
            return None   # this show has nowhere for the group to sit

        new_plans = {}
        for spot in spots:
            here = distance(chart, spot[0], spot[1], size)
            if show_number == 0:
                new_plans[spot] = (0, here, [spot])
                continue
            best = None
            for old_spot, (moves, total, path) in plans.items():
                if old_spot == spot:
                    new_moves = moves          # they stay put
                else:
                    new_moves = moves + 1      # they have to get up and move
                option = (new_moves, total + here, path + [spot])
                if best is None or option[:2] < best[:2]:
                    best = option
            new_plans[spot] = best
        plans = new_plans

    if not plans:
        return []   # no shows at all, so nothing to plan
    best = min(plans.values(), key=lambda plan: plan[:2])
    return best[2]


if __name__ == "__main__":
    # A quick tour of every level using the data in data.py.
    print("Level 1: open seats:", len(open_seats(CHART)))
    for size in (2, 3, 4):
        print(f"Level 2: ways to seat {size}:", len(all_spots(CHART, size)))
    for size in (2, 3, 4, 5):
        print(f"Level 3: best spot for {size}:", best_spot(CHART, size))
    final_chart, seated, waitlist = run_night(CHART, EVENTS)
    print("Level 4: seated:", seated, "waitlist:", waitlist)
    for row in final_chart:
        print("        ", row)

    greedy = [best_spot(show[1], 2) for show in SHOWS]
    print("Level 5: best spot every show:", greedy)
    print("         fewest moves plan:   ", marathon_plan(SHOWS, 2))
