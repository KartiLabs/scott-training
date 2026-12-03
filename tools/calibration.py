#!/usr/bin/env python3
"""Compare the agent's grades with Ty's, per dimension.

Usage:  python3 -I tools/calibration.py [grades-dir]     (default: calibration/grades)

Pairs grades/agent/<item>.yml with grades/ty/<item>.yml. Items Ty has not graded yet are listed
as pending, not counted. Reports agreement (within one point), bias (mean agent - Ty), and the
agent's mean stated confidence next to its actual agreement.
"""
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit('needs PyYAML: pip install pyyaml (or run with ~/.cache/karti/hw-venv/bin/python)')

MIN_ITEMS = 10


def grades(path):
    d = yaml.safe_load(path.read_text()) or {}
    return {k: v for k, v in (d.get('grades') or {}).items() if v and v.get('grade') is not None}


def main(argv):
    root = Path(argv[0] if argv else Path(__file__).resolve().parent.parent / 'calibration' / 'grades')
    by_dim, pending = {}, []
    for a in sorted((root / 'agent').glob('*.yml')):
        t = root / 'ty' / a.name
        ag = grades(a)
        ty = grades(t) if t.exists() else {}
        if not ty:
            pending.append(a.stem)
            continue
        for dim, g in ag.items():
            if dim in ty:
                by_dim.setdefault(dim, []).append(
                    (a.stem, g['grade'], ty[dim]['grade'], g.get('confidence')))

    for dim, rows in sorted(by_dim.items()):
        n = len(rows)
        agree = sum(abs(x - y) <= 1 for _, x, y, _ in rows) / n
        bias = sum(x - y for _, x, y, _ in rows) / n
        confs = [c for *_, c in rows if c is not None]
        conf = sum(confs) / len(confs) if confs else None
        print(f'\n{dim}  n={n}' + ('  (uncalibrated: fewer than %d items)' % MIN_ITEMS if n < MIN_ITEMS else ''))
        print(f'  agreement within 1 point: {agree:.0%}')
        print(f'  bias (agent - Ty):        {bias:+.2f}')
        if conf is not None:
            print(f'  mean stated confidence:   {conf:.0f}%   (vs actual agreement {agree:.0%})')
        for item, x, y, c in rows:
            flag = '' if abs(x - y) <= 1 else '   <-- gap > 1: write a lesson'
            print(f'    {item:24s} agent {x}  ty {y}  conf {c if c is not None else "-"}%{flag}')
    if pending:
        print('\npending (no Ty grade yet):', ', '.join(pending))
    if not by_dim:
        print('nothing to compare yet')


if __name__ == '__main__':
    main(sys.argv[1:])
