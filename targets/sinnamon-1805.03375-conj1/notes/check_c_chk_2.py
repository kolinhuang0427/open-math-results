"""Independent exact-arithmetic verifier for targets/sinnamon-1805.03375-conj1.

Written solely from the primary source (arXiv:1805.03375v2) and COUNTEREXAMPLE.md,
without reading the author's verify.py.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/sinnamon-1805.03375-conj1/notes/check_c_chk_2.py
"""

import ast
from collections import deque
import sys


def build_dfa(n):
    """Build complete DFA D_n = (Q_n, Sigma_n, delta_n, 0, {1}) from COUNTEREXAMPLE.md."""
    assert n >= 4
    identity = list(range(n))

    def mk_map(updates):
        arr = identity.copy()
        for src, dst in updates.items():
            arr[src] = dst
        return tuple(arr)

    gens = {}
    # a: cyclic shift (2, 3, ..., n-1)
    a_upd = {}
    for q in range(2, n - 1):
        a_upd[q] = q + 1
    a_upd[n - 1] = 2
    gens["a"] = mk_map(a_upd)

    # b: transposition (2, 3) for n >= 5
    if n >= 5:
        gens["b"] = mk_map({2: 3, 3: 2})

    # c: (2 -> 0), d: (2 -> 1), e: (2 -> 3), f: (1 -> 0), g: (0 -> 1), h: (Q_n -> 2)
    gens["c"] = mk_map({2: 0})
    gens["d"] = mk_map({2: 1})
    gens["e"] = mk_map({2: 3})
    gens["f"] = mk_map({1: 0})
    gens["g"] = mk_map({0: 1})
    gens["h"] = tuple(2 for _ in range(n))

    # Verify completeness
    for sym, t in gens.items():
        assert len(t) == n
        for q in t:
            assert 0 <= q < n, f"Invalid target {q} for sym {sym}"

    return gens, 0, frozenset([1])


def run_word(gens, q0, word):
    """Evaluate delta(q0, word) under right action."""
    q = q0
    for ch in word:
        q = gens[ch][q]
    return q


def compose_right(s, t):
    """Return right-action composition st where q(st) = (qs)t."""
    return tuple(t[sq] for sq in s)


def verify_minimality(n, gens, q0, F):
    """Verify all states reachable and all pairs distinguishable (exact witnesses)."""
    # Reachability via BFS
    seen = {q0: ""}
    q = deque([q0])
    while q:
        u = q.popleft()
        w = seen[u]
        for sym in sorted(gens):
            v = gens[sym][u]
            if v not in seen:
                seen[v] = w + sym
                q.append(v)
    assert len(seen) == n, f"Reachable={len(seen)} != n={n}"

    # Pairwise distinguishability via BFS on unordered pairs
    dist_witness = {}
    for p in range(n):
        for r in range(p + 1, n):
            if (p in F) != (r in F):
                dist_witness[(p, r)] = ""
    # Reverse-BFS / iterative refinement storing distinguishing words
    while len(dist_witness) < (n * (n - 1)) // 2:
        added = 0
        for p in range(n):
            for r in range(p + 1, n):
                if (p, r) in dist_witness:
                    continue
                for sym in sorted(gens):
                    ps = gens[sym][p]
                    rs = gens[sym][r]
                    if ps == rs:
                        continue
                    key = (ps, rs) if ps < rs else (rs, ps)
                    if key in dist_witness:
                        dist_witness[(p, r)] = sym + dist_witness[key]
                        added += 1
                        break
        assert added > 0, "Found indistinguishable pair of states!"

    # Independently confirm every distinguishing witness word
    for (p, r), w in dist_witness.items():
        ep = run_word(gens, p, w) in F
        er = run_word(gens, r, w) in F
        assert ep != er, f"Witness {w!r} failed to distinguish {p}, {r}"

    return seen, dist_witness


def compute_transition_semigroup(gens):
    """Compute exact transition semigroup T_D = {delta_w : w in Sigma^+} by BFS closure."""
    gen_list = [gens[sym] for sym in sorted(gens)]
    semigroup = set(gen_list)
    q = deque(gen_list)
    while q:
        cur = q.popleft()
        for g in gen_list:
            nxt = compose_right(cur, g)
            if nxt not in semigroup:
                semigroup.add(nxt)
                q.append(nxt)
    return semigroup


def expected_tn_star(n):
    """Construct exact set T_n^* from COUNTEREXAMPLE.md definition."""
    T = set()
    # Enumerate all n^(n-2) tuples for states 2..n-1
    total_tail = n ** (n - 2)
    for code in range(total_tail):
        tail = [0] * (n - 2)
        rem = code
        for idx in range(n - 2):
            tail[idx] = rem % n
            rem //= n
        tt = tuple(tail)
        # Type 1: 0->0, 1->0 and 0->0, 1->1
        T.add((0, 0) + tt)
        T.add((0, 1) + tt)
        # Type 2: 0->1, 1->1
        T.add((1, 1) + tt)
    # Type 3: constant maps c_r for r in 2..n-1
    for r in range(2, n):
        T.add(tuple(r for _ in range(n)))
    assert len(T) == 3 * (n ** (n - 2)) + n - 2
    return T


def verify_suffix_convex_direct(n, q0, F, semigroup):
    """Directly verify the raw word definition of suffix-convexity:
    forall u, v, w in Sigma^*: (w in L and uvw in L) => vw in L.

    Since every state in Q_n is reachable from q0 (verified in verify_minimality),
    {(0*delta_u, 0) : u in Sigma^*} = {(r, 0) : r in Q_n}.
    Thus {(0*delta_{uv}, 0*delta_v) : u, v in Sigma^*} = {(r*t_v, 0*t_v) : r in Q_n, t_v in M},
    where M = semigroup U {id}.
    """
    identity = tuple(range(n))
    monoid = set(semigroup)
    monoid.add(identity)

    # Exact set of pairs (p1, p2) = (0*delta_{uv}, 0*delta_v)
    pairs = set()
    for r in range(n):
        for tv in monoid:
            pairs.add((tv[r], tv[q0]))

    # Check forall (p1, p2) in pairs, forall tw in monoid:
    # (0*tw in F and p1*tw in F) => p2*tw in F
    for p1, p2 in pairs:
        for tw in monoid:
            if tw[q0] in F and tw[p1] in F:
                assert tw[p2] in F, (
                    f"Suffix-convexity violated: p1={p1}, p2={p2}, tw={tw}"
                )
    return len(pairs), (identity in semigroup)


def verify_triple_system(n, q0, F, semigroup):
    """Double-check Sinnamon's triple system R_n axioms (A)-(D) and Conditions 1 & 2."""
    R = set()
    for p in range(n):
        for q in range(n):
            R.add((p, q, p))
            R.add((p, q, q))
        R.add((0, p, 1))
        R.add((p, 0, 1))

    # (A)
    for p in range(n):
        for q in range(n):
            assert (p, q, p) in R
    # (B)
    for p in range(n):
        for q in range(n):
            for r in range(n):
                assert ((p, q, r) in R) == ((q, p, r) in R)
    # (C)
    for p, q, r in R:
        for s in range(n):
            if (q, r, s) in R:
                assert (p, q, s) in R
    # (D)
    for p, q, r in R:
        if p in F and q in F:
            assert r in F

    # Conditions 1 & 2 for every t in semigroup
    for t in semigroup:
        for p, q, r in R:
            assert (t[p], t[q], t[r]) in R
            if p == q0:
                assert (q0, t[q], t[r]) in R
    return len(R)


def verify_proper_and_alphabet(gens, q0, F):
    """Check every letter appears in L_n and L_n is not LI, SC, or SF."""
    for sym in sorted(gens):
        w = sym + "hd"
        assert run_word(gens, q0, w) in F, f"Letter {sym} witness {w!r} rejected"

    # Not empty
    assert run_word(gens, q0, "g") in F

    # Not a left ideal: w in L, uw not in L
    u_li, w_li = "h", "gc"
    assert run_word(gens, q0, w_li) in F
    assert run_word(gens, q0, u_li + w_li) not in F

    # Not suffix-closed: uw in L, suffix w not in L
    u_sc, w_sc = "g", ""
    assert run_word(gens, q0, u_sc + w_sc) in F
    assert run_word(gens, q0, w_sc) not in F

    # Not suffix-free: w in L, vw in L, v nonempty
    v_sf, w_sf = "g", "g"
    assert len(v_sf) >= 1
    assert run_word(gens, q0, w_sf) in F
    assert run_word(gens, q0, v_sf + w_sf) in F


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

    for n in (4, 5, 6):
        gens, q0, F = build_dfa(n)
        reach, dist_w = verify_minimality(n, gens, q0, F)
        verify_proper_and_alphabet(gens, q0, F)
        semigroup = compute_transition_semigroup(gens)
        T_star = expected_tn_star(n)
        assert semigroup == T_star, (
            f"n={n}: |T_D|={len(semigroup)} != |T_n*|={len(T_star)}"
        )
        n_pairs, is_monoid = verify_suffix_convex_direct(n, q0, F, semigroup)
        n_triples = verify_triple_system(n, q0, F, semigroup)

        t_size = len(semigroup)
        bound = n * ((n - 1) ** (n - 2)) + ((n - 1) ** 2)
        assert t_size == 3 * (n ** (n - 2)) + n - 2
        assert t_size > bound, f"n={n}: {t_size} <= {bound}"
        assert is_monoid, f"n={n}: expected id in T_D (monoid == semigroup)"
        print(
            f"[OK] n={n}: |Sigma|={len(gens)}, kappa={len(reach)}, "
            f"dist_pairs={len(dist_w)}, |T_D|={t_size} > bound={bound} (+{t_size - bound}), "
            f"is_monoid={is_monoid}, sc_pairs={n_pairs}, |R_n|={n_triples}"
        )

    # Check remark for n = 3 (tie) and n = 7..25 (family falls below bound)
    assert 3 * (3 ** 1) + 1 == 10 == 3 * (2 ** 1) + 2 ** 2
    for n in range(7, 26):
        fam = 3 * (n ** (n - 2)) + n - 2
        bnd = n * ((n - 1) ** (n - 2)) + ((n - 1) ** 2)
        assert fam < bnd, f"Unexpected excess at n={n}: {fam} >= {bnd}"
    print("[OK] n=3 tie (10==10); n=7..25 family strictly below bound")

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
