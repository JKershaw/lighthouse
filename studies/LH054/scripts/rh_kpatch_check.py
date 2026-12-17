"""LH054 sensitivity check (Research run 2026-12-17T151000Z-anthropic-research). Offline: reads only retained reads.

    python3 -I studies/LH054/scripts/rh_kpatch_check.py studies/LH054/data
"""
import gzip, json, sys, glob, os
# Sensitivity of Red Hat product counts to excluding kpatch-patch (live patch) entries, per retained LH054 read.
base = sys.argv[1]
for d in sorted(glob.glob(os.path.join(base, 'read-*'))):
    f = [p for p in glob.glob(os.path.join(d, '*redhat*'))]
    if not f: print(os.path.basename(d), 'no redhat file'); continue
    raw = gzip.open(f[0]).read() if f[0].endswith('.gz') else open(f[0],'rb').read()
    try: r = json.loads(raw)
    except Exception: print(os.path.basename(d), 'unparseable/unavailable'); continue
    ar = r.get('affected_release', [])
    allp = {a.get('product_name') for a in ar}
    nok = {a.get('product_name') for a in ar if not (a.get('package') or '').startswith('kpatch-patch')}
    kp = sum(1 for a in ar if (a.get('package') or '').startswith('kpatch-patch'))
    print(os.path.basename(d), 'products_with_fixed_entry', len(allp), 'excluding_kpatch', len(nok), 'kpatch_entries', kp, 'only_kpatch_products', len(allp-nok))
