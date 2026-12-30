"""Writes results.json."""
import json
from itertools import permutations

from check import assets_in_loan_currency, breached, found_late, rates

r = rates()
rows, late = [], []
for assets, loan in permutations(("CHF", "EUR", "USD", "GBP", "JPY"), 2):
    v = assets_in_loan_currency(r, assets, loan)
    row = dict(assets=assets, loan=loan)
    for m in (0.02, 0.05, 0.10):
        s, worst, day, n = breached(v, m, 10)
        row[f"margin_{round(m * 100)}"] = round(100 * s, 2)
    row.update(worst_fall=round(100 * worst, 1), after=str(day.date()), days=n)
    rows.append(row)
    late.append({"assets": assets, "loan": loan, **{f"every_{e}": [round(x, 2) for x in found_late(v, 0.05, 60, e)] for e in (1, 5, 20)}})
for x in sorted(rows, key=lambda x: -x["margin_5"]):
    print(x)
tot = {e: [sum(x[f"every_{e}"][0] for x in late), *[round(sum(x[f"every_{e}"][0] * x[f"every_{e}"][k] for x in late) / sum(x[f"every_{e}"][0] for x in late), 2) for k in (1, 2)], sum(x[f"every_{e}"][3] for x in late)] for e in (1, 5, 20)}
print(tot, r.index[0], r.index[-1])
json.dump(dict(first=str(r.index[0].date()), last=str(r.index[-1].date()), ten_days=rows, checks=tot), open("results.json", "w"), indent=1)
