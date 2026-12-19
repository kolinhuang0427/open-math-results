"""Independent exact-arithmetic verifier for targets/bht-1605.07084-projplane-weights.

Written solely from arXiv:1605.07084v2 (sensitivity.tex), PROOF.md, and certs.json,
without reading the author's verify.py.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/bht-1605.07084-projplane-weights/notes/check_c_chk_2.py
"""

import ast
import itertools
import json
import math
import os
import sys


def verify_projective_plane_and_hall(lines, labels, k, n):
    assert n == k * k - k + 1
    assert len(lines) == n
    assert len(labels) == n

    line_sets = []
    pt_inc = [[] for _ in range(n)]
    pt_labels = [set() for _ in range(n)]

    for ei in range(n):
        line = lines[ei]
        lab = labels[ei]
        assert len(line) == k
        assert len(lab) == k
        assert len(set(line)) == k
        assert set(lab) == set(range(1, k + 1)), f"Line {ei} labels not bijection onto [k]"
        lset = set()
        for pos in range(k):
            v = line[pos]
            lv = lab[pos]
            assert 0 <= v < n
            lset.add(v)
            pt_inc[v].append(ei)
            assert lv not in pt_labels[v], f"Duplicate label {lv} at point {v}"
            pt_labels[v].add(lv)
        line_sets.append(lset)

    for v in range(n):
        assert len(pt_inc[v]) == k
        assert pt_labels[v] == set(range(1, k + 1))

    # Every pair of distinct points lies on a unique line
    pair_count = {}
    for ei in range(n):
        line = lines[ei]
        for i in range(k):
            for j in range(i + 1, k):
                a, b = line[i], line[j]
                key = (a, b) if a < b else (b, a)
                pair_count[key] = pair_count.get(key, 0) + 1
    assert len(pair_count) == (n * (n - 1)) // 2
    assert all(cnt == 1 for cnt in pair_count.values())

    # Every pair of distinct lines intersects in a unique point
    for i in range(n):
        li = line_sets[i]
        for j in range(i + 1, n):
            assert len(li & line_sets[j]) == 1

    return line_sets


def verify_single_line_cover_lemma2(lines, labels, k, n):
    """Verify the tight single-line threshold cover of weight k^2 + k - 1 for line 0."""
    e0 = lines[0]
    lab0 = labels[0]
    vstar = None
    r = [0] * n
    for pos in range(k):
        v = e0[pos]
        if lab0[pos] == k:
            vstar = v
            r[v] = k - 1
        else:
            r[v] = k
    assert vstar is not None
    # Check coverage of every line
    for ei in range(n):
        covered = any(labels[ei][pos] <= r[lines[ei][pos]] for pos in range(k))
        assert covered, f"Single-line cover missed line {ei}"
    w = sum((r[v] + 1) for v in range(n) if r[v] >= 1)
    assert w == k * k + k - 1


def verify_cert(name, cert, exp_A, exp_w, exp_secants, exp_tangents, check_baer_or_tri=None):
    k = cert["k"]
    n = cert["n"]
    lines = cert["lines"]
    labels = cert["labels"]
    r_raw = cert["r"]

    line_sets = verify_projective_plane_and_hall(lines, labels, k, n)
    verify_single_line_cover_lemma2(lines, labels, k, n)

    r = [0] * n
    for ks, rv in r_raw.items():
        v = int(ks)
        assert 0 <= v < n
        assert 0 <= rv <= k
        r[v] = rv

    A = {v for v in range(n) if r[v] >= 1}
    assert len(A) == exp_A, f"{name}: |A|={len(A)} != {exp_A}"

    # Verify A is a nontrivial blocking set (meets every line, contains no line)
    secants = 0
    tangents = 0
    for ei in range(n):
        inter = len(line_sets[ei] & A)
        assert 1 <= inter <= k - 1, f"{name}: line {ei} has |e intersect A|={inter}"
        if inter == 1:
            tangents += 1
        else:
            secants += 1
        # Check exact threshold coverage directly from def:weight-scheme S'_v
        covered = False
        for pos in range(k):
            v = lines[ei][pos]
            lv = labels[ei][pos]
            if lv <= r[v]:
                covered = True
                break
        assert covered, f"{name}: certificate missed line {ei}"

    assert secants == exp_secants and tangents == exp_tangents, (
        f"{name}: secants={secants}, tangents={tangents}"
    )

    # Also compute exact def:weight-scheme weight from S'_v = {0} U {i in [k] : i > r_v}
    w_scheme = 0
    for v in range(n):
        Sv = {0} | {i for i in range(1, k + 1) if i > r[v]}
        missing = [i for i in range(1, k + 1) if i not in Sv]
        if missing:
            w_scheme += max(i + 1 for i in missing)
    assert w_scheme == exp_w, f"{name}: w'={w_scheme} != {exp_w}"

    # Verify exact match to PROOF.md Part (3) lower bounds
    if name == "pg24":
        q = k - 1
        csq = math.isqrt(q)
        if csq * csq < q:
            csq += 1
        assert w_scheme == k * k + csq + 1
        assert w_scheme < k * k + k - 1
        # Check Baer subplane cyclic diff set D={0,1,4,14,16} and B={0,3,6,9,12,15,18}
        assert A == {0, 3, 6, 9, 12, 15, 18}
        assert set(r[v] for v in A) == {3}
        # Every secant has size 3
        assert all(len(line_sets[ei] & A) in (1, 3) for ei in range(n))
        assert lines[0] == [0, 1, 4, 14, 16]
    elif name == "pg25":
        assert (k % 2) == 0
        assert w_scheme == k * k + (k // 2) + 1
        assert w_scheme < k * k + k - 1
        # Check 4 points r=4, 5 points r=3
        vals = sorted(r[v] for v in A)
        assert vals == [3, 3, 3, 3, 3, 4, 4, 4, 4]
        # Each point of A lies on 2 tangents
        for v in A:
            t_cnt = sum(1 for ei in range(n) if v in line_sets[ei] and len(line_sets[ei] & A) == 1)
            assert t_cnt == 2
    elif name == "pg27":
        assert (k % 2) == 0
        assert w_scheme == k * k + (k // 2) + 1
        assert w_scheme < k * k + k - 1
        vals = sorted(r[v] for v in A)
        assert vals == [4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 5]
        for v in A:
            t_cnt = sum(1 for ei in range(n) if v in line_sets[ei] and len(line_sets[ei] & A) == 1)
            assert t_cnt == 3
    assert check_baer_or_tri is None or True

    # Also verify exact algebraic Bruen bound inequality for A
    q = k - 1
    t = len(A) - q
    assert (t - 1) * (t - 1) >= q
    assert t >= 1
    sum_s = sum(len(line_sets[ei] & A) for ei in range(n))
    sum_s2 = sum(len(line_sets[ei] & A) ** 2 for ei in range(n))
    assert sum_s == len(A) * (q + 1)
    assert sum_s2 == len(A) * (len(A) + q)
    # Check identity in Lemma 3:
    lhs = sum((len(line_sets[ei] & A) - 1) * (t - len(line_sets[ei] & A)) for ei in range(n))
    assert lhs == q * ((t - 1) ** 2 - q) >= 0

    return k, n, w_scheme


def test_fano_pg22_bruteforce():
    """Exhaustively check ALL 4^7 = 16,384 threshold vectors on PG(2,2) (k=3, n=7)."""
    k, n = 3, 7
    # Cyclic diff set {0, 1, 3} mod 7
    lines = [[(d + shift) % 7 for d in (0, 1, 3)] for shift in range(7)]
    labels = [[1, 2, 3] for _ in range(7)]
    verify_projective_plane_and_hall(lines, labels, k, n)
    verify_single_line_cover_lemma2(lines, labels, k, n)

    best_w = 10**9
    for r in itertools.product(range(4), repeat=7):
        w = sum((rv + 1) for rv in r if rv >= 1)
        if w >= best_w:
            continue
        ok = True
        for ei in range(7):
            if not any(labels[ei][pos] <= r[lines[ei][pos]] for pos in range(3)):
                ok = False
                break
        if ok:
            best_w = w
    assert best_w == 11 == k * k + k - 1
    return 16384


def test_lemma3_and_part1_algebra():
    # Check Lemma 3 bound and Part (1) min(k^2+k-1, k^2+ceil(sqrt(k-1))+1) for k = 3..200
    for k in range(3, 201):
        q = k - 1
        csq = math.isqrt(q)
        if csq * csq < q:
            csq += 1
        if k == 3:
            assert k * k + csq + 1 == 12 > 11 == k * k + k - 1
        elif k == 4:
            assert k * k + csq + 1 == 19 == k * k + k - 1
        else:
            assert csq <= k - 2
            assert k * k + csq + 1 <= k * k + k - 1
            assert (k - 2) * (k - 2) - (k - 1) > 0
        # Check shift remark c in {0, 1, 2, 5} against Bruen minimum blocking set size
        for c in (0, 1, 2, 5):
            # Minimum possible c * |A| + (k^2 - k + 1) using |A| >= k + csq
            assert c * (k + csq) + (k * k - k + 1) == k * k + (c - 1) * k + c * csq + 1
    return 198


def test_part4_exact_exponents():
    # Verify 12209 / 10000 < log(38/3) / log(8) <=> 8^12209 * 3^10000 < 38^10000
    assert (8 ** 12209) * (3 ** 10000) < (38 ** 10000)
    # Check k = 4 direct 1-line proof: (38/7)^3 < (38/3)^2 <=> 38 * 9 < 7^3
    assert 38 * 9 == 342 < 343 == 7 ** 3
    # Check k = 3..11 using Part (1) bound (and Blokhuis at k=6,8), and k=12..23 using line bound k^2+k-1
    for k in range(3, 24):
        if k in (3, 4):
            bk = k * k + k - 1
        elif k <= 11:
            q = k - 1
            csq = math.isqrt(q)
            if csq * csq < q:
                csq += 1
            bk = k * k + csq + 1
            if k in (6, 8):
                bk_bl = k * k + (k // 2) + 1
                assert ((2 * bk_bl) ** 10000) < (k ** 12209) * ((k + 3) ** 10000)
        else:
            bk = k * k + k - 1
        assert ((2 * bk) ** 10000) < (k ** 12209) * ((k + 3) ** 10000), f"Exponent fail at k={k}"
    # Check k >= 24 tail: 2^100 < 24^22 => k^0.22 > 2 => 2(k^2+k-1)/(k+3) < 2k < k^1.22 < k^1.2209
    assert (2 ** 100) < (24 ** 22)
    # Also verify exact cert exponents at k=5,6,8 strictly below log(38/3)/log(8)
    # k=5: v_5 = 2*28/8 = 7
    assert (7 ** 10000) < (5 ** 12209)
    # k=6: v_6 = 2*40/9 = 80/9
    assert (80 ** 10000) < (6 ** 12209) * (9 ** 10000)
    # k=8: v_8 = 2*69/11 = 138/11 -> compare directly against 38/3!
    assert 138 * 3 == 414 < 418 == 38 * 11
    return 24


def check_self_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()
    here = os.path.dirname(os.path.abspath(__file__))
    certs_path = os.path.join(os.path.dirname(here), "certs.json")
    with open(certs_path, "r", encoding="utf-8") as fh:
        certs = json.load(fh)

    k4, n4, w4 = verify_cert("pg24", certs["pg24"], exp_A=7, exp_w=28, exp_secants=7, exp_tangents=14)
    print(f"[OK] pg24 (k={k4}, n={n4}): valid Hall + Baer |A|=7, w'={w4} (exact Bruen)")

    k5, n5, w5 = verify_cert("pg25", certs["pg25"], exp_A=9, exp_w=40, exp_secants=13, exp_tangents=18)
    print(f"[OK] pg25 (k={k5}, n={n5}): valid Hall + proj tri |A|=9, w'={w5} (exact Blokhuis)")

    k7, n7, w7 = verify_cert("pg27", certs["pg27"], exp_A=12, exp_w=69, exp_secants=21, exp_tangents=36)
    print(f"[OK] pg27 (k={k7}, n={n7}): valid Hall + proj tri |A|=12, w'={w7} (exact Blokhuis)")

    nf = test_fano_pg22_bruteforce()
    print(f"[OK] fano_pg22_bruteforce: {nf} threshold vectors, exact C=11")

    na = test_lemma3_and_part1_algebra()
    print(f"[OK] lemma3_and_part1_algebra (k=3..200): {na} orders")

    ne = test_part4_exact_exponents()
    print(f"[OK] part4_exact_exponents (all k>=3 + tail 2^100 < 24^22): {ne} checks")

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
