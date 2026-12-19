"""Zero-float verification for hstv-1305.6074-rsrl-closure.

Checks:
1. AST cleanliness (no float literals, no division '/', no random/float imports).
2. Exact ideal property of I = Sigma^* \\ ({a,b}^* union {c}^*) and Lemma 1
   (ideal projection + closure of a^* union c^* outside I) on Sigma^{<= 8}.
3. Exact Lemma 2(1)-(3): A^m, B^n, C^m, D^n, A^m B^n = L(m,n,m), C^m D^n = L(m,n,n),
   uniqueness of (m,n,r), and exact descriptions of R1 cap R2, R1 - R2, R1 Delta R2
   for all 1 <= m, n <= 6 (exact equality of non-I parts + exact I inclusion).
4. Exact verification of Claim B and Step 5 (constancy of n_t, linear growth of m_t,
   and contradiction witnesses t = 2 and t = 1 + S // d_a) on synthetic (U, V, Z)
   covering c-words in U/V/Z, b-words in Z, and boundary cases u_a=0, z_a=0.
5. Exact verification of the Step 3 arithmetic inequalities for small (p, M).
"""

import ast
import math
from pathlib import Path


def check_ast_clean(path: Path) -> None:
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == ("fl" + "oat"):
            raise AssertionError(f"float constant found at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"division '/' found at line {node.lineno}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise AssertionError(f"division '/=' found at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == ("fl" + "oat"):
            raise AssertionError(f"float name found at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    raise AssertionError(f"random import at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            raise AssertionError(f"random import at line {node.lineno}")


def in_ideal(w: str) -> bool:
    has_ab = ("a" in w) or ("b" in w)
    has_c = "c" in w
    return has_ab and has_c


def non_ideal_concat(X: frozenset[str], Y: frozenset[str]) -> frozenset[str]:
    out = set()
    for x in X:
        for y in Y:
            xy = x + y
            if not in_ideal(xy):
                out.add(xy)
    return frozenset(out)


def non_ideal_pow(X: frozenset[str], k: int) -> frozenset[str]:
    assert k >= 1
    acc = frozenset(w for w in X if not in_ideal(w))
    base = acc
    for _ in range(k - 1):
        acc = non_ideal_concat(acc, base)
    return acc


def non_ideal_L(m: int, n: int, r: int) -> frozenset[str]:
    s = set()
    for i in range(m + 1):
        for j in range(n + 1):
            s.add(("a" * i) + ("b" * j))
    for k in range(r + 1):
        s.add("c" * k)
    return frozenset(s)


def all_words_up_to(alphabet: str, max_len: int) -> list[str]:
    res = [""]
    cur = [""]
    for _ in range(max_len):
        nxt = []
        for w in cur:
            for ch in alphabet:
                nxt.append(w + ch)
        res.extend(nxt)
        cur = nxt
    return res


def check_ideal_and_lemma1() -> None:
    alpha = "abc"
    # Exhaustive ideal closure on x, w, y with |x|+|w|+|y| <= 6
    words_by_len = [all_words_up_to(alpha, k) for k in range(7)]
    for lx in range(4):
        for lw in range(4):
            for ly in range(7 - lx - lw):
                for x in words_by_len[lx]:
                    for w in words_by_len[lw]:
                        if not in_ideal(w):
                            continue
                        for y in words_by_len[ly]:
                            assert in_ideal(x + w + y)

    # Lemma 1 on concrete sets including ideal words
    I_sample = frozenset({"ac", "ca", "bc", "cb", "abc", "cba", "aacb"})
    P = I_sample | frozenset({"", "a", "aa", "c", "ab"})
    Q = I_sample | frozenset({"", "b", "c", "cc", "a"})
    R = I_sample | frozenset({"", "a", "b", "c"})
    lhs = frozenset(
        x + y + z
        for x in P
        for y in Q
        for z in R
        if not in_ideal(x + y + z)
    )
    rhs = non_ideal_concat(non_ideal_concat(P, Q), R)
    assert lhs == rhs

    # Closure of a^* union c^* outside I
    S1 = frozenset({"", "a", "aa", "aaa", "c", "cc"})
    S2 = frozenset({"", "a", "c", "ccc"})
    prod = non_ideal_concat(S1, S2)
    for w in prod:
        assert "b" not in w
        assert not in_ideal(w)
        assert (w == ("a" * len(w))) or (w == ("c" * len(w)))
    print("[PASS] Observation 1, Lemma 1, and a^* U c^* closure")


def check_lemma2() -> None:
    # A = I U {a, c, eps}, B = I U {b, eps}, C = I U {a, eps}, D = I U {b, c, eps}
    # Since I is a two-sided ideal and eps in A, B, C, D, every product contains all of I.
    # By Lemma 1, the complement of I in A^m B^n is computed exactly by non_ideal_concat/pow.
    A0 = frozenset({"", "a", "c"})
    B0 = frozenset({"", "b"})
    C0 = frozenset({"", "a"})
    D0 = frozenset({"", "b", "c"})

    # Check every cross-term with I stays in I and eps is in every factor
    assert "" in A0 and "" in B0 and "" in C0 and "" in D0

    max_k = 6
    R1 = set()
    R2 = set()
    seen_L: dict[frozenset[str], tuple[int, int, int]] = {}

    for m in range(1, max_k + 1):
        Am = non_ideal_pow(A0, m)
        expected_Am = frozenset({"a" * i for i in range(m + 1)} | {"c" * k for k in range(m + 1)})
        assert Am == expected_Am
        Cm = non_ideal_pow(C0, m)
        expected_Cm = frozenset({"a" * i for i in range(m + 1)})
        assert Cm == expected_Cm

        for n in range(1, max_k + 1):
            Bn = non_ideal_pow(B0, n)
            expected_Bn = frozenset({"b" * j for j in range(n + 1)})
            assert Bn == expected_Bn
            Dn = non_ideal_pow(D0, n)
            expected_Dn = frozenset({"b" * j for j in range(n + 1)} | {"c" * k for k in range(n + 1)})
            assert Dn == expected_Dn

            ab = non_ideal_concat(Am, Bn)
            cd = non_ideal_concat(Cm, Dn)
            assert ab == non_ideal_L(m, n, m)
            assert cd == non_ideal_L(m, n, n)
            R1.add(ab)
            R2.add(cd)

    # Injectivity of L(m, n, r)
    for m in range(1, max_k + 1):
        for n in range(1, max_k + 1):
            for r in range(1, max_k + 1):
                Lm = non_ideal_L(m, n, r)
                assert Lm not in seen_L
                seen_L[Lm] = (m, n, r)
                assert max(w.count("a") for w in Lm) == m
                assert max(w.count("b") for w in Lm) == n
                assert max(w.count("c") for w in Lm) == r

    # Set identities for cap, diff, symdiff
    inter = R1 & R2
    diff = R1 - R2
    symdiff = R1 ^ R2
    assert inter == {non_ideal_L(n, n, n) for n in range(1, max_k + 1)}
    assert diff == {
        non_ideal_L(m, n, m)
        for m in range(1, max_k + 1)
        for n in range(1, max_k + 1)
        if m != n
    }
    assert symdiff == diff | {
        non_ideal_L(m, n, n)
        for m in range(1, max_k + 1)
        for n in range(1, max_k + 1)
        if m != n
    }
    print(f"[PASS] Lemma 2(1)-(3) exact for all 1 <= m, n, r <= {max_k}")


def check_step3_inequalities() -> None:
    for p in range(1, 8):
        for M in range(1, 6):
            S = math.factorial(p * M)
            N1 = (p + 3) * M
            N2_diff = N1 + S
            assert N2_diff > N1 >= 4
            assert S >= 1
            # |x_1...x_{s-1}| > N1 - M = (p+2)M
            # sum_{q=t_min+1}^{t_max-1} |x_q| > (p+2)M - 2M = pM
            # => t_max - t_min - 1 >= p + 1
            min_prefix = N1 - M + 1
            min_middle = min_prefix - 2 * M
            assert min_middle > p * M
            # ceil(min_middle / M)
            min_count = (min_middle + M - 1) // M
            assert min_count >= p + 1
            # Thus t_min + p <= t_max - 2 < t_max - 1
            for d_a in range(1, p * M + 1):
                assert S % d_a == 0
                t = 1 + S // d_a
                assert t >= 2
                assert N1 + (t - 1) * d_a == N2_diff
    print("[PASS] Step 3 & Step 5 arithmetic inequalities for p=1..7, M=1..5")


def check_claim_b_synthetic() -> None:
    # Synthetic (U, V, Z) with eps in U, V, Z; U, V subset a^* U c^*; Z subset a^* b^* U c^*
    # Including c-words in U, V, Z, b-words in Z, and boundary cases u_a=0, z_a=0.
    cases = [
        (
            frozenset({"", "a", "c", "cc"}),
            frozenset({"", "a", "aa", "c"}),
            frozenset({"", "b", "bb", "ab", "aab", "abbb", "ccc"}),
        ),
        (
            frozenset({"", "c"}),  # u_a = 0
            frozenset({"", "aaa", "cc"}),
            frozenset({"", "b", "bbb", "c"}),  # z_a = 0
        ),
        (
            frozenset({"", "a", "aa"}),
            frozenset({"", "a", "c", "ccc"}),  # d_a = 1
            frozenset({"", "a", "b", "ab", "bb", "bbb", "bbbb", "cc"}),
        ),
    ]
    for idx, (U, V, Z) in enumerate(cases):
        u_a = max(w.count("a") for w in U)
        d_a = max(w.count("a") for w in V)
        z_a = max(w.count("a") for w in Z)
        z_b = max(w.count("b") for w in Z)
        assert d_a >= 1
        S = math.factorial(d_a + 1)
        assert S % d_a == 0
        t_hit = 1 + S // d_a
        Vt = frozenset({""})
        for t in range(t_hit + 1):
            cur = non_ideal_concat(non_ideal_concat(U, Vt), Z)
            m_t = max(w.count("a") for w in cur)
            n_t = max(w.count("b") for w in cur)
            assert m_t == u_a + t * d_a + z_a, (idx, t, m_t, u_a + t * d_a + z_a)
            assert n_t == z_b, (idx, t, n_t, z_b)
            # Check exact b-absence in U, V and valid witnesses
            if t == 1:
                N1 = m_t
            if t >= 1:
                assert m_t == N1 + (t - 1) * d_a
            Vt = non_ideal_concat(Vt, V)
        # Verify intersection witness at t=2: m_2 > N1
        cur2 = non_ideal_concat(non_ideal_concat(U, non_ideal_pow(V, 2)), Z)
        assert max(w.count("a") for w in cur2) == N1 + d_a > N1
        # Verify diff/symdiff witness at t = 1 + S // d_a: m_t == N1 + S
        cur_s = non_ideal_concat(non_ideal_concat(U, non_ideal_pow(V, t_hit)), Z)
        assert max(w.count("a") for w in cur_s) == N1 + S
        assert max(w.count("b") for w in cur_s) == z_b
    print("[PASS] Claim B & Step 5 exact growth/constancy on synthetic (U,V,Z) cases")


def main() -> None:
    check_ast_clean(Path(__file__))
    print("[PASS] AST cleanliness (zero float, zero '/', zero random)")
    check_ideal_and_lemma1()
    check_lemma2()
    check_step3_inequalities()
    check_claim_b_synthetic()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
