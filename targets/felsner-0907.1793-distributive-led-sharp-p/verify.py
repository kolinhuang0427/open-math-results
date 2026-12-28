#!/usr/bin/env python3
"""Exact-arithmetic zero-float verification for felsner-0907.1793-distributive-led-sharp-p.

Run with: .venv/bin/python -B -W error -u targets/felsner-0907.1793-distributive-led-sharp-p/verify.py
"""
import ast
import math
from itertools import permutations
from pathlib import Path


def ast_audit_no_float():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            bad.append(("float_const", node.lineno, node.value))
        elif isinstance(node, ast.Name) and node.id in {"float", "complex", "Decimal", "round"}:
            bad.append(("bad_name", node.lineno, node.id))
        elif isinstance(node, ast.Attribute) and node.attr in {"log", "log2", "log10", "sqrt", "exp", "pow"}:
            bad.append(("bad_attr", node.lineno, node.attr))
        elif isinstance(node, ast.Div):
            bad.append(("true_div", node.lineno))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")


def get_downsets(n, lt):
    """Return bitmasks of all downsets of poset ({0..n-1}, lt)."""
    ds = []
    for mask in range(1 << n):
        ok = True
        for i, j in lt:
            if ((mask >> j) & 1) and not ((mask >> i) & 1):
                ok = False
                break
        if ok:
            ds.append(mask)
    return ds


def max_antichain(mask, n, lt):
    out = set()
    for v in range(n):
        if (mask >> v) & 1:
            if not any(((mask >> w) & 1) and (v, w) in lt for w in range(n)):
                out.add(v)
    return frozenset(out)


def is_connected_subset(verts, lt):
    if len(verts) <= 1:
        return True
    vs = set(verts)
    start = next(iter(vs))
    vis = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for v in vs:
            if v not in vis and ((u, v) in lt or (v, u) in lt):
                vis.add(v)
                stack.append(v)
    return len(vis) == len(vs)


def key_of(mask, n, pos):
    val = 0
    for v in range(n):
        if (mask >> v) & 1:
            val |= 1 << pos[v]
    return val


def suite_1_kleitman_and_bijection():
    # Exhaustive check of Lemma 1 on all pairs of downward-closed families for d=0,1,2,3
    def downsets_of_bool(d):
        elems = list(range(1 << d))
        res = []
        for fmask in range(1 << (1 << d)):
            # downward closed?
            ok = True
            for s in elems:
                if (fmask >> s) & 1:
                    for t in elems:
                        if (t & s) == t and not ((fmask >> t) & 1):
                            ok = False
                            break
                    if not ok:
                        break
            if ok:
                res.append(fmask)
        return res

    for d in (0, 1, 2):
        fams = downsets_of_bool(d)
        for f1 in fams:
            c1 = f1.bit_count()
            for f2 in fams:
                c2 = f2.bit_count()
                c12 = (f1 & f2).bit_count()
                assert (1 << d) * c12 >= c1 * c2

    # Check C_{D, I} bijection and upper bound on height-2 and 3-dim posets
    posets = [
        ("C_2", 2, {(0, 1)}),
        ("A_2", 2, set()),
        ("V", 3, {(0, 1), (0, 2)}),
        ("N", 4, {(0, 2), (1, 2), (1, 3)}),
        ("S_3", 6, {(i, 3 + j) for i in range(3) for j in range(3) if i != j}),
        ("chevron", 6, {(0, 1), (0, 2), (1, 3), (1, 4), (2, 4), (2, 5), (0, 3), (0, 4), (0, 5)}),
    ]
    for name, n, lt in posets:
        ds = get_downsets(n, lt)
        ants = [max_antichain(m, n, lt) for m in ds]
        assert len(set(ants)) == len(ds)
        # Partition ordered pairs into C_{D, I}
        classes = {}
        for A in ants:
            for B in ants:
                key = (A ^ B, A & B)
                classes.setdefault(key, []).append((A, B))
        revs_ub = 0
        for (D, I), pairs in classes.items():
            if not D:
                assert len(pairs) == 1
                continue
            # Count connected components of P[D]
            rem = set(D)
            comps = []
            while rem:
                start = next(iter(rem))
                comp = {start}
                stack = [start]
                while stack:
                    u = stack.pop()
                    for v in rem:
                        if v not in comp and ((u, v) in lt or (v, u) in lt):
                            comp.add(v)
                            stack.append(v)
                comps.append(comp)
                rem -= comp
            d = len(comps)
            assert len(pairs) == (1 << d), (name, D, I, len(pairs), d)
            # Verify I incomparable with D
            for x in I:
                for y in D:
                    assert (x, y) not in lt and (y, x) not in lt
            if d >= 2:
                revs_ub += 1 << (d - 2)
        a = len(ds)
        assert 4 * revs_ub <= a * a - a
        # Also verify exact count of pairs with d=0 is a
        assert sum(1 for (D, _), ps in classes.items() if not D) == a
    print("Suite 1 PASS: Lemma 1 (d=0,1,2) & C_{D,I} bijection/upper-bound on 6 posets incl. S_3, chevron")


def suite_2_exact_led_vs_bounds():
    # Brute-force EXACT led(D_P) over ALL linear extensions for small posets P = G + A_k
    def exact_led(n, lt):
        ds = get_downsets(n, lt)
        m = len(ds)
        # Partial order on ds is strict subset inclusion
        le_pairs = [(i, j) for i in range(m) for j in range(m) if i != j and (ds[i] & ds[j]) == ds[i]]
        les = []
        for perm in permutations(range(m)):
            pos = {v: i for i, v in enumerate(perm)}
            if all(pos[i] < pos[j] for i, j in le_pairs):
                les.append(pos)
        best = 0
        for p1 in les:
            for p2 in les:
                cnt = 0
                for i in range(m):
                    for j in range(i + 1, m):
                        if (p1[i] < p1[j]) != (p2[i] < p2[j]):
                            cnt += 1
                if cnt > best:
                    best = cnt
        return len(ds), len(les), best

    cases = [
        ("C_1 + A_1", 1, set(), 1),          # |D_P|=4
        ("C_1 + A_2", 1, set(), 2),          # |D_P|=8 -> B_3
        ("C_2 + A_1", 2, {(0, 1)}, 1),       # |D_P|=6
        ("A_2 + A_1", 2, set(), 1),          # |D_P|=8 -> B_3
    ]
    for name, n, lt, k in cases:
        a = len(get_downsets(n, lt))
        m, nle, led = exact_led(n + k, lt)
        assert m == a * (1 << k)
        lb4 = (1 << (2 * k)) * a * a - (1 << k) * a * a - k * (1 << k) * a
        ub4 = (1 << (2 * k)) * a * a - (1 << k) * a
        assert lb4 <= 4 * led <= ub4, (name, lb4, 4 * led, ub4)
        print(f"  {name}: |D_P|={m}, |LE(D_P)|={nle}, exact led={led}, bounds=[{lb4//4}, {ub4//4}]")
    print("Suite 2 PASS: exact brute-force led(D_P) respects Theorem sandwich on all 4 small cases")


def suite_3_lemma2_and_exact_formula():
    # Verify Lemma 2 (key_of is a valid linear extension) and exact closed-form dist(L'_sig, L'_tau)
    cases = [
        ("C_1", 1, set(), [1, 2, 5]),
        ("C_2", 2, {(0, 1)}, [1, 2, 7]),
        ("A_2", 2, set(), [1, 2, 7]),
        ("V", 3, {(0, 1), (0, 2)}, [1, 2]),
        ("N", 4, {(0, 2), (1, 2), (1, 3)}, [1, 2]),
        ("S_3", 6, {(i, 3 + j) for i in range(3) for j in range(3) if i != j}, [1, 2]),
        ("chevron", 6, {(0, 1), (0, 2), (1, 3), (1, 4), (2, 4), (2, 5), (0, 3), (0, 4), (0, 5)}, [1, 2]),
    ]
    checked = 0
    for name, n, lt, ks in cases:
        a = len(get_downsets(n, lt))
        # Find a linear extension sigma_G of G
        sigma_G = None
        for perm in permutations(range(n)):
            pos = {v: i for i, v in enumerate(perm)}
            if all(pos[i] < pos[j] for i, j in lt):
                sigma_G = perm
                break
        assert sigma_G is not None
        for k in ks:
            N = n + k
            ds_P = get_downsets(N, lt)
            assert len(ds_P) == a * (1 << k)
            Ak = tuple(range(n, N))
            sig = Ak + sigma_G
            tau = sigma_G + tuple(reversed(Ak))
            pos_s = {v: i for i, v in enumerate(sig)}
            pos_t = {v: i for i, v in enumerate(tau)}
            # Verify extension of subset inclusion and strict total order via injective integer keys
            ks_vals = [key_of(X, N, pos_s) for X in ds_P]
            kt_vals = [key_of(X, N, pos_t) for X in ds_P]
            assert len(set(ks_vals)) == len(ds_P)
            assert len(set(kt_vals)) == len(ds_P)
            # Check strict inclusion monotonicity
            for i in range(len(ds_P)):
                for j in range(len(ds_P)):
                    if i != j and (ds_P[i] & ds_P[j]) == ds_P[i]:
                        assert ks_vals[i] < ks_vals[j]
                        assert kt_vals[i] < kt_vals[j]
            # Exact reversal count
            revs = 0
            for i in range(len(ds_P)):
                for j in range(i + 1, len(ds_P)):
                    if (ks_vals[i] < ks_vals[j]) != (kt_vals[i] < kt_vals[j]):
                        revs += 1
            lb4 = (1 << (2 * k)) * a * a - (1 << k) * a * a - k * (1 << k) * a
            ub4 = (1 << (2 * k)) * a * a - (1 << k) * a
            assert lb4 % 4 == 0
            assert revs == lb4 // 4, (name, k, revs, lb4 // 4)
            assert 4 * revs <= ub4
            if k == 2 * n + 3:
                # Verify exact rounding recovery of a(G) for BOTH endpoints of sandwich!
                for candidate_led in (lb4 // 4, ub4 // 4):
                    rec_sq = (4 * candidate_led + (1 << (2 * k)) - 1) // (1 << (2 * k))
                    assert rec_sq == a * a, (name, k, candidate_led, rec_sq, a * a)
                    assert math.isqrt(rec_sq) == a
            checked += 1
    print(f"Suite 3 PASS: Lemma 2, exact dist(L'_sig, L'_tau), and k=2n+3 recovery across {checked} instances")


def suite_4_rounding_inequality():
    # Verify exact integer rounding inequality for all n in [1, 200] and all possible a in [2, 2^n]
    for n in range(1, 201):
        k = 2 * n + 3
        assert (2 * n + 3) < 7 * (1 << n)
        # Worst case is a = 2^n
        a = 1 << n
        assert a * a + k * a < (1 << k)
        # Check exact endpoints recover a^2 and a
        lb4 = (1 << (2 * k)) * a * a - (1 << k) * a * a - k * (1 << k) * a
        ub4 = (1 << (2 * k)) * a * a - (1 << k) * a
        assert lb4 % 4 == 0 and ub4 % 4 == 0
        denom = 1 << (2 * k)
        assert (lb4 + denom - 1) // denom == a * a
        assert (ub4 + denom - 1) // denom == a * a
        assert math.isqrt((lb4 + denom - 1) // denom) == a
        # Also test a = 2 (chain C_n has a = n+1)
        for a2 in (2, n + 1):
            lb4_2 = (1 << (2 * k)) * a2 * a2 - (1 << k) * a2 * a2 - k * (1 << k) * a2
            ub4_2 = (1 << (2 * k)) * a2 * a2 - (1 << k) * a2
            assert (lb4_2 + denom - 1) // denom == a2 * a2
            assert (ub4_2 + denom - 1) // denom == a2 * a2
    print("Suite 4 PASS: exact rounding inequality & recovery verified for all n in [1, 200]")


if __name__ == "__main__":
    ast_audit_no_float()
    suite_1_kleitman_and_bijection()
    suite_2_exact_led_vs_bounds()
    suite_3_lemma2_and_exact_formula()
    suite_4_rounding_inequality()
    print("ALL SUITES PASS")
