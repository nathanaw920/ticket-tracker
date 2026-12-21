"""Ticket class for the ticket tracker."""


class Ticket:
    """One ticket.

    Attributes:
        number: The ticket's ID number.
        reporter: Who reported the problem.
        issue: A short description of what's wrong.
        priority: "low", "medium", or "high".
        status: "open" or "closed". New tickets start open.
        notes: A list of notes added while working the ticket.
    """

    def __init__(self, number, reporter, issue, priority):
        self.number = number
        self.reporter = reporter
        self.issue = issue
        self.priority = priority
        self.status = "open"
        self.notes = []

    def add_note(self, note):
        """Add a note to this ticket's notes list."""
        self.notes.append(note)

    def close(self):
        """Mark this ticket as closed."""
        self.status = "closed"
