"""Independent from-scratch exact-arithmetic verifier for ECCC TR10-163 Open Problem 2:
Recursive oracle A where NEXP^A has a sparse <=_T^{P,A}-selfreducible hard set S.

Written directly from TR10-163 Def. 2.1, Lem. 3.6, OP 2 and PROOF.md without
reading verify.py. Strictly zero floating point and zero true division (pure int).
"""

from __future__ import annotations

import itertools
import random
from typing import Dict, List, Set, Tuple


def eval_Sm(m: int, input_bits: Dict[Tuple[str, int], int]) -> Tuple[Dict[str, int], Dict[str, int], int]:
    """Build and evaluate S_m exactly from PROOF.md §1.

    Inputs: (u, leaf_idx) for u in Sigma^{<=m}, leaf_idx in 0..2^m - 1.
    Returns (e_vals, g_vals, total_1_gates).
    """
    all_u = [
        "".join(bits)
        for length in range(m + 1)
        for bits in itertools.product("01", repeat=length)
    ]
    e_vals: Dict[str, int] = {}
    ones = 0
    num_leaves = 1 << m
    for u in all_u:
        # Depth-m complete binary OR-tree over 2^m leaves
        layer = [input_bits.get((u, idx), 0) for idx in range(num_leaves)]
        ones += sum(layer)
        while len(layer) > 1:
            layer = [layer[2 * i] | layer[2 * i + 1] for i in range(len(layer) // 2)]
            ones += sum(layer)
        e_vals[u] = layer[0]
    g_vals: Dict[str, int] = {}
    for u in all_u:
        val = 1 if e_vals[u] == 0 else 0
        for pref_len in range(len(u)):
            if g_vals[u[:pref_len]] == 1:
                val = 0
                break
        g_vals[u] = val
        ones += val
    return e_vals, g_vals, ones


def test_lemma1_exact() -> None:
    rng = random.Random(10163)
    for m in (2, 3, 4):
        leaves_m = ["".join(bits) for bits in itertools.product("01", repeat=m)]
        all_u = ["".join(bits) for l in range(m + 1) for bits in itertools.product("01", repeat=l)]
        all_inputs = [(u, idx) for u in all_u for idx in range(1 << m)]
        # Test tiny output sets O (exhaustive for m=2, sampled for m=3,4)
        if m == 2:
            O_list = [set(c) for r in range(1 << (m - 1)) for c in itertools.combinations(leaves_m, r)]
        else:
            O_list = [set(rng.sample(leaves_m, rng.randrange(1 << (m - 1)))) for _ in range(12)]
        for O in O_list:
            # Find sibling pair {p0, p1} disjoint from O
            pair = None
            for p_tup in itertools.product("01", repeat=m - 1):
                p = "".join(p_tup)
                if (p + "0") not in O and (p + "1") not in O:
                    pair = (p, p + "0", p + "1")
                    break
            assert pair is not None
            p, v, w = pair
            anc_p = [p[:k] for k in range(m)]
            assert len(anc_p) == m
            # Random small I (|I| < 2^m)
            I_sz = rng.randrange(1 << m)
            I = set(rng.sample(all_inputs, I_sz))
            P = set()
            for a in anc_p:
                cands = [(a, idx) for idx in range(1 << m) if (a, idx) not in I]
                assert cands
                P.add(rng.choice(cands))
            assert len(P) == m and not (P & I)
            # Check (1): 1_P
            inp_P = {x: 1 for x in P}
            _, gv, ones = eval_Sm(m, inp_P)
            assert {u for u in leaves_m if gv[u] == 1} == {v, w}
            assert ones == (m + 1) ** 2, (m, ones)
            # Random small J >= I (|J| < 2^m)
            rem = [x for x in all_inputs if x not in I]
            add_sz = rng.randrange((1 << m) - I_sz)
            J = I | set(rng.sample(rem, add_sz))
            q_cands = [(w, idx) for idx in range(1 << m) if (w, idx) not in J]
            assert q_cands
            q = rng.choice(q_cands)
            assert q not in P and q not in J
            # Check (2): 1_{P u Q}
            inp_PQ = dict(inp_P)
            inp_PQ[q] = 1
            _, gv2, ones2 = eval_Sm(m, inp_PQ)
            assert {u for u in leaves_m if gv2[u] == 1} == {v}
            assert ones2 == (m + 1) ** 2 + m, (m, ones2)
    print("  [OK] Lemma 1 exact Sm outputs & 1-gate counts (m+1)^2, (m+1)^2+m for m=2,3,4")


def test_parameter_inequalities() -> None:
    for n in range(4, 201):
        assert n * (1 << (2 * n)) < (1 << (4 * n - 1))            # tiny O_i
        assert (n + 1) * (1 << (2 * n)) + 4 * n < (1 << (4 * n))   # small J
        assert (n + 1) * (1 << (2 * n)) < (1 << (3 * n))           # m_{2n} dodging
        # |w_{2n+1}| = 1 + 3 * sum_{k=4}^n k
        w_len = 1 + 3 * (n - 3) * (n + 4) // 2
        assert 2 * w_len + 1 > 6 * n                               # Claim 1 length bound
        # Gate count <= 2^(9n+2) and code fits in 11n < 12n bits
        gates = (n + 2) * ((1 << (4 * n + 1)) - 1) * (1 << (4 * n + 1)) + ((1 << (4 * n + 1)) - 1)
        assert gates <= (1 << (9 * n + 2))
        assert 9 * n + 2 <= 11 * n
        # Census polynomial identity
        assert (n + 2) * ((4 * n + 1) ** 2 + 4 * n) + (4 * n + 1) == 16 * n**3 + 44 * n**2 + 29 * n + 3
        # Depth formula
        assert (n + 2) * (8 * n + 2) + 4 * n == 8 * n**2 + 22 * n + 4
        # Substage n+2 binary-search upper bound invariant: T_0=0, 2^(n+1)-1 >= 2^n
        assert (1 << (n + 1)) - 1 >= (1 << n)
    print("  [OK] All parameter, sparsity, depth, cone-length, and bit-width inequalities (n=4..200)")


def test_binary_search_simulation() -> None:
    # Verify exact binary-search invariant Claims 2 on ALL possible true sizes K in 0..2^n for n=1..7!
    for n in range(1, 8):
        for K_true in range((1 << n) + 1):
            T = 0
            for i in range(1, n + 2):
                theta = T + (1 << (n + 1 - i))
                if K_true >= theta:
                    T = theta  # Case 2
                # invariant: K_true <= T + 2^(n+1-i) - 1
                assert T <= K_true <= T + (1 << (n + 1 - i)) - 1
            assert T == K_true
    print("  [OK] Binary-search locking invariant exact across all K in 0..2^n (n=1..7)")


def main() -> None:
    print("Running check-1 independent verifier for ECCC TR10-163 Open Problem 2...")
    test_lemma1_exact()
    test_parameter_inequalities()
    test_binary_search_simulation()
    print("PASS")


if __name__ == "__main__":
    main()
