# Ticket Tracker

A small command-line ticket tracker in Python. You can log support tickets, see the open ones with the most urgent at the top, add notes as you work them, close them, and get a quick count of where things stand.

I built this to sharpen my Python and to practice testing my own code the way a QA tester would, instead of just running it and hoping.

## Running it

You'll need Python 3. Download or clone this repo, open a terminal in the folder, and run:

```
python main.py
```

The tracker starts with three sample tickets so there's something to look at. Here's a short session where I add a note to ticket 2, close ticket 1, and check the summary:

```
Choose an option: 1
1: Steve Rogers - VPN won't connect from home (high)
2: Joe Montana - Teams audio cuts out in meetings (medium)
3: Christian Yelich - Needs Adobe Acrobat installed (low)

Choose an option: 4
Ticket number to add note to: 2
What note to add: Restarted audio service
Note added to ticket #2

Choose an option: 3
Ticket number to close: 1
Closed ticket #1

Choose an option: 1
2: Joe Montana - Teams audio cuts out in meetings (medium)
    - Restarted audio service
3: Christian Yelich - Needs Adobe Acrobat installed (low)

Choose an option: 5
Open: 2 (high 0, medium 1, low 1)
Closed: 1
```

(The menu prints before each prompt. I left it out above to keep this short.)

## Running the tests

There are 10 tests, written with pytest:

```
python -m pip install -r requirements.txt
python -m pytest
```

## How it's put together

`ticket.py` has the `Ticket` class. Each ticket keeps its number, who reported it, the issue, a priority, a status, and a list of notes.

`main.py` stores the tickets in a dictionary keyed by ticket number and runs the menu. I kept the functions that add, find, sort, and count tickets separate from the parts that ask for input, so the tests can call them directly without the menu getting in the way.

`test_ticket.py` and `test_main.py` hold the tests. A lot of them came from trying to break the program by hand first. Spaces around a ticket number and numbers that don't exist both tripped it up at some point, so those have tests now, along with letters typed where a number should go. The menu also catches blank answers, made-up priorities, and closing a ticket that's already closed.

I also ran the code through Ruff and Pylint and cleaned up everything they flagged.

## What I'd add next

Right now tickets disappear when you quit, so saving them to a file is the first thing on the list. After that, I'd like to be able to change a ticket's priority and search tickets by name or keyword.
