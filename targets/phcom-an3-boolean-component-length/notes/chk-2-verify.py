"""Independent exact-arithmetic verifier for targets/phcom-an3-boolean-component-length.

Written strictly from TARGET.md, PROOF.md, and /tmp/phcom.pdf ([*AN3] p. 18, [L1] p. 2-3)
without reading the author's verify.py. Uses exact integer arithmetic only (no float, no ast.Div).
"""

import ast
import itertools
import random


def check_no_float_or_div(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    banned = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned:
            raise AssertionError(f"Forbidden {banned} constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == banned:
            raise AssertionError(f"Forbidden {banned} reference at line {node.lineno}")


def eval_dnf(terms, x_bits, y_bits):
    """terms: list of terms, each term is list of ('x' or 'y', idx, negated_bool).
    Empty terms list = False; empty term = True.
    """
    for term in terms:
        ok = True
        for kind, idx, neg in term:
            bit = x_bits[idx] if kind == "x" else y_bits[idx]
            lit = (1 - bit) if neg else bit
            if lit == 0:
                ok = False
                break
        if ok:
            return 1
    return 0


def eval_phi(terms, m, t, ell, val_int, lsb_first=False):
    """Evaluate phi(x, g, z, y) directly from integer val_int."""
    N = m + 1 + t + ell
    bits = []
    if lsb_first:
        for j in range(N):
            bits.append((val_int >> j) & 1)
    else:
        for j in range(N):
            bits.append((val_int >> (N - 1 - j)) & 1)
    x_bits = bits[:m]
    g = bits[m]
    z_bits = bits[m + 1:m + 1 + t]
    y_bits = bits[m + 1 + t:]
    if g == 1:
        return eval_dnf(terms, x_bits, y_bits)
    # g == 0: second disjunct holds iff all bits are 0
    return 1 if all(b == 0 for b in bits) else 0


def exact_components_and_opt(terms, m, t, ell, lsb_first=False):
    N = m + 1 + t + ell
    size = 1 << N
    vals = [eval_phi(terms, m, t, ell, u, lsb_first=lsb_first) for u in range(size)]
    comps = []
    cur = 0
    for u, v in enumerate(vals):
        if v == 1:
            cur += 1
        else:
            if cur > 0:
                comps.append((u - cur, u - 1, cur))
                cur = 0
    if cur > 0:
        comps.append((size - cur, size - 1, cur))
    opt = max((c[2] for c in comps), default=0)
    return vals, comps, opt


def verify_phi_instance(name, m, ell, terms, t, check_lsb=False):
    assert m >= 1 and ell >= 1 and t >= 1
    # Ground truth exists-x forall-y psi(x, y)
    yes_xs = []
    for x_bits in itertools.product((0, 1), repeat=m):
        if all(eval_dnf(terms, x_bits, y_bits) == 1 for y_bits in itertools.product((0, 1), repeat=ell)):
            yes_xs.append(x_bits)
    is_yes = len(yes_xs) >= 1

    vals, comps, opt = exact_components_and_opt(terms, m, t, ell, lsb_first=False)
    # Check isolated {0} component (requires t + ell >= 1, always true!)
    assert vals[0] == 1 and vals[1] == 0
    assert comps[0] == (0, 0, 1)

    # Check a_x - 1 absent for all x
    for x_int in range(1 << m):
        a_x = x_int * (1 << (t + ell + 1)) + (1 << (t + ell))
        assert vals[a_x - 1] == 0
        b_x = (x_int + 1) * (1 << (t + ell + 1)) - 1
        if b_x + 1 < (1 << (m + 1 + t + ell)):
            assert vals[b_x + 1] == 0

    if is_yes:
        assert opt == (1 << (t + ell)), f"{name}: YES opt={opt} != {1 << (t + ell)}"
    else:
        assert 1 <= opt <= (1 << ell) - 1, f"{name}: NO opt={opt} not in [1, {(1 << ell) - 1}]"

    # Verify semantic essentiality of ALL N variables
    N = m + 1 + t + ell
    for bit_pos in range(N):
        # bit_pos 0 is MSB (x_0), bit_pos m is g, etc.
        shift = N - 1 - bit_pos
        if bit_pos != m:
            # Flip from 0 in all-zeros vector
            assert vals[0] == 1 and vals[1 << shift] == 0, f"{name}: var {bit_pos} not essential"
        else:
            # g: test at 0 (if psi(0,0)==0) and at z=1^t (distinct from 0 since t>=1)
            v0 = vals[0]
            vg0 = vals[1 << shift]
            alt_base = ((1 << t) - 1) << ell
            va0 = vals[alt_base]
            vag = vals[alt_base | (1 << shift)]
            assert (v0 != vg0) or (va0 != vag), f"{name}: guard g not essential!"

    if check_lsb:
        # In LSB-first convention, reversing the variable order (x, g, z, y) -> (rev_y, rev_z, g, rev_x)
        # makes bit N-1-j sit at bit position j, reproducing the exact same integer set L(phi).
        # Verify by evaluating eval_phi with reversed bit indexing on the reversed bitstring.
        for u in range(1 << N):
            rev_u = 0
            for j in range(N):
                if (u >> j) & 1:
                    rev_u |= 1 << (N - 1 - j)
            assert eval_phi(terms, m, t, ell, rev_u, lsb_first=True) == vals[u]
    return opt, is_yes


def ceil_div(a, b):
    return (a + b - 1) // b


def test_instances():
    # Adversarial cases (small t=2..3 for fast full 2^N enumeration)
    adv = [
        ("all_true_empty_term", 2, 2, [[]], 2),
        ("all_false_empty_dnf", 2, 2, [], 2),
        ("miss_y0", 1, 2, [[("y", 0, False)], [("y", 1, False)]], 2),
        ("miss_ymax", 1, 2, [[("y", 0, True)], [("y", 1, True)]], 2),
        ("miss_ymid", 1, 2, [[("y", 0, False), ("y", 1, False)], [("y", 0, True), ("y", 1, True)]], 2),
        # Distinct y_x per x (NO case: x=0 fails on y=0, x=1 fails on y=1)
        ("distinct_yx", 1, 1, [[("x", 0, False), ("y", 0, True)], [("x", 0, True), ("y", 0, False)]], 3),
        # Unique good x (YES: only x=(1,0) works for all y)
        ("unique_good_x", 2, 1, [[("x", 0, False), ("x", 1, True)], [("y", 0, False)]], 2),
        # psi(0,0) = 1 while NO overall (x=0 fails on y=1; x=1 fails on y=0)
        ("psi00_eq_1_NO", 1, 1, [[("x", 0, True), ("y", 0, True)], [("x", 0, False), ("y", 0, False)]], 3),
        # Unused x and y in psi (still essential in phi!)
        ("unused_xy", 2, 2, [[("x", 0, False)]], 2),
        # Un-overridden exact t = K * S_0 instances (K=2, m=1, l=1)
        # 1) |psi|=0 (empty DNF), S_0 = 0 + 1 + 1 + 2 = 4, t = 8, N = 11 (2048 states)
        ("exact_unoverridden_empty", 1, 1, [], 8),
        # 2) |psi|=1 (psi = x_0), S_0 = 1 + 1 + 1 + 2 = 5, t = 10, N = 13 (8192 states)
        ("exact_unoverridden_x0", 1, 1, [[("x", 0, False)]], 10),
    ]
    for name, m, ell, terms, t in adv:
        verify_phi_instance(name, m, ell, terms, t, check_lsb=True)
        # Verify exact |phi| formula when t = K * S_0
        if name.startswith("exact_unoverridden"):
            lit_psi = sum(len(tm) for tm in terms)
            S0 = lit_psi + m + ell + 2
            K = 2
            assert t == K * S0
            phi_lits = lit_psi + 1 + (m + 1 + t + ell)
            assert phi_lits == (K + 1) * S0

    # 30 random 3-DNF instances
    rng = random.Random(19860325)
    for idx in range(30):
        m = rng.randint(1, 3)
        ell = rng.randint(1, 2)
        t = rng.randint(2, 3)
        n_terms = rng.randint(1, 5)
        terms = []
        pool = [("x", i) for i in range(m)] + [("y", j) for j in range(ell)]
        for _ in range(n_terms):
            width = rng.randint(1, min(3, len(pool)))
            chosen = rng.sample(pool, width)
            terms.append([(k, i, bool(rng.randint(0, 1))) for k, i in chosen])
        verify_phi_instance(f"rand_{idx}", m, ell, terms, t)
    print(f"Exact Component Structure & Essentiality PASS: {len(adv)} adversarial (incl. 2 un-overridden t=K*S0) + 30 random 3-DNF")


def test_gap_inequalities_and_promise_check():
    # Exact integer checks for eps = a/b in (0, 1)
    for a, b in [(1, 2), (1, 3), (1, 5), (1, 10), (2, 3), (9, 10)]:
        assert 0 < a < b
        K = ceil_div(b, a)  # ceil(1/eps)
        assert K >= 2
        # Check K/(K+1) > 1 - a/b  <=>  K*b > (K+1)*(b-a)
        assert K * b > (K + 1) * (b - a)
        for S0 in (4, 5, 10, 50):
            t = K * S0
            phi_len = (K + 1) * S0
            for m in range(1, S0 - 2):
                ell = 1
                if m + ell + 2 <= S0:
                    N = m + 1 + t + ell
                    assert N < phi_len
                    # t > (1 - eps) * phi_len  <=>  t*b > (b - a) * phi_len
                    assert t * b > (b - a) * phi_len
                    assert t * b > (b - a) * N
                    # Ratio check: 2^{t+ell} > 2^t * (2^ell - 1)
                    assert (1 << (t + ell)) > (1 << t) * ((1 << ell) - 1)

    # Check the L100 fixed NO-instance nit:
    # (¬x1 ∧ ¬x2, 4) has OPT=1, k=4. For any alpha >= 4 (e.g. L_bit=16, eps=1/2 => alpha = 2^4 = 16),
    # OPT = 1 is NOT < k / alpha = 4 / 16!
    opt_bad = 1
    k_bad = 4
    alpha_example = 16
    assert not (opt_bad * alpha_example < k_bad)
    # Fixed replacement (¬x1 ∧ ... ∧ ¬xs, 2^s) with s=16, eps=1/2: OPT=1, k=2^16, alpha <= 2^s/2^1 => OPT*alpha < k
    assert 1 * (1 << 15) < (1 << 16)
    print("Gap Inequalities PASS (plus confirmed L100 fixed-NO-instance promise nit for alpha_3)")


def main():
    check_no_float_or_div(__file__)
    test_instances()
    test_gap_inequalities_and_promise_check()
    print("PASS")


if __name__ == "__main__":
    main()
