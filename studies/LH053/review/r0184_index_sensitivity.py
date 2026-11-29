"""R-0184 (reader review of LH053 0.2): how much of measure 3's ratio could come
from fetches of 2.4.1 that its time as `latest` cannot explain. Inputs are figures
printed in data/record_v01_output.txt; no data file is read, no network.
Post hoc reviewer arithmetic, not a measure of the brief."""
V41, P41, MIN41, TOT41 = 398, 2530, 271.97, 2880
I40 = (1000 / 5013) / (4203.49 / 5760)
def ratio(v):
    return ((v / P41) / (MIN41 / TOT41)) / I40
print(f"raw fetches in each version's own window: 2.4.1 398 (2 days), 2.4.0 1000 (4 days); 398/1000 = {398/1000:.3f}")
print(f"ratio as recorded: {ratio(V41):.4f}; I(2.4.0) = {I40:.4f}")
print(f"V(2.4.1) at which ratio = 2: {2 * I40 * (MIN41 / TOT41) * P41:.1f}, i.e. {V41 - 2 * I40 * (MIN41 / TOT41) * P41:.0f} fetches not driven by `latest` would bring it to the band")
# Benchmarks for fetches not driven by `latest`, from the record's own figures:
cases = {
    "2.4.1 on 17 Nov (deprecated, never latest that day), scaled to the ~20 h of 16 Nov after 04:03": 143 * (1196.2 / 1440),
    "2.4.1 on 17 Nov, whole day": 143,
    "2.10.82 on 16 Nov, its first day, never latest (sibling release)": 236,
    "StepSecurity's 155 in 2.4.1's first 28 minutes (publication burst) plus 17 Nov scaled": 155 + 143 * (1196.2 / 1440),
}
for k, b in cases.items():
    print(f"  subtract {b:6.1f} ({k}): ratio {ratio(V41 - b):.2f}")
