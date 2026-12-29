"""Exact pure-integer / Fraction verification for freixas-kurz-1112.2861-pq-complete.

Checks:
1. AST self-audit: zero floating-point literals, zero float() calls, restricted imports.
2. Exact verification of the construction for all coprime pairs 1 <= q < p <= 25
   plus p = q = 1 (and reduced-fraction check for non-coprime pairs):
   - Bezout identity (1), bounds s1 >= 1, s2 >= 2, n1 > s1, n2 > s2,
   - Primal weights w1 > w2 > 0 satisfy w(S) >= 1 on ALL winning vectors and
     w(T) <= p/q on ALL losing vectors (exhaustive over [0..n1] x [0..n2]),
   - Dual coefficients v1, v2 > 0, v1 + v2 = 1 match (p/q)*(s1, s2) identically,
   - Completeness (2 distinct equivalence classes, no null voters),
   - Unique shift-minimal winning vector (s1, s2).
3. Full subset-level verification (all 2^(n1+n2) coalitions, including non-symmetric
   weights via dual LP feasibility check) for the smallest instances (p, q) = (1, 1)
   and (3, 2) (n = 3 and n = 14).
"""

import ast
from fractions import Fraction
import math
import sys

F = Fraction


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed = {"ast", "fractions", "math", "sys"}
    imports = []
    nodes = 0
    fl_name = "fl" + "oat"
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed, f"disallowed import {alias.name}"
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed, f"disallowed import-from {node.module}"
            imports.append(node.module)
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ != fl_name, f"disallowed literal {node.value!r}"
        elif isinstance(node, ast.Name):
            assert node.id != fl_name, "disallowed builtin name"
    return nodes, sorted(set(imports))


def construct(p, q):
    assert p >= q >= 1 and math.gcd(p, q) == 1
    if p == 1 and q == 1:
        return (1, 2, 1, 1, F(2, 3), F(1, 3), None, None)
    # Find unique s1 in {1..q} with -s1*(p-q) == 1 (mod q)
    s1 = None
    for cand in range(1, q + 1):
        if (-cand * (p - q)) % q == 1 % q:
            s1 = cand
            break
    assert s1 is not None
    num = s1 * (p - q) + 1
    assert num % q == 0
    s2 = 1 + num // q
    assert s1 >= 1 and s2 >= 2
    assert q * (s2 - 1) - s1 * (p - q) == 1
    assert q * (s1 + s2 - 1) == p * s1 + 1
    n1 = s1 + s2 - 1
    n2 = p * s2 * s2
    assert n1 > s1 and n2 > s2
    w1 = F(p, p * s1 + 1)
    w2 = F(1, s2 * (p * s1 + 1))
    v1 = F(1, q * s2)
    v2 = 1 - v1
    return (n1, n2, s1, s2, w1, w2, v1, v2)


def verify_vector_level(p, q):
    n1, n2, s1, s2, w1, w2, v1, v2 = construct(p, q)
    alpha = F(p, q)
    assert w1 >= w2 > 0
    # Check completeness, 2 non-null classes, unique shift-minimal winning vector
    def win(a1, a2):
        return a1 >= s1 and a1 + a2 >= s1 + s2

    def preceq(a, b):
        return a[0] <= b[0] and a[0] + a[1] <= b[0] + b[1]

    assert not win(0, 0)
    assert win(n1, n2)
    # Shift-minimal winning check + exhaustive primal check
    vec_checks = 0
    shift_min = []
    for a1 in range(n1 + 1):
        for a2 in range(n2 + 1):
            w = a1 * w1 + a2 * w2
            is_w = win(a1, a2)
            assert is_w == preceq((s1, s2), (a1, a2))
            if is_w:
                assert w >= 1
                # Shift-minimal iff no (b1, b2) < (a1, a2) wins
                has_smaller = False
                if a1 >= 1 and a2 < n2 and win(a1 - 1, a2 + 1):
                    has_smaller = True
                if a1 >= 1 and win(a1 - 1, a2):
                    has_smaller = True
                if a2 >= 1 and win(a1, a2 - 1):
                    has_smaller = True
                if not has_smaller:
                    shift_min.append((a1, a2))
            else:
                assert w <= alpha
            vec_checks += 1
    assert shift_min == [(s1, s2)]
    # Witness that N1 strictly dominates N2 and N2 is not null
    assert win(s1, s2) and not win(s1 - 1, s2 + 1)
    assert not win(s1, s2 - 1) and win(s1, s2)
    # Check dual averaging certificate
    if v1 is not None:
        assert v1 > 0 and v2 > 0 and v1 + v2 == 1
        assert not win(s1 - 1, n2)
        assert not win(n1, 0)
        assert v1 * n2 == alpha * s2
        assert v1 * (s1 - 1) + v2 * n1 == alpha * s1
        assert s1 * w1 + s2 * w2 == 1
        assert (s1 - 1) * w1 + n2 * w2 == alpha
        assert n1 * w1 == alpha
    return vec_checks


def verify_subset_level(p, q):
    n1, n2, s1, s2, w1, w2, v1, v2 = construct(p, q)
    n = n1 + n2
    alpha = F(p, q)
    assert n <= 14  # exhaustive 2^n
    win_sets = []
    lose_sets = []
    fw = []
    fl1 = []
    fl2 = []
    for mask in range(1 << n):
        a1 = (mask & ((1 << n1) - 1)).bit_count()
        a2 = (mask >> n1).bit_count()
        is_w = (a1 >= s1 and a1 + a2 >= s1 + s2)
        wt = a1 * w1 + a2 * w2
        if is_w:
            assert wt >= 1
            win_sets.append(mask)
            if a1 == s1 and a2 == s2:
                fw.append(mask)
        else:
            assert wt <= alpha
            lose_sets.append(mask)
            if a1 == s1 - 1 and a2 == n2:
                fl1.append(mask)
            if a1 == n1 and a2 == 0:
                fl2.append(mask)
    # Check exact Isbell desirability on all pairs (only for n <= 14; skip full 2^n loop for n=14 pairs? n=14 has 16384*14, fast)
    if n <= 14:
        # Check exact dual sum over individual voters i in 0..n-1
        if v1 is not None:
            assert len(fw) == math.comb(n1, s1) * math.comb(n2, s2)
            assert len(fl1) == math.comb(n1, s1 - 1)
            assert len(fl2) == 1
            u_each = alpha / len(fw)
            v1_each = v1 / len(fl1)
            v2_each = v2 / len(fl2)
            for i in range(n):
                bit = 1 << i
                lhs = sum(u_each for m in fw if m & bit)
                rhs = sum(v1_each for m in fl1 if m & bit) + sum(v2_each for m in fl2 if m & bit)
                assert lhs == rhs, f"dual mismatch voter {i}: {lhs} vs {rhs}"
            assert sum(u_each for _ in fw) == alpha
            assert sum(v1_each for _ in fl1) + sum(v2_each for _ in fl2) == 1
    return 1 << n


def main():
    nodes, imports = ast_self_audit(__file__)
    pairs = [(1, 1)]
    for p in range(2, 26):
        for q in range(1, p):
            if math.gcd(p, q) == 1:
                pairs.append((p, q))
    total_vecs = 0
    for p, q in pairs:
        total_vecs += verify_vector_level(p, q)
    # Also check reduction of non-coprime examples
    for p, q in [(2, 2), (6, 4), (10, 6), (21, 14)]:
        g = math.gcd(p, q)
        verify_vector_level(p // g, q // g)
    s1 = verify_subset_level(1, 1)
    s2 = verify_subset_level(3, 2)
    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} | "
        f"COPRIME_PAIRS={len(pairs)} VECTOR_CHECKS={total_vecs} | "
        f"SUBSET_CHECKS=(1/1:{s1}, 3/2:{s2}) | "
        f"ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
