#!/usr/bin/env python3
"""Count the readability metrics that can be measured from .kicad_sch text alone.

Usage:  python3 -I tools/sch_metrics.py path/to/root.kicad_sch [--json]

Reads the root sheet and every sub-sheet next to it. Measures:

  symbols          placed symbols that are not power symbols or PWR_FLAG
  labels           local + global + hierarchical net labels
  labels_per_symbol  labels / symbols. The "label on every pin" defect as one number
  wires            wire segments
  wires_per_symbol   wires / symbols. Near zero means nothing is actually drawn together
  label_share      labels / (labels + wires): how much of the connectivity is drawn as labels
                   rather than wires. The headline readability number for 'labels everywhere'.
  diagonal_wires   wire segments that are neither horizontal nor vertical
  tight_labels     labels in the same column (same x, same rotation) closer than 3.81 mm
  internal_names   labels starting with n_ or Net-(
  blocks           rectangles carrying a title (approximate: rectangles on the sheet)

What it does NOT measure, printed every run: overlaps (needs symbol body extents from the
library, see karti-schematic "Nothing overlaps anything"), parts outside blocks, frame
coverage, signal-flow order. Those need the lint tool planned for karti-hw. A metric this
script does not measure is not a pass.
"""
import json
import re
import sys
from pathlib import Path

MIN_PITCH = 3.81
NUM = r'(-?[\d.]+)'
FLAGS = r'(?:\s*\([a-z_]+ [a-z_]+\))*\s*'

NOT_MEASURED = ['overlaps (all classes)', 'parts outside a titled block', 'frame coverage',
                'signal-flow order', 'SHEET CONNECTIONS completeness']


def top_level_blocks(src, head):
    """Yield the text of every top-level (head ...) s-expression."""
    i = 0
    needle = '(' + head
    while True:
        i = src.find(needle, i)
        if i < 0:
            return
        nxt = src[i + len(needle)]
        if nxt not in ' \n\t':
            i += 1
            continue
        depth, j, in_str = 0, i, False
        while j < len(src):
            c = src[j]
            if in_str:
                if c == '\\':
                    j += 1
                elif c == '"':
                    in_str = False
            elif c == '"':
                in_str = True
            elif c == '(':
                depth += 1
            elif c == ')':
                depth -= 1
                if depth == 0:
                    break
            j += 1
        yield src[i:j + 1]
        i = j + 1


def strip_lib_symbols(src):
    k = src.find('(lib_symbols')
    if k < 0:
        return src
    blk = next(top_level_blocks(src[k:], 'lib_symbols'))
    return src[:k] + src[k + len(blk):]


def power_lib_ids(src):
    """Library symbols marked (power), e.g. GND, +3V3, and imported rail symbols."""
    k = src.find('(lib_symbols')
    if k < 0:
        return set()
    lib = next(top_level_blocks(src[k:], 'lib_symbols'))
    ids = set()
    for blk in top_level_blocks(lib[1:], 'symbol'):
        name = re.match(r'\(symbol "([^"]*)"', blk)
        if name and re.search(r'\(power\b', blk):
            ids.add(name.group(1))
    return ids


def measure(path):
    raw = path.read_text()
    power_ids = power_lib_ids(raw)
    src = strip_lib_symbols(raw)
    m = dict(symbols=0, power=0, labels=0, wires=0, diagonal_wires=0, tight_labels=0,
             internal_names=0, rectangles=0)
    for blk in top_level_blocks(src, 'symbol'):
        lib = re.search(r'\(lib_id "([^"]*)"', blk)
        if not lib:
            continue
        if lib.group(1) in power_ids or lib.group(1).startswith('power:') or 'PWR_FLAG' in lib.group(1):
            m['power'] += 1
        else:
            m['symbols'] += 1
    labs = []
    for kind in ('label', 'global_label', 'hierarchical_label'):
        for mm in re.finditer(r'\(%s\s+"((?:[^"\\]|\\.)*)"' % kind + FLAGS +
                              r'\(at %s %s %s\)' % (NUM, NUM, NUM), src):
            labs.append((mm.group(1), float(mm.group(2)), float(mm.group(3)), float(mm.group(4))))
    m['labels'] = len(labs)
    m['internal_names'] = sum(1 for n, *_ in labs if n.startswith(('n_', 'Net-(')))
    cols = {}
    for n, x, y, r in labs:
        cols.setdefault((round(x, 2), r % 180), []).append(y)
    for ys in cols.values():
        ys.sort()
        m['tight_labels'] += sum(1 for a, b in zip(ys, ys[1:]) if 0 < b - a < MIN_PITCH - 1e-6)
    for w in top_level_blocks(src, 'wire'):
        pts = re.findall(r'\(xy %s %s\)' % (NUM, NUM), w)
        if len(pts) == 2:
            m['wires'] += 1
            (x1, y1), (x2, y2) = [(float(a), float(b)) for a, b in pts]
            if abs(x1 - x2) > 1e-3 and abs(y1 - y2) > 1e-3:
                m['diagonal_wires'] += 1
    m['rectangles'] = len(list(top_level_blocks(src, 'rectangle')))
    return m


def main(argv):
    root = Path(argv[0])
    files = sorted(root.parent.glob('*.kicad_sch'))
    per = {f.name: measure(f) for f in files}
    tot = {k: sum(v[k] for v in per.values()) for k in next(iter(per.values()))}
    s = max(tot['symbols'], 1)
    tot['labels_per_symbol'] = round(tot['labels'] / s, 2)
    tot['wires_per_symbol'] = round(tot['wires'] / s, 2)
    tot['label_share'] = round(tot['labels'] / max(tot['labels'] + tot['wires'], 1), 2)
    out = {'sheets': per, 'total': tot, 'not_measured': NOT_MEASURED}
    if '--json' in argv:
        print(json.dumps(out, indent=2))
    else:
        for name, v in per.items():
            print(f'{name:28s} ' + ' '.join(f'{k}={v[k]}' for k in v))
        print('TOTAL', ' '.join(f'{k}={v}' for k, v in tot.items()))
        print('NOT MEASURED:', ', '.join(NOT_MEASURED))


if __name__ == '__main__':
    main(sys.argv[1:])
