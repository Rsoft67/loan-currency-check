"""Loan in one currency, assets in another: what do exchange rates alone do to the safety margin?"""
import pandas as pd


def rates(path="rates.csv"):
    r = pd.read_csv(path, index_col="Date", parse_dates=True).sort_index()
    r["EUR"] = 1.0
    return r


def assets_in_loan_currency(r, assets, loan):
    """Value of one unit of the assets' currency, in the loan's currency."""
    return (r[loan] / r[assets]).dropna()


def breached(value, margin, days):
    """Share of start days after which the margin is used up at least once within `days` working days."""
    low = value[::-1].rolling(days).min()[::-1].shift(-1)
    fall = (1 - low / value).dropna()
    return float((fall > margin).mean()), float(fall.max()), fall.idxmax(), len(fall)


def found_late(value, margin, horizon, every):
    """Loans that use up their margin within `horizon` days, when the check runs only every `every` working days.
    Returns: number of loans, days of delay (mean), missing cover on the day it is seen (mean, in % of the loan's cover)."""
    v = value.to_numpy()
    n, delay, gap, unseen = 0, 0, 0.0, 0
    for i in range(len(v) - horizon):
        path = v[i + 1:i + 1 + horizon] / v[i]
        bad = (path < 1 - margin).nonzero()[0]
        if not len(bad):
            continue
        n += 1
        seen = [k for k in range(every - 1, horizon, every) if path[k] < 1 - margin]
        if not seen:
            unseen += 1
            continue
        delay += seen[0] - bad[0]
        gap += 1 - margin - path[seen[0]]
    found = max(n - unseen, 1)
    return n, delay / found, 100 * gap / found, unseen
