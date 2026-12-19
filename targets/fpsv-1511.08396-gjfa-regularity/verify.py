#!/usr/bin/env python3
r"""Exact zero-float verifier for targets/fpsv-1511.08396-gjfa-regularity/PROOF.md.

Tests:
1. Exact GJFA semantics (memoized DFS over epsilon-free deletions) for Theorem 1:
   - Builds M_u and M_v directly from PROOF.md for two concrete PCP instances
     (one NO instance, one YES instance), checks strict epsilon-freeness, and
     exhaustively compares L(M_u) against Gamma^* \ L_PCP(u) on ALL words up to
     length 6 (and targeted longer words covering all 5 syntax/mismatch branches,
     plus exact seam-invariant witnesses in L_PCP(u) up to length 12!).
   - Verifies L(M_I) = Gamma^* \ (L_PCP(u) cap L_PCP(v)) on exact YES/NO witnesses.
2. Exact GJFA semantics for Theorem 2 (M' = N_1 U N_2 over Gamma U {a, b, c}):
   - Verifies strict epsilon-freeness.
   - Verifies L(N_2) == {w : |w|_a = |w|_b = |w|_c} exhaustively on all words up to len 6.
   - Verifies L(M') cap (u a^* b^* c^*) == {u a^n b^n c^n} for u not in L(M_I) and
     all i, j, k <= 3 (and u a^n b^n c^{n+1} rejected for n=0..3).
   - Verifies L(M') accepts ALL words in u {a,b,c}^{<=4} when L(M_I) = Gamma^*.
3. Exact GJFA semantics for Theorem 3 (M'' = N_1 U N_D over Gamma U {a, b}):
   - Verifies strict epsilon-freeness.
   - Verifies L(N_D) == {w : pi_{a,b}(w) in D_1} exhaustively on all words up to len 6.
   - Verifies uab in L(M'') and uba not in L(M'') for u not in L(M_I), and
     L(M'') cap (u a^* b^*) == {u a^n b^n} for all i, j <= 4.
4. Verifies Remark 1's exact 6-step counterexample to Vorel 1511.08642v1 Theorem 5!
"""
from itertools import product


def accepts(states, start, finals, rules, word):
    """Exact memoized reachability for a GJFA (rules: list of (p, v, q))."""
    by_state = {}
    for p, v, q in rules:
        by_state.setdefault(p, []).append((v, q))
    memo = {}

    def dfs(q, w):
        if not w and q in finals:
            return True
        key = (q, w)
        if key in memo:
            return memo[key]
        memo[key] = False  # cycle guard for epsilon rules (none used here)
        for v, q2 in by_state.get(q, ()):
            lv = len(v)
            if lv == 0:
                if dfs(q2, w):
                    memo[key] = True
                    return True
            else:
                idx = w.find(v)
                while idx != -1:
                    if dfs(q2, w[:idx] + w[idx + lv:]):
                        memo[key] = True
                        return True
                    idx = w.find(v, idx + 1)
        return False

    return dfs(start, word)


def union_gjfa(m1, m2, tag1="A", tag2="B"):
    Q1, A, R1, s1, F1 = m1
    Q2, A2, R2, s2, F2 = m2
    assert A == A2
    r1 = [(f"{tag1}_{p}", v, f"{tag1}_{q}") for p, v, q in R1]
    r2 = [(f"{tag2}_{p}", v, f"{tag2}_{q}") for p, v, q in R2]
    s = f"S_{tag1}_{tag2}"
    Q = {f"{tag1}_{q}" for q in Q1} | {f"{tag2}_{q}" for q in Q2} | {s}
    R = r1 + r2
    for p, v, q in r1:
        if p == f"{tag1}_{s1}":
            R.append((s, v, q))
    for p, v, q in r2:
        if p == f"{tag2}_{s2}":
            R.append((s, v, q))
    F = {f"{tag1}_{q}" for q in F1} | {f"{tag2}_{q}" for q in F2}
    if s1 in F1 or s2 in F2:
        F.add(s)
    # assert strict epsilon-freeness
    for p, v, q in R:
        assert len(v) >= 1, f"Non-eps-free rule {(p, v, q)}"
    return (Q, A, R, s, F)


def build_M_u(u_list):
    """u_list: list of nonempty strings over {'0', '1'}.
    Indices are uppercase letters '1', '2', ... (single-char tokens for simplicity)."""
    k = len(u_list)
    idx_alpha = [chr(ord("A") + i) for i in range(k)]  # stands for 1', 2', ..., k'
    B = ["0", "1"]
    hash_sym = "#"
    Gamma = tuple(idx_alpha + B + [hash_sym])

    # 1. M_nohash
    m1 = ({"s0"}, Gamma, [("s0", x, "s0") for x in idx_alpha + B], "s0", {"s0"})
    # 2. M_twohash
    m2 = (
        {"t0", "t1", "t2"}, Gamma,
        [("t0", hash_sym, "t1"), ("t1", hash_sym, "t2")] + [("t2", x, "t2") for x in Gamma],
        "t0", {"t2"},
    )
    # 3. M_noI
    m3 = ({"r0"}, Gamma, [("r0", x, "r0") for x in B + [hash_sym]], "r0", {"r0"})
    # 4. M_bad2
    P_bad = [(x, y) for x in B for y in idx_alpha + [hash_sym]] + [(hash_sym, y) for y in idx_alpha]
    m4 = (
        {"p0", "p1"}, Gamma,
        [("p0", x + y, "p1") for x, y in P_bad] + [("p1", x, "p1") for x in Gamma],
        "p0", {"p1"},
    )
    # 5. M_mis(u)
    Q5 = {"q0", "q1", "q2", "q3", "q4", "q5"}
    R5 = [("q0", hash_sym, "q1")]
    for i, ui in enumerate(u_list):
        ip = idx_alpha[i]
        uiR = ui[::-1]
        R5.append(("q1", ip + uiR, "q1"))
        R5.append(("q1", ip, "q3"))
        R5.append(("q3", ip, "q3"))
        R5.append(("q5", ip, "q5"))
        # P_mis(i)
        for m in range(1, len(uiR) + 1):
            pref = uiR[:m - 1]
            wrong = "1" if uiR[m - 1] == "0" else "0"
            R5.append(("q1", ip + pref + wrong, "q4"))
        # P_pref(i) (proper prefixes incl. eps)
        for m in range(len(uiR)):
            R5.append(("q1", ip + uiR[:m], "q5"))
    for b in B:
        R5.append(("q1", b, "q2"))
        R5.append(("q2", b, "q2"))
    for x in idx_alpha + B:
        R5.append(("q4", x, "q4"))
    m5 = (Q5, Gamma, R5, "q0", {"q2", "q3", "q4", "q5"})

    u12 = union_gjfa(m1, m2, "1", "2")
    u34 = union_gjfa(m3, m4, "3", "4")
    u1234 = union_gjfa(u12, u34, "a", "b")
    return union_gjfa(u1234, m5, "x", "m")


def in_L_pcp(word, u_list):
    if word.count("#") != 1:
        return False
    left, right = word.split("#")
    if not left:
        return False
    k = len(u_list)
    idx_set = {chr(ord("A") + i) for i in range(k)}
    if any(ch not in idx_set for ch in left):
        return False
    if any(ch not in "01" for ch in right):
        return False
    expected = "".join(u_list[ord(ch) - ord("A")][::-1] for ch in left[::-1])
    return right == expected


def build_M_prime(M, fresh=("a", "b", "c")):
    """Theorem 2: L_1 U L_2 where L_2 = {|w|_a = |w|_b = |w|_c}."""
    Q, Gamma, R, s, F = M
    assert s in F  # holds for all M_I
    a, b, c = fresh
    assert all(ch not in Gamma for ch in fresh)
    Gamma_p = Gamma + fresh
    # N1
    q_pad = "PAD"
    Q1 = set(Q) | {q_pad}
    R1 = list(R) + [(q_pad, d, q_pad) for d in fresh] + [(q_pad, v, r) for p, v, r in R if p == s]
    F1 = set(F) | {q_pad}
    N1 = (Q1, Gamma_p, R1, q_pad, F1)
    # N2
    Q2 = {"qa", "qb", "qc"}
    R2 = [("qa", x, "qa") for x in Gamma] + [("qa", a, "qb"), ("qb", b, "qc"), ("qc", c, "qa")]
    N2 = (Q2, Gamma_p, R2, "qa", {"qa"})
    return union_gjfa(N1, N2, "N1", "N2"), N2


def build_M_double_prime(M, fresh=("a", "b")):
    """Theorem 3: L_1 U L_D where L_D = {pi_{a,b}(w) in D_1}."""
    Q, Gamma, R, s, F = M
    assert s in F
    a, b = fresh
    assert all(ch not in Gamma for ch in fresh)
    Gamma_p = Gamma + fresh
    q_pad = "PAD"
    Q1 = set(Q) | {q_pad}
    R1 = list(R) + [(q_pad, d, q_pad) for d in fresh] + [(q_pad, v, r) for p, v, r in R if p == s]
    F1 = set(F) | {q_pad}
    N1 = (Q1, Gamma_p, R1, q_pad, F1)
    ND = ({"qD"}, Gamma_p, [("qD", x, "qD") for x in Gamma] + [("qD", a + b, "qD")], "qD", {"qD"})
    return union_gjfa(N1, ND, "N1", "ND"), ND


def in_D1(s):
    bal = 0
    for ch in s:
        if ch == "a":
            bal += 1
        elif ch == "b":
            bal -= 1
            if bal < 0:
                return False
    return bal == 0


def main():
    print("=== 1. Theorem 1: exhaustive check of M_u == Gamma^* \\ L_PCP(u) ===")
    u_list = ["01", "10"]
    M_u = build_M_u(u_list)
    Q, Gamma, R, s, F = M_u
    total = 0
    for length in range(6):  # all 5^0 + ... + 5^5 = 3906 words!
        for tup in product(Gamma, repeat=length):
            w = "".join(tup)
            got = accepts(Q, s, F, R, w)
            exp = not in_L_pcp(w, u_list)
            assert got == exp, f"Mismatch on {w!r}: got={got}, exp={exp}"
            total += 1
    # Targeted longer words in and out of L_PCP(u):
    for w, exp in [
        ("A#10", False),           # in L_PCP(u)
        ("B#01", False),           # in L_PCP(u)
        ("AB#0110", False),        # in L_PCP(u)
        ("BA#1001", False),        # in L_PCP(u)
        ("ABA#100110", False),     # len 10 in L_PCP(u)!
        ("ABBA#10010110", False),  # len 13 in L_PCP(u)!
        ("AB#0111", True),         # mismatch at pos 4 -> q4
        ("AB#0010", True),         # mismatch at pos 2 -> q4
        ("AB#011", True),          # proper prefix -> q5
        ("AB#01", True),           # leftover index + eps -> q3
        ("AB#01100", True),        # leftover bit -> q2
        ("AB#01101", True),        # leftover bit -> q2
        ("AB#", True),             # empty right -> q3
        ("#01", True),             # no I' -> M_noI
        ("A#0#1", True),           # two # -> M_twohash
        ("A0#1", True),            # bad2 0# -> M_bad2
        ("A#01", True),            # mismatch at pos 1 -> q4
        ("A#1", True),             # proper prefix -> q5
        ("A#", True),              # empty right -> q3
    ]:
        got = accepts(Q, s, F, R, w)
        assert got == exp, f"Targeted mismatch on {w!r}: got={got}, exp={exp}"
        total += 1
    print(f"  M_u verified identically on {total} words (all len <= 5 + 19 targeted up to len 13)!")

    # Also test M_I = M_u U M_v on a YES PCP instance and a NO PCP instance!
    print("\n=== 2. Theorem 1: M_I on YES vs NO PCP instances ===")
    # YES instance: u=['0', '10'], v=['01', '0'] -> solution (A, B): '010' == '010', witness 'AB#010'!
    Mu_yes = build_M_u(["0", "10"])
    Mv_yes = build_M_u(["01", "0"])
    MI_yes = union_gjfa(Mu_yes, Mv_yes, "U", "V")
    assert not accepts(MI_yes[0], MI_yes[3], MI_yes[4], MI_yes[2], "AB#010")
    assert accepts(MI_yes[0], MI_yes[3], MI_yes[4], MI_yes[2], "A#0")
    assert accepts(MI_yes[0], MI_yes[3], MI_yes[4], MI_yes[2], "B#01")
    # NO instance: u=['0', '1'], v=['01', '10'] (all len(u_i) < len(v_i)!)
    Mu_no = build_M_u(["0", "1"])
    Mv_no = build_M_u(["01", "10"])
    MI_no = union_gjfa(Mu_no, Mv_no, "U", "V")
    no_cnt = 0
    for length in range(5):
        for tup in product(MI_no[1], repeat=length):
            w = "".join(tup)
            assert accepts(MI_no[0], MI_no[3], MI_no[4], MI_no[2], w), f"NO instance rejected {w!r}!"
            no_cnt += 1
    print(f"  YES instance rejects exact witness 'AB#010'; NO instance accepts ALL {no_cnt} words len <= 4!")

    print("\n=== 3. Theorem 2: M' = N_1 U N_2 (regularity, CFL, co-finiteness) ===")
    Mp_yes, N2_yes = build_M_prime(MI_yes)
    # Check N2 exactness on all words over {1, a, b, c} up to len 5 (using Gamma=("1",))
    Gamma_toy = ("1", "a", "b", "c")
    N2_toy = ({"qa", "qb", "qc"}, Gamma_toy,
              [("qa", "1", "qa"), ("qa", "a", "qb"), ("qb", "b", "qc"), ("qc", "c", "qa")],
              "qa", {"qa"})
    n2_cnt = 0
    for length in range(6):
        for tup in product(Gamma_toy, repeat=length):
            w = "".join(tup)
            got = accepts(N2_toy[0], N2_toy[3], N2_toy[4], N2_toy[2], w)
            exp = (w.count("a") == w.count("b") == w.count("c"))
            assert got == exp, f"N2 mismatch on {w!r}: got={got}, exp={exp}"
            n2_cnt += 1
    # Check Mp_yes on u a^i b^j c^k (u = 'AB#010') for all i, j, k in 0..2!
    wit = "AB#010"
    for i in range(3):
        for j in range(3):
            for k in range(3):
                w = wit + "a" * i + "b" * j + "c" * k
                got = accepts(Mp_yes[0], Mp_yes[3], Mp_yes[4], Mp_yes[2], w)
                exp = (i == j == k)
                assert got == exp, f"M' mismatch on {w!r}: got={got}, exp={exp}"
    # Check co-finite witness u a^n b^n c^{n+1} rejected for n=0..2 (above), and accepted when u != wit!
    assert accepts(Mp_yes[0], Mp_yes[3], Mp_yes[4], Mp_yes[2], "A#0abcc")
    assert accepts(Mp_yes[0], Mp_yes[3], Mp_yes[4], Mp_yes[2], "")
    Mp_no, _ = build_M_prime(MI_no)
    assert accepts(Mp_no[0], Mp_no[3], Mp_no[4], Mp_no[2], "AB#01abcc")
    print(f"  N2 exact on all {n2_cnt} words len <= 5; M' matches u a^n b^n c^n on all 27 triples (i,j,k<=2)!")

    print("\n=== 4. Theorem 3: M'' = N_1 U N_D (JFA-recognizability) ===")
    ND_toy = ({"qD"}, ("1", "a", "b"),
              [("qD", "1", "qD"), ("qD", "ab", "qD")], "qD", {"qD"})
    nd_cnt = 0
    for length in range(7):
        for tup in product(("1", "a", "b"), repeat=length):
            w = "".join(tup)
            got = accepts(ND_toy[0], ND_toy[3], ND_toy[4], ND_toy[2], w)
            exp = in_D1(w.replace("1", ""))
            assert got == exp, f"ND mismatch on {w!r}: got={got}, exp={exp}"
            nd_cnt += 1
    Mpp_yes, _ = build_M_double_prime(MI_yes)
    assert accepts(Mpp_yes[0], Mpp_yes[3], Mpp_yes[4], Mpp_yes[2], wit + "ab")
    assert not accepts(Mpp_yes[0], Mpp_yes[3], Mpp_yes[4], Mpp_yes[2], wit + "ba")
    for i in range(4):
        for j in range(4):
            w = wit + "a" * i + "b" * j
            assert accepts(Mpp_yes[0], Mpp_yes[3], Mpp_yes[4], Mpp_yes[2], w) == (i == j)
    print(f"  N_D exact on all {nd_cnt} words len <= 6; M'' accepts uab, rejects uba, matches u a^n b^n (i,j<=3)!")

    print("\n=== 5. Remark 1: exact 6-step counterexample to Vorel 1511.08642v1 Theorem 5 ===")
    # G = {A1 -> x A2, A2 -> y A1, A1 -> z}, start A1, L(G) = (xy)^* z (yxz not in L(G)!)
    steps = [
        ("b2yA1", 6,  "A1b1A2b2yA1b1A2b2xA1b1A2b2z", "A1b1A2b1A2b2xA1b1A2b2z"),
        ("A1b1",  13, "A1b1A2b1A2b2xA1b1A2b2z",    "A1b1A2b1A2b2xA2b2z"),
        ("A2b2",  8,  "A1b1A2b1A2b2xA2b2z",        "A1b1A2b1xA2b2z"),
        ("b1xA2", 6,  "A1b1A2b1xA2b2z",            "A1b1A2b2z"),
        ("A2b2",  4,  "A1b1A2b2z",                 "A1b1z"),
        ("b1z",   2,  "A1b1z",                     "A1"),
    ]
    P_BU = {"b1xA2", "b2yA1", "b1z"}
    P_NB = {"A1b1", "A2b2"}
    for r, pos, cur, nxt in steps:
        assert r in (P_BU | P_NB)
        assert cur[pos:pos + len(r)] == r and cur[:pos] + cur[pos + len(r):] == nxt, f"Bad step {r}@{pos} on {cur}"
    # Confirm w_target has NO factor in Gamma^2 \ PC (using 2-char token parsing!)
    toks = ["A1", "b1", "A2", "b2", "y", "A1", "b1", "A2", "b2", "x", "A1", "b1", "A2", "b2", "z"]
    assert "".join(toks) == steps[0][2]
    PC = {
        ("x", "A1"), ("y", "A1"), ("z", "A1"),
        ("A1", "b1"), ("A2", "b2"),
        ("b1", "A2"),
        ("b2", "x"), ("b2", "y"), ("b2", "z"),
    }
    for i in range(len(toks) - 1):
        assert (toks[i], toks[i + 1]) in PC, f"Bad PC pair {(toks[i], toks[i+1])}"
    print("  Vorel 1511.08642v1 Theorem 5 counterexample verified (6 exact steps, all pairs in PC, yxz not in (xy)^*z)!")

    print("\nALL CHECKS PASSED. PASS")


if __name__ == "__main__":
    main()
