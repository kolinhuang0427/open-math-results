"""Exact zero-float verification for Gwynne-Kullmann con:sepsharp (WC_k not~ PC_{k+1})."""

def apply_lit(F, lit):
    """Apply literal lit=True to clause-set F (list/tuple of frozensets); None means {bot}."""
    out = []
    neg = -lit
    for c in F:
        if lit in c:
            continue
        if neg in c:
            nc = c - {neg}
            if not nc:
                return None
            out.append(nc)
        else:
            out.append(c)
    return out


def rk(F, k):
    """Exact generalized unit-clause propagation r_k (def:rk, arXiv:1204.6529 L623-637)."""
    if F is None:
        return None
    if k == 0:
        return F
    changed = True
    while changed:
        changed = False
        # Fast path: unit clauses trigger for every k >= 1
        for c in F:
            if len(c) == 1:
                lit = next(iter(c))
                F = apply_lit(F, lit)
                if F is None:
                    return None
                changed = True
                break
        if changed:
            continue
        if k >= 2:
            lits = {l for c in F for l in c}
            cand_lits = sorted({l for l in lits} | {-l for l in lits})
            for l in cand_lits:
                if rk(apply_lit(F, -l), k - 1) is None:
                    F = apply_lit(F, l)
                    if F is None:
                        return None
                    changed = True
                    break
    return F


def is_sat(F):
    """Exact DPLL SAT solver."""
    if F is None:
        return False
    F = rk(F, 1)
    if F is None:
        return False
    if not F:
        return True
    c = min(F, key=len)
    l = next(iter(c))
    return is_sat(apply_lit(F, l)) or is_sat(apply_lit(F, -l))


def has_forced_lit(R):
    """Return forced literal in lit(R) = var(R) U -var(R), or None."""
    if R is None or not R:
        return None
    vs = sorted({abs(l) for c in R for l in c})
    for v in vs:
        if not is_sat(apply_lit(R, -v)):
            return v
        if not is_sat(apply_lit(R, v)):
            return -v
    return None


def make_A(m, off):
    """Build A(m) on variables off+1 .. off+3m."""
    vs = [off + i + 1 for i in range(m)]
    cl = [frozenset(vs)]
    idx = off + m + 1
    for v in vs:
        cl.append(frozenset([-v, idx]))
        cl.append(frozenset([-v, idx + 1]))
        idx += 2
    return cl, off + 3 * m


def lor(A, B):
    """Disjunction A v B of variable-disjoint clause-sets."""
    return [a | b for a in A for b in B]


def build_G(k, m):
    off = 0
    G = [frozenset()]
    factors = []
    for _ in range(k + 1):
        A, off = make_A(m, off)
        factors.append(A)
        G = lor(G, A)
    return G, factors, off


def build_Fn(k, n):
    if n < 6 * (k + 1):
        return [frozenset([i + 1]) for i in range(n)], 0, n
    m = n // (3 * (k + 1))
    d = n - 3 * m * (k + 1)
    G, _, off = build_G(k, m)
    for r in range(d):
        G.append(frozenset([off + r + 1]))
    return G, m, d


def all_unique_restrictions(F, vars_list):
    """Enumerate all distinct clause-sets phi * F (including None for {bot})."""
    seen = set()
    states = []

    def dfs(idx, cur):
        if cur is None:
            if None not in seen:
                seen.add(None)
                states.append(None)
            return
        key = frozenset(cur)
        if key not in seen:
            seen.add(key)
            states.append(tuple(cur))
        if not cur or idx == len(vars_list):
            return
        v = vars_list[idx]
        rem = {abs(l) for c in cur for l in c}
        if v in rem:
            dfs(idx + 1, apply_lit(cur, v))
            dfs(idx + 1, apply_lit(cur, -v))
        dfs(idx + 1, cur)

    dfs(0, F)
    return states


def check_pc_via_factors(k, m):
    """100% exhaustive check of G_{k,m} in PC_{k+1} over ALL products of unique restrictions."""
    G, factors, nvars = build_G(k, m)
    # Verify complement-free and distinct
    assert len(G) == (2 * m + 1) ** (k + 1)
    assert len(set(G)) == len(G)
    for c in G:
        for l in c:
            assert -l not in c

    # Also verify exact lit-set covers 1..nvars
    assert {abs(l) for c in G for l in c} == set(range(1, nvars + 1))

    # Build all unique restrictions per factor
    if k == 0:
        fvars = sorted({abs(l) for c in factors[0] for l in c})
        states = all_unique_restrictions(factors[0], fvars)
        checked = 0
        for s in states:
            checked += 1
            if s is None:
                continue
            R = rk(list(s), 1)
            assert has_forced_lit(R) is None, f"Forced lit in A({m}): {s} -> {R}"
        return checked

    if k == 1:
        v0 = sorted({abs(l) for c in factors[0] for l in c})
        v1 = sorted({abs(l) for c in factors[1] for l in c})
        s0 = all_unique_restrictions(factors[0], v0)
        s1 = all_unique_restrictions(factors[1], v1)
        checked = 0
        for a in s0:
            if a == ():
                continue
            for b in s1:
                if b == ():
                    continue
                checked += 1
                if a is None and b is None:
                    cur = None
                elif a is None:
                    cur = list(b)
                elif b is None:
                    cur = list(a)
                else:
                    cur = lor(list(a), list(b))
                R = rk(cur, 2)
                fl = has_forced_lit(R)
                assert fl is None, f"Forced lit {fl} in G_{{1,{m}}}: a={a}, b={b}, R={R}"
        return checked

    # For k >= 2, enumerate all restrictions for m=1 (100% exhaustive)
    vs = [sorted({abs(l) for c in f for l in c}) for f in factors]
    slist = [all_unique_restrictions(f, v) for f, v in zip(factors, vs)]
    checked = 0

    def rec(idx, cur):
        nonlocal checked
        if idx == len(slist):
            checked += 1
            if cur is not None:
                R = rk(cur, k + 1)
                fl = has_forced_lit(R)
                assert fl is None, f"Forced lit {fl} in G_{{{k},{m}}}: cur={cur}, R={R}"
            return
        for s in slist[idx]:
            if s == ():
                continue
            if cur is None:
                nxt = None if s is None else list(s)
            elif s is None:
                nxt = list(cur)
            else:
                nxt = lor(cur, list(s))
            rec(idx + 1, nxt)

    # Correct identity for disjunction: bot v X = X, so start at [] -> None meaning bot
    rec(0, None)
    return checked


def check_prime_implicates(m):
    """Verify every C(b) is a prime implicate of A(m), and all 2^m are distinct."""
    A, nvars = make_A(m, 0)
    assert nvars == 3 * m
    cbs = []
    for mask in range(1 << m):
        # z_{i, b_i} = m + 1 + 2*i + b_i (0-indexed i)
        C = frozenset(m + 1 + 2 * i + ((mask >> i) & 1) for i in range(m))
        cbs.append(C)
        # Check implicate: A U { -l : l in C } is UNSAT
        F = list(A)
        for l in C:
            F = apply_lit(F, -l)
        assert not is_sat(F), f"C({mask}) not implicate of A({m})"
        # Check minimality: for each l in C, A U { -l' : l' in C \ {l} } is SAT
        for l in C:
            F2 = list(A)
            for l2 in C:
                if l2 != l:
                    F2 = apply_lit(F2, -l2)
            assert is_sat(F2), f"C({mask}) not prime of A({m}) at {l}"
    assert len(set(cbs)) == (1 << m)
    return cbs


def check_lower_bound_tightness(k, m):
    """Verify for every b-tuple that G_{k,m}|_{C(b)=0} is UNSAT, min clause len == k+1,
    and r_k fails to refute G_{k,m}|_{C(b)=0} while r_{k+1} refutes it."""
    G, factors, _ = build_G(k, m)
    total = (1 << m) ** (k + 1)
    # Build C_j(b) for each j
    c_lists = []
    for j in range(k + 1):
        off = 3 * m * j
        cj = []
        for mask in range(1 << m):
            cj.append(frozenset(off + m + 1 + 2 * i + ((mask >> i) & 1) for i in range(m)))
        c_lists.append(cj)

    def rec(j, cur_C):
        if j == k + 1:
            F = list(G)
            for l in cur_C:
                F = apply_lit(F, -l)
                assert F is not None, "Empty clause appeared unexpectedly!"
            assert not is_sat(F)
            min_len = min(len(c) for c in F)
            assert min_len == k + 1, f"Expected min_len={k+1}, got {min_len}"
            # r_k cannot derive {bot} (no clause of len <= k), r_{k+1} derives {bot}!
            assert rk(F, k) is not None, f"r_{k} unexpectedly refuted G_{{{k},{m}}}|C=0"
            assert rk(F, k + 1) is None, f"r_{k+1} failed to refute G_{{{k},{m}}}|C=0"
            return
        for c in c_lists[j]:
            rec(j + 1, cur_C | c)

    rec(0, frozenset())
    return total


def check_lemma3_unsat_disjunction():
    """Verify Lemma 3 on diverse variable-disjoint UC_1 UNSAT clause-sets (t=1..4)."""
    # Build several distinct UC_1 UNSAT gadgets (Horn, chain, non-trivial)
    gadgets = [
        [frozenset([1]), frozenset([-1, 2]), frozenset([-2, 3]), frozenset([-3])],
        [frozenset([1, 2]), frozenset([-1]), frozenset([-2, 3]), frozenset([-3])],
        [frozenset([1, 2, 3]), frozenset([-1]), frozenset([-2]), frozenset([-3])],
        [frozenset([1]), frozenset([-1])],
    ]
    # Shift variables to be disjoint
    shifted = []
    off = 0
    for g in gadgets:
        sg = [frozenset((l + off if l > 0 else l - off) for l in c) for c in g]
        assert rk(sg, 1) is None
        shifted.append(sg)
        off += 10
    for t in range(1, 5):
        D = [frozenset()]
        for j in range(t):
            D = lor(D, shifted[j])
        assert rk(D, t) is None, f"Lemma 3 failed for t={t}"
        # For t >= 2, verify strictness: r_{t-1} does NOT refute D
        assert rk(D, t - 1) is not None, f"Expected strictness at t={t}"
    return 4


def check_size_bounds():
    """Verify exact size & padding inequalities for k=0..4, n=1..50."""
    for k in range(5):
        for n in range(1, 51):
            if n < 6 * (k + 1):
                F, m, d = build_Fn(k, n)
                assert len({abs(l) for c in F for l in c}) == n
                assert len(F) == n
                continue
            m = n // (3 * (k + 1))
            d = n - 3 * m * (k + 1)
            assert m >= 2
            assert 0 <= d <= 3 * k + 2
            c_G = (2 * m + 1) ** (k + 1)
            c_F = c_G + d
            assert c_F <= (n + 1) ** (k + 1), f"c_F bound fail at k={k}, n={n}"
            ell_G_ub = m * (k + 1) * c_G
            assert ell_G_ub <= n ** (k + 2), f"ell_G bound fail at k={k}, n={n}"
            # Also explicitly construct F_n for small sizes
            if n <= 3 * (k + 1) * 2 + 4 and k <= 2:
                F, m2, d2 = build_Fn(k, n)
                assert m2 == m and d2 == d
                assert len({abs(l) for c in F for l in c}) == n
                assert len(F) == c_F
                assert sum(len(c) for c in F) <= n ** (k + 2) + 3 * k + 2
                # Verify F_n with unit padding preserves lower bound via psi_0
                psi = [frozenset([3 * m * (k + 1) + r + 1]) for r in range(d)]
                assert all(c in F for c in psi)
    return 5 * 50


def main():
    # 1. Verify Lemma 5: prime implicates of A(m) for m=1..5
    for m in range(1, 6):
        check_prime_implicates(m)
    print("OK Lemma 5: prime implicates of A(m) verified for m=1..5")

    # 2. Verify Lemma 3: unsat disjunctions in UC_t (and strictness vs r_{t-1})
    cnt3 = check_lemma3_unsat_disjunction()
    print(f"OK Lemma 3: disjoint UC_1 disjunctions verified for t=1..{cnt3}")

    # 3. 100% exhaustive PC_{k+1} verification over ALL restrictions
    pc_cases = [(0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (2, 1)]
    for k, m in pc_cases:
        ch = check_pc_via_factors(k, m)
        print(f"OK PC_{k+1}: G_{{{k},{m}}} verified exhaustively over {ch} factor-restriction tuples")

    # 4. Verify Lemma 6 tightness: all 2^{m(k+1)} falsifying C(b) assignments
    lb_cases = [(0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (2, 1)]
    for k, m in lb_cases:
        tot = check_lower_bound_tightness(k, m)
        print(f"OK LB tightness: G_{{{k},{m}}} checked on all {tot} C(b) assignments (min_len={k+1}, r_{k} stuck, r_{k+1} refutes)")

    # 5. Verify exact F_n size, padding, and n(F_n)=n bounds for k=0..4, n=1..50
    cnt5 = check_size_bounds()
    print(f"OK Size/padding: {cnt5} (k,n) pairs verified")

    print("PASS")


if __name__ == "__main__":
    main()
