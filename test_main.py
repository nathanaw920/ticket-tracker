"""Tests for the helper functions in main.py."""

from main import add_ticket, find_ticket, get_open_tickets, get_summary


def test_add_ticket_numbers_count_up_from_one():
    tickets = {}
    first = add_ticket(tickets, "Steve Rogers", "VPN won't connect from home", "high")
    second = add_ticket(tickets, "Joe Montana", "Laptop won't charge", "low")
    assert first == 1
    assert second == 2


def test_open_tickets_are_sorted_high_first():
    tickets = {}
    add_ticket(tickets, "Christian Yelich", "Needs Adobe Acrobat installed", "low")
    add_ticket(tickets, "Steve Rogers", "VPN won't connect from home", "high")
    add_ticket(tickets, "Joe Montana", "Teams audio cuts out in meetings", "medium")
    open_list = get_open_tickets(tickets)
    assert open_list[0].priority == "high"
    assert open_list[1].priority == "medium"
    assert open_list[2].priority == "low"


def test_open_tickets_skip_closed_ones():
    tickets = {}
    add_ticket(tickets, "Steve Rogers", "VPN won't connect from home", "high")
    add_ticket(tickets, "Joe Montana", "Laptop won't charge", "high")
    tickets[1].close()
    open_list = get_open_tickets(tickets)
    assert len(open_list) == 1
    assert open_list[0].number == 2


def test_find_ticket_ignores_extra_spaces():
    tickets = {}
    add_ticket(tickets, "Joe Montana", "Password reset", "low")
    assert find_ticket(tickets, " 1 ").number == 1


def test_find_ticket_returns_none_for_bad_input():
    tickets = {}
    add_ticket(tickets, "Joe Montana", "Password reset", "low")
    assert find_ticket(tickets, "99") is None
    assert find_ticket(tickets, "abc") is None
    assert find_ticket(tickets, "") is None


def test_summary_counts_open_and_closed():
    tickets = {}
    add_ticket(tickets, "Steve Rogers", "VPN won't connect from home", "high")
    add_ticket(tickets, "Joe Montana", "Laptop won't charge", "low")
    add_ticket(tickets, "Christian Yelich", "Monitor flickering", "low")
    tickets[3].close()
    summary = get_summary(tickets)
    assert summary["open"] == 2
    assert summary["closed"] == 1
    assert summary["low"] == 1
