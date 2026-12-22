"""LH070 evidence review (R-0322): history of the download-log condition and hashes, from git repositories already on disk.

    python3 -I studies/LH070/review/evidence_config.py <dir holding r1/infra r2/lh r3/wh r4/cp> > studies/LH070/review/evidence_config.txt

Reads with git show and git log only; runs nothing from the repositories. Prints no address pattern: a line that
tests the request's path is printed as "[path test]".
"""
import hashlib, re, subprocess, sys, pathlib
B = pathlib.Path(sys.argv[1])
def git(d, *a, raw=False):
    o = subprocess.run(["git", "-C", str(B / d), *a], capture_output=True, check=True).stdout
    return o if raw else o.decode()
heads = {"r1/infra": "11bcee08588bc5cbf4c6b19efba9e456f19d5a58", "r2/lh": "9889139a44193134ec8bb4a57b4f4b6284d12955",
         "r3/wh": "009f42d691cc8b30169f0c95fd4a0cf7dd6a31cd", "r4/cp": "9476c90241dd089327b54c8f37315caf48b7d6df"}
for d, h in heads.items():
    print(d, git(d, "rev-parse", "HEAD").strip() == h, git(d, "log", "-1", "--format=%cI").strip())
want = {"r1/infra": {"terraform/file-hosting/vcl/files.vcl": "8de94f0ffb1b95b3", "terraform/file-hosting/fastly-service.tf": "cd242356a77497e2", "terraform/config.tf": "40d52b1e1134a7b4", "terraform/main.tf": "b897f8018dfa991b"},
 "r2/lh": {"main.py": "a825a25be7d473a4", "linehaul/events/parser.py": "394ddfeddc5faa1f", "README.md": "7f96d2b4fae96d4e", "cloudbuild.yaml": "e12ee98940c4982b"},
 "r3/wh": {"docs/blog/posts/2026-08-31-download-counts.md": "c4030a45998a75be", "warehouse/utils/project.py": "d616466d8559487c", "warehouse/packaging/interfaces.py": "4dc31fff0063b6b4", "warehouse/packaging/services.py": "e9d849e04d0ce5b6", "warehouse/packaging/utils.py": "557db35ae7969604", "docs/user/using-pypi/pypi-basics.md": "44b2cad0f27ac046", "docs/user/about/security-and-internals.md": "2479e59d9a6ce583", "docs/blog/posts/2024-12-30-quarantine.md": "1e2b32c372726609", "warehouse/forklift/legacy.py": "f23fbbbe1cb26e46", "warehouse/manage/views/__init__.py": "8559cb7ae87c214e"},
 "r4/cp": {"scripts/load.sh": "fafb1aa72e7a1df0", "scripts/day-fix.sh": "050326c7b83930d8"}}
for d, fs in want.items():
    for f, h in fs.items():
        print(" ", d, f, hashlib.sha256(git(d, "show", "HEAD:" + f, raw=True)).hexdigest()[:16] == h)
V = "terraform/file-hosting/vcl/files.vcl"
print("\nThe condition on the download line, at each commit that touched the file, oldest first")
prev = None
for c in reversed(git("r1/infra", "log", "--format=%h", "--", V).split()):
    t = git("r1/infra", "show", f"{c}:{V}")
    body = t[t.index("sub vcl_log"):]
    cond = re.search(r"if \((!req\.http\.Fastly-FF.*?)\) \{", body, re.S).group(1)
    parts = [re.sub(r"\s+", " ", x).strip() for x in cond.split("&&")]
    parts = ["[path test]" if "packages" in x else "[name ends .whl, .tar.gz or .zip]" if "whl" in x else x for x in parts]
    opt = [bool(re.search(k, t)) for k in (r'error 204 "CORS preflight"', r'error 605 "Method Not Allowed"', r"unset req\.http\.If-None-Match")]
    now = (tuple(parts), "resp.status" in body[body.index('log {"syslog'):], tuple(opt))
    print(" ", c, git("r1/infra", "log", "-1", "--format=%cI", c).strip(), "same" if now == prev else f"\n     {parts}\n     status on the line: {now[1]}; OPTIONS preflight answered at the edge, other OPTIONS refused at the edge, conditional headers removed: {opt}")
    prev = now
print("\nOther writers to the same log bucket (terraform/warehouse/main.tf)")
w = git("r1/infra", "show", "HEAD:terraform/warehouse/main.tf")
print("  message type:", re.search(r'format\s+=\s+"(\w+)\|', w).group(1), "; statuses:", re.search(r'name\s+=\s+"Linehaul Log".*?http_status_matches\(resp.status, \\"([\d,]+)\\"', w, re.S).group(1))
s = git("r1/infra", "show", "HEAD:terraform/file-hosting/main.tf")
print("\nStorage configuration (terraform/file-hosting/main.tf): any rule that expires or deletes files:", bool(re.search(r"expiration|days_from", s)))
print("\nMethods of the storage classes in warehouse/packaging/services.py (only the documentation stores can remove)")
sv = git("r3/wh", "show", "HEAD:warehouse/packaging/services.py")
for m in re.finditer(r"^class (\w*(?:Storage|BlobStorage))\b.*?(?=^class |\Z)", sv, re.S | re.M):
    print("  ", m.group(1), re.findall(r"def (\w+)\(", m.group(0)))
r = git("r4/cp", "show", "HEAD:README.md")
print("\nClickPy: import filter on python_minor and system, in README.md:", "WHERE python_minor != '' AND system != ''" in r,
      "; in load.sh or day-fix.sh:", any("python_minor !=" in git("r4/cp", "show", "HEAD:scripts/" + f) for f in ("load.sh", "day-fix.sh")))
sel = re.search(r'select "(SELECT.*?)"', git("r4/cp", "show", "HEAD:scripts/load.sh")).group(1)
print("load.sh's SELECT keeps the file name:", "filename" in sel)
