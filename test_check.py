import pandas as pd

from check import assets_in_loan_currency, breached, found_late


def test_direction_of_the_rate():
    r = pd.DataFrame({"EUR": [1.0], "USD": [1.25], "CHF": [1.0]})
    assert assets_in_loan_currency(r, "EUR", "USD").iloc[0] == 1.25   # assets of 1 euro cover 1.25 dollars


def test_fall_is_found():
    share, worst, _, n = breached(pd.Series([100.0, 100, 90, 100, 100]), 0.05, 2)
    assert n == 3 and round(worst, 2) == 0.10 and round(share, 2) == 0.67


def test_a_daily_check_is_never_late():
    n, delay, _, unseen = found_late(pd.Series([100.0, 94, 93, 92, 91, 90, 89]), 0.05, 5, 1)
    assert n > 0 and delay == 0 and unseen == 0


def test_a_weekly_check_can_be_late():
    assert found_late(pd.Series([100.0, 94, 93, 92, 91, 90, 89]), 0.05, 5, 5)[1] > 0
