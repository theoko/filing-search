"""Find sentences in a 10-Q text file that mention a phrase, then keep the ones that state an amount.
Usage: python3 refund_search.py FILING.txt [phrase] [max_chars]
Limit: sentences are split on '. ', so a figure with a period inside a long table row can still slip through. Read every hit."""
import re, sys

def search(text, phrase="tariff refund", max_chars=400):
    t = re.sub(r"[​\n ]+", " ", text)
    hits = [s for s in t.split(". ") if phrase in s]
    kept = [s for s in hits if "$" in s and len(s) < max_chars]
    return hits, kept

if __name__ == "__main__":
    path = sys.argv[1]
    phrase = sys.argv[2] if len(sys.argv) > 2 else "tariff refund"
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 400
    hits, kept = search(open(path).read(), phrase, n)
    print(f"{len(hits)} hits, {len(kept)} kept (has '$', under {n} chars)")
    for s in kept:
        print("-", s[:n])

def _selftest():
    a = "Intro. We booked a tariff refund of $5 million. The tariff refund talk had no number. " + "x" * 10
    h, k = search(a, "tariff refund", 400)
    assert len(h) == 2 and len(k) == 1, (len(h), len(k))
    long = "We booked a tariff refund of $9 million " + "y" * 320
    assert search(long, "tariff refund", 300)[1] == [] and len(search(long, "tariff refund", 400)[1]) == 1
_selftest()
