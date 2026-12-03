"""R-0224 reader review: checks on measure 3 from analysis/m3_index.csv only (no network)."""
import csv, sys, statistics as st
p = sys.argv[1]
rows = list(csv.DictReader(open(p)))
inst = [r for r in rows if r['basis'].startswith('installer') and r['clock'] == '']
print("Comparison releases, installer basis: release, day0, h, installer_C0, I, installer fetches per hour as newest")
for r in sorted(inst, key=lambda r: float(r['h'])):
    h = float(r['h']); n = int(r['installer_C0'])
    print(f"  {r['release']} {r['day0']} h={h:.3f} inst={n} I={float(r['I']):.4f} per_h={n/h:.1f}")
mx = max(float(r['I']) for r in inst)
# 1.26.1: I = (k/6357)/(h/24); smallest k still above max
for clock, h in (('StepSecurity', 0.5156), ('Aikido', 0.5553)):
    kmin = mx * (h/24) * 6357
    print(f"1.26.1 {clock}: installer fetches needed to exceed comparison max {mx:.4f}: >{kmin:.2f}; observed 42; margin {42-kmin:.2f} fetches")
# Short-h comparison releases (h<3) vs long
short = [float(r['I']) for r in inst if float(r['h']) < 3]
long_ = [float(r['I']) for r in inst if float(r['h']) >= 3]
print("installer I, comparison releases with h<3:", short, " median of h>=3:", round(st.median(long_),4))
