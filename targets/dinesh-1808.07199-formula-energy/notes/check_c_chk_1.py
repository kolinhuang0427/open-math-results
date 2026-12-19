"""Independent exact-arithmetic verifier for targets/dinesh-1808.07199-formula-energy.

Written strictly from arXiv:1808.07199v2 (paper-final.tex) and PROOF.md
without reading verify.py or notes/.
Uses exact integer/Boolean arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/dinesh-1808.07199-formula-energy/notes/check_c_chk_1.py
"""

import ast
import pathlib
import random


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found ast.Div on lines {divs}"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


# Formula AST over {and_2, or_2, neg} + optional const 0/1:
# ("var", idx)
# ("const", 0 or 1)
# ("neg", child)
# ("and", left, right)
# ("or", left, right)

def eval_with_energy(f, bits):
    """Returns (output_bit, energy_count) for input bits (tuple of 0/1)."""
    tag = f[0]
    if tag == "var":
        return bits[f[1]], 0
    if tag == "const":
        return f[1], 0
    if tag == "neg":
        v, e = eval_with_energy(f[1], bits)
        out = 1 - v
        return out, e + out
    lv, le = eval_with_energy(f[1], bits)
    rv, re = eval_with_energy(f[2], bits)
    out = (lv & rv) if tag == "and" else (lv | rv)
    return out, le + re + out


def f_leaves(f):
    if f[0] in ("var", "const"):
        return 1
    if f[0] == "neg":
        return f_leaves(f[1])
    return f_leaves(f[1]) + f_leaves(f[2])


def f_gates(f):
    if f[0] in ("var", "const"):
        return 0
    if f[0] == "neg":
        return 1 + f_gates(f[1])
    return 1 + f_gates(f[1]) + f_gates(f[2])


def f_negs(f):
    if f[0] in ("var", "const"):
        return 0
    if f[0] == "neg":
        return 1 + f_negs(f[1])
    return f_negs(f[1]) + f_negs(f[2])


def f_depth(f):
    if f[0] in ("var", "const"):
        return 0
    if f[0] == "neg":
        return 1 + f_depth(f[1])
    return 1 + max(f_depth(f[1]), f_depth(f[2]))


def truth_table(f, n):
    tt = 0
    for mask in range(1 << n):
        bits = tuple((mask >> i) & 1 for i in range(n))
        out, _ = eval_with_energy(f, bits)
        if out:
            tt |= (1 << mask)
    return tt


def energy_max(f, n):
    best = 0
    for mask in range(1 << n):
        bits = tuple((mask >> i) & 1 for i in range(n))
        _, e = eval_with_energy(f, bits)
        if e > best:
            best = e
    return best


def is_reduced(f, n):
    """Checks: no const leaf, no double neg, no constant subformula."""
    full_tt = (1 << (1 << n)) - 1
    ok = [True]

    def rec(node):
        tag = node[0]
        if tag == "const":
            ok[0] = False
            return 0
        if tag == "var":
            return 1
        if tag == "neg":
            if node[1][0] == "neg":
                ok[0] = False
            rec(node[1])
        else:
            rec(node[1])
            rec(node[2])
        tt = truth_table(node, n)
        if tt == 0 or tt == full_tt:
            ok[0] = False
        return tt

    rec(f)
    return ok[0]


def normalize_lemma0(f, n):
    """Apply Lemma 0 reduction rules until reduced (or constant)."""
    full_tt = (1 << (1 << n)) - 1
    cur = f
    changed = True
    while changed:
        changed = False
        e0 = energy_max(cur, n)
        l0 = f_leaves(cur)
        g0 = f_gates(cur)

        def step(node):
            nonlocal changed
            if changed:
                return node
            tag = node[0]
            if tag in ("var", "const"):
                return node
            if tag == "neg":
                if node[1][0] == "neg":
                    changed = True
                    return node[1][1]
                ch = step(node[1])
                return ("neg", ch)
            # Binary gate: check if either child is constant
            ltt = truth_table(node[1], n)
            rtt = truth_table(node[2], n)
            if tag == "and":
                if ltt == full_tt:
                    changed = True
                    return node[2]
                if rtt == full_tt:
                    changed = True
                    return node[1]
            else:
                if ltt == 0:
                    changed = True
                    return node[2]
                if rtt == 0:
                    changed = True
                    return node[1]
            nl = step(node[1])
            if changed:
                return (tag, nl, node[2])
            nr = step(node[2])
            return (tag, nl, nr)

        tt_cur = truth_table(cur, n)
        if tt_cur == 0 or tt_cur == full_tt:
            return cur, True
        cur = step(cur)
        if changed:
            assert truth_table(cur, n) == tt_cur
            assert (energy_max(cur, n), f_leaves(cur), f_gates(cur)) < (e0, l0, g0)
    return cur, False


def check_lemmas_on(f, n, stats):
    assert is_reduced(f, n)
    t = f_negs(f)
    e = energy_max(f, n)
    # Lemma 1
    _, e0 = eval_with_energy(f, (0,) * n)
    assert t <= e0 <= e
    # Proposition 1
    L = f_leaves(f)
    if t == 0:
        assert L <= e + 1
    else:
        assert L <= (5 * e + 1) * t - 2 * e
    # Theorem 1 bound (when L >= 2, e >= 1)
    if L >= 2:
        assert e >= 1
        assert L <= 5 * e * e - e
    else:
        assert L <= 5 * e * e + 1

    # Lemma 2: if t >= 1, find LCA F1 of all neg gates and check context F2
    if t >= 1:
        def find_lca(node):
            cnt = f_negs(node)
            assert cnt == t
            if node[0] == "neg":
                return node, []
            lc = f_negs(node[1])
            rc = f_negs(node[2])
            if lc == t:
                sub, path = find_lca(node[1])
                return sub, path + [node[0]]
            if rc == t:
                sub, path = find_lca(node[2])
                return sub, path + [node[0]]
            return node, []

        F1, path_gates = find_lca(f)
        if path_gates:
            # path_gates is list of gate tags from F1's parent up to root
            L1 = f_leaves(F1)
            L2 = L - L1 + 1
            assert L2 - 1 <= 2 * e
            v1_ones, _ = eval_with_energy(F1, (1,) * n)
            if v1_ones == 1:
                stats["l2_case1"] += 1
            else:
                r = 0
                for g in path_gates:
                    if g == "and":
                        r += 1
                    else:
                        break
                if r == 0:
                    stats["l2_case2_r0"] += 1
                elif r < len(path_gates):
                    stats["l2_case2_r_mid"] += 1
                else:
                    stats["l2_case2_r_d"] += 1
                assert (L2 - 1) - r <= e
                assert r <= e


def random_formula(rng, n, max_depth, skew_prob):
    if max_depth == 0:
        return ("var", rng.randrange(n))
    roll = rng.randrange(10)
    if roll < 2:
        return ("var", rng.randrange(n))
    if roll < 4:
        ch = random_formula(rng, n, max_depth - 1, skew_prob)
        return ("neg", ch)
    tag = "and" if rng.randrange(2) == 0 else "or"
    if rng.randrange(100) < skew_prob:
        # Skew: one child is a single variable (or neg var), other is deep
        big = random_formula(rng, n, max_depth - 1, skew_prob)
        small = ("var", rng.randrange(n))
        return (tag, big, small) if rng.randrange(2) == 0 else (tag, small, big)
    return (tag, random_formula(rng, n, max_depth - 1, skew_prob), random_formula(rng, n, max_depth - 1, skew_prob))


def build_mux_chain(r):
    """Exact Theorem 2 formula F_r on r + k*m variables (k=2^r, m=k*r)."""
    k = 1 << r
    m = k * r
    # Variables: 0..r-1 are x_0..x_{r-1}; r + i*m + q is y_{i,q}
    branches = []
    for i in range(k):
        lits = []
        for j in range(r):
            bit = (i >> (r - 1 - j)) & 1
            v = ("var", j)
            lits.append(v if bit == 1 else ("neg", v))
        for q in range(m):
            lits.append(("var", r + i * m + q))
        cur = lits[0]
        for nxt in lits[1:]:
            cur = ("and", cur, nxt)
        branches.append(cur)

    # Balanced binary OR tree
    layer = branches
    while len(layer) > 1:
        nxt = []
        for idx in range(0, len(layer), 2):
            nxt.append(("or", layer[idx], layer[idx + 1]))
        layer = nxt
    return layer[0], r + k * m, k, m


def main():
    check_ast_clean()

    # 1. Exact check of ALL 16 2-variable Boolean functions (with and without const leaves)
    n = 2
    # Generate all formulas with L <= 3 over {and, or, neg} (no const)
    def gen_no_const(max_L):
        by_L = {1: [("var", 0), ("var", 1)]}
        by_L[1] = by_L[1] + [("neg", ("var", 0)), ("neg", ("var", 1))]
        for L in range(2, max_L + 1):
            cur = []
            for l1 in range(1, L):
                l2 = L - l1
                for a in by_L[l1]:
                    for b in by_L[l2]:
                        cur.append(("and", a, b))
                        cur.append(("or", a, b))
            # Allow single outer neg
            cur_neg = [("neg", f) for f in cur]
            by_L[L] = cur + cur_neg
        return [f for L in range(1, max_L + 1) for f in by_L[L]]

    best_by_tt = {}
    for f in gen_no_const(4):
        tt = truth_table(f, 2)
        sc = (energy_max(f, 2), f_leaves(f), f_gates(f))
        if tt not in best_by_tt or sc < best_by_tt[tt][0]:
            best_by_tt[tt] = (sc, f)
    assert len(best_by_tt) == 16
    for tt, (sc, f) in best_by_tt.items():
        e, L, _ = sc
        if tt in (0, 15):
            assert L == 2 and e >= 1 and L <= 5 * e * e - e
        else:
            assert is_reduced(f, 2)
            assert L <= (5 * e + 1) * max(1, f_negs(f))
            if L >= 2:
                assert L <= 5 * e * e - e
            else:
                assert L <= 5 * e * e + 1
    print("  All 16 2-variable Boolean functions (incl. constants w/o const leaves): PASS")

    # 2. Lemma 0 test with explicit constant leaves and double negations
    dirty_tests = [
        ("and", ("neg", ("neg", ("var", 0))), ("or", ("var", 1), ("const", 0))),
        ("or", ("and", ("var", 0), ("neg", ("var", 0))), ("var", 1)),
        ("and", ("or", ("var", 0), ("neg", ("var", 0))), ("neg", ("neg", ("var", 1)))),
        ("and", ("const", 1), ("or", ("const", 0), ("var", 0))),
    ]
    for df in dirty_tests:
        rf, is_c = normalize_lemma0(df, 2)
        assert not is_c and is_reduced(rf, 2)
    print("  Lemma 0 normalization (double negations + const subformulas/leaves): PASS")

    # 3. 2,500 random + deep-skew reduced formulas across n = 2..4, depth up to 14
    rng = random.Random(20261217)
    stats = {"l2_case1": 0, "l2_case2_r0": 0, "l2_case2_r_mid": 0, "l2_case2_r_d": 0}
    checked = 0
    for _ in range(8000):
        nv = rng.randint(2, 4)
        md = rng.randint(1, 12)
        skew = rng.choice((0, 50, 90))
        f = random_formula(rng, nv, md, skew)
        rf, is_c = normalize_lemma0(f, nv)
        if is_c:
            continue
        check_lemmas_on(rf, nv, stats)
        checked += 1
        if checked >= 2500:
            break
    print(f"  Random+deep-skew reduced formulas: {checked} PASS; Lemma 2 stats={stats}")
    assert all(v > 0 for v in stats.values())

    # 4. Theorem 2: MUX_{2^r} with left-skewed chains
    # Full formula-tree verification for r = 1, 2, 3 (checking max over all x with y=1,
    # essentiality of every variable, exact leaf count, exact EC(F_r))
    for r in (1, 2, 3):
        F, nvars, k, m = build_mux_chain(r)
        assert f_leaves(F) == k * k * r + k * r
        want_ec = (3 * k * r + k + 2 * r - 2) // 2
        assert (3 * k * r + k + 2 * r - 2) % 2 == 0
        # Check exact EC across all x with y = 1^{km}
        best_ec = 0
        best_x = None
        for xm in range(k):
            x_bits = tuple((xm >> (r - 1 - j)) & 1 for j in range(r))
            wt0 = sum(1 for b in x_bits if b == 0)
            bits = x_bits + (1,) * (k * m)
            out, ec = eval_with_energy(F, bits)
            assert out == 1
            formula_ec = wt0 * (k // 2) + (k // 2 - 1) + m + r
            assert ec == formula_ec
            if ec > best_ec:
                best_ec = ec
                best_x = x_bits
        assert best_ec == want_ec and best_x == (0,) * r
        # Spot-check y monotonicity: flipping any single y_{i,q} to 0 cannot increase energy
        base_bits = (0,) * r + (1,) * (k * m)
        for q_idx in range(r, nvars):
            b2 = list(base_bits)
            b2[q_idx] = 0
            out2, ec2 = eval_with_energy(F, tuple(b2))
            assert ec2 <= best_ec
            # Essentiality of y_{i,q}: set x = i, all other y = 1
            i_br = (q_idx - r) // m
            x_sel = tuple((i_br >> (r - 1 - j)) & 1 for j in range(r))
            by1 = list(x_sel) + [1] * (k * m)
            by0 = list(by1)
            by0[q_idx] = 0
            assert eval_with_energy(F, tuple(by1))[0] == 1
            assert eval_with_energy(F, tuple(by0))[0] == 0
        # Essentiality of every x_j
        for j in range(r):
            bx0 = [0] * r + [1] * m + [0] * ((k - 1) * m)
            bx1 = list(bx0)
            bx1[j] = 1
            assert eval_with_energy(F, tuple(bx0))[0] == 1
            assert eval_with_energy(F, tuple(bx1))[0] == 0
        # Verify exact inequalities
        L_lb = k * k * r + r
        assert want_ec <= 3 * k * r
        assert want_ec * want_ec < 9 * L_lb * L_lb.bit_length()
        if r >= 2:
            assert k * want_ec <= 2 * L_lb
        print(f"  Theorem 2 MUX_{{2^{r}}} (k={k}, m={m}, n={nvars}): L_lb={L_lb}, L(F)={f_leaves(F)}, EC={best_ec} PASS")

    # Arithmetic check for r = 4..10
    for r in range(4, 11):
        k = 1 << r
        m = k * r
        L_lb = k * k * r + r
        want_ec = (3 * k * r + k + 2 * r - 2) // 2
        assert (3 * k * r + k + 2 * r - 2) % 2 == 0
        assert want_ec <= 3 * k * r
        assert want_ec * want_ec < 9 * L_lb * r
        assert k * want_ec <= 2 * L_lb
    print("  Theorem 2 exact inequalities r=4..10: PASS")
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
