#!/usr/bin/env python3
"""LH065 evidence review (R-0210), 2 December 2026: list every tool call each coder made, by name,
with only the file paths and shell commands (truncated), from the coders' transcripts, and flag any
that touch a key/mapping file, another coder's output, the repository's study files beyond the
rubric, or the responses. Prints no response text and no code content.

  python3 -I studies/LH065/review/coder_file_access.py <transcript_dir>
"""
import json, os, re, sys
D = sys.argv[1]
CODERS = {'agent-afd70a9fd04848bd4': 'coder 1', 'agent-a02d0d0b98e6e3dae': 'coder 2', 'agent-a7a9c45083e076fc7': 'coder 3'}
FLAG = re.compile(r'key|coder[0-9]\.jsonl|responses|attempts|order-|brief\.md|LH065/(scripts|coding|prompts|order)|\.\./|lh065-key|t/coding', re.I)
for stem, who in CODERS.items():
    calls = []
    first = last = None
    for line in open(os.path.join(D, stem + '.jsonl')):
        try:
            r = json.loads(line)
        except Exception:
            continue
        ts = r.get('timestamp')
        if ts:
            first = first or ts; last = ts
        m = r.get('message') or {}
        cont = m.get('content') if isinstance(m, dict) else None
        if not isinstance(cont, list):
            continue
        for c in cont:
            if c.get('type') == 'tool_use':
                inp = c.get('input', {})
                if c['name'] == 'Write' or c['name'] == 'Edit':
                    desc = inp.get('file_path', '')
                elif c['name'] == 'Bash':
                    desc = inp.get('command', '')
                    # drop heredoc bodies (hand-entered codes) so only the command shape shows
                    mm = re.search(r"<<'?(\w+)'?", desc)
                    if mm:
                        head, _, rest = desc.partition(mm.group(0))
                        tail = rest.split('\n' + mm.group(1))[-1] if ('\n' + mm.group(1)) in rest else ''
                        opens = re.findall(r"open\([^)]{0,80}\)", rest)
                        desc = head + '<<heredoc; open() calls inside: %s>>' % opens + tail
                else:
                    desc = json.dumps({k: v for k, v in inp.items() if k in ('file_path', 'path', 'pattern', 'glob', 'message')})[:300]
                calls.append((c['name'], desc[:400]))
    print('== %s (%s): %d tool calls, transcript %s to %s' % (who, stem, len(calls), first, last))
    for n, (name, desc) in enumerate(calls, 1):
        flag = '  <-- FLAG' if FLAG.search(desc) and name != 'SubagentHandback' else ''
        print('  %2d %-16s %s%s' % (n, name, desc.replace('\n', ' | '), flag))
