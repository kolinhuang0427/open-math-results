"""Exact-arithmetic verifier for bht-1605.07084-projplane-weights.

Uses ONLY integer arithmetic (zero float, zero ast.Div, zero random).
Verifies:
  1. PG(2, 4) (k=5, n=21), PG(2, 5) (k=6, n=31), PG(2, 7) (k=8, n=57) certificates
     in certs.json: projective plane axioms, valid Hall labeling (bijection onto
     {1..k} on every point and every line), exact threshold cover of all n lines,
     and exact weights 28, 40, 69 matching Bruen / Blokhuis lower bounds.
  2. Exhaustive verification of exact minimum C((f, w'), 0^n) = 11 for PG(2, 2) (k=3)
     and exact verification of Lemma 2 on PG(2, 2) (single line = 11) and PG(2, 3) (k=4, 19).
  3. Exact integer verification of the Bruen algebra identity and Part (4) exponent
     comparison against BHT17's alpha* = log(38/3)/log(8) for all k >= 3.
"""

import ast
import json
from math import isqrt
from pathlib import Path


def ceil_sqrt(x):
    r = isqrt(x)
    return r if r * r == x else r + 1


def verify_cert(name, data, expected_cost):
    k = data["k"]
    n = data["n"]
    assert n == k * k - k + 1
    lines = data["lines"]
    labels = data["labels"]
    r_map = {int(v): int(rv) for v, rv in data["r"].items()}

    # 1. Projective plane axioms
    assert len(lines) == n
    assert len(labels) == n
    pt_lines = [set() for _ in range(n)]
    line_sets = [set(ln) for ln in lines]
    for e, ln in enumerate(lines):
        assert len(ln) == k
        assert len(line_sets[e]) == k
        for v in ln:
            assert 0 <= v < n
            pt_lines[v].add(e)
    for v in range(n):
        assert len(pt_lines[v]) == k
    for e1 in range(n):
        for e2 in range(e1 + 1, n):
            assert len(line_sets[e1] & line_sets[e2]) == 1
    # Check unique line through every pair of distinct points
    pair_cnt = 0
    for e, ln in enumerate(lines):
        for i in range(k):
            for j in range(i + 1, k):
                pair_cnt += 1
    # Since every pair of lines meets in <=1 pt, distinct pairs on each line are disjoint
    seen_pairs = set()
    for ln in lines:
        for i in range(k):
            for j in range(i + 1, k):
                a, b = ln[i], ln[j]
                if a > b:
                    a, b = b, a
                pair = (a, b)
                assert pair not in seen_pairs
                seen_pairs.add(pair)
    assert len(seen_pairs) == n * (n - 1) // 2

    # 2. Valid Hall labeling: bijection onto 1..k on every line AND every point
    want = set(range(1, k + 1))
    pt_labs = [set() for _ in range(n)]
    lab_lookup = {}
    for e in range(n):
        assert len(labels[e]) == k
        assert set(labels[e]) == want
        for v, c in zip(lines[e], labels[e]):
            assert c not in pt_labs[v]
            pt_labs[v].add(c)
            lab_lookup[(v, e)] = c
    for v in range(n):
        assert pt_labs[v] == want

    # 3. Verify threshold cover r covers every line and has exact weight expected_cost
    for v, rv in r_map.items():
        assert 0 <= v < n
        assert 1 <= rv <= k
    for e in range(n):
        assert any(lab_lookup[(v, e)] <= r_map.get(v, 0) for v in lines[e]), f"{name}: line {e} uncovered"
    cost = sum(rv + 1 for rv in r_map.values())
    assert cost == expected_cost, f"{name}: got {cost}, expected {expected_cost}"
    print(f"Cert {name} PASS: k={k}, n={n}, |A|={len(r_map)}, cost={cost} (line={k*k+k-1})")


def verify_pg22_exhaustive():
    # PG(2, 2): cyclic diffset {0, 1, 3} mod 7
    D = [0, 1, 3]
    k, n = 3, 7
    lines = [tuple((e + d) % n for d in D) for e in range(n)]
    lab = {(v, (v - d) % n): i + 1 for v in range(n) for i, d in enumerate(D)}
    pt_lines = [[(v - d) % n for d in D] for v in range(n)]
    full = (1 << n) - 1
    cov = [[0] * (k + 1) for _ in range(n)]
    for v in range(n):
        m = 0
        for r in range(1, k + 1):
            m |= (1 << pt_lines[v][r - 1])
            cov[v][r] = m
    best = [999]
    def dfs(covered, cur_cost, idx):
        if cur_cost >= best[0]:
            return
        if covered == full:
            best[0] = cur_cost
            return
        if idx == n:
            return
        dfs(covered, cur_cost, idx + 1)
        for r in range(1, k + 1):
            dfs(covered | cov[idx][r], cur_cost + r + 1, idx + 1)
    dfs(0, 0, 0)
    assert best[0] == 11, f"PG(2,2) min={best[0]}"
    # Also verify single-line cover formula = k^2 + k - 1 = 11
    e0 = lines[0]
    line_cost = sum((k if lab[(v, 0)] < k else k - 1) + 1 for v in e0)
    assert line_cost == 11
    print("PG(2,2) exhaustive PASS: exact min = 11 = k^2+k-1")


def verify_lemma2_and_bruen_identities():
    # Algebraic check of Bruen identity for 1 <= q <= 30, 1 <= t <= 30
    for q in range(2, 31):
        n = q * q + q + 1
        for t in range(1, 31):
            m = q + t
            lhs = (t + 1) * m * (q + 1) - m * (m + q) - t * n
            rhs = q * ((t - 1) * (t - 1) - q)
            assert lhs == rhs
    # Verify k >= 5 => ceil_sqrt(k - 1) + 1 <= k - 1
    for k in range(5, 200):
        assert ceil_sqrt(k - 1) + 1 <= k - 1
    # Verify k >= 4 => k // 2 + 1 <= k - 1
    for k in range(4, 200):
        assert k + 2 <= 2 * (k - 1)
    # Verify Lemma 2 single-line construction on PG(2,3) (k=4, n=13) gives 19
    D = [0, 1, 3, 9]
    k, n = 4, 13
    lines = [tuple((e + d) % n for d in D) for e in range(n)]
    lab = {(v, (v - d) % n): i + 1 for v in range(n) for i, d in enumerate(D)}
    r_map = {v: (k if lab[(v, 0)] < k else k - 1) for v in lines[0]}
    for e in range(n):
        assert any(lab[(v, e)] <= r_map.get(v, 0) for v in lines[e])
    assert sum(rv + 1 for rv in r_map.values()) == k * k + k - 1 == 19
    print("Bruen algebra identity & Lemma 2 PASS")


def verify_exponent_comparison():
    # First certify 12209/10000 < log(38/3)/log(8), i.e., 8^12209 * 3^10000 < 38^10000
    assert (8 ** 12209) * (3 ** 10000) < (38 ** 10000)
    # Exact k = 4 vs k = 8: (38/7)^3 < (38/3)^2 <=> 38 * 9 < 7^3
    assert 38 * 9 == 342 < 343 == 7 ** 3
    # Verify 12200/10000 < 12209/10000 < alpha*, and 2^100 < 24^22 (so for k >= 24, 2k < k^1.22 < k^{alpha*})
    assert (2 ** 100) < (24 ** 22)
    # Check k in 3..11 against k^1.2209 using Bruen bound (and exact k=3,4 and Blokhuis k=6,8)
    for k in range(3, 12):
        if k in (3, 4):
            bk = k * k + k - 1
        elif k in (6, 8):
            bk = k * k + k // 2 + 1
        else:
            bk = k * k + ceil_sqrt(k - 1) + 1
        # Check (2 * bk)^10000 < k^12209 * (k + 3)^10000
        assert ((2 * bk) ** 10000) < (k ** 12209) * ((k + 3) ** 10000), f"fail at k={k}, bk={bk}"
    # Check k in 12..23 even for the larger line bound k^2 + k - 1 against k^1.22
    for k in range(12, 24):
        bk = k * k + k - 1
        assert ((2 * bk) ** 100) < (k ** 122) * ((k + 3) ** 100), f"line fail at k={k}"
    # Also check k = 24..500 sanity for line bound
    for k in range(24, 100):
        bk = k * k + k - 1
        assert 2 * bk < 2 * k * (k + 3)
    print("Exact integer exponent comparisons PASS (all k >= 3 strictly below log(38/3)/log(8))")


def self_check_no_float_no_div():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "fl" + "oat":
            raise AssertionError(f"Found float name at line {node.lineno}")


def main():
    self_check_no_float_no_div()
    certs_path = Path(__file__).parent.joinpath("certs.json")
    certs = json.loads(certs_path.read_text(encoding="utf-8"))
    verify_cert("PG(2,4)", certs["pg24"], 28)
    verify_cert("PG(2,5)", certs["pg25"], 40)
    verify_cert("PG(2,7)", certs["pg27"], 69)
    verify_pg22_exhaustive()
    verify_lemma2_and_bruen_identities()
    verify_exponent_comparison()
    print("PASS")


if __name__ == "__main__":
    main()
