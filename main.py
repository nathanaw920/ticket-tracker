"""Ticket tracker: a terminal menu for managing support tickets."""

# imports
from ticket import Ticket

# constants
# Highest first; get_open_tickets relies on this order.
PRIORITIES = ("high", "medium", "low")


# functions
def add_ticket(tickets, reporter, issue, priority):
    """Create a new ticket and file it under the next ticket number.

    Args:
        tickets: Dictionary of Ticket objects, keyed by ticket number.
        reporter: Who reported the problem.
        issue: A short description of what's wrong.
        priority: "low", "medium", or "high".

    Returns:
        The new ticket's number.
    """
    # Safe because tickets are never deleted, so numbers never repeat.
    number = len(tickets) + 1
    tickets[number] = Ticket(number, reporter, issue, priority)
    return number


def get_open_tickets(tickets):
    """List open tickets, high priority first.

    Args:
        tickets: Dictionary of Ticket objects, keyed by ticket number.

    Returns:
        A list of open Ticket objects, sorted high, then medium, then low.
    """
    result = []
    for level in PRIORITIES:
        for ticket in tickets.values():
            if ticket.status == "open" and ticket.priority == level:
                result.append(ticket)
    return result


def find_ticket(tickets, text):
    """Look up a ticket by the number the user typed.

    Args:
        tickets: Dictionary of Ticket objects, keyed by ticket number.
        text: What the user typed, such as "2" or " 2 ".

    Returns:
        The matching Ticket, or None if the text isn't a valid ticket number.
    """
    text = text.strip()
    if text.isdigit() and int(text) in tickets:
        return tickets[int(text)]
    return None


def get_summary(tickets):
    """Count tickets by status, and open tickets by priority.

    Args:
        tickets: Dictionary of Ticket objects, keyed by ticket number.

    Returns:
        A dictionary of counts with the keys "open", "closed", "high",
        "medium", and "low". Priority counts include open tickets only.
    """
    counts = {"open": 0, "closed": 0, "high": 0, "medium": 0, "low": 0}
    for ticket in tickets.values():
        counts[ticket.status] += 1
        if ticket.status == "open":
            counts[ticket.priority] += 1
    return counts


# menu actions
def print_open_tickets(tickets):
    """Print every open ticket, high priority first, with its notes."""
    open_list = get_open_tickets(tickets)
    if len(open_list) == 0:
        print("No open tickets.")
    else:
        for ticket in open_list:
            print(
                f"{ticket.number}: {ticket.reporter} - "
                f"{ticket.issue} ({ticket.priority})"
            )
            for note in ticket.notes:
                print(f"    - {note}")


def prompt_add_ticket(tickets):
    """Ask the user for ticket details and add the new ticket."""
    reporter = input("Who is reporting it? ").strip()
    while reporter == "":
        print("This can't be blank.")
        reporter = input("Who is reporting it? ").strip()
    issue = input("What's wrong? ").strip()
    while issue == "":
        print("This can't be blank.")
        issue = input("What's wrong? ").strip()
    priority = input("Priority (low/medium/high): ").strip().lower()
    while priority not in PRIORITIES:
        print("Please type low, medium, or high.")
        priority = input("Priority (low/medium/high): ").strip().lower()
    number = add_ticket(tickets, reporter, issue, priority)
    print(f"Created ticket #{number}")


def prompt_close_ticket(tickets):
    """Ask the user for a ticket number and close that ticket."""
    number = input("Ticket number to close: ")
    ticket = find_ticket(tickets, number)
    # Check for None first; a missing ticket has no status to check.
    if ticket is None:
        print("No ticket with that number.")
    elif ticket.status == "closed":
        print(f"Ticket #{ticket.number} is already closed.")
    else:
        ticket.close()
        print(f"Closed ticket #{ticket.number}")


def prompt_add_note(tickets):
    """Ask the user for a ticket number and a note, then add the note."""
    number = input("Ticket number to add note to: ")
    ticket = find_ticket(tickets, number)
    if ticket is not None:
        new_note = input("What note to add: ").strip()
        while new_note == "":
            print("This can't be blank.")
            new_note = input("What note to add: ").strip()
        ticket.add_note(new_note)
        print(f"Note added to ticket #{ticket.number}")
    else:
        print("No ticket with that number.")


def print_summary(tickets):
    """Print how many tickets are open and closed, with open ones by priority."""
    summary = get_summary(tickets)
    print(
        f"Open: {summary['open']} "
        f"(high {summary['high']}, "
        f"medium {summary['medium']}, "
        f"low {summary['low']})"
    )
    print(f"Closed: {summary['closed']}")


def main():
    """Run the ticket tracker menu until the user quits."""
    # initial data
    tickets = {}

    add_ticket(tickets, "Steve Rogers", "VPN won't connect from home", "high")
    add_ticket(tickets, "Joe Montana", "Teams audio cuts out in meetings", "medium")
    add_ticket(tickets, "Christian Yelich", "Needs Adobe Acrobat installed", "low")

    # program
    while True:
        print()
        print("1. List tickets")
        print("2. Add a ticket")
        print("3. Close a ticket")
        print("4. Add a note")
        print("5. Summary")
        print("q. Quit")
        choice = input("Choose an option: ").strip().lower()

        if choice == "1":
            print_open_tickets(tickets)
        elif choice == "2":
            prompt_add_ticket(tickets)
        elif choice == "3":
            prompt_close_ticket(tickets)
        elif choice == "4":
            prompt_add_note(tickets)
        elif choice == "5":
            print_summary(tickets)
        elif choice == "q":
            print("Goodbye!")
            break
        else:
            print("Not an option. Try again.")


# program run
if __name__ == "__main__":
    main()
