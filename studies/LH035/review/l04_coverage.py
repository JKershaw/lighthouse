"""What paper L04 (VanderSloot et al., IMC 2016) gives on how many certificates the public logs
lacked: its own figures, copied by hand from its Tables 1, 2, 6 and 7 (read 26 December 2026),
checked against each other, and three shares worked from them. Written for record 0.6; the second
and third shares are Lighthouse's sums, chosen after reading the paper, so post hoc.
Run from the repository root: python3 -I studies/LH035/review/l04_coverage.py   (offline)"""
universe, in_logs = 16_989_236, 15_374_936              # Table 1
only_logs_t1 = 6_830_849                                # Table 1, certificates exclusive to CT logs
missing_t2 = 1_614_300                                  # Table 2
t6 = dict(both=4_927_174, logs_only=10_447_762, censys_only=1_521_414, neither=92_886)     # Table 6
t7 = dict(both=1_283_379, logs_only=1_073_965, censys_only=37_825, neither=36_077)         # Table 7
t7_total = 2_431_246

pct = lambda a, b: f"{100 * a / b:.2f} per cent"
print("Table 6 sums to the universe:", sum(t6.values()) == universe)
print("Table 6 logs equal Table 1 logs:", t6["both"] + t6["logs_only"] == in_logs)
print("universe less logs equals Table 2:", universe - in_logs == missing_t2)
print("Table 7 sums to its total:", sum(t7.values()) == t7_total)
print("1. missing from the logs, of every certificate seen (the paper's 9.5):", pct(missing_t2, universe))
gone = t7["censys_only"] + t7["neither"]
print("2. missing from the logs, of those in the .com, .net and .org scan:", gone, "of", t7_total, "=", pct(gone, t7_total))
seen_elsewhere = universe - only_logs_t1
print("3. missing from the logs, of those some other method saw:", missing_t2, "of", seen_elsewhere, "=", pct(missing_t2, seen_elsewhere))
