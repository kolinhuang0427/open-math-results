#!/usr/bin/env python3
"""Independent zero-float exact verifier for hansen-0809.4792-weighted-fl-no-pne.

Written from scratch directly from arXiv:0809.4792v2 and PROOF.md without
reading the author's verify.py.

Pure Python stdlib (zero floating point, exact Fraction arithmetic).
Run with:
    .venv/bin/python -B -W error -u targets/hansen-0809.4792-weighted-fl-no-pne/notes/check-2-verify.py
"""

from fractions import Fraction
from itertools import product
from pathlib import Path
import re
import sys


NAMES = ["u1", "u2", "u3", "u4", "v1", "v2", "v3"]
IDX = {nm: i for i, nm in enumerate(NAMES)}
W = [1, 1, 1, 2]
BETA = [1000, 1000, 1000, 1000, 19, 41, 23]
DIST = [
    [0, 73, 54, 40, 51, 14, 55],
    [73, 0, 56, 53, 23, 78, 18],
    [54, 56, 0, 66, 79, 40, 38],
    [40, 53, 66, 0, 30, 26, 42],
    [51, 23, 79, 30, 0, 56, 41],
    [14, 78, 40, 26, 56, 0, 68],
    [55, 18, 38, 42, 41, 68, 0],
]


def cost(profile: tuple[int, int, int, int], i: int) -> Fraction:
    si = profile[i]
    load = sum(W[j] for j in range(4) if profile[j] == si)
    return Fraction(W[i] * DIST[i][si], 1) + Fraction(W[i] * BETA[si], load)


def main() -> int:
    # 1. Exact metric check on all 7^3 = 343 triples + symmetry + strict positivity + K_{4,3} closure
    for x in range(7):
        assert DIST[x][x] == 0
        for y in range(7):
            assert DIST[x][y] == DIST[y][x]
            if x != y:
                assert DIST[x][y] > 0
            for z in range(7):
                assert DIST[x][z] <= DIST[x][y] + DIST[y][z]
    for i in range(4):
        for k in range(4):
            if i != k:
                assert DIST[i][k] == min(DIST[i][4 + j] + DIST[k][4 + j] for j in range(3))
    for j in range(3):
        for l in range(3):
            if j != l:
                assert DIST[4 + j][4 + l] == min(DIST[i][4 + j] + DIST[i][4 + l] for i in range(4))

    # 2. Check all 7^4 = 2401 profiles: zero PNEs, min add gain == 1/6, min mult ratio == 436/435
    min_add_gain: Fraction | None = None
    min_mult_ratio: Fraction | None = None
    best_mult_witness = None
    pne_count = 0
    for prof in product(range(7), repeat=4):
        best_gain = Fraction(0)
        best_ratio = Fraction(1)
        best_mv = None
        for i in range(4):
            ci = cost(prof, i)
            for v in range(7):
                if v == prof[i]:
                    continue
                alt = prof[:i] + (v,) + prof[i + 1:]
                ci_new = cost(alt, i)
                gain = ci - ci_new
                ratio = ci / ci_new
                if gain > best_gain:
                    best_gain = gain
                if ratio > best_ratio:
                    best_ratio = ratio
                    best_mv = (prof, i, v, ci, ci_new)
        if best_gain <= 0:
            pne_count += 1
        # Check strict domination bound on profiles with any u_i
        if any(s < 4 for s in prof):
            assert best_gain >= 102
            assert best_ratio >= Fraction(200, 98)
        if min_add_gain is None or best_gain < min_add_gain:
            min_add_gain = best_gain
        if min_mult_ratio is None or best_ratio < min_mult_ratio:
            min_mult_ratio = best_ratio
            best_mult_witness = best_mv

    assert pne_count == 0
    assert min_add_gain == Fraction(1, 6), f"Got min_add_gain={min_add_gain}"
    assert min_mult_ratio == Fraction(436, 435), f"Got min_mult_ratio={min_mult_ratio}"
    assert best_mult_witness is not None
    assert best_mult_witness[0] == (5, 4, 5, 4) and best_mult_witness[1] == 3 and best_mult_witness[2] == 5
    assert best_mult_witness[3] == Fraction(218, 3) and best_mult_witness[4] == Fraction(145, 2)

    # 3. Parse & verify ALL 81 rows of PROOF.md Step 3 table verbatim!
    proof_txt = Path("targets/hansen-0809.4792-weighted-fl-no-pne/PROOF.md").read_text(encoding="utf-8")
    row_re = re.compile(
        r"^\|\s*\$\(v_(\d),v_(\d),v_(\d),v_(\d)\)\$\s*\|\s*\$\((\d+),(\d+),(\d+)\)\$\s*\|\s*(\d+)\s*\|\s*\$v_(\d)\s*\\to\s*v_(\d)\$\s*\|\s*\$([0-9/]+)\$\s*\|\s*\$([0-9/]+)\$\s*\|\s*\$([0-9/]+)\$\s*\|$",
        re.MULTILINE,
    )
    rows = row_re.findall(proof_txt)
    assert len(rows) == 81, f"Expected 81 table rows, parsed {len(rows)}"
    seen_profs = set()
    for r in rows:
        p1, p2, p3, p4 = int(r[0]) + 3, int(r[1]) + 3, int(r[2]) + 3, int(r[3]) + 3
        prof = (p1, p2, p3, p4)
        assert prof not in seen_profs
        seen_profs.add(prof)
        w1, w2, w3 = int(r[4]), int(r[5]), int(r[6])
        assert w1 == sum(W[j] for j in range(4) if prof[j] == 4)
        assert w2 == sum(W[j] for j in range(4) if prof[j] == 5)
        assert w3 == sum(W[j] for j in range(4) if prof[j] == 6)
        ag = int(r[7]) - 1
        src, dst = int(r[8]) + 3, int(r[9]) + 3
        assert prof[ag] == src
        c_cur = Fraction(r[10])
        c_new = Fraction(r[11])
        gain = Fraction(r[12])
        alt = prof[:ag] + (dst,) + prof[ag + 1:]
        assert cost(prof, ag) == c_cur
        assert cost(alt, ag) == c_new
        assert c_cur - c_new == gain > 0
    assert len(seen_profs) == 81

    print(
        f"CHECK PASS: K_7 strict metric (343 tri ineqs + K_{{4,3}} closure); "
        f"0/2401 PNEs; min_add_gain=1/6; min_mult_ratio=436/435 at (v2,v1,v2,v1) ag4 v1->v2; "
        f"all 81/81 PROOF.md table rows verified exact in Fraction"
    )
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
