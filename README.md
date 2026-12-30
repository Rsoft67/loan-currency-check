# Loan currency check

A client borrows in one currency and gives assets in another. Even if the assets do not move at all, the exchange rate
can use up the safety margin. How often, how fast, and how late is it seen?

Data: official euro rates of the European Central Bank, 4 January 1999 to 30 December 2026. Five currencies (CHF, EUR,
USD, GBP, JPY), so 20 pairs, about 7,158 start days for each. The assets keep the same value in their own currency: only
the exchange rate moves.

## Within 10 working days

Share of start days after which the margin is used up at least once:

| Assets | Loan | Margin 2 % | Margin 5 % | Margin 10 % | Worst fall |
|---|---|---|---|---|---|
| GBP | JPY | 24.8 % | 3.62 % | 0.45 % | 20.6 % (October 2008) |
| USD | CHF | 19.8 % | 1.38 % | 0.25 % | 16.1 % (January 2015) |
| EUR | USD | 17.5 % | 0.95 % | 0.00 % | 9.4 % (October 2008) |
| EUR | CHF | 5.0 % | 0.60 % | 0.14 % | **18.3 %** (January 2015) |
| CHF | EUR | 3.5 % | 0.22 % | 0.00 % | 8.7 % (September 2011) |

**The quiet pair is the trap.** Euro assets with a loan in Swiss francs look very safe on ordinary days, yet they have the
second worst fall of the 20 pairs. The two directions of a pair are also different: with assets in francs and a loan in
euros, the worst fall is half as large.

## Does the rhythm of the check matter?

Margin of 5 %, loans followed for 60 working days, 25,779 cases where the margin is used up:

| Check | Seen after (average) | Cover missing when seen | Never seen |
|---|---|---|---|
| every day | same day | 0.5 % | 0 |
| every 5 days | 3.5 working days | 1.0 % | 13 % |
| every 20 days | 11 working days | 1.7 % | 30 % |

"Never seen" = the rate had come back on the days of the check. These loans were below their margin and no report shows it.

## Limits

- Start days follow each other, so the cases are not independent: one crisis gives many of them.
- Real assets move too. Here they are fixed, to isolate the effect of the currency.
- The margins are examples, not the rules of a bank. It is a study, not advice.

```
pip install pandas pytest
python download.py && python run.py && pytest -q
```
