# Bonus: the Starlight Theater ticket counter.
# Run with:  python counter.py
#
# Bonuses in this file:
#   - Seat labels: seats show the way a ticket does, like 3B instead of (3, 2).
#   - Ticket counter menu: see the chart, book, cancel, view the waitlist.
#   - Save the night: bookings are saved to night.json and come back on restart.
#   - Marathon planner: Level 5 from the menu, with show times and labels.
#
# The big idea: the counter never edits the chart itself. It only keeps the
# list of events ("book" and "cancel") and asks run_night() from Level 4 to
# replay them. So the menu always follows exactly the same rules as Level 4,
# and saving the night just means saving that list of events.
import json
import os

from data import CHART, SHOWS
from theater import marathon_plan, run_night

SAVE_FILE = "night.json"


def seat_label(row, seat):
    """(3, 2) -> "3B". Row is the number, seat is the letter (1 = A)."""
    return f"{row}{chr(ord('A') + seat - 1)}"


def group_label(row, first, size):
    """(3, 2) for 3 people -> "3B-3D". One person -> just "3B"."""
    if size == 1:
        return seat_label(row, first)
    return f"{seat_label(row, first)}-{seat_label(row, first + size - 1)}"


def load_events():
    if not os.path.exists(SAVE_FILE):
        return []
    with open(SAVE_FILE) as file:
        # JSON has no tuples, so each saved event comes back as a list.
        return [tuple(event) for event in json.load(file)]


def save_events(events):
    with open(SAVE_FILE, "w") as file:
        json.dump(events, file)


def group_sizes(events):
    """name -> size of that name's latest booking."""
    sizes = {}
    for event in events:
        if event[0] == "book":
            sizes[event[1]] = event[2]
    return sizes


def show_chart(chart):
    width = len(chart[0])
    letters = "".join(chr(ord("A") + i) for i in range(width))
    print()
    print("        " + "SCREEN".center(width))
    print("       " + "-" * (width + 2))
    for row_number, row in enumerate(chart, start=1):
        print(f"  Row {row_number}  {row}")
    print("        " + letters)
    print("  O = open, X = taken")


def show_guests(seated, waitlist, sizes):
    print()
    if not seated:
        print("  Nobody is seated yet.")
    for name, (row, first) in seated.items():
        size = sizes[name]
        print(f"  {name} ({size}): {group_label(row, first, size)}")
    if waitlist:
        print("  Waitlist, in order:", ", ".join(waitlist))
    else:
        print("  The waitlist is empty.")


def ask_size(prompt):
    """Ask until we get a whole number of at least 1."""
    while True:
        text = input(prompt).strip()
        if text.isdigit() and int(text) >= 1:
            return int(text)
        print("  Please type a whole number, like 2.")


def book(events, seated, waitlist):
    name = input("  Name for the booking: ").strip()
    if not name:
        return
    if name in seated or name in waitlist:
        print(f"  {name} already has a booking. Cancel it first to change it.")
        return
    size = ask_size("  How many people? ")
    events.append(("book", name, size))
    save_events(events)

    _, seated, _ = run_night(CHART, events)
    if name in seated:
        row, first = seated[name]
        print(f"  {name} is seated at {group_label(row, first, size)}. Enjoy the show!")
    else:
        print(f"  No spot fits {size} right now. {name} is on the waitlist.")


def cancel(events, seated, waitlist):
    name = input("  Name to cancel: ").strip()
    if name not in seated and name not in waitlist:
        print(f"  There's no booking for {name}.")
        return
    events.append(("cancel", name))
    save_events(events)
    print(f"  Cancelled {name}.")

    # Did anyone on the waitlist just get seats?
    _, new_seated, _ = run_night(CHART, events)
    sizes = group_sizes(events)
    for waiting in waitlist:
        if waiting in new_seated:
            row, first = new_seated[waiting]
            print(f"  Good news: {waiting} got seats at "
                  f"{group_label(row, first, sizes[waiting])}.")


def plan_marathon():
    size = ask_size("  How many people are staying for every show? ")
    plan = marathon_plan(SHOWS, size)
    if plan is None:
        print(f"  Sorry, at least one show has no spot for {size} together.")
        return
    print()
    moves = 0
    for i, (time, _) in enumerate(SHOWS):
        row, first = plan[i]
        note = ""
        if i > 0 and plan[i] != plan[i - 1]:
            moves += 1
            note = "  <- move here"
        print(f"  {time:>8}: {group_label(row, first, size)}{note}")
    print(f"  Moves all night: {moves}")


def main():
    events = load_events()
    if events:
        print(f"Welcome back! Loaded {len(events)} bookings and cancellations "
              f"from {SAVE_FILE}.")

    while True:
        chart, seated, waitlist = run_night(CHART, events)
        print()
        print("=== Starlight Theater: New Year's Eve ===")
        print("  1. See the seating chart")
        print("  2. Book a group")
        print("  3. Cancel a booking")
        print("  4. Who's seated and who's waiting")
        print("  5. Plan seats for the whole marathon")
        print("  6. Start a new night (clears all bookings)")
        print("  q. Quit")
        choice = input("Choose: ").strip().lower()

        if choice == "1":
            show_chart(chart)
        elif choice == "2":
            book(events, seated, waitlist)
        elif choice == "3":
            cancel(events, seated, waitlist)
        elif choice == "4":
            show_guests(seated, waitlist, group_sizes(events))
        elif choice == "5":
            plan_marathon()
        elif choice == "6":
            if input("  Clear every booking? (y/n) ").strip().lower() == "y":
                events = []
                save_events(events)
                print("  Fresh night. All seats are back to the starting chart.")
        elif choice == "q":
            print("Happy New Year!")
            break
        else:
            print("  Please choose 1-6 or q.")


if __name__ == "__main__":
    main()
