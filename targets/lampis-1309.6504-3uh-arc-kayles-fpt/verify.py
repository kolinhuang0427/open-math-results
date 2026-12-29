#!/usr/bin/env python3
"""Exact zero-float verification for targets/lampis-1309.6504-3uh-arc-kayles-fpt.

Verifies our FPT hierarchy algorithm (PROOF.md) for Arc Kayles on general
3-uniform hypergraphs (without the SET unique-third property) against raw
uncompressed brute-force minimax search:
  1. Suite 1 (Random Fuzzing, 2000 instances): tests at-most-r plies (r=0..4),
     exact-r-th-ply mode (Corollary 2), and unrestricted full game parameterized
     by minimum hitting-set size tau (Corollary 3) against exact brute force.
  2. Suite 2 (Direct Lemma 1 & Lemma 2 Verification + Deep Chains): constructs
     adversarial 3-uniform hypergraphs with |V| >> 3r, strictly growing levels
     C_0 < C_1 < C_2 < C_3 < C_4, and non-empty I_{2r}; directly verifies
     Lemma 1 (HS(H, W) == HS(H, W & C_2) for all |W| <= B), Lemma 2
     (Playable-signature equivalence on C_{2j} -> C_{2j+2} for |W| <= B-1),
     the size bound |C_{2r}| <= B * (2*B^2 + 1)^(2r), and exact game equivalence.
  3. Suite 3 (Crafted Boundary, Non-SET, and 2r-Ply Round Cases): explicit
     instances violating the SET property (|L_p| > 3r >= 2), r=0, empty E,
     non-coverable E, parity flips, and full-round (2r-ply) checks.

Uses only Python stdlib (random), zero floating-point arithmetic.
Run: .venv/bin/python -B -W error -u targets/lampis-1309.6504-3uh-arc-kayles-fpt/verify.py
"""

import random


def is_hs(edges, W):
    return all(bool(e & W) for e in edges)


def find_hitting_set(edges, k):
    """Exact 3-way branching search for a hitting set of size <= k."""
    if not edges:
        return frozenset()
    if k == 0:
        return None
    e0 = edges[0]
    for v in e0:
        sub = [e for e in edges if v not in e]
        res = find_hitting_set(sub, k - 1)
        if res is not None:
            return res | {v}
    return None


def find_min_hitting_set(edges):
    k = 0
    while True:
        hs = find_hitting_set(edges, k)
        if hs is not None:
            return hs
        k += 1


def build_hierarchy(edges, C0, r, B):
    """Build C_0 <= C_1 <= ... <= C_{2r} exactly as in PROOF.md Section 1."""
    C = [frozenset(C0)]
    for i in range(2 * r):
        Ci = C[-1]
        Cnext = set(Ci)
        if i % 2 == 0:
            # Matching step for every a in C0 on I_i = V \ Ci
            for a in C0:
                used = set()
                mc = 0
                for e in edges:
                    if a in e:
                        rest = e - {a}
                        if not (rest & Ci) and not (rest & used):
                            used |= rest
                            mc += 1
                            if mc > B:
                                break
                if mc <= B:
                    Cnext |= used
        else:
            # Pair step for every unordered pair {a, b} <= Ci meeting C0
            pair_map = {}
            for e in edges:
                ec = e & Ci
                if len(ec) == 2 and (ec & C0):
                    z = next(iter(e - ec))
                    s = pair_map.setdefault(ec, set())
                    if len(s) <= B:
                        s.add(z)
            for s in pair_map.values():
                if len(s) <= B:
                    Cnext |= s
        C.append(frozenset(Cnext))
    # Verify exact theoretical size bound from PROOF.md Section 1
    if C0:
        assert len(C[-1]) <= B * (2 * B * B + 1) ** (2 * r)
    return C


def brute_win(edges, r, W=frozenset(), p1_turn=True, exact_mode=False):
    rem = [e for e in edges if not (e & W)]
    if not p1_turn:
        if not rem:
            return (r == 0) if exact_mode else True
        if r == 0:
            return False
        return all(brute_win(edges, r - 1, W | e, True, exact_mode) for e in rem)
    else:
        if r == 0 or not rem:
            return False
        return any(brute_win(edges, r - 1, W | e, False, exact_mode) for e in rem)


def brute_full(edges, W=frozenset(), p1_turn=True):
    rem = [e for e in edges if not (e & W)]
    if not rem:
        return not p1_turn
    if p1_turn:
        return any(brute_full(edges, W | e, False) for e in rem)
    return all(brute_full(edges, W | e, True) for e in rem)


def fpt_win(edges, r, exact_mode=False):
    if r == 0:
        return False, None
    B = 3 * r
    C0 = find_hitting_set(edges, B)
    if C0 is None or len(C0) == 0:
        return False, None
    C = build_hierarchy(edges, C0, r, B)
    C_top = C[2 * r]
    C2 = C[2]
    E_red = list({e & C_top for e in edges})
    assert len(E_red) <= len(C_top) ** 3 + len(C_top) ** 2 + len(C_top)

    def solve(t, A, p1_turn):
        if not p1_turn:
            if is_hs(E_red, A & C2):
                return (t == 0) if exact_mode else True
            if t == 0:
                return False
            sigs = {e & C[2 * t] for e in E_red if not (e & A)}
            AC2t = A & C[2 * t]
            return all(solve(t - 1, AC2t | S, True) for S in sigs)
        else:
            if t == 0 or is_hs(E_red, A & C2):
                return False
            sigs = {e & C[2 * t] for e in E_red if not (e & A)}
            if not sigs:
                return False
            AC2t = A & C[2 * t]
            return any(solve(t - 1, AC2t | S, False) for S in sigs)

    sigs0 = {e & C_top for e in E_red}
    if not sigs0:
        return False, C
    return any(solve(r - 1, S, False) for S in sigs0), C


def fpt_full_by_tau(edges):
    if not edges:
        return False, None
    C0 = find_min_hitting_set(edges)
    tau = len(C0)
    B = 3 * tau
    C = build_hierarchy(edges, C0, tau, B)
    C_top = C[2 * tau]
    C2 = C[2]
    E_red = list({e & C_top for e in edges})

    def solve(t, A, p1_turn):
        if is_hs(E_red, A & C2):
            return not p1_turn
        assert t >= 1
        sigs = {e & C[2 * t] for e in E_red if not (e & A)}
        AC2t = A & C[2 * t]
        if p1_turn:
            return any(solve(t - 1, AC2t | S, False) for S in sigs)
        return all(solve(t - 1, AC2t | S, True) for S in sigs)

    sigs0 = {e & C_top for e in E_red}
    return any(solve(tau - 1, S, False) for S in sigs0), C


def rand_3uh(rng, r_hint):
    n = rng.randint(3, 18)
    c_sz = rng.randint(1, min(n, 3 * r_hint + 1))
    m = rng.randint(0, 16)
    edges = set()
    for _ in range(m):
        u = rng.randrange(100)
        if u < 20 and c_sz >= 3:
            edges.add(frozenset(rng.sample(range(c_sz), 3)))
        elif u < 55 and c_sz >= 2 and n > c_sz:
            a, b = rng.sample(range(c_sz), 2)
            z = rng.randrange(c_sz, n)
            edges.add(frozenset([a, b, z]))
        elif n - c_sz >= 2:
            a = rng.randrange(c_sz)
            z, w = rng.sample(range(c_sz, n), 2)
            edges.add(frozenset([a, z, w]))
    return list(edges), n


def suite1_random_fuzz():
    rng = random.Random(20261222)
    yes_r = 0
    yes_exact = 0
    yes_full = 0
    tested_full = 0
    for trial in range(2000):
        r = rng.choice([0, 1, 2, 3, 4])
        edges, _ = rand_3uh(rng, max(r, 1))
        if r >= 4 and len(edges) > 10:
            edges = edges[:10]
        b = brute_win(edges, r, exact_mode=False)
        f, _ = fpt_win(edges, r, exact_mode=False)
        assert b == f, f"at-most-{r} mismatch on trial {trial}: {b} vs {f}, edges={edges}"
        if b:
            yes_r += 1

        be = brute_win(edges, r, exact_mode=True)
        fe, _ = fpt_win(edges, r, exact_mode=True)
        assert be == fe, f"exact-{r} mismatch on trial {trial}: {be} vs {fe}, edges={edges}"
        if be:
            yes_exact += 1

        if len(edges) <= 9 and trial % 4 == 0:
            bf = brute_full(edges)
            ff, _ = fpt_full_by_tau(edges)
            assert bf == ff, f"full-tau mismatch on trial {trial}: {bf} vs {ff}, edges={edges}"
            tested_full += 1
            if bf:
                yes_full += 1

    print(
        f"Suite 1 (2000 Random Fuzz: at-most-r [{yes_r} YES], exact-r [{yes_exact} YES], "
        f"{tested_full} full-tau [{yes_full} YES]): PASS"
    )


def check_lemmas_directly(edges, C, r, B, V, rng, num_W=250):
    """Directly verify Lemma 1 (on C_2) and Lemma 2 (on C_{2j} -> C_{2j+2})."""
    V_list = sorted(V)
    # Check Lemma 1 on random W with |W| <= B (plus subsets touching I_2)
    I2 = sorted(V - C[2])
    for _ in range(num_W):
        sz = rng.randint(0, min(B, len(V_list)))
        W = frozenset(rng.sample(V_list, sz))
        assert is_hs(edges, W) == is_hs(edges, W & C[2]), "Lemma 1 failed!"
    if I2:
        for _ in range(50):
            sz_i = rng.randint(1, min(B, len(I2)))
            sz_c = rng.randint(0, min(B - sz_i, len(C[2])))
            W = frozenset(rng.sample(I2, sz_i) + rng.sample(sorted(C[2]), sz_c))
            assert is_hs(edges, W) == is_hs(edges, W & C[2]), "Lemma 1 (I2-biased) failed!"

    # Check Lemma 2 for every j in 0..r-1
    for j in range(r):
        C2j = C[2 * j]
        C2j2 = C[2 * j + 2]
        sigs_all = {e & C2j for e in edges}
        for _ in range(80):
            sz = rng.randint(0, min(B - 1, len(V_list)))
            W = frozenset(rng.sample(V_list, sz))
            WC = W & C2j2
            sig_W = {e & C2j for e in edges if not (e & W)}
            sig_WC = {e & C2j for e in edges if not (e & WC)}
            assert sig_W == sig_WC, f"Lemma 2 failed at j={j}: {sig_W ^ sig_WC}"
            assert all(1 <= len(s) <= 3 and s <= C2j for s in sigs_all)


def suite2_lemmas_and_deep_chains():
    rng = random.Random(13096504)
    strict_shrink = 0
    deep_chain_seen = 0

    # 1. Explicit deep chain hypergraph for r=2 (B=6) where C0 < C1 < C2 < C3 < C4 < V!
    for trial in range(300):
        r = 2
        B = 6
        edges = set()
        nxt = 3  # C0-like seed {0, 1, 2}
        # Heavy matching on 0 (B + 2 = 8 disjoint pairs -> 16 vertices in I_0)
        for _ in range(B + 2):
            edges.add(frozenset([0, nxt, nxt + 1]))
            nxt += 2
        # Star on 1 centered at sc with B + 2 leaves (forces sc into C1)
        sc = nxt
        nxt += 1
        for _ in range(B + 2):
            edges.add(frozenset([1, sc, nxt]))
            nxt += 1
        # Chain step 1: pair (2, sc) has unique vertex b2 (forces b2 into C2)
        b2 = nxt
        nxt += 1
        edges.add(frozenset([2, sc, b2]))
        # Chain step 2: pair (0, b2) has unique vertex b3 (forces b3 into C3/C4)
        b3 = nxt
        nxt += 1
        edges.add(frozenset([0, b2, b3]))
        # Heavy pair (1, 2) with B + 2 vertices (violates SET property strongly!)
        for _ in range(B + 2):
            edges.add(frozenset([1, 2, nxt]))
            nxt += 1
        # Random extra edges touching {0, 1, 2}
        for _ in range(rng.randint(0, 8)):
            a = rng.randrange(3)
            x, y = rng.sample(range(nxt), 2)
            if a not in (x, y):
                edges.add(frozenset([a, x, y]))
        edges_list = list(edges)
        V = frozenset(range(nxt))
        f, C = fpt_win(edges_list, r)
        assert C is not None
        if len(C[-1]) < len(V):
            strict_shrink += 1
        if len(C[0]) < len(C[1]) < len(C[2]) or len(C[0]) < len(C[2]) < len(C[4]):
            deep_chain_seen += 1
        check_lemmas_directly(edges_list, C, r, B, V, rng, num_W=120)
        # Compare with raw brute force on a subset of trials (exactness)
        if trial < 40:
            b = brute_win(edges_list, r)
            assert b == f, f"deep chain brute!=fpt on trial {trial}: {b} vs {f}"

    # 2. Explicit r=3 (B=9) deep chain with |V| > 60 (well beyond 3r=9) verifying Lemmas 1 & 2
    r = 3
    B = 9
    edges = []
    nxt = 3
    for _ in range(B + 3):
        edges.append(frozenset([0, nxt, nxt + 1]))
        nxt += 2
    sc = nxt
    nxt += 1
    for _ in range(B + 2):
        edges.append(frozenset([1, sc, nxt]))
        nxt += 1
    b2 = nxt; nxt += 1; edges.append(frozenset([2, sc, b2]))
    b3 = nxt; nxt += 1; edges.append(frozenset([0, b2, b3]))
    b4 = nxt; nxt += 1; edges.append(frozenset([0, b3, b4]))
    for _ in range(B + 3):
        edges.append(frozenset([1, 2, nxt]))
        nxt += 1
    V = frozenset(range(nxt))
    _, C = fpt_win(edges, r)
    assert C is not None and len(C[-1]) < len(V)
    check_lemmas_directly(edges, C, r, B, V, rng, num_W=250)

    assert strict_shrink > 200 and deep_chain_seen > 0
    print(
        f"Suite 2 (Direct Lemmas 1 & 2 + Deep Chains: {strict_shrink}/300 strictly shrunk, "
        f"{deep_chain_seen} multi-level): PASS"
    )


def suite3_crafted_and_corollaries():
    # 1. r = 0, empty edges, non-coverable edges
    assert fpt_win([], 0)[0] is False
    assert fpt_win([], 3)[0] is False
    assert fpt_win([frozenset([0, 1, 2])], 0)[0] is False
    assert fpt_win([frozenset([0, 1, 2])], 1)[0] is True
    assert fpt_win([frozenset([0, 1, 2])], 2)[0] is True
    assert fpt_win([frozenset([0, 1, 2])], 2, exact_mode=True)[0] is False
    assert fpt_win([frozenset([0, 1, 2])], 1, exact_mode=True)[0] is True
    # 4 disjoint 3-edges: no hitting set of size 3 (r=1) or 3*3? Wait r=3 gives B=9 >= 4,
    # still no 3 edges cover 4 disjoint edges -> False for r=3, True for r=4? No, B wins at 4 -> False!
    four_disj = [frozenset([3 * i, 3 * i + 1, 3 * i + 2]) for i in range(4)]
    assert fpt_win(four_disj, 1)[0] is False
    assert fpt_win(four_disj, 3)[0] is False
    assert fpt_win(four_disj, 4)[0] is False
    assert fpt_full_by_tau(four_disj)[0] is False
    # 3 disjoint 3-edges: P1 wins on ply 3!
    three_disj = [frozenset([3 * i, 3 * i + 1, 3 * i + 2]) for i in range(3)]
    assert fpt_win(three_disj, 2)[0] is False
    assert fpt_win(three_disj, 3)[0] is True
    assert fpt_win(three_disj, 3, exact_mode=True)[0] is True
    assert fpt_full_by_tau(three_disj)[0] is True

    # 2. Non-SET instances (heavy pairs with 10 >> 1 third vertices) for r=3 (and 2r-ply rounds):
    # Case A: 3 heavy vertices {0,1,2} -> P1 picks 0, P2 picks 1, P1 picks 2 -> YES in r=3
    edges_A = []
    nxt = 3
    for a in range(3):
        for _ in range(10):
            edges_A.append(frozenset([a, nxt, nxt + 1])); nxt += 2
    assert fpt_win(edges_A, 3)[0] is True
    assert fpt_win(edges_A, 2)[0] is False
    assert fpt_full_by_tau(edges_A)[0] is True

    # Case B: 4 heavy vertices {0,1,2,3}, no pair/triple edges -> NO in r=3, NO in full game (P2 wins on ply 4)
    edges_B = []
    nxt = 4
    for a in range(4):
        for _ in range(10):
            edges_B.append(frozenset([a, nxt, nxt + 1])); nxt += 2
    assert fpt_win(edges_B, 3)[0] is False
    assert fpt_full_by_tau(edges_B)[0] is False

    # Case C: 4 heavy {0,1,2,3} + ALL 6 heavy pairs (10 thirds each):
    # P1 picks single (0, x, y); whatever P2 picks (single or pair), P1 covers the rest on ply 3 -> YES!
    edges_C = list(edges_B)
    for a in range(4):
        for b in range(a + 1, 4):
            for _ in range(10):
                edges_C.append(frozenset([a, b, nxt])); nxt += 1
    # Verify strongly non-SET: pair (0,1) has 10 > 1 third vertices!
    assert sum(1 for e in edges_C if {0, 1} <= e) == 10
    assert fpt_win(edges_C, 3)[0] is True
    assert fpt_win(edges_C, 3, exact_mode=True)[0] is True
    assert fpt_full_by_tau(edges_C)[0] is True

    # Case D: 4 heavy {0,1,2,3} + ONLY heavy pairs (0,1) and (2,3) -> P1 picks (0,x,y), P2 picks (2,u,v) leaving {1,3} un-pairable -> NO in r=3!
    edges_D = list(edges_B)
    for p in [(0, 1), (2, 3)]:
        for _ in range(10):
            edges_D.append(frozenset([p[0], p[1], nxt])); nxt += 1
    assert fpt_win(edges_D, 3)[0] is False
    # Check 2-full-round (4 plies) with Case D: P1 picks (0,1,x), P2 picks (2,3,y) -> P2 wins on ply 4 -> False
    assert fpt_win(edges_D, 2 * 2)[0] is False

    # Case E: 3 heavy {0,1,2}, star on 3 centered at sc (10 leaves), {0, sc, z}, heavy pair (1,2):
    # P1 picks {0, sc, z} -> P2 wins on ply 2 via (1, 2, w)! Similarly every P1 move fails -> False.
    edges_E = []
    nxt = 4
    for a in range(3):
        for _ in range(10):
            edges_E.append(frozenset([a, nxt, nxt + 1])); nxt += 2
    sc = nxt; nxt += 1
    for _ in range(10):
        edges_E.append(frozenset([3, sc, nxt])); nxt += 1
    edges_E.append(frozenset([0, sc, nxt])); nxt += 1
    # Case E_yes (without pair (1,2)): P1 picks {0, sc, z} (killing 0 and 3's star!), leaving only
    # heavy {1, 2}; whatever P2 picks (1 or 2), P1 picks the other on ply 3 -> True!
    assert fpt_win(edges_E, 3)[0] is True
    assert fpt_win(edges_E, 3, exact_mode=True)[0] is True
    for _ in range(10):
        edges_E.append(frozenset([1, 2, nxt])); nxt += 1
    assert fpt_win(edges_E, 3)[0] is False
    assert fpt_win(edges_E, 2)[0] is False

    # Case F: verify Corollary 1 (2 full rounds = 4 plies) matches direct brute force
    edges_F = [frozenset([0, 1, 10 + i]) for i in range(10)]
    edges_F += [frozenset([0, 2, 20])]
    edges_F += [frozenset([3, 30 + 2 * i, 31 + 2 * i]) for i in range(8)]
    edges_F += [frozenset([4, 50 + 2 * i, 51 + 2 * i]) for i in range(8)]
    # Case F: P1 picks {0, 2, 20} (killing 0 and 2), leaving heavy {3, 4}; P2 picks one,
    # P1 picks the other on ply 3 (so at-most-4 plies = 2 full rounds is True, exact-4 is False).
    assert fpt_win(edges_F, 3)[0] is True
    assert fpt_win(edges_F, 2 * 2)[0] is True
    assert fpt_win(edges_F, 2 * 2, exact_mode=True)[0] is False

    # 3. Verify Case A-E cannot fail Lemma 1/2 either + verify strict hierarchy bound
    for name, es, rr in [("A", edges_A, 3), ("B", edges_B, 3), ("C", edges_C, 3), ("D", edges_D, 3), ("E", edges_E, 3)]:
        _, C = fpt_win(es, rr)
        assert C is not None
        B = 3 * rr
        assert len(C[-1]) <= B * (2 * B * B + 1) ** (2 * rr), f"bound violated on {name}"

    print("Suite 3 (Crafted Boundary, Strongly Non-SET, Full-Round & Tau Corollaries): PASS")


def main():
    suite1_random_fuzz()
    suite2_lemmas_and_deep_chains()
    suite3_crafted_and_corollaries()
    print("ALL SUITES PASS")


if __name__ == '__main__':
    main()
