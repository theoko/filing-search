# Search a 10-Q for tariff refunds, and test your filter

Free. Nothing is for sale. Code: `refund_search.py` (stdlib only, one self-test).

## The method
1. Get a 10-Q as text. 2. Split on `". "`. 3. Keep sentences containing your phrase. 4. Keep only those with a `$` and under N characters. 5. Read every kept sentence: a hit is not a total. Check the period and the unit.

## The bug this post is about
Five Below's 10-Q (39 weeks to Oct 31, 2026): 7 sentences mention "tariff refund". My filter kept sentences under 300 characters with a `$`: it kept **0**. The sentence stating the benefit ($169.5M, of which $163.6M reduced cost of goods) is 315 characters long. At 400 it keeps 3.

## Same filter, saved 10-Qs (phrase "tariff refund")
| Company | Hits | Kept at 400 chars |
|---|---|---|
| Five Below | 7 | 3 |
| Target | 15 | 4 |
| Walmart | 7 | 2 |
| Lowe's | 6 | 2 |

Counts come from running `python3 refund_search.py FILING.txt` on text saved from each company's 10-Q on SEC EDGAR.

## Where to get the filings
Each company's 10-Q list on SEC EDGAR (pick the quarter ended Oct 31, 2026, open the main document, save it as text):
- Five Below: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=FIVE&type=10-Q
- Target: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=TGT&type=10-Q
- Walmart: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=WMT&type=10-Q
- Lowe's: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=LOW&type=10-Q

## Limits
A length cutoff is a guess. Tables flatten into one long "sentence", and a figure may sit in a sentence without "$" (for example "bps"). Always read the kept sentences, and test the filter on a second company before trusting it.
