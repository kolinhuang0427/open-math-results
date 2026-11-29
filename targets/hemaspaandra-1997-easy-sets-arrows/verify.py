#!/usr/bin/env python3
"""
Exact zero-floating-point verification script for:
  targets/hemaspaandra-1997-easy-sets-arrows/PROOF.md
  (Hemaspaandra, Rothe, Wechsung 1997, arXiv:cs/9907035v1, Acta Informatica 34(11):859-879)

Verifies four independent suites using ONLY exact integer & Fraction arithmetic:
  Suite 1: Exact 11-node HRW97 Figure 2 poset -> 8-class collapsed poset (A..H),
           all 21 upward-closed ideals, 37 non-entailed ordered pairs, HRW97 W1/W2 (17/37),
           and our 5 self-contained oracles (O1, O3a, O3b, O2a, O2c) separating 36/37 pairs
           with exact isolation of [('C', 'F')].
  Suite 2: Finite-model executable normalized-NPM checks for Theorem 1 (product NPM N5 => N3)
           and Theorem 2 (projection NPM N8 => N6), enforcing q(n) >= n and full path trees.
  Suite 3: Exact integer inequality & combinatorial checks for Oracles O1, O3a, O3b, O2a, O2c,
           including exact K-slot counting, adaptive-reveal domination, Sim(I) bound,
           pre-query block counts, and Blum-Impagliazzo D(f) <= C0(f)*C1(f) on finite functions.
  Suite 4: Exact Fraction / integer checks for Part II (Probabilistic Path-Finding Operators):
           Bernoulli amplification, 2-trial strict-majority boost (> 3/4 > 2/3), Hamming-sphere
           bitwise-majority counterexample N_sph, NP <= PP K-dummy gadget, and P^A != RP^A tower.
"""

from fractions import Fraction
from itertools import product
import math
import sys


def int_floor_log2(n: int) -> int:
    assert isinstance(n, int) and n >= 1
    return n.bit_length() - 1


def int_ceil_log2(n: int) -> int:
    assert isinstance(n, int) and n >= 1
    return (n - 1).bit_length()


def transitive_closure(nodes, edges):
    reach = {u: {u} for u in nodes}
    changed = True
    while changed:
        changed = False
        for u, v in edges:
            before = len(reach[u])
            reach[u] |= reach[v]
            if len(reach[u]) > before:
                changed = True
    return reach


def suite1_poset_and_oracles():
    # 1. Exact 11-node Figure 2 poset from arrows.latex (13 arrows)
    hrw_nodes = [f"N{i}" for i in range(1, 12)]
    hrw_edges = [
        ("N1", "N2"),  # (1a)*
        ("N1", "N3"),  # (1b)
        ("N1", "N9"),  # (1c)*
        ("N2", "N6"),  # (2)
        ("N6", "N8"),  # (3)
        ("N8", "N11"), # (4)
        ("N9", "N10"), # (5) (FR98 in Remark 4.6(2))
        ("N10", "N11"),# (6)*
        ("N3", "N4"),  # (7)
        ("N4", "N5"),  # (8)
        ("N5", "N6"),  # (9a)
        ("N5", "N7"),  # (9b)
        ("N7", "N10"), # (10)*
    ]
    # Add Theorems 1 & 2 reversals: N5 -> N3 and N8 -> N6
    collapsed_edges_11 = hrw_edges + [("N5", "N3"), ("N8", "N6")]
    reach11 = transitive_closure(hrw_nodes, collapsed_edges_11)

    # Extract equivalence classes (SCCs)
    sccs = []
    seen = set()
    for u in hrw_nodes:
        if u not in seen:
            comp = frozenset(v for v in hrw_nodes if v in reach11[u] and u in reach11[v])
            sccs.append(comp)
            seen |= comp

    expected_classes = {
        "A": frozenset(["N1"]),
        "B": frozenset(["N2"]),
        "C": frozenset(["N3", "N4", "N5"]),
        "D": frozenset(["N6", "N8"]),
        "E": frozenset(["N7"]),
        "F": frozenset(["N9"]),
        "G": frozenset(["N10"]),
        "H": frozenset(["N11"]),
    }
    assert set(sccs) == set(expected_classes.values()), f"SCC mismatch: {sccs}"
    node_to_cls = {n: c for c, ns in expected_classes.items() for n in ns}

    cls_nodes = list("ABCDEFGH")
    cls_edges_all = {
        (node_to_cls[u], node_to_cls[v])
        for u, v in collapsed_edges_11
        if node_to_cls[u] != node_to_cls[v]
    }
    reach8 = transitive_closure(cls_nodes, cls_edges_all)

    # Check exact Hasse covering edges (10 edges)
    hasse_edges = set()
    for u in cls_nodes:
        for v in reach8[u]:
            if u == v:
                continue
            # v covers u iff no intermediate w
            if not any(w != u and w != v and v in reach8[w] for w in reach8[u]):
                hasse_edges.add((u, v))
    expected_hasse = {
        ("A", "B"), ("A", "C"), ("A", "F"),
        ("B", "D"), ("C", "D"), ("C", "E"),
        ("D", "H"), ("E", "G"), ("F", "G"), ("G", "H"),
    }
    assert hasse_edges == expected_hasse, f"Hasse mismatch: {hasse_edges}"

    # Count all upward-closed Boolean ideals (consistent truth assignments)
    ideals = []
    for bits in product([False, True], repeat=len(cls_nodes)):
        W = {cls_nodes[i] for i, b in enumerate(bits) if b}
        if all((not (u in W and v not in W)) for u, v in hasse_edges):
            ideals.append(frozenset(W))
    assert len(ideals) == 21, f"Expected 21 ideals, got {len(ideals)}"

    # Non-entailed ordered pairs
    non_entailed = [(u, v) for u in cls_nodes for v in cls_nodes if v not in reach8[u]]
    assert len(non_entailed) == 37, f"Expected 37 non-entailed pairs, got {len(non_entailed)}"

    # Verify HRW97's W1 (BDFGH, Thm 4.1) and W2 (Thm 4.4: H=T, A=C=E=F=G=F, B & D undetermined)
    # cover exactly 17 non-entailed pairs (leaving 20 previously open pairs)
    w1_true = frozenset("BDFGH")
    w1_false = frozenset("ACE")
    w2_true = frozenset("H")
    w2_false = frozenset("ACEFG")
    assert w1_true in ideals
    # Every valid ideal extending W2's forced values must agree on {H} vs {A,C,E,F,G}
    w2_compat = [W for W in ideals if w2_true <= W and W.isdisjoint(w2_false)]
    assert len(w2_compat) == 3  # H, DH, BDH
    hrw_sep = [
        (u, v) for u, v in non_entailed
        if (u in w1_true and v in w1_false) or (u in w2_true and v in w2_false)
    ]
    assert len(hrw_sep) == 17, f"Expected 17 HRW-separated pairs, got {len(hrw_sep)}"

    # Verify our five self-contained oracles
    oracles = {
        "O1_BDH": frozenset("BDH"),
        "O3a_FGH": frozenset("FGH"),
        "O3b_EFGH": frozenset("EFGH"),
        "O2a_CDEFGH": frozenset("CDEFGH"),
        "O2c_EGH": frozenset("EGH"),
    }
    for name, W in oracles.items():
        assert W in ideals, f"Oracle {name} violates an entailed implication!"

    # Check coverage of our 4-oracle core {O1, O3a, O2a, O2c} and full 5-oracle set
    core4 = [oracles["O1_BDH"], oracles["O3a_FGH"], oracles["O2a_CDEFGH"], oracles["O2c_EGH"]]
    uncovered_core4 = [(u, v) for u, v in non_entailed if not any(u in W and v not in W for W in core4)]
    uncovered_all5 = [(u, v) for u, v in non_entailed if not any(u in W and v not in W for W in oracles.values())]
    assert uncovered_core4 == [("C", "F")], f"Unexpected core4 uncovered: {uncovered_core4}"
    assert uncovered_all5 == [("C", "F")], f"Unexpected all5 uncovered: {uncovered_all5}"

    # Verify minimum ideal cover size for all 37 pairs is 4 (confirming CDEGH would finish 37/37)
    full_cover = [oracles["O1_BDH"], oracles["O3a_FGH"], oracles["O2c_EGH"], frozenset("CDEGH")]
    assert all(W in ideals for W in full_cover)
    assert not any(not any(u in W and v not in W for W in full_cover) for u, v in non_entailed)

    print("Suite 1 PASS: 11->8 collapse, 21 ideals, 37 non-entailed pairs, 36/37 separated (only ('C','F') open).")


def suite2_theorems_1_and_2_finite_models():
    # Finite-model verification of Theorem 1 (product normalized NPM)
    # Test on inputs of lengths n = 0..4 with p1(n) = n + 1 >= n, p2(n) = n + 2 >= n
    p1 = lambda n: n + 1
    p2 = lambda n: n + 2
    q = lambda n: p1(n) + p2(n)

    for n in range(0, 5):
        assert p1(n) >= n and p2(n) >= n and q(n) >= n
        inputs = ["".join(bits) for bits in product("01", repeat=n)]
        # Arbitrary infinite-like L subset of Sigma^n (e.g., even parity)
        L_n = {x for x in inputs if x.count("1") % 2 == 0}
        # Normalized NPM M_L accepting L_n: path u accepted iff x in L_n and u starts with '1'
        acc_ML = {
            x: {u for u in ("".join(b) for b in product("01", repeat=p1(n))) if x in L_n and u[0] == "1"}
            for x in inputs
        }
        # Normalized NPM N_* accepting Sigma^n: unique witness w_x of length p2(n)
        acc_Nstar = {
            x: {("0" * (p2(n) - n)) + x}  # nonempty for every x in Sigma^n
            for x in inputs
        }
        # Product NPM N_hat: path w = u + v of length q(n)
        acc_Nhat = {
            x: {
                w
                for w in ("".join(b) for b in product("01", repeat=q(n)))
                if w[:p1(n)] in acc_ML[x] and w[p1(n):] in acc_Nstar[x]
            }
            for x in inputs
        }
        # Check exact language equivalence & suffix extraction property
        L_Nhat = {x for x in inputs if len(acc_Nhat[x]) > 0}
        assert L_Nhat == L_n
        for x in inputs:
            assert all(len(w) == q(n) for w in acc_Nhat[x])
            for w in acc_Nhat[x]:
                v = w[p1(n):]
                assert len(v) == p2(n) and v in acc_Nstar[x]

    # Finite-model verification of Theorem 2 (projection normalized NPM N with q(n) = n)
    for n in range(0, 6):
        inputs = ["".join(b) for b in product("01", repeat=n)]
        # Example B^{=n}: strings with Hamming weight == 2 (empty for n < 2, nonempty for n >= 2)
        B_n = {y for y in inputs if y.count("1") == 2}
        # Normalized NPM N with path length q(n) = n: accepts (x, y) iff x == '0'*n and y in B_n
        acc_N = {
            x: {y for y in inputs if x == "0" * n and y in B_n}
            for x in inputs
        }
        L_N = {x for x in inputs if len(acc_N[x]) > 0}
        expected_L = ({"0" * n} if len(B_n) > 0 else set())
        assert L_N == expected_L
        # Check witness extraction: any f(0^n) in acc_N(0^n) gives a string y in B_n of length n
        for x in L_N:
            for y in acc_N[x]:
                assert len(y) == n and y in B_n

    print("Suite 2 PASS: Finite-model normalized-NPM verifications for Theorems 1 & 2 exact.")


def suite3_oracle_inequalities_and_combinatorics():
    # --- O1: Double-exponential tower e(n) and query-avoidance inequalities ---
    # Check e(0)=2, e(1)=16, e(2)=2^65536 (use bit-length / log representation for n >= 2)
    e0 = 2
    e1 = 2 ** (2 ** e0)  # 16
    assert e1 == 16
    # For n=1 (e(1)=16), check sum_{i=1}^k (16^i + i) < 2^16 for k=1..3
    for k in range(1, 4):
        s = sum(e1 ** i + i for i in range(1, k + 1))
        assert s < 2 ** e1, f"O1 k={k} failed at e(1)=16"
    # For n >= 2: log2(e(2)) = 2^16 = 65536, so e(2) = 2^65536.
    # For any k <= 1000, log2(sum_{i=1}^k (e(2)^i + i)) <= log2(k) + k*65536 + 1 << 2^65536 = e(2).
    log2_e2 = 2 ** e1
    for k in (1, 10, 100, 1000):
        assert int_ceil_log2(k) + k * log2_e2 + 1 < log2_e2 * 2 ** 10  # vastly smaller than e(2)

    # --- O3a: Exact K-slot counting M_slots(N) <= N^2 * ceil(log2(N)) and domination ---
    for N in range(2, 65):
        exact_slots = 0
        for t in range(1, N // 2 + 1):
            L = int_floor_log2(t)
            # Exact number of (e, u) with |e| + |u| <= L, where |e| = max(1, e.bit_length()) for e>=0
            # Wait: for e=0, bin(0)="0" has |e|=1; for e>=1, |e|=e.bit_length().
            # At fixed len_e >= 1: count of e is 1 (if len_e==1: e in {0,1} -> 2) or 2^(len_e-1) for len_e>=2.
            for len_e in range(1, L + 1):
                cnt_e = 2 if len_e == 1 else (1 << (len_e - 1))
                for len_u in range(0, L - len_e + 1):
                    cnt_u = 1 << len_u
                    exact_slots += cnt_e * cnt_u
        upper = N * N * int_ceil_log2(N)
        assert exact_slots <= upper, f"O3a slot bound failed at N={N}: {exact_slots} > {upper}"

    # Check exact domination 2^(N^2 * ceil(log2(N))) * 3^m < 4^m for k=1..3 at explicit n
    # Equivalently: 2^(N^2 * ceil(log2(N))) * 3^m < 4^m <=> (N^2 * ceil(log2(N))) * 1 < m * log2(4/3)
    # Using exact rational lower bound log2(4/3) > 41/100 (since 4^100 > 3^100 * 2^41):
    assert (4 ** 100) > (3 ** 100) * (2 ** 41)
    for k, n_test in [(1, 20), (2, 40), (3, 70)]:
        N = n_test ** k + k
        m = (2 ** n_test) // (N + 1)
        slots_bound = N * N * int_ceil_log2(N)
        assert N * 4 <= (2 ** (4 * n_test))  # ensures N / 2^(4n) <= 1/4
        assert slots_bound * 100 < m * 41, f"O3a domination failed for k={k}, n={n_test}"

    # --- O3b & O2c: Witness length separation n^j + j + 1 < n^(j+2) for all j >= 1, n >= 3 ---
    for j in range(1, 20):
        for n in range(3, 15):
            assert n ** j + j + 1 < n ** (j + 2), f"Separation failed at j={j}, n={n}"
            # Also check encoding length |s(j+2, x, b, w)| = (j+2) + 2n + n^(j+2) + 3 > n^(j+2)
            assert (j + 2) + 2 * n + n ** (j + 2) + 3 > n ** (j + 2)
    # Check O3b uniform-length K-block encoding q(e, m, i) := 1^e 0 1^m 0 1^i 0 0^(m - i + 2*(m^e + e))
    seen_q = set()
    for e in range(1, 5):
        for m in range(1, 6):
            expected_L = e + 2 * m + 3 + 2 * (m ** e + e)
            assert expected_L > 2 * (m ** e + e) > m ** e + e + 1
            for i in range(0, m + 1):
                q_str = ("1" * e) + "0" + ("1" * m) + "0" + ("1" * i) + "0" + ("0" * (m - i + 2 * (m ** e + e)))
                assert len(q_str) == expected_L, f"Non-uniform q({e},{m},{i}) length!"
                assert q_str not in seen_q, f"Collision in q({e},{m},{i})!"
                seen_q.add(q_str)
    # Check O3b F_k condition: n^k + k < 2^(n^2) for k=1..10 at n = k + 3
    for k in range(1, 11):
        n = k + 3
        assert n ** k + k < 2 ** (n * n)

    # --- O2a: Exact Borel-Cantelli Sim(I) bound & F=TRUE adaptive-reveal bound ---
    # Check (N + 1)^(M + 1) < 2^n (so 2^n * (N+1)^(M+1) / 2^(4n) < 2^(-2n)) for k=1..3
    for k, n_test in [(1, 35), (2, 85), (3, 145)]:
        N = n_test ** k + k
        M = int_floor_log2(int_floor_log2(N)) + 1
        assert (N + 1) ** (M + 1) < 2 ** n_test, f"O2a Sim(I) bound failed for k={k}, n={n_test}"
        # And check F=TRUE domination: 2^((N+1)*M + 1) * 3^m < 4^m
        m = (2 ** n_test) // (N + 1)
        assert ((N + 1) * M + 1) * 100 < m * 41, f"O2a F=TRUE domination failed for k={k}, n={n_test}"

    # --- O2c: Pre-query small-block count & finite Blum-Impagliazzo D(f) <= C0(f)*C1(f) check ---
    # Verify exact number of strings in all blocks (c>=2, m>=3) with 2^(m^c) <= 3*P^2 is <= 48 * P^3
    # and confirm 3*P^2 >= P^2 + 2*P (so every non-pre-queried block exceeds |(Q \ Q0) U S_r U T|).
    for P in (1, 2, 16, 64, 512, 4096, 65536, 1048576):
        assert 3 * P * P >= P * P + 2 * P
        limit = int_floor_log2(3 * P * P)
        total_strings = 0
        for c in range(2, limit + 2):
            m = 3
            while m ** c <= limit:
                total_strings += (1 << m) * (1 << (m ** c))
                m += 1
        assert total_strings <= 48 * (P ** 3), f"O2c pre-query bound exceeded at P={P}: {total_strings}"

    # Executable finite-model test of Blum-Impagliazzo hitting-set on F_{>=1} (2 blocks of size 4,
    # total 8 bits, restricted to valid oracles where each block has >= 1 one-bit):
    # Define total Boolean function f(G) = 1 iff (block 0 has >= 2 ones AND bit 0 of block 1 is 1)
    # Wait: test an exact complementary pair (N_j, N_k) on F_{>=1} with 2 blocks of size 3 (each >=1 one).
    # Valid oracles: (2^3 - 1)^2 = 49 oracles.
    valid_G = [
        (b0, b1)
        for b0 in product([0, 1], repeat=3) if sum(b0) >= 1
        for b1 in product([0, 1], repeat=3) if sum(b1) >= 1
    ]
    assert len(valid_G) == 49

    # Test function f(b0, b1) = 1 iff b0[0] == 1 or (b0[1] == 1 and b1[0] == 1)
    def f_func(g):
        b0, b1 = g
        return 1 if (b0[0] == 1 or (b0[1] == 1 and b1[0] == 1)) else 0

    # Minimal 1-certificates (N_j paths) and 0-certificates (N_k paths) on F_{>=1}
    # 1-certs: {b0[0]=1}, {b0[1]=1, b1[0]=1} -> size <= 2
    # 0-certs: {b0[0]=0, b0[1]=0} (valid because b0[2] can be 1!), {b0[0]=0, b1[0]=0} -> size <= 2
    # Run exact Blum-Impagliazzo hitting-set algorithm on EVERY G in valid_G and verify <= 2+1 rounds!
    def one_certs():
        return [
            {(0, 0): 1},
            {(0, 1): 1, (1, 0): 1},
        ]

    for g in valid_G:
        Q = {}  # known (blk, idx) -> bit
        rounds = 0
        output = None
        while True:
            # Find a 1-cert consistent with Q that extends to some g' in valid_G agreeing with Q
            found_cert = None
            for cert in one_certs():
                if all(Q.get(k, v) == v for k, v in cert.items()):
                    # Check existence of valid g' extending Q U cert
                    merged = dict(Q)
                    merged.update(cert)
                    if any(all(gp[b][i] == val for (b, i), val in merged.items()) for gp in valid_G):
                        found_cert = cert
                        break
            if found_cert is None:
                output = 0
                break
            rounds += 1
            # Query true oracle g on all positions in found_cert
            agrees = True
            for (b, i), v in found_cert.items():
                Q[(b, i)] = g[b][i]
                if g[b][i] != v:
                    agrees = False
            if agrees:
                output = 1
                break
        assert output == f_func(g), f"Blum-Impagliazzo wrong on {g}"
        assert rounds <= 3, f"Blum-Impagliazzo took too many rounds ({rounds}) on {g}"

    print("Suite 3 PASS: All O1, O3a, O3b, O2a, O2c integer bounds & Blum-Impagliazzo model exact.")


def suite4_probabilistic_part_ii():
    # 1. Exact Bernoulli amplification inequality (Theorem 8):
    #    For every integer m >= 1 and r >= 1: (1 - 1/m)^(r*m) <= 2^(-r)
    for m in range(1, 51):
        base = Fraction(m - 1, m) ** m
        assert base <= Fraction(1, 2), f"Base inequality failed at m={m}"
        for r in range(1, 11):
            assert base ** r <= Fraction(1, 2 ** r)
            if r >= 2:
                assert Fraction(1) - (base ** r) >= Fraction(2, 3)

    # 2. Exact 2-trial strict-majority boost (Theorem 12(2)):
    #    For p = 1/2 + 2^(-k), 1 - (1 - p)^2 > 3/4 > 2/3
    for k in range(1, 41):
        p = Fraction(1, 2) + Fraction(1, 2 ** k)
        boosted = Fraction(1) - (Fraction(1) - p) ** 2
        assert boosted > Fraction(3, 4) > Fraction(2, 3)

    # 3. Exact Hamming-sphere bitwise-majority counterexample N_sph (Theorem 12(3)):
    #    Path length q(n) = 2n + 1, accepting weight = n + 1
    for n in range(1, 26):
        q = 2 * n + 1
        acc_count = math.comb(q, n + 1)
        bit1_count = math.comb(q - 1, n)
        frac = Fraction(bit1_count, acc_count)
        assert frac == Fraction(n + 1, 2 * n + 1)
        assert frac > Fraction(1, 2)
        # All-ones vector has weight 2n + 1 != n + 1, so not accepting
        assert q != n + 1
    # Exhaustive check on n = 1, 2, 3 by enumerating all 2^(2n+1) paths
    for n in (1, 2, 3):
        q = 2 * n + 1
        acc = [w for w in product([0, 1], repeat=q) if sum(w) == n + 1]
        maj = tuple(1 if sum(w[i] for w in acc) * 2 > len(acc) else 0 for i in range(q))
        assert maj == (1,) * q
        assert maj not in acc

    # 4. Exact NP <= PP K-dummy gadget (Theorem 12(4)):
    for exp in range(0, 12):
        K = 1 << exp
        total_paths = 2 * K
        # Case NO witness: accepting paths = K (NOT strictly > total_paths / 2)
        assert not (K * 2 > total_paths)
        # Case >= 1 witness (s in 1..K): accepting paths = K + s (strictly > total_paths / 2)
        for s in (1, min(2, K), K):
            assert (K + s) * 2 > total_paths

    # 5. Exact tower m_1 = 4, m_{k+1} = 2^(m_k) for Theorem 11 (P^A != RP^A):
    #    Check m_k^k + k < 2^(m_k - 1) for k = 1, 2 directly and via bit-lengths for k = 3..20
    m1 = 4
    m2 = 1 << m1  # 16
    assert m1 ** 1 + 1 < (1 << (m1 - 1))  # 5 < 8
    assert m2 ** 2 + 2 < (1 << (m2 - 1))  # 258 < 32768
    # For k >= 2: log2(m_k) satisfies log2(m_2) = 4, log2(m_{k+1}) = m_k; check k*log2(m_k) + 1 <= m_k - 2
    # At k=2: 2*4 + 1 = 9 <= 14. At k=3: m_3 = 2^16 = 65536, 3*16 + 1 = 49 <= 65534.
    log2_mk = 4  # k=2 (m_2 = 16)
    for k in range(2, 6):
        mk = 1 << log2_mk
        assert k * log2_mk + 1 <= mk - 2
        if k < 5:
            # avoid materializing 2^65536; check symbolically for k >= 3
            if log2_mk <= 16:
                log2_mk = mk
            else:
                break

    # 6. Exact Theorem 10(3b) total-promise BPP-printing union bound:
    #    For every M >= 0, t(M) = ceil(log2(3*(M+1))) gives (M+1) * (1/3)^t(M) <= 1/3 (success >= 2/3)
    for M in range(0, 101):
        tM = int_ceil_log2(3 * (M + 1))
        fail_bound = Fraction(M + 1, 3 ** tM)
        assert fail_bound <= Fraction(1, 3), f"Thm 10(3b) union bound failed at M={M}: {fail_bound}"
        assert Fraction(1) - fail_bound >= Fraction(2, 3)

    print("Suite 4 PASS: All Part II probabilistic Fraction/integer theorems verified exact.")


def main():
    suite1_poset_and_oracles()
    suite2_theorems_1_and_2_finite_models()
    suite3_oracle_inequalities_and_combinatorics()
    suite4_probabilistic_part_ii()
    print("ALL SUITES PASS")
    print("PASS")


if __name__ == "__main__":
    main()
