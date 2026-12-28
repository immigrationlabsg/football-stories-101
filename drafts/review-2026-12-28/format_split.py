# Format split of the scored daily posts 14-27 Dec, from the SCORED lines in numbers.md (built from data/metrics by run28*.py).
import re, statistics as st
likes = {}
for line in open('drafts/review-2026-12-28/numbers.md'):
    m = re.match(r'- (\d{3}) (instagram|facebook|threads) .*SCORED .*?likes (\d+)', line)
    if m: likes[m[1]] = likes.get(m[1], 0) + int(m[3])
fmt = {'059': 'on this day (comparison)', '061': 'legendary-xi', '062': 'legendary-xi'}
groups = {}
for s, l in sorted(likes.items()):
    groups.setdefault(fmt.get(s, 'regular'), []).append((s, l))
for g, rows in groups.items():
    v = [l for _, l in rows]
    print(g, [s for s, _ in rows], 'likes mean %.2f median %s' % (st.mean(v), st.median(v)))
