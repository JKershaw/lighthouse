"""Evidence review R-0348's own check of the certificate shares drawn from paper L04 (VanderSloot
et al., IMC 2016). Figures copied by the reviewer from the paper's Tables 1, 2, 6 and 7, read
26 December 2026, not from l04_coverage.py.
Run from the repository root: python3 -I studies/LH035/review/r0348_l04_check.py   (offline)"""
total, logs, logs_exclusive = 16989236, 15374936, 6830849   # Table 1
notary_all, notary_exclusive = 256869, 3805                 # Table 1, the passive monitor, left out of the union
zone_t1 = 2436425                                           # Table 1, zone scan
censys_only, neither = 1521414, 92886                       # Table 6
z_both, z_logs, z_censys, z_neither = 1283379, 1073965, 37825, 36077   # Table 7

p = lambda a, b: round(100 * a / b, 2)
missing = censys_only + neither
print("missing from the logs, from Table 6:", missing, "; from Table 1:", total - logs, "; Table 2 prints 1614300")
print("share of the whole set:", p(missing, total))
print("share of the whole set that only the logs had:", p(logs_exclusive, total))
others = total - logs_exclusive
print("missing, of those another method saw:", p(missing, others))
print("  the same if every monitored certificate had to leave the denominator (upper bound):", p(missing, others - notary_all))
print("  the same with the monitor's own certificates added to both:", p(missing + notary_exclusive, others + notary_exclusive))
zone = z_both + z_logs + z_censys + z_neither
print("zone scan, Table 7 total:", zone, "; Table 1 gives", zone_t1, "; difference", zone_t1 - zone)
print("missing from the logs, zone scan:", p(z_censys + z_neither, zone))
print("  the same if all of the difference were missing too (upper bound):", p(z_censys + z_neither + zone_t1 - zone, zone_t1))
print("missing from the logs and Censys together, zone scan (the paper's 1.5):", p(z_neither, zone))
