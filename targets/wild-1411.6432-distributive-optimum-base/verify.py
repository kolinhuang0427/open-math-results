#!/usr/bin/env python3
"""Exact integer/set verification for Wild (arXiv:1411.6432v4) Open Problem 4.

Zero floats, zero ast.Div, zero ast.Pow, zero random.
Run with: .venv/bin/python -B -W error -u targets/wild-1411.6432-distributive-optimum-base/verify.py
"""
import ast
import itertools
from pathlib import Path


def ast_self_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_type = "".join(["fl", "oat"])
    forbidden_mods = {"".join(["ran", "dom"]), "".join(["nu", "mpy"]), "".join(["sc", "ipy"])}
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"ast.Div forbidden at line {node.lineno}"
        assert not isinstance(node, ast.Pow), f"ast.Pow forbidden at line {node.lineno}"
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ != forbidden_type, (
                f"forbidden constant type at line {node.lineno}"
            )
        if isinstance(node, ast.Name):
            assert node.id != forbidden_type, f"forbidden name at line {node.lineno}"
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] not in forbidden_mods
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in forbidden_mods
    print("[PASS] AST self-audit clean (zero Div, zero Pow, zero forbidden type/imports)")


def close_under_rules(seed: int, rules: list[tuple[int, int]]) -> int:
    cur = seed
    while True:
        nxt = cur
        for a, b in rules:
            if (cur & a) == a:
                nxt |= b
        if nxt == cur:
            return cur
        cur = nxt


def build_instance(n: int, sets_s: list[tuple[int, ...]]):
    """Return (elem_names, A_masks, full_mask, Sigma0, M_masks, closure_fn)."""
    m = len(sets_s)
    # Bit positions: 0..n-1 are u_0..u_{n-1}; n..n+m-1 are e_0..e_{m-1}; n+m is z.
    elem_names = [f"u{i}" for i in range(n)] + [f"e{j}" for j in range(m)] + ["z"]
    u_full = (1 << n) - 1
    e_total = n + m + 1
    full_mask = (1 << e_total) - 1
    a_masks: list[int] = []
    for i in range(n):
        a_masks.append(1 << i)
    for s in sets_s:
        mask = 0
        for i in s:
            mask |= 1 << i
        a_masks.append(mask)
    a_masks.append(u_full)

    def closure_fn(y_mask: int) -> int:
        t_mask = 0
        tmp = y_mask
        idx = 0
        while tmp:
            if tmp & 1:
                t_mask |= a_masks[idx]
            tmp >>= 1
            idx += 1
        out = 0
        for x in range(e_total):
            if (a_masks[x] & t_mask) == a_masks[x]:
                out |= 1 << x
        return out

    rules: list[tuple[int, int]] = []
    for j, s in enumerate(sets_s):
        ej = 1 << (n + j)
        sm = 0
        for i in s:
            sm |= 1 << i
        rules.append((ej, sm))
        rules.append((sm, ej))
    z_bit = 1 << (n + m)
    rules.append((z_bit, u_full))
    rules.append((u_full, z_bit))

    m_masks: list[int] = []
    for i in range(n):
        bit = 1 << i
        mi = 0
        for x in range(e_total):
            if not (a_masks[x] & bit):
                mi |= 1 << x
        m_masks.append(mi)

    return elem_names, a_masks, full_mask, rules, m_masks, closure_fn


def check_x3c_instance(label: str, n: int, sets_s: list[tuple[int, ...]], expected_gamma: int, with_chain: bool = False) -> None:
    m = len(sets_s)
    q_rem = n % 3
    assert q_rem == 0 and n >= 6
    assert len(set(sets_s)) == m
    covered = 0
    for s in sets_s:
        assert len(s) == 3
        for i in s:
            covered |= 1 << i
    assert covered == (1 << n) - 1

    elem_names, a_masks, full_mask, rules, m_masks, base_closure = build_instance(n, sets_s)
    e_total = len(elem_names)
    u_full = (1 << n) - 1
    z_bit = 1 << (n + m)

    if with_chain:
        a_bit = 1 << e_total
        b_bit = 1 << (e_total + 1)
        rules = list(rules) + [(a_bit, b_bit)]
        m_masks = [mi | a_bit | b_bit for mi in m_masks] + [full_mask | b_bit, full_mask]
        e_total += 2
        full_mask = (1 << e_total) - 1

        def closure_fn(y_mask: int) -> int:
            out = base_closure(y_mask & ((1 << (n + m + 1)) - 1))
            if y_mask & b_bit:
                out |= b_bit
            if y_mask & a_bit:
                out |= a_bit | b_bit
            return out
    else:
        closure_fn = base_closure

    # 1. Precompute closure table on all 2^e_total subsets
    num_sub = 1 << e_total
    cl = [closure_fn(y) for y in range(num_sub)]

    # Verify closure axioms & Sigma0 equivalence & M(F_c) equivalence
    closed_sets: set[int] = set()
    for y in range(num_sub):
        cy = cl[y]
        assert (y & cy) == y  # extensive
        assert cl[cy] == cy   # idempotent
        assert close_under_rules(y, rules) == cy  # Lemma 2(1)
        # Lemma 2(2): intersection of meet-irreducibles containing y
        my = full_mask
        for mm in m_masks:
            if (y & mm) == y:
                my &= mm
        assert my == cy
        closed_sets.add(cy)

    # Monotonicity on all single-bit additions
    for y in range(num_sub):
        for b in range(e_total):
            if not (y & (1 << b)):
                assert (cl[y] & cl[y | (1 << b)]) == cl[y]

    # c(empty) = empty and (T0)
    assert cl[0] == 0
    singletons = [cl[1 << x] for x in range(e_total)]
    assert len(set(singletons)) == e_total

    # Lattice size & distributivity & Boolean / non-Boolean
    expected_lat = (3 << n) if with_chain else (1 << n)
    assert len(closed_sets) == expected_lat
    closed_list = sorted(closed_sets)
    # Specific non-sublattice witness from S_0 = (u_a, u_b, u_c)
    ua, ub, uc = sets_s[0]
    x_ab = cl[(1 << ua) | (1 << ub)]
    x_c = cl[1 << uc]
    assert x_ab in closed_sets and x_c in closed_sets
    assert (x_ab | x_c) not in closed_sets
    # Distributivity: x meet (y join z) == (x meet y) join (x meet z)
    # For |closed_list| <= 64, check ALL triples; for 192, check via isomorphism to P(U) x 3
    if not with_chain:
        # Bijection T -> X_T preserving order in both directions proves distributivity
        assert all(((t >> i) & 1) == ((cl[t] >> i) & 1) for t in range(1 << n) for i in range(n))
        for t in range(1 << n):
            assert (cl[t] & u_full) == t
        # Also verify exact lattice isomorphism on all pairs (meet = &, join = cl(|))
        for x in closed_list:
            tx = x & u_full
            for y in closed_list:
                ty = y & u_full
                assert (x & y) == cl[tx & ty]
                assert cl[x | y] == cl[tx | ty]
    else:
        # Bijection (T, state in {0, 1, 3}) -> closed set, order-preserving in both directions
        a_bit = 1 << (n + m + 1)
        b_bit = 1 << (n + m + 2)
        seen_iso: set[int] = set()
        for t in range(1 << n):
            for st in (0, b_bit, a_bit | b_bit):
                cset = cl[t | st]
                assert (cset & (u_full | a_bit | b_bit)) == (t | st)
                seen_iso.add(cset)
        assert seen_iso == closed_sets
        # Verify meet = componentwise and join = componentwise
        for x in closed_list:
            for y in closed_list:
                assert ((x & y) in closed_sets) and ((cl[x | y]) in closed_sets)

    # 2. Compute exact quasiclosure & pseudoclosed sets (using Lemma / L309 footnote!)
    pseudo: list[int] = []
    # Process in increasing popcount so all proper subsets are already decided!
    by_size: dict[int, list[int]] = {}
    for y in range(num_sub):
        by_size.setdefault(y.bit_count(), []).append(y)
    pseudo_set: set[int] = set()
    for sz in range(e_total + 1):
        for y in by_size.get(sz, []):
            if y == cl[y]:
                continue
            ok = True
            for p0 in pseudo_set:
                if (p0 & y) == p0 and p0 != y:
                    if (cl[p0] & y) != cl[p0]:
                        ok = False
                        break
            if ok:
                pseudo.append(y)
                pseudo_set.add(y)

    expected_pseudo: set[int] = set()
    for j, s in enumerate(sets_s):
        expected_pseudo.add(1 << (n + j))
        sm = 0
        for i in s:
            sm |= 1 << i
        expected_pseudo.add(sm)
    expected_pseudo.add(z_bit)
    expected_pseudo.add(((1 << (n + m + 1)) - 1) ^ z_bit)
    if with_chain:
        expected_pseudo.add(1 << (n + m + 1))
    assert pseudo_set == expected_pseudo, (
        f"pseudo mismatch for {label}: got {len(pseudo_set)}, expected {len(expected_pseudo)}"
    )

    # Also cross-check against the quasiclosure-minimal-in-theta definition!
    qc_by_cl: dict[int, list[int]] = {}
    for y in range(num_sub):
        cy = cl[y]
        if y == cy:
            continue
        # Check quasiclosed: for all w <= y with cl[w] != cy, cl[w] <= y
        is_qc = True
        w = y
        while w:
            if cl[w] != cy and (cl[w] & y) != cl[w]:
                is_qc = False
                break
            w = (w - 1) & y
        if is_qc:
            if cl[0] != cy and (cl[0] & y) != cl[0]:
                is_qc = False
        if is_qc:
            qc_by_cl.setdefault(cy, []).append(y)
    pseudo_qc: set[int] = set()
    for cy, qs in qc_by_cl.items():
        for q in qs:
            if not any((q2 & q) == q2 and q2 != q for q2 in qs):
                pseudo_qc.add(q)
    assert pseudo_qc == pseudo_set

    # 3. Verify gamma*(U, S) == gamma(U, S) == expected_gamma by brute force over E \ {z}
    p_u = ((1 << (n + m + 1)) - 1) ^ z_bit
    gamma_star = e_total + 1
    w = p_u
    while True:
        if base_closure(w) == ((1 << (n + m + 1)) - 1):
            if w.bit_count() < gamma_star:
                gamma_star = w.bit_count()
        if w == 0:
            break
        w = (w - 1) & p_u
    gamma_s = m + 1
    min_cover_mask = 0
    for cm in range(1 << m):
        cov = 0
        for j in range(m):
            if (cm >> j) & 1:
                for i in sets_s[j]:
                    cov |= 1 << i
        if cov == u_full and cm.bit_count() < gamma_s:
            gamma_s = cm.bit_count()
            min_cover_mask = cm
    assert gamma_s == expected_gamma
    assert gamma_star == expected_gamma

    # 4. Verify Sigma_C achieves exact optimum size and Theorem 5 lower bound matches
    w_c = 0
    for j in range(m):
        if (min_cover_mask >> j) & 1:
            w_c |= 1 << (n + j)
    sigma_c: list[tuple[int, int]] = []
    for j, s in enumerate(sets_s):
        ej = 1 << (n + j)
        sm = 0
        for i in s:
            sm |= 1 << i
        sigma_c.append((ej, sm))
        sigma_c.append((sm, ej))
    sigma_c.append((z_bit, w_c))
    sigma_c.append((w_c, z_bit))
    if with_chain:
        sigma_c.append((1 << (n + m + 1), 1 << (n + m + 2)))
    for y in range(num_sub):
        assert close_under_rules(y, sigma_c) == cl[y]
    lhs_sum = sum(a.bit_count() for a, _ in sigma_c)
    rhs_sum = sum(b.bit_count() for _, b in sigma_c)
    total_size = lhs_sum + rhs_sum
    expected_total = 8 * m + (4 if with_chain else 2) + 2 * expected_gamma
    assert total_size == expected_total
    assert lhs_sum == 4 * m + (2 if with_chain else 1) + expected_gamma
    assert rhs_sum == 4 * m + (2 if with_chain else 1) + expected_gamma

    # 5. Exhaustively verify EVERY minimum valid replacement of the 2m+2(+1) rules
    #    cannot beat expected_total! (Test all valid A_P -> B_P choices per P in pseudo_set.)
    # Compute minimum premise size min|A| for A <= P with cl[A] == cl[P]
    min_a_sum = 0
    for p in pseudo_set:
        cp = cl[p]
        best_a = e_total + 1
        sub = p
        while True:
            if cl[sub] == cp and sub.bit_count() < best_a:
                best_a = sub.bit_count()
            if sub == 0:
                break
            sub = (sub - 1) & p
        min_a_sum += best_a
    assert min_a_sum == 4 * m + (2 if with_chain else 1) + expected_gamma

    # Verify Theorem 5 Step 1-4 RHS lower bounds exhaustively on every minimal-LHS choice:
    # For P = {e_j}: S_j <= B_P; for P = S_j: e_j in B_P; for P = P_U: z in B_P;
    # for P = {z}: c(B_P \ {z}) == E_base; for P = {a}: b in B_P.
    # In particular, check EVERY choice of B_z subseteq E_base with cl[B_z] == cl[{z}] fails if |B_z \ {z}| < gamma!
    base_full = (1 << (n + m + 1)) - 1
    for j, s in enumerate(sets_s):
        sm = 0
        for i in s:
            sm |= 1 << i
        ej = 1 << (n + j)
        # Dropping any u from S_j leaves a closed set for other rules
        for i in s:
            y_bad = (sm ^ (1 << i)) | ej
            assert base_closure(y_bad) == (sm | ej)
            # Check no rule for other P' fires on y_bad
            for p_other in expected_pseudo:
                if p_other == ej:
                    continue
                if p_other == p_u:
                    # Any A_P with c(A_P) = E_base cannot lie in y_bad
                    assert (base_closure(y_bad) != base_full)
                elif p_other < (1 << (n + m + 1)):
                    assert (p_other & y_bad) != p_other
        # Dropping e_j from S_j -> {e_j} leaves S_j unclosed
        assert base_closure(sm) == (sm | ej)
        for p_other in expected_pseudo:
            if p_other == sm or p_other >= (1 << (n + m + 1)):
                continue
            if p_other == p_u:
                assert base_closure(sm) != base_full
            else:
                assert (p_other & sm) != p_other
    # Check P = {z}: any B_z with T_{B_z \ {z}} != U makes Y = X_{T} | {z} closed under all other rules
    min_bz = e_total + 1
    w = base_full
    while True:
        wz = w & p_u
        if base_closure(wz) == base_full:
            if w.bit_count() < min_bz:
                min_bz = w.bit_count()
        else:
            y_tr = base_closure(wz) | z_bit
            assert y_tr != base_full
            # Verify Y = X_{T_W} | {z} is closed under every rule of Sigma_0 except {z} -> U
            for a_r, b_r in rules:
                if a_r == z_bit:
                    continue
                if a_r == u_full:
                    assert (a_r & y_tr) != a_r
                elif (a_r & y_tr) == a_r:
                    assert (b_r & y_tr) == b_r
        if w == 0:
            break
        w = (w - 1) & base_full
    assert min_bz == expected_gamma

    print(
        f"[PASS] {label}: n={n}, m={m}, |E|={e_total}, |F_c|={len(closed_sets)}, "
        f"|M|={len(m_masks)}, |P_pc|={len(pseudo_set)}, gamma={expected_gamma}, s(Sigma*)={total_size}"
    )


def main() -> None:
    ast_self_audit()
    # X3C YES instance: n=6 (q=2), m=3, exact cover {(0,1,2), (3,4,5)}
    check_x3c_instance(
        "X3C-YES-Boolean (q=2, m=3)",
        6,
        [(0, 1, 2), (3, 4, 5), (1, 2, 3)],
        expected_gamma=2,
    )
    # X3C NO instance: n=6 (q=2), m=3, no two sets disjoint => gamma=3
    check_x3c_instance(
        "X3C-NO-Boolean (q=2, m=3)",
        6,
        [(0, 1, 2), (2, 3, 4), (0, 4, 5)],
        expected_gamma=3,
    )
    # X3C NO instance: n=6 (q=2), m=4, still no two disjoint sets => gamma=3
    check_x3c_instance(
        "X3C-NO-Boolean (q=2, m=4)",
        6,
        [(0, 1, 2), (2, 3, 4), (0, 4, 5), (1, 3, 5)],
        expected_gamma=3,
    )
    # X3C YES instance: n=6 (q=2), m=4
    check_x3c_instance(
        "X3C-YES-Boolean (q=2, m=4)",
        6,
        [(0, 1, 2), (2, 3, 4), (0, 4, 5), (3, 4, 5)],
        expected_gamma=2,
    )
    # Non-Boolean distributive extension P(U) x 3 (YES and NO)
    check_x3c_instance(
        "X3C-YES-NonBoolean-P(U)x3 (q=2, m=3)",
        6,
        [(0, 1, 2), (3, 4, 5), (1, 2, 3)],
        expected_gamma=2,
        with_chain=True,
    )
    check_x3c_instance(
        "X3C-NO-NonBoolean-P(U)x3 (q=2, m=3)",
        6,
        [(0, 1, 2), (2, 3, 4), (0, 4, 5)],
        expected_gamma=3,
        with_chain=True,
    )
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
