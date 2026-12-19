#!/usr/bin/env python3
"""Exact-arithmetic verifier refuting Conjecture 1 (conj:syntactic) of
Corwin Sinnamon, "Complexity of Proper Suffix-Convex Regular Languages",
arXiv:1805.03375v2 (May 2018), Section 6.

Verifies for n in {4, 5, 6} that the explicit complete DFA D_n = (Q_n, Sigma_n, delta_n, 0, {1}):
  1. is complete and deterministic over a finite alphabet Sigma_n (7 or 8 letters);
  2. has every letter of Sigma_n appearing in at least one word of L(D_n);
  3. is minimal (all n states reachable from 0, and all pairs distinguishable by explicit words),
     so kappa(L(D_n)) = n and the syntactic semigroup T_{L(D_n)} is isomorphic to T_{D_n};
  4. has exact transition semigroup size |T_{D_n}| = 3 * n**(n - 2) + n - 2,
     matching the exact triple-system semigroup T_n^* and strictly exceeding
     Sinnamon's conjectured bound n * (n - 1)**(n - 2) + (n - 1)**2
     (50 > 45 for n=4, 378 > 336 for n=5, 3892 > 3775 for n=6);
  5. recognizes a suffix-convex language: for all u, v, w in Sigma_n^*,
     w in L and uvw in L implies vw in L (verified directly via exact BFS on
     all reachable state triples (0, q, r) = (0, 0uv, 0v) over T_{D_n} U {id},
     and also via the triple system R_n axioms (A)-(D) and Conditions 1-2);
  6. is proper (neither a left ideal, nor suffix-closed, nor suffix-free),
     witnessed by explicit words over Sigma_n.

Pure exact integer/tuple arithmetic (no float, no division operator).
"""

from collections import deque
import sys


def compose(s, t):
    """Right-action composition (st)[q] = t[s[q]]."""
    return tuple(t[s[q]] for q in range(len(s)))


def build_dfa(n):
    """Construct complete DFA D_n = (Q_n, Sigma_n, delta_n, 0, {1}) for n >= 4."""
    assert n >= 4
    ident = tuple(range(n))

    def mod_map(mapping):
        arr = list(ident)
        for k, v in mapping.items():
            arr[k] = v
        return tuple(arr)

    gens = {}
    # g1: cycle (2, 3, ..., n-1)
    cyc = {}
    for i in range(2, n - 1):
        cyc[i] = i + 1
    cyc[n - 1] = 2
    gens["a"] = mod_map(cyc)

    # g2: transposition (2, 3) (omit if identical to 'a', i.e., n == 4)
    if n >= 5:
        gens["b"] = mod_map({2: 3, 3: 2})

    # g3: 2 -> 0
    gens["c"] = mod_map({2: 0})
    # g4: 2 -> 1
    gens["d"] = mod_map({2: 1})
    # g5: 2 -> 3
    gens["e"] = mod_map({2: 3})
    # g6: 1 -> 0  (Type 1)
    gens["f"] = mod_map({1: 0})
    # g7: 0 -> 1  (Type 2)
    gens["g"] = mod_map({0: 1})
    # g8: constant Q_n -> 2 (Type 3)
    gens["h"] = tuple(2 for _ in range(n))

    return gens, 0, frozenset((1,))


def run_word(q, word, gens):
    cur = q
    for ch in word:
        cur = gens[ch][cur]
    return cur


def compute_semigroup_with_words(n, gens):
    """Return dict mapping each transformation in T_{D_n} to a shortest word realizing it."""
    semigroup = {}
    queue = deque()
    for ch in sorted(gens):
        t = gens[ch]
        if t not in semigroup:
            semigroup[t] = ch
            queue.append((t, ch))
    gen_items = sorted(gens.items())
    while queue:
        t, w = queue.popleft()
        for ch, gt in gen_items:
            nxt = compose(t, gt)
            if nxt not in semigroup:
                semigroup[nxt] = w + ch
                queue.append((nxt, w + ch))
    return semigroup


def in_explicit_family(n, t):
    """Membership test for the explicit semigroup T_n^* of size 3*n**(n-2) + n - 2."""
    if t[0] == 0 and t[1] in (0, 1):
        return True
    if t[0] == 1 and t[1] == 1:
        return True
    if t[0] >= 2 and all(val == t[0] for val in t):
        return True
    return False


def check_triple_system(n, F, gens):
    """Verify R_n satisfies (A)-(D) and every generator satisfies Conditions 1 & 2."""
    R = set()
    for p in range(n):
        for q in range(n):
            R.add((p, q, p))
            R.add((p, q, q))
        R.add((0, p, 1))
        R.add((p, 0, 1))

    # (A) and (B)
    for p in range(n):
        for q in range(n):
            assert (p, q, p) in R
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

    # Conditions 1 and 2 for every generator
    for ch, t in gens.items():
        for p, q, r in R:
            assert (t[p], t[q], t[r]) in R, f"Cond 1 failed for {ch} on {(p, q, r)}"
            if p == 0:
                assert (0, t[q], t[r]) in R, f"Cond 2 failed for {ch} on {(p, q, r)}"


def check_direct_suffix_convexity(n, F, gens):
    """Directly verify: for all u, v, w in Sigma^*, w in L and uvw in L => vw in L.

    Let x = 0w, y = 0uvw, z = 0vw. As u, v range over Sigma^*, the set of pairs
    (0uv, 0v) is exactly the set of pairs (q, r) reachable from {(0, 0)}... more
    precisely, let p = 0u range over all states reachable from 0 (here all of Q_n),
    then for any v in Sigma^*, (p*t_v, 0*t_v) is reachable from (p, 0) via letters
    of Sigma. Then for any w in Sigma^*, (0*t_w, (p*t_v)*t_w, (0*t_v)*t_w) is
    reachable from (0, p*t_v, 0*t_v). We assert no such reachable triple lies in
    F x F x (Q_n \\ F).
    """
    gen_list = [gens[ch] for ch in sorted(gens)]

    # 1. Reachable states from 0 (all p = 0u for u in Sigma^*)
    reach_u = {0}
    dq = deque([0])
    while dq:
        s = dq.popleft()
        for t in gen_list:
            ns = t[s]
            if ns not in reach_u:
                reach_u.add(ns)
                dq.append(ns)

    # 2. All pairs (0uv, 0v) = (p*v, 0*v) for p in reach_u, v in Sigma^*
    pairs_qr = set((p, 0) for p in reach_u)
    dp = deque(pairs_qr)
    while dp:
        q, r = dp.popleft()
        for t in gen_list:
            nq, nr = t[q], t[r]
            if (nq, nr) not in pairs_qr:
                pairs_qr.add((nq, nr))
                dp.append((nq, nr))

    # 3. From every (0, q, r) with (q, r) in pairs_qr, check no w in Sigma^*
    #    reaches (x, y, z) with x in F, y in F, z not in F.
    triples = set((0, q, r) for (q, r) in pairs_qr)
    dt = deque(triples)
    while dt:
        x, y, z = dt.popleft()
        if x in F and y in F and z not in F:
            raise AssertionError(f"Suffix-convexity violated at {(x, y, z)}")
        for t in gen_list:
            nxt = (t[x], t[y], t[z])
            if nxt not in triples:
                triples.add(nxt)
                dt.append(nxt)
    return len(reach_u), len(pairs_qr), len(triples)


def check_instance(n):
    gens, q0, F = build_dfa(n)
    ident = tuple(range(n))

    # 1. Complete deterministic DFA
    for ch, t in gens.items():
        assert len(t) == n
        assert all(isinstance(v, int) and 0 <= v < n for v in t)

    # 2. Semigroup closure and exact size
    sg = compute_semigroup_with_words(n, gens)
    expected = 3 * (n ** (n - 2)) + n - 2
    sinnamon_bound = n * ((n - 1) ** (n - 2)) + (n - 1) ** 2
    assert len(sg) == expected, f"n={n}: got {len(sg)}, expected {expected}"
    assert all(in_explicit_family(n, t) for t in sg), f"n={n}: element outside T_n^*"
    assert len(sg) > sinnamon_bound, f"n={n}: {len(sg)} <= {sinnamon_bound}"

    # Verify semigroup closure explicitly on all pairs only for n <= 5 (fast),
    # and on (sg x gens) for all n (already guaranteed by BFS, double-checked here).
    for t in sg:
        for ch, gt in gens.items():
            assert compose(t, gt) in sg

    # Build constant map words c_r: Q_n -> r for r in Q_n
    const_words = {}
    for r in range(n):
        ct = tuple(r for _ in range(n))
        assert ct in sg, f"constant map c_{r} missing from T_{{D_{n}}}"
        const_words[r] = sg[ct]

    # 3. Every letter appears in at least one word of L(D_n)
    for ch in sorted(gens):
        w = ch + const_words[1]
        assert run_word(q0, w, gens) in F, f"letter {ch} not used in L"

    # 4. Minimality: reachability + pairwise distinguishability
    for r in range(n):
        assert run_word(q0, const_words[r], gens) == r

    for p in range(n):
        for q in range(p + 1, n):
            if (p in F) != (q in F):
                dist_word = ""
            else:
                # Find a shortest witness word in sg distinguishing p and q
                dist_word = None
                for t, w in sg.items():
                    if (t[p] in F) != (t[q] in F):
                        dist_word = w
                        break
                assert dist_word is not None, f"states {p}, {q} indistinguishable!"
            assert (run_word(p, dist_word, gens) in F) != (
                run_word(q, dist_word, gens) in F
            )

    # 5. Suffix-convexity (both triple system and direct BFS)
    check_triple_system(n, F, gens)
    n_u, n_qr, n_tri = check_direct_suffix_convexity(n, F, gens)

    # 6. Properness: NOT left-ideal, NOT suffix-closed, NOT suffix-free
    # (a) NOT left-ideal: w = 'gc' sends 0 -> 1 -> 1 in F, 2 -> 2 -> 0 not in F;
    #     u = 'h' sends 0 -> 2, so uw = 'hgc' sends 0 -> 2 -> 2 -> 0 not in F.
    w_li = "gc"
    u_li = "h"
    assert run_word(q0, w_li, gens) in F, "LI witness w not in L"
    assert run_word(q0, u_li + w_li, gens) not in F, "LI witness uw in L"

    # (b) NOT suffix-closed: u = 'g', w = '' -> uw = 'g' in L, w = '' not in L
    u_sc = "g"
    w_sc = ""
    assert run_word(q0, u_sc + w_sc, gens) in F, "SC witness uw not in L"
    assert run_word(q0, w_sc, gens) not in F, "SC witness w in L"

    # (c) NOT suffix-free: v = 'g', w = 'g' -> w in L, vw = 'gg' in L, v != ''
    v_sf = "g"
    w_sf = "g"
    assert len(v_sf) >= 1
    assert run_word(q0, w_sf, gens) in F, "SF witness w not in L"
    assert run_word(q0, v_sf + w_sf, gens) in F, "SF witness vw not in L"

    # Cross-check exact syntactic congruence via explicit D_n definition:
    # Since D_n is complete and minimal, T_{L(D_n)} is isomorphic to T_{D_n} (Myhill-Nerode).
    # Verify generators are distinct transformations.
    assert len(set(gens.values())) == len(gens)

    # Extra sanity for n=4: verify ALL pairs (a, b) in sg x sg satisfy compose(a, b) in sg
    if n <= 5:
        sg_keys = list(sg.keys())
        for a in sg_keys:
            for b in sg_keys:
                assert compose(a, b) in sg

    print(
        f"n={n}: |Sigma|={len(gens)}, kappa={n}, |T_D|={len(sg)}, "
        f"bound={sinnamon_bound}, diff=+{len(sg) - sinnamon_bound}, "
        f"bfs=({n_u},{n_qr},{n_tri}), "
        f"notLI=({u_li!r}+{w_li!r}), notSC=({u_sc!r}+{w_sc!r}), notSF=({v_sf!r}+{w_sf!r})"
    )


def main():
    for n in (4, 5, 6):
        check_instance(n)
    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
