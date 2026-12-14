# Bonus: my own tests, for cases check.py doesn't cover.
# Run with:  python -m unittest test_theater.py -v
# Each test says why it matters.
import unittest

from data import CHART, SHOWS
from theater import all_spots, best_spot, marathon_plan, run_night


def count_moves(plan):
    """How many times the spot changes from one show to the next."""
    moves = 0
    for i in range(1, len(plan)):
        if plan[i] != plan[i - 1]:
            moves += 1
    return moves


class TestTheater(unittest.TestCase):

    def test_group_too_big_or_empty(self):
        # Why: a group longer than the row, or a size of 0, must not crash
        # or return weird windows. range() going negative is an easy bug.
        self.assertEqual(all_spots(["OOO"], 4), [])
        self.assertEqual(all_spots(["OOO"], 0), [])

    def test_wall_counts_as_space_but_a_taken_seat_does_not(self):
        # Why: this is the edge of the space rule. Seat 1 has the wall on its
        # left and an open seat on its right, so it's fine. Seat 2 has a
        # taken seat on its right, so it isn't, even though it's open.
        self.assertEqual(best_spot(["OOX"], 1), (1, 1))
        self.assertEqual(best_spot(["XOX"], 1), None)

    def test_middle_of_an_even_row_is_a_half(self):
        # Why: in a row of 4 the middle is 2.5. Seats 2-3 have their middle
        # at 2.5 too, so they're exactly centered. Using whole numbers here
        # (4 // 2 = 2) would wrongly tie or pick seats 1-2.
        self.assertEqual(best_spot(["OOOO"], 2), (1, 2))

    def test_new_booking_jumps_ahead_of_the_waitlist(self):
        # Why: the README says a new booking gets a spot if one fits, even if
        # others are waiting. Bo (7 people) waits; Cy (1 person) still gets
        # a seat right away.
        _, seated, waitlist = run_night(
            ["OOOOOOO"], [("book", "Al", 3), ("book", "Bo", 7), ("book", "Cy", 1)])
        self.assertEqual(seated, {"Al": (1, 3), "Cy": (1, 1)})
        self.assertEqual(waitlist, ["Bo"])

    def test_cancel_from_waitlist_and_unknown_cancel(self):
        # Why: cancelling someone on the waitlist opens no seats, so nobody
        # new should be seated. Cancelling a name that never booked should
        # be ignored, not crash.
        _, seated, waitlist = run_night(
            ["OOO"],
            [("book", "Al", 3), ("book", "Bo", 3), ("cancel", "Bo"), ("cancel", "Zed")])
        self.assertEqual(seated, {"Al": (1, 1)})
        self.assertEqual(waitlist, [])

    def test_one_show_plan_is_just_the_best_spot(self):
        # Why: with only one show there are no moves, so the plan should
        # match Level 3 exactly. It shows Levels 3 and 5 agree.
        for size in (1, 2, 3, 4):
            self.assertEqual(marathon_plan([("7:00 PM", CHART)], size),
                             [best_spot(CHART, size)])

    def test_plan_never_moves_more_than_greedy(self):
        # Why: the whole point of Level 5. Whatever the size, my plan must
        # move the group no more than picking the best spot at every show.
        # (Sizes 1-3 fit at every show in SHOWS; size 4 is tested below.)
        for size in (1, 2, 3):
            plan = marathon_plan(SHOWS, size)
            greedy = [best_spot(show[1], size) for show in SHOWS]
            self.assertLessEqual(count_moves(plan), count_moves(greedy))

    def test_one_full_show_ruins_the_plan(self):
        # Why: a group of 4 fits at 7:00, 9:30 and 2:30 but not at 12:00 AM.
        # If even one show has no spot, the README says return None, not a
        # partial plan that skips that show.
        self.assertIsNotNone(best_spot(SHOWS[0][1], 4))
        self.assertIsNone(best_spot(SHOWS[2][1], 4))
        self.assertIsNone(marathon_plan(SHOWS, 4))

    def test_no_shows_means_an_empty_plan(self):
        # Why: an empty list of shows shouldn't crash on min() of nothing.
        self.assertEqual(marathon_plan([], 2), [])


if __name__ == "__main__":
    unittest.main()
