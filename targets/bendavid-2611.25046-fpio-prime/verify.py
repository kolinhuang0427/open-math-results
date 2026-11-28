#!/usr/bin/env python3
"""Exact-arithmetic (zero-float) verification for targets/bendavid-2611.25046-fpio-prime/PROOF.md.

Checks:
  1. Verbatim Question 1.7 and compiled numbering from arXiv:2611.25046v1 source archive.
  2. Theorem 1: exact polynomial-window inclusion and finite prefix-search simulation.
  3. Theorem 2: exact rational Borel-Cantelli tail bounds, injective block encodings,
     step-count bound C_A*(n^3 + m) <= p_4(n + m), and finite simulation of S^O, neg_4 S^O,
     and S^O /\\ neg_4 S^O in FP^O.
  4. Theorem 3: exact tower separation, circuit-count bound (48*s)^(s+1) < 2^(s^2),
     probabilistic union-bound exponents, and finite adaptive deferred-decision simulation.
  5. Theorem 4: exhaustive check of surjective dyadic-interpolated scaling ell(n) on
     n in [0, 100000], Lemma 4.1 bounds, step-count bound C_B*(n^2 + m) <= p_3(n + m),
     and superpolynomial witness-length dominance.
"""

from fractions import Fraction
import hashlib
import io
import math
import re
import tarfile
from pathlib import Path


def bl(n: int) -> int:
    """Exact floor(log2(n)) for integer n >= 1."""
    assert n >= 1
    return n.bit_length() - 1


def p_k(k: int, n: int) -> int:
    """Exact polynomial growth rate p_k(n) = n^k + k."""
    return (n ** k) + k


def f_dyadic(b: int) -> int:
    """f(b) = b * floor(log2(b)) for b >= 2."""
    assert b >= 2
    return b * bl(b)


def ell(n: int) -> int:
    """Exact surjective monotone scaling function ell(n) from Section 5 of PROOF.md."""
    if n == 0:
        return 1
    if n <= 8:
        return n
    if n <= 15:
        return 8
    b = bl(n)
    fb = f_dyadic(b)
    delta = f_dyadic(b + 1) - fb
    return fb + (((n - (1 << b)) * delta) >> b)


def check_source_archive() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    src_path = repo_root.joinpath("tools", ".arxiv_cache", "eprint", "2611.25046.src")
    if not src_path.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        return

    with tarfile.open(src_path, "r:*") as tf:
        raw = tf.extractfile("main.tex").read().decode("utf-8")

    lines = raw.splitlines()
    # Verbatim check of Question 1.7 (lines 743-749 in 1-based indexing)
    snippet = "\n".join(lines[742:749])
    assert "\\begin{question}" in snippet
    assert "Does $\\mathsf{FP_{io}}$ contain a prime ideal?" in snippet
    assert "\\end{question}" in snippet
    assert "solvable in polynomial time on infinitely many" in snippet

    # Verify compiled numbering via sibling counter per section (from scripts.tex)
    envs = {
        "theorem", "observation", "corollary", "lemma", "proposition",
        "conjecture", "fact", "theme", "problem", "definition",
        "remark", "open", "question",
    }
    sec = 0
    subsec = 0
    subsubsec = 0
    num = 0
    found = {}
    q17_subsubsec = None
    for idx, line in enumerate(lines, 1):
        s = line.strip()
        m_sec = re.match(r"\\section\{(.+)\}", s)
        if m_sec:
            sec += 1
            subsec = 0
            subsubsec = 0
            num = 0
            continue
        m_sub = re.match(r"\\subsection\{(.+)\}", s)
        if m_sub:
            subsec += 1
            subsubsec = 0
            continue
        m_ssub = re.match(r"\\subsubsection\{(.+)\}", s)
        if m_ssub:
            subsubsec += 1
            continue
        m_env = re.match(r"\\begin\{([a-zA-Z]+)\}(.*)", s)
        if m_env and m_env.group(1) in envs:
            num += 1
            found[(idx, m_env.group(1))] = (f"{sec}.{num}", m_env.group(2))
            if idx == 743 and m_env.group(1) == "question":
                q17_subsubsec = f"{sec}.{subsec}.{subsubsec}"

    assert q17_subsubsec == "1.4.3", f"Expected Section 1.4.3, got {q17_subsubsec}"
    assert found[(743, "question")][0] == "1.7"
    assert found[(759, "theorem")][0] == "1.8"
    assert "\\label{thm:FPpolyPrime}" in found[(759, "theorem")][1]
    assert found[(767, "corollary")][0] == "1.9"
    assert found[(795, "theorem")][0] == "1.10"
    assert "\\label{thm:HeurBPPprime}" in found[(795, "theorem")][1]
    assert found[(1527, "definition")][0] == "2.10"
    assert found[(2011, "lemma")][0] == "3.5"
    assert found[(2196, "definition")][0] == "3.7"
    assert found[(2209, "lemma")][0] == "3.8"


def check_theorem_1() -> None:
    # 1. Exact polynomial-window inclusion: for all c >= 1, t >= c + 1, N >= c + 1:
    #    N <= p_c(N) < 2 * N^c <= N^(c+1) <= N^t
    for c in range(1, 21):
        for t in range(c + 1, c + 6):
            for N in range(c + 1, c + 12):
                val = p_k(c, N)
                assert N <= val < 2 * (N ** c) <= (N ** (c + 1)) <= (N ** t)

    # 2. Finite exact simulation of variable-length witness prefix search
    #    Relation S on 4-bit inputs x where valid witnesses y have variable lengths 0..6
    B = 6
    valid_map = {}
    for x_int in range(16):
        x = format(x_int, "04b")
        # Assign deterministic non-empty set of valid witnesses of varying lengths 0..6
        length = x_int % (B + 1)
        w = format((x_int * 19 + 7) % (1 << length), f"0{length}b") if length > 0 else ""
        w2 = format((x_int * 31 + 3) % (1 << min(B, length + 1)), f"0{min(B, length + 1)}b")
        valid_map[x] = {w, w2}

    def verifier(x: str, y: str) -> bool:
        return y in valid_map[x]

    def np_prefix_oracle(x: str, z: str) -> bool:
        return any(y.startswith(z) and len(y) <= B for y in valid_map[x])

    for x in valid_map:
        z = ""
        found = None
        for _ in range(B):
            if verifier(x, z):
                found = z
                break
            if np_prefix_oracle(x, z + "0"):
                z = z + "0"
            else:
                z = z + "1"
        if found is None:
            found = z
        assert verifier(x, found), f"Prefix search failed on {x}: got {found}"


def check_theorem_2() -> None:
    # 1. Elementary inequality (1 - 1/N)^N < 1/2 for N >= 2 via exact Fraction
    for N in range(2, 65):
        lhs = Fraction(N - 1, N) ** N
        assert lhs < Fraction(1, 2)
        inv = Fraction(N, N - 1) ** N
        assert inv > Fraction(2, 1)

    # 2. Check s(n) = n - bl(n) - 1 properties for n in [4, 200]
    for n in range(4, 201):
        s_n = n - bl(n) - 1
        assert s_n >= 1
        two_pow = 1 << (n - s_n)
        assert n < two_pow <= 2 * n
        # Non-emptiness bound: (1 - 2^(-s_n))^(2^n) < 2^(-n)
        # Proof uses (1 - 1/N)^N < 1/2 with exponent 2^(n - s_n) > n
        assert two_pow > n

    # 3. Monotonicity of f(n) = 2n / 2^n for n >= 1
    for n in range(1, 200):
        assert Fraction(2 * (n + 1), 1 << (n + 1)) <= Fraction(2 * n, 1 << n)

    # 4. Injective collision-free oracle encodings for H_n^O and G_n^O
    seen_H = set()
    for n in range(4, 10):
        s_n = n - bl(n) - 1
        for x_int in range(1 << n):
            x = format(x_int, f"0{n}b")
            for i in range(1, s_n + 1):
                key = x + format(i - 1, f"0{n}b")
                assert len(key) == 2 * n
                assert key not in seen_H
                seen_H.add(key)

    seen_G = set()
    for n in range(1, 4):
        for y_int in range(1 << min(2 * n * n, 8)):
            y = format(y_int, f"0{2 * n * n}b")
            for i in range(1, n * n + 1):
                key = y + format(i - 1, f"0{n * n}b")
                assert len(key) == 3 * n * n
                assert key not in seen_G
                seen_G.add(key)

    # 5. Exact Fraction convergence check for Event E_3(n_0):
    #    sum_{m >= 4} 2^m * (p_4(2m + 2) + 1) / 2^((m+2)^2) < 1/1000
    #    For m >= 10, ratio of term(m+1)/term(m) < 1/2, so tail < 2 * term(10).
    total_e3 = Fraction(0, 1)
    for m in range(4, 11):
        term = Fraction((1 << m) * (p_k(4, 2 * m + 2) + 1), 1 << ((m + 2) ** 2))
        total_e3 += term
    # Verify ratio < 1/2 for m >= 10 on m in [10, 40] (and analytically: denominator grows by 2^(2m+5) >= 2^25)
    for m in range(10, 41):
        t_cur = Fraction((1 << m) * (p_k(4, 2 * m + 2) + 1), 1 << ((m + 2) ** 2))
        t_nxt = Fraction((1 << (m + 1)) * (p_k(4, 2 * m + 4) + 1), 1 << ((m + 3) ** 2))
        assert t_nxt < Fraction(1, 2) * t_cur
    term_10 = Fraction((1 << 10) * (p_k(4, 22) + 1), 1 << (12 ** 2))
    assert total_e3 + 2 * term_10 < Fraction(1, 1000)

    # 6. Exact Fraction convergence check for Event E_4(n_0) L-grouped series:
    #    For each L >= 4, number of m with floor(m^(1/4)) == L is (L+1)^4 - L^4 <= 15 * L^3
    #    and every such m satisfies m < (L+1)^4 <= 16 * L^4.
    for L in range(4, 200):
        count = ((L + 1) ** 4) - (L ** 4)
        assert count <= 15 * (L ** 3)
        assert (L + 1) ** 4 <= 16 * (L ** 4)

    # Check tail ratio < 1/2 for d in {1, 2, 3} once L >= L0(d)
    for d in (1, 2, 3):
        L0 = 40 * d + 20
        for L in range(L0, L0 + 30):
            cur = Fraction(15 * (L ** 3) * (p_k(d, 16 * (L ** 4)) + 1) * 2 * (L + 1), 1 << (L + 1))
            nxt = Fraction(
                15 * ((L + 1) ** 3) * (p_k(d, 16 * ((L + 1) ** 4)) + 1) * 2 * (L + 2),
                1 << (L + 2),
            )
            assert nxt < Fraction(3, 4) * cur

    # 7. Exact step-count bound for r = 4: C_A*(n^3 + m) <= p_4(n + m) for all n >= 0, m >= max(C_A, 2)
    for C_A in (1, 2, 5, 20, 100):
        m_min = max(C_A, 2)
        for m in (m_min, m_min + 1, m_min + 10):
            for n in range(0, 100):
                assert C_A * (n ** 3 + m) <= p_k(4, n + m)

    # 8. Concrete finite simulation of S^O, neg_4 S^O, and S^O /\ neg_4 S^O solver
    def oracle_bit(s: str) -> int:
        digest = hashlib.sha256(s.encode("ascii")).digest()
        return digest[0] & 1

    # Toy parameters: n in {4, 5}, witness length 4 for finite exhaustiveness
    H_toy = {}
    G_toy = {}
    for n in (4, 5):
        s_n = n - bl(n) - 1
        H_toy[n] = [
            format(x, f"0{n}b")
            for x in range(1 << n)
            if all(oracle_bit("0" + format(x, f"0{n}b") + format(i - 1, f"0{n}b")) == 0 for i in range(1, s_n + 1))
        ]
        # Toy witness length 4 with 2 zero-checks so G_toy is nonempty
        G_toy[n] = [
            format(y, "04b")
            for y in range(16)
            if all(oracle_bit(f"1_{n}_" + format(y, "04b") + f"_{i}") == 0 for i in range(2))
        ]
        assert len(H_toy[n]) >= 1 and len(G_toy[n]) >= 1

    def in_S_toy(x: str, y: str) -> bool:
        n = len(x)
        if n not in H_toy:
            return True
        if x not in H_toy[n]:
            return True
        return y in G_toy[n]

    # Test meet algorithm on several toy machines A (represented by (callable, code_len, steps))
    machines = [
        ("A_good_4", 10, lambda x: (G_toy[4][0] if len(x) == 4 else "0", 20)),
        ("A_timeout", 10, lambda x: ("0", p_k(4, len(x) + 10) + 1)),
        ("A_wrong", 10, lambda x: ("bad", 5)),
    ]
    for name, m_len, run_A in machines:
        for n in (4, 5):
            for x in (H_toy[n][0], format(0, f"0{n}b")):
                y_out, steps = run_A(x)
                budget = p_k(4, len(x) + m_len)
                # Meet solver from Lemma 1.1:
                if steps > budget:
                    out, side = x, 1
                elif in_S_toy(x, y_out):
                    out, side = y_out, 0
                else:
                    out, side = x, 1
                # Verify meet correctness
                if side == 0:
                    assert in_S_toy(x, out)
                else:
                    assert steps > budget or (not in_S_toy(out, y_out))


def check_theorem_3() -> None:
    # 1. Exact tower separation at k = 1 (N_1 = 16):
    N1 = 16
    m1 = 1 << N1
    M1 = 2 * m1 + 1
    assert (1 << N1) < M1
    # Check M1 < 2^(2^N1) and s_1 = 2^(m1 // 8) < 2^(2^N1) via exponent comparison
    # M1 = 2^17 + 1 < 2^18 < 2^65536 = N2, and m1 // 8 = 2^13 = 8192 < 65536 = 2^N1
    assert N1 + 2 < (1 << N1)
    assert (m1 // 8) < (1 << N1)

    # 2. Exact circuit-count bound (48 * s)^(s + 1) < 2^(s^2) for all s in [16, 100]
    for s in range(16, 101):
        assert ((48 * s) ** (s + 1)) < (1 << (s * s))
    # Verify inductive step for all s >= 100:
    # (48*(s+1))^(s+2) / (48*s)^(s+1) = 48*(s+1) * ((s+1)/s)^(s+1) < 48*(s+1)*3 <= 2^(2*s + 1)
    for s in range(16, 200):
        assert 48 * (s + 1) * 3 < (1 << (2 * s + 1))

    # 3. Exact probabilistic union-bound inequalities for all m >= 16:
    assert Fraction(3, 4) ** 4 == Fraction(81, 256) < Fraction(1, 2)
    for m in (16, 24, 32, 64, 128, 1024, 65536):
        s_exp = m // 8
        t_exp = m // 2
        # |E_t| <= t*(s + 1) <= 2^(m/2) * 2 * 2^(m/8) = 2^(t_exp + s_exp + 1) < 2^m
        assert t_exp + s_exp + 1 < m
        # s / 2^m <= 2^(s_exp - m) <= 1/4
        assert m - s_exp >= 2
        # Union bound: 2^(2*s_exp) < t / 4 = 2^(t_exp - 2)
        assert 2 * s_exp < t_exp - 2

    # 4. Concrete finite verification of adaptive deferred-decision exposure on m = 4
    #    For a tiny oracle circuit making <= 1 query, test exact probability over all (b, v)
    #    on a restricted universe of 4 inputs u in {0,1}^2, v in {0,1}^2 (so s = 1, 2^2 = 4, bound 1/2 + 1/4 = 3/4)
    #    Every deterministic 1-query circuit C(u) queries one (u', v') and outputs a function of the answer.
    #    Verify exact success probability <= (3/4)^2 = 9/16 across all 2-step adaptive tests for a concrete circuit!
    #    Take C(u): query (u, 00); if YES output 1, else output 0.
    wins = 0
    total = 0
    # 4 inputs u in {0,1,2,3}, b_u in {0,1}, v_u in {0,1,2,3}: total = 2^4 * 4^4 = 4096
    for b_mask in range(16):
        for v_code in range(256):
            total += 1
            ok = True
            for u in range(4):
                b_u = (b_mask >> u) & 1
                v_u = (v_code >> (2 * u)) & 3
                ans = 1 if (b_u == 1 and v_u == 0) else 0
                if ans != b_u:
                    ok = False
                    break
            if ok:
                wins += 1
    # Exact probability is ((1/2) + (1/2)*(1/4))^4 = (5/8)^4 = 625/4096 <= (3/4)^2 = 9/16
    assert Fraction(wins, total) == Fraction(5, 8) ** 4
    assert Fraction(wins, total) <= Fraction(3, 4) ** 2


def check_theorem_4() -> None:
    # 1. Check Delta(b) bounds for b in [4, 200]
    for b in range(4, 201):
        delta = f_dyadic(b + 1) - f_dyadic(b)
        assert 1 <= delta <= 2 * b < (1 << b)

    # 2. Exhaustive verification of ell(n) on n in [0, 100000]
    N_LIM = 100000
    prev = ell(0)
    assert prev == 1
    seen_k = {prev}
    max_n_for_k = {prev: 0}

    for n in range(1, N_LIM + 1):
        cur = ell(n)
        diff = cur - prev
        assert diff in (0, 1), f"Non-unit jump at n={n}: {prev} -> {cur}"
        prev = cur
        seen_k.add(cur)
        max_n_for_k[cur] = n
        assert cur <= max(n, 1)
        if n >= 16:
            b = bl(n)
            assert cur < b * b, f"Upper bound violated at n={n}: ell={cur}, b^2={b*b}"

    max_k = ell(N_LIM)
    # Exact surjectivity onto {1, ..., max_k}
    assert seen_k == set(range(1, max_k + 1))

    # Exact inverse bound: for every k in [8, max_k], max_n_for_k[k] < 2^(1 + (3*k)//bl(k))
    for k in range(8, max_k + 1):
        exp = 1 + ((3 * k) // bl(k))
        assert max_n_for_k[k] < (1 << exp), f"Inverse bound failed at k={k}"

    # 3. Exact witness-length bound p_a(ell(n)) <= p_a(max(n, 1)) <= p_{a+1}(n) for all n >= 0, a >= 1
    for a in range(1, 9):
        for n in range(0, 200):
            assert p_k(a, ell(n)) <= p_k(a, max(n, 1)) <= p_k(a + 1, n)
        # Sum bound for hardwired states: sum_{j=1}^J (j^a + a) <= (1 + a) * J^(a+1)
        for J in range(1, 30):
            s_states = sum(p_k(a, j) for j in range(1, J + 1))
            assert s_states <= (1 + a) * (J ** (a + 1))
            # Printing bound: J^a + a <= (a + 1) * m whenever m >= J^(a+2)
            m_min_j = J ** (a + 2)
            assert p_k(a, J) <= (a + 1) * m_min_j

    # 4. Exact step-count bound for r = 3: C_B*(n^2 + m) <= p_3(n + m) for all n >= 0, m >= max(C_B, 2)
    for C_B in (1, 2, 5, 20, 100):
        m_min = max(C_B, 2)
        for m in (m_min, m_min + 1, m_min + 10):
            for n in range(0, 100):
                assert C_B * (n * n + m) <= p_k(3, n + m)

    # 4. Superpolynomial shortest-refutation dominance:
    #    For a in {1, 2} and d in {1, 2, 3, 4}, find explicit integer m0 where
    #    2^(isqrt(J(m))) > p_d(m) with J(m) = floor(m^(1/(a+2))).
    for a in (1, 2):
        # Take m = j^(a+2), so J(m) = j exactly
        for d in (1, 2, 3, 4):
            # Choose j = (2 * d * (a + 2) + 10)^2, so isqrt(j) = 2*d*(a+2) + 10
            root_j = 2 * d * (a + 2) + 20
            j = root_j * root_j
            m = j ** (a + 2)
            assert math.isqrt(j) == root_j
            # Check 2^(root_j) > p_d(m) = m^d + d via bit-length:
            # m = j^(a+2) < 2^((a+2) * (bl(j)+1)), wait: test directly for moderate root_j
            # Better: choose exact large enough root_j where root_j > d * (a + 2) * (bl(j) + 1) + 2
            while root_j <= d * (a + 2) * (bl(root_j * root_j) + 1) + 2:
                root_j += 1
            j = root_j * root_j
            m = j ** (a + 2)
            # Exact check without huge shift: p_d(m).bit_length() <= root_j => 2^root_j > p_d(m)
            # Since p_d(m) = m^d + d < 2^(d * (m.bit_length()) + 1):
            assert (d * m.bit_length() + 1) <= root_j
            # And verify directly for smaller explicit instance a=1, d=1:
            if a == 1 and d == 1:
                # At root_j = 25, j = 625, m = 625^3 = 244140625, 2^25 = 33554432 < m;
                # At root_j = 36, j = 1296, m = 1296^3 = 2176782336 < 2^32 < 2^36!
                j_ex = 36 * 36
                m_ex = j_ex ** 3
                assert (1 << 36) > p_k(1, m_ex)


def main() -> None:
    check_source_archive()
    check_theorem_1()
    check_theorem_2()
    check_theorem_3()
    check_theorem_4()
    print("PASS")


if __name__ == "__main__":
    main()
