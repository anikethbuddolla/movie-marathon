# New Year's Eve Movie Marathon

The Code2College coding assessment for winter break.

The Starlight Theater is showing movies all night on New Year's Eve, and you're writing the program the ticket counter uses.

The seating chart is a list of strings, one per row. "O" is an open seat and "X" is taken. Rows and seats are numbered from 1. Row 1 is closest to the screen and seat 1 is on the left, so (3, 2) means row 3, seat 2.

## Make it yours

This is your chance to go above and beyond. The levels are the starting point. Build something cool on the theme, add extras you come up with, and show us what you can do and what you understand.

What we look for:

- **Understand what you turn in.** You can use AI, but you should be able to say what every part does and why it's there.
- **Work on it steadily.** Commit as you go, at least once for each level you finish. Your repo should show the project growing over time, not one big commit at the last minute.
- **Be ready to explain it.** In your video and the quiz, you'll explain how your project works in your own words.

## Start here

1. Press **Use this template**, then **Create a new repository**. Pick your own account and choose **Public**.
2. In your new repo, press **Code**, then **Codespaces**, then **Create codespace**.
3. Write your code in `theater.py`. Start with a short plan in the comments at the top. Put any `input()` or menu under `if __name__ == "__main__":` so the checker can run.
4. Run `python check.py` any time. It tells you which levels work.
5. Commit and push each time you finish a piece, at least once per level.
6. When you're done, go to the Coding assessment page on Homeroom, paste your repo link, record your video and take the quiz.

## Files

- `theater.py`: your program. This is the file you turn in.
- `data.py`: test data. Don't change it.
- `check.py`: checks your levels. Don't change it.

## Levels

Do them in order and get as far as you can. Level 1 is the least you can turn in.

### Level 1: Open seats

`open_seats(chart)`

Return a list of every open seat as (row, seat), front row first, left to right.

**Check yourself:** open_seats(CHART) has 28 seats and starts (1, 3), (1, 4), (1, 6).

### Level 2: Seats together

`all_spots(chart, size)`

Return every way to seat a group of that size side by side in one row.

- Each way is a list of (row, seat), and the ways go front row first, left to right.
- Ways can overlap: seats 6, 7, 8 and 9 open means three different ways to seat 2.
- If the group can't fit anywhere, return an empty list.

**Check yourself:** CHART has 19 ways to seat 2, 10 ways to seat 3 and 4 ways to seat 4.

### Level 3: The best spot

`best_spot(chart, size)`

Return the (row, seat) of the leftmost seat of the best spot for the group, or None if there isn't one.

- Space: the group needs an empty seat on both sides. The end of a row counts as space, so a group can sit against the wall.
- Best means closest to the middle of the theater. Distance is how many rows the group is from the middle row, plus how many seats the middle of the group is from the middle of its row.
- Middles can be halves. In a row of 4 the middle is 2.5, and a group in seats 3 and 4 has its middle at 3.5. The middle row works the same way.
- If two spots tie, pick the one further from the screen. If they still tie, pick the one further left.

**Check yourself:** A group of 2 gets (3, 3), 3 gets (4, 6), 4 gets (4, 6) and 5 gets None.

### Level 4: Run the night

`run_night(chart, events)`

Go through a night of bookings and cancellations in order. Return (final_chart, seated, waitlist).

- ("book", name, size) gives the group its best spot from Level 3. If there isn't one, the name goes on the end of the waitlist. A new booking gets a spot if one fits, even if others are waiting.
- ("cancel", name) opens that group's seats again. If the group was on the waitlist, just take them off it.
- After seats open up, go through the whole waitlist once in order and seat every group that now fits. If one doesn't fit, skip it and keep going.
- seated is a dictionary of name to (row, seat) for the groups with seats at the end of the night. waitlist is a list of names.
- The chart you were given must not change. Return a new one.

**Check yourself:** With EVENTS, Cam ends at (2, 7), Eli at (2, 1) and Dee at (4, 6), and the waitlist is Fay.

### Level 5: The whole marathon

`marathon_plan(shows, size)`

A group is staying for every show, and each show has different open seats. Return a list with the group's (row, seat) for each show, with as few moves as possible.

- shows is a list of (time, chart) pairs, like SHOWS in data.py.
- Every spot has to follow the space rule from Level 3.
- A move is any time the group's spot changes from one show to the next.
- If two plans have the same number of moves, pick the one with the smaller total distance from the middle. Add up the distance at every show, even when the group stays put. If they still tie, either one is right.
- If any show has no spot for the group, return None.

**Check yourself:** Picking the best spot at each show makes a group of 2 move 3 times. The right plan moves them once: (2, 5), then (2, 2) for the rest of the night.

## What each level shows

| Level | What it shows |
| --- | --- |
| 1 | You can loop through data and use if statements. |
| 2 | You can look at neighboring items, not just one at a time. |
| 3 | You can turn a set of written rules into code that handles ties and edges. |
| 4 | You can plan a program out of several functions that work together. |
| 5 | You can solve a problem where the first idea that comes to mind gives the wrong answer. |

## Bonuses

Optional. Pick any, in any order, or come up with your own. Show them off in your video.

- **Seat labels.** Show seats the way a ticket does, like 3B instead of (3, 2).
- **Ticket counter menu.** A menu in the terminal to see the chart, book, cancel and view the waitlist.
- **Split the party.** When a group is too big for one row, seat them in two rows, one right behind the other.
- **Save the night.** Save bookings to a file so they're still there when the program restarts.
- **Your own tests.** Write at least 5 tests for cases check.py doesn't cover, and say why each one matters.
- **A real app.** A web page where someone clicks a group size, sees their seats on a map of the theater and books them.
- **Ask for seats in plain English.** Someone types "4 of us, near the back, not on the end" and your program finds the seats.

AI tools like Copilot can help a lot here, and the AI Training Track shows you how to use them well. Put bonuses in their own files and keep your five levels in theater.py. The quiz only covers theater.py. Never put an API key or password in your repo, because it's public.

## Using AI

AI tools are allowed, but you need to understand every line you turn in. The quiz is on your own code, 45 seconds a question, and you explain your code in the video.

## If you get stuck

- Write a simpler version first. For Level 2, try a group of 2 before any size.
- Use small helper functions. Later levels can call your earlier ones.
- If a level doesn't work yet, leave your attempt in with comments on what you tried.
