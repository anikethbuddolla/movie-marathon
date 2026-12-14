# Run this any time: python check.py
# It runs your functions and tells you which levels work. You don't need to
# read or change this file. We run our own copy when we look at your code.
import builtins
import copy
import importlib
import threading
import traceback

from data import CHART, EVENTS, SHOWS

FILE = "theater.py"
TIME_LIMIT = 10  # seconds for each call

SMALL = ['OOOO', 'XOOX', 'OOOO', 'OXXO']
FULL = ['XXX', 'XOX']
BACK_TIE = ['OOO', 'XXX', 'OOO']
LEFT_TIE = ['OOOXOOO']
FAR_APART = ['XXXXXXXXX', 'XXXXXXXXX', 'XXXXXXOOO', 'XXXXXXXXX', 'XOOOXXXXX']
TWO_ROWS = ['OOOOO', 'OOOOO']
MORE_EVENTS = [('book', 'Gus', 4),
 ('book', 'Hana', 4),
 ('book', 'Ivy', 2),
 ('cancel', 'Ivy'),
 ('book', 'Jo', 1),
 ('cancel', 'Gus')]
LONG_WAIT = [('book', 'Ana', 5),
 ('book', 'Bo', 5),
 ('book', 'Cy', 1),
 ('book', 'Di', 5),
 ('book', 'Ed', 1),
 ('book', 'Flo', 1),
 ('cancel', 'Ana'),
 ('cancel', 'Ed'),
 ('book', 'Gil', 1)]
LATE_SHOWS = [('8:00', ['OOOOO']), ('10:00', ['OOOOO']), ('12:00', ['OOOOO'])]
EXTRA = {"SMALL": SMALL, "FULL": FULL, "BACK_TIE": BACK_TIE, "LEFT_TIE": LEFT_TIE, "FAR_APART": FAR_APART, "TWO_ROWS": TWO_ROWS, "MORE_EVENTS": MORE_EVENTS, "LONG_WAIT": LONG_WAIT, "LATE_SHOWS": LATE_SHOWS}

# (level, function, arguments, the same arguments as text, answers we accept)
CASES = [
    (1, "open_seats", (CHART,), 'CHART', [[(1, 3), (1, 4), (1, 6), (1, 7), (1, 8), (2, 1), (2, 2), (2, 3), (2, 6), (2, 7), (2, 8), (2, 9), (3, 2), (3, 3), (3, 4), (3, 5), (3, 8), (3, 9), (4, 1), (4, 2), (4, 5), (4, 6), (4, 7), (4, 8), (4, 9), (5, 4), (5, 5), (5, 6)]]),
    (1, "open_seats", (SMALL,), 'SMALL', [[(1, 1), (1, 2), (1, 3), (1, 4), (2, 2), (2, 3), (3, 1), (3, 2), (3, 3), (3, 4), (4, 1), (4, 4)]]),
    (1, "open_seats", (FULL,), 'FULL', [[(2, 2)]]),
    (2, "all_spots", (CHART, 2), 'CHART, 2', [[[(1, 3), (1, 4)], [(1, 6), (1, 7)], [(1, 7), (1, 8)], [(2, 1), (2, 2)], [(2, 2), (2, 3)], [(2, 6), (2, 7)], [(2, 7), (2, 8)], [(2, 8), (2, 9)], [(3, 2), (3, 3)], [(3, 3), (3, 4)], [(3, 4), (3, 5)], [(3, 8), (3, 9)], [(4, 1), (4, 2)], [(4, 5), (4, 6)], [(4, 6), (4, 7)], [(4, 7), (4, 8)], [(4, 8), (4, 9)], [(5, 4), (5, 5)], [(5, 5), (5, 6)]]]),
    (2, "all_spots", (CHART, 3), 'CHART, 3', [[[(1, 6), (1, 7), (1, 8)], [(2, 1), (2, 2), (2, 3)], [(2, 6), (2, 7), (2, 8)], [(2, 7), (2, 8), (2, 9)], [(3, 2), (3, 3), (3, 4)], [(3, 3), (3, 4), (3, 5)], [(4, 5), (4, 6), (4, 7)], [(4, 6), (4, 7), (4, 8)], [(4, 7), (4, 8), (4, 9)], [(5, 4), (5, 5), (5, 6)]]]),
    (2, "all_spots", (CHART, 4), 'CHART, 4', [[[(2, 6), (2, 7), (2, 8), (2, 9)], [(3, 2), (3, 3), (3, 4), (3, 5)], [(4, 5), (4, 6), (4, 7), (4, 8)], [(4, 6), (4, 7), (4, 8), (4, 9)]]]),
    (2, "all_spots", (SMALL, 1), 'SMALL, 1', [[[(1, 1)], [(1, 2)], [(1, 3)], [(1, 4)], [(2, 2)], [(2, 3)], [(3, 1)], [(3, 2)], [(3, 3)], [(3, 4)], [(4, 1)], [(4, 4)]]]),
    (2, "all_spots", (FULL, 2), 'FULL, 2', [[]]),
    (3, "best_spot", (CHART, 2), 'CHART, 2', [(3, 3)]),
    (3, "best_spot", (CHART, 3), 'CHART, 3', [(4, 6)]),
    (3, "best_spot", (CHART, 4), 'CHART, 4', [(4, 6)]),
    (3, "best_spot", (CHART, 5), 'CHART, 5', [None]),
    (3, "best_spot", (SMALL, 2), 'SMALL, 2', [(3, 2)]),
    (3, "best_spot", (SMALL, 4), 'SMALL, 4', [(3, 1)]),
    (3, "best_spot", (FULL, 1), 'FULL, 1', [None]),
    (3, "best_spot", (BACK_TIE, 3), 'BACK_TIE, 3', [(3, 1)]),
    (3, "best_spot", (LEFT_TIE, 1), 'LEFT_TIE, 1', [(1, 2)]),
    (3, "best_spot", (FAR_APART, 1), 'FAR_APART, 1', [(3, 8)]),
    (4, "run_night", (CHART, EVENTS), 'CHART, EVENTS', [(['XXOOXOOOX', 'XXOXXOXXX', 'XOOOOXXOO', 'OOXXOXXXX', 'XXXOOOXXX'], {'Cam': (2, 7), 'Eli': (2, 1), 'Dee': (4, 6)}, ['Fay'])]),
    (4, "run_night", (SMALL, MORE_EVENTS), 'SMALL, MORE_EVENTS', [(['XXXX', 'XOOX', 'OXOO', 'OXXO'], {'Hana': (1, 1), 'Jo': (3, 2)}, [])]),
    (4, "run_night", (TWO_ROWS, LONG_WAIT), 'TWO_ROWS, LONG_WAIT', [(['XXXXX', 'XOXOX'], {'Bo': (1, 1), 'Cy': (2, 3), 'Flo': (2, 5), 'Gil': (2, 1)}, ['Di'])]),
    (5, "marathon_plan", (SHOWS, 2), 'SHOWS, 2', [[(2, 5), (2, 2), (2, 2), (2, 2)]]),
    (5, "marathon_plan", (SHOWS, 3), 'SHOWS, 3', [[(1, 4), (2, 1), (2, 1), (2, 1)], [(4, 7), (4, 7), (4, 7), (5, 4)]]),
    (5, "marathon_plan", (SHOWS, 5), 'SHOWS, 5', [None]),
    (5, "marathon_plan", (SHOWS[1:3], 1), 'SHOWS[1:3], 1', [[(2, 3), (2, 3)], [(4, 7), (4, 7)]]),
    (5, "marathon_plan", (LATE_SHOWS, 2), 'LATE_SHOWS, 2', [[(1, 2), (1, 2), (1, 2)], [(1, 3), (1, 3), (1, 3)]]),
]


def plain(value):
    """Lists and tuples count as the same thing."""
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if isinstance(value, dict):
        return {k: plain(v) for k, v in value.items()}
    return value


class AskedForInput(BaseException):
    pass


def no_input(*_args):
    raise AskedForInput


def run(what, function, *args):
    """(answer, problem). Stops waiting after TIME_LIMIT seconds."""
    result = {}

    def work():
        try:
            result["answer"] = function(*args)
        except AskedForInput:
            result["problem"] = (
                f"{what} asked for input(). Put input() and menus under\n"
                '      if __name__ == "__main__":  at the bottom of your file.'
            )
        except SystemExit:
            result["problem"] = f"{what} called exit() or quit(). Take that out, or put it under\n" \
                '      if __name__ == "__main__":  at the bottom of your file.'
        except SyntaxError as e:
            result["problem"] = f"Python can't read {e.filename}, line {e.lineno}: {e.msg}\n      {(e.text or '').strip()}"
        except BaseException:
            result["problem"] = f"{what} crashed:\n" + traceback.format_exc(limit=-1)

    thread = threading.Thread(target=work, daemon=True)
    thread.start()
    thread.join(TIME_LIMIT)
    if thread.is_alive():
        return None, f"{what} was still running after {TIME_LIMIT} seconds. Look for a loop that never ends."
    return result.get("answer"), result.get("problem")


def run_case(student, name, args, shown, accepted):
    function = getattr(student, name, None)
    if function is None:
        return f"{name} is missing"
    call = f"{name}({shown})"
    for word in EXTRA:
        if word in shown.replace("[", ",").replace(" ", "").split(","):
            call += f"\n      where {word} = {EXTRA[word]!r}\n     "
    args = copy.deepcopy(args)
    before = copy.deepcopy(args)
    got, problem = run(name, function, *args)
    if problem:
        return f"{problem}\n      The call was {call}".rstrip()
    if args != before:
        return f"{name} changed the data it was given. Make a copy instead."
    if plain(got) not in [plain(a) for a in accepted]:
        hint = "\n      Did you print the answer instead of returning it?" if got is None else ""
        return f"{call} gave {got!r}\n      expected {accepted[0]!r}{hint}"
    return None


def main():
    builtins.input = no_input
    student, problem = run(FILE, importlib.import_module, "theater")
    if problem:
        print(problem)
        print("\nFix that first, then run python check.py again.")
        return
    reached = 0
    for level in range(1, 6):
        problem = None
        for case_level, name, args, shown, accepted in CASES:
            if case_level == level:
                problem = run_case(student, name, args, shown, accepted)
                if problem:
                    break
        if problem:
            print(f"Level {level}: not yet")
            print(f"      {problem}")
        else:
            print(f"Level {level}: works")
            if reached == level - 1:
                reached = level
    print()
    print(f"You've finished Level {reached} of 5." if reached else "Start with Level 1.")


if __name__ == "__main__":
    main()
