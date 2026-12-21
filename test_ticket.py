"""Tests for the Ticket class."""

from ticket import Ticket


def test_new_ticket_starts_open():
    ticket = Ticket(1, "Steve Rogers", "VPN won't connect from home", "high")
    assert ticket.status == "open"


def test_add_note_saves_the_note():
    ticket = Ticket(1, "Steve Rogers", "VPN won't connect from home", "high")
    ticket.add_note("Reset MFA token")
    assert ticket.notes == ["Reset MFA token"]


def test_close_marks_ticket_closed():
    ticket = Ticket(1, "Steve Rogers", "VPN won't connect from home", "high")
    ticket.close()
    assert ticket.status == "closed"


def test_new_ticket_has_no_notes():
    ticket = Ticket(1, "Steve Rogers", "VPN won't connect from home", "high")
    assert len(ticket.notes) == 0
