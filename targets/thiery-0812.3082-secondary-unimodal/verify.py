"""Pure-stdlib exact verifier for the disproof of Thiery Conjecture 9.3
(arXiv:0812.3082v1 / ACM SIGSAM Bulletin 34(3):9-20, 2000).

Verifies four explicit counterexamples (V4 <= S4, C6 <= S6, C3xC3 <= S6,
and G4 = S4 acting on the 6 edges of K4) using BOTH:
  (1) Exact integer power-series expansion of Molien's formula multiplied by
      prod_{k=1}^m (1 - z^k), and
  (2) Independent direct G-orbit counting of degree-d monomials in K[x_1..x_m]^G
      for every 0 <= d <= e_t, then multiplying the Hilbert series by prod(1-z^k).

Zero floats, zero complex, zero ast.Div, zero ast.Pow, zero pow.
"""

import ast
import sys
from collections import Counter


def cycle_type(perm):
    m = len(perm)
    seen = [False] * m
    ct = []
    for i in range(m):
        if seen[i]:
            continue
        length = 0
        j = i
        while not seen[j]:
            seen[j] = True
            j = perm[j]
            length += 1
        ct.append(length)
    return tuple(sorted(ct))


def gen_group(gens, m):
    ident = tuple(range(m))
    seen = {ident}
    queue = [ident]
    while queue:
        g = queue.pop()
        for h in gens:
            gh = tuple(h[g[i]] for i in range(m))
            if gh not in seen:
                seen.add(gh)
                queue.append(gh)
    return sorted(seen)


def molien_secondary(m, group, max_deg):
    # Compute S_G(z) = (1/|G|) * sum_{g in G} prod_{k=1}^m (1-z^k) / prod_{c in cyc(g)} (1-z^c)
    # truncated through degree max_deg, using exact integers only.
    cts = Counter(cycle_type(g) for g in group)
    order = len(group)
    acc = [0] * (max_deg + 1)
    for ct, mult in cts.items():
        poly = [0] * (max_deg + 1)
        poly[0] = 1
        for k in range(1, m + 1):
            for i in range(max_deg, k - 1, -1):
                poly[i] -= poly[i - k]
        for c in ct:
            for i in range(c, max_deg + 1):
                poly[i] += poly[i - c]
        for i in range(max_deg + 1):
            acc[i] += mult * poly[i]
    out = []
    for i, val in enumerate(acc):
        q, r = divmod(val, order)
        assert r == 0, f"Molien coeff at deg {i} not divisible by |G|={order}: {val}"
        out.append(q)
    while out and out[-1] == 0:
        out.pop()
    return out, dict(sorted(cts.items()))


def orbit_hilbert_dim(m, group, deg):
    # Exact dimension of I(G)_deg = number of G-orbits on exponent vectors
    # (a_1, ..., a_m) in Z_{>=0}^m with sum a_i == deg (valid in char 0).
    # Wait: use Burnside's lemma on exponent vectors? No, literally enumerate
    # orbits to stay 100% independent of Molien / cycle-index counting!
    seen = set()
    orbits = 0

    def dfs(pos, rem, cur):
        nonlocal orbits
        if pos == m - 1:
            vec = tuple(cur + [rem])
            if vec in seen:
                return
            orbits += 1
            for g in group:
                # (g . x^vec) has exponent vec[g^{-1}(i)] at i, i.e. at position g[i] put vec[i].
                img = [0] * m
                for i in range(m):
                    img[g[i]] = vec[i]
                seen.add(tuple(img))
            return
        for a in range(rem + 1):
            cur.append(a)
            dfs(pos + 1, rem - a, cur)
            cur.pop()

    dfs(0, deg, [])
    return orbits


def direct_secondary(m, group, max_deg):
    hilb = [orbit_hilbert_dim(m, group, d) for d in range(max_deg + 1)]
    poly = list(hilb)
    for k in range(1, m + 1):
        for i in range(max_deg, k - 1, -1):
            poly[i] -= poly[i - k]
    while poly and poly[-1] == 0:
        poly.pop()
    return poly, hilb


def pair_action(n, p):
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    idx = {e: k for k, e in enumerate(pairs)}
    res = []
    for i, j in pairs:
        a, b = p[i], p[j]
        res.append(idx[(a, b) if a < b else (b, a)])
    return tuple(res)


def check_counterexample(name, m, gens, expected_order, expected_cts, expected_seq, witness):
    group = gen_group(gens, m)
    assert len(group) == expected_order, f"{name}: |G|={len(group)} != {expected_order}"
    max_deg = (m * (m - 1)) // 2
    s_molien, cts = molien_secondary(m, group, max_deg)
    assert cts == expected_cts, f"{name}: cycle types {cts} != {expected_cts}"
    assert s_molien == expected_seq, f"{name}: Molien {s_molien} != {expected_seq}"

    # Verify sum(s_d) == m! / |G|
    m_fact = 1
    for k in range(2, m + 1):
        m_fact *= k
    q, r = divmod(m_fact, expected_order)
    assert r == 0 and sum(s_molien) == q

    # Independent verification via direct monomial orbit enumeration
    s_direct, hilb = direct_secondary(m, group, max_deg)
    assert s_direct == expected_seq, f"{name}: direct {s_direct} != {expected_seq}"

    # Verify exact non-unimodality witness strictly inside [1, e_t - 1]
    e_t = len(s_molien) - 1
    a, b, c = witness
    assert 1 <= a < b < c <= e_t - 1, f"{name}: witness {witness} outside [1, {e_t - 1}]"
    assert s_molien[a] > s_molien[b] and s_molien[b] < s_molien[c], (
        f"{name}: witness failed: s[{a}]={s_molien[a]}, s[{b}]={s_molien[b]}, s[{c}]={s_molien[c]}"
    )
    print(
        f"PASS {name}: m={m}, |G|={len(group)}, t={sum(s_molien)}, e_t={e_t}, "
        f"dip s[{a}]={s_molien[a]} > s[{b}]={s_molien[b]} < s[{c}]={s_molien[c]}"
    )
    return hilb


def suite1_v4():
    check_counterexample(
        name="V4<=S4",
        m=4,
        gens=[(1, 0, 3, 2), (2, 3, 0, 1)],
        expected_order=4,
        expected_cts={(1, 1, 1, 1): 1, (2, 2): 3},
        expected_seq=[1, 0, 2, 0, 2, 0, 1],
        witness=(2, 3, 4),
    )


def suite2_c6():
    seq = [1, 0, 2, 5, 8, 11, 17, 16, 17, 15, 12, 7, 6, 2, 1]
    assert all(x > 0 for x in seq[2:])
    check_counterexample(
        name="C6<=S6",
        m=6,
        gens=[(1, 2, 3, 4, 5, 0)],
        expected_order=6,
        expected_cts={(1, 1, 1, 1, 1, 1): 1, (2, 2, 2): 1, (3, 3): 2, (6,): 2},
        expected_seq=seq,
        witness=(6, 7, 8),
    )


def suite3_c3xc3():
    seq = [1, 1, 2, 5, 5, 7, 10, 9, 9, 10, 7, 5, 5, 2, 1, 1]
    assert all(x > 0 for x in seq)
    assert seq == list(reversed(seq))
    check_counterexample(
        name="C3xC3<=S6",
        m=6,
        gens=[(1, 2, 0, 3, 4, 5), (0, 1, 2, 4, 5, 3)],
        expected_order=9,
        expected_cts={(1, 1, 1, 1, 1, 1): 1, (1, 1, 1, 3): 4, (3, 3): 4},
        expected_seq=seq,
        witness=(6, 7, 9),
    )


def suite4_g4_k4_edges():
    seq = [1, 0, 1, 2, 2, 2, 4, 3, 3, 4, 2, 2, 2, 1, 0, 1]
    assert seq == list(reversed(seq))
    check_counterexample(
        name="G4(S4 on E(K4))<=S6",
        m=6,
        gens=[pair_action(4, (1, 0, 2, 3)), pair_action(4, (1, 2, 3, 0))],
        expected_order=24,
        expected_cts={(1, 1, 1, 1, 1, 1): 1, (1, 1, 2, 2): 9, (2, 4): 6, (3, 3): 8},
        expected_seq=seq,
        witness=(6, 7, 9),
    )


def suite5_ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(f"constant:{type(node.value).__name__}@{node.lineno}")
        if isinstance(node, (ast.Div, ast.Pow)):
            bad.append(f"op:{type(node).__name__}@{node.lineno}")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("pow", "float", "complex"):
                bad.append(f"call:{node.func.id}@{node.lineno}")
    assert not bad, f"AST audit failed: {bad}"
    print("Suite 5 PASS: AST clean (zero float/complex/Div/Pow/pow).")


def main():
    suite1_v4()
    suite2_c6()
    suite3_c3xc3()
    suite4_g4_k4_edges()
    suite5_ast_self_audit()
    print("ALL 5 SUITES PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
