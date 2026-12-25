"""Exact pure-integer verifier for Karhumaki-Lifshits-Rytter (DMTCS 2010) Sec. 7 Q3.

Verifies:
  1. Hardened AST self-audit (strict import allowlist {"ast", "itertools", "pathlib"};
     no float, complex, Decimal, Fraction, Div, FloorDiv, Pow, pow, eval, exec,
     compile, __import__).
  2. Suite 1: Explicit n = 42 binary counterexample w_3 = (abbabbb)^3 (bbbabba)^3,
     valid tilings S_1 (size 14) and S_2 (size 21), exhaustive enumeration of all
     L(42) = 26 tiling supports confirming TILERS(w_3) = {w_3, S_1, S_2}, and direct
     subset-decomposition primitivity checks on S_1 and S_2.
  3. Suite 2: Infinite palindromic binary family w_m for m = 3..12 (lengths 42..600):
     exact letter counts, valid tilings S_1^(m) (size 4m+2) and S_2^(m) (size m(2m+1)),
     complete multi-period DAG check confirming min tiling size = 4m+2 and primitivity
     of both S_1^(m) and S_2^(m).
  4. Suite 3: Exact length-minimality over every alphabet for all 1 <= n <= 42 via
     independent monic cyclotomic {0,1}-factorizations and Theorem 4 hierarchical
     multi-period chains, confirming 0 counterexamples for n <= 41 and first at n = 42.
"""

import ast
import itertools
from pathlib import Path


def ast_self_audit(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    allowed_imports = {"ast", "itertools", "pathlib"}
    banned_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "eval",
        "exec",
        "compile",
        "__import__",
        "pow",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"Banned literal {node.value!r} at line {node.lineno}")
        if isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError(f"Banned operator {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned name {node.id!r} at line {node.lineno}")
        if isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise AssertionError(f"Banned attribute {node.attr!r} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    raise AssertionError(f"Unlisted import {alias.name!r} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            mod_root = (node.module or "").split(".")[0]
            if mod_root not in allowed_imports:
                raise AssertionError(f"Unlisted import-from {node.module!r} at line {node.lineno}")
            for alias in node.names:
                if alias.name in banned_names:
                    raise AssertionError(f"Banned imported symbol {alias.name!r} at line {node.lineno}")


def exact_div(a: int, b: int) -> int:
    """Exact integer division a / b assuming b > 0 and b | a, without Div/FloorDiv."""
    assert b > 0 and a >= 0
    q = 0
    acc = 0
    while acc < a:
        acc += b
        q += 1
    assert acc == a
    return q


def gcd_int(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a


def poly_mul(p: list[int], q: list[int]) -> list[int]:
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a != 0:
            for j, b in enumerate(q):
                if b != 0:
                    r[i + j] += a * b
    return r


def monic_poly_div(p: list[int], q: list[int]) -> list[int]:
    """Exact polynomial division p / q in Z[x] for monic q (q[-1] == 1)."""
    assert q[-1] == 1
    rem = list(p)
    dq = len(q) - 1
    assert len(rem) > dq
    out = [0] * (len(rem) - dq)
    for i in range(len(rem) - 1, dq - 1, -1):
        c = rem[i]
        out[i - dq] = c
        if c != 0:
            for j in range(dq + 1):
                rem[i - dq + j] -= c * q[j]
    assert all(x == 0 for x in rem)
    return out


def cyclotomic_table(n: int) -> tuple[list[int], dict[int, list[int]]]:
    """Return divisors d > 1 of n and monic cyclotomic polynomials Phi_d(x) in Z[x]."""
    divs = [d for d in range(2, n + 1) if n % d == 0]
    phi: dict[int, list[int]] = {}
    for k in divs:
        # (x^k - 1) / (x - 1) = 1 + x + ... + x^(k-1)
        p = [1] * k
        for d in divs:
            if d < k and k % d == 0:
                p = monic_poly_div(p, phi[d])
        assert p[-1] == 1
        phi[k] = p
    return divs, phi


def cyclotomic_factorizations(n: int) -> tuple[list[tuple[tuple[int, ...], tuple[int, ...], int]], list[int], dict[int, list[int]]]:
    """Return all direct-sum factorizations (A, B, mask) of {0..n-1} via Phi_d subsets."""
    divs, phi = cyclotomic_table(n)
    m = len(divs)
    res: list[tuple[tuple[int, ...], tuple[int, ...], int]] = []
    for mask in range(1 << m):
        ap = [1]
        bp = [1]
        for i, k in enumerate(divs):
            if (mask >> i) & 1:
                ap = poly_mul(ap, phi[k])
            else:
                bp = poly_mul(bp, phi[k])
        if all(c in (0, 1) for c in ap) and all(c in (0, 1) for c in bp):
            a_supp = tuple(idx for idx, c in enumerate(ap) if c == 1)
            b_supp = tuple(idx for idx, c in enumerate(bp) if c == 1)
            # Directly verify A + B = {0..n-1} as a direct sum
            assert len(a_supp) * len(b_supp) == n
            covered = set()
            for a in a_supp:
                for b in b_supp:
                    s = a + b
                    assert 0 <= s < n and s not in covered
                    covered.add(s)
            assert len(covered) == n
            res.append((a_supp, b_supp, mask))
    return res, divs, phi


def hierarchical_supports(n: int) -> set[tuple[int, ...]]:
    """All tiling supports of {0..n-1} via embedded multi-period chains (Thm. 4 / Sec. 3)."""
    divs = [d for d in range(1, n + 1) if n % d == 0]
    chains: list[tuple[tuple[int, int], ...]] = [()]

    def dfs(chain: tuple[tuple[int, int], ...], bound: int) -> None:
        for b in divs:
            if b > bound or bound % b != 0:
                continue
            for a in divs:
                if a < b and b % a == 0:
                    nc = chain + ((a, b),)
                    chains.append(nc)
                    dfs(nc, a)

    dfs((), n)
    supps: set[tuple[int, ...]] = set()
    for ch in chains:
        a_supp = tuple(i for i in range(n) if all((i % b) < a for a, b in ch))
        supps.add(a_supp)
    return supps


def verify_tiling_exact(word, a_supp: tuple[int, ...], d_shifts: tuple[int, ...]) -> None:
    """Directly check conditions (a) and (b) of Section 1 for tiler support A and shifts D."""
    n = len(word)
    assert a_supp[0] == 0 and d_shifts[0] == 0
    assert len(a_supp) * len(d_shifts) == n
    covered = [0] * n
    for a in a_supp:
        ch = word[a]
        for d in d_shifts:
            pos = a + d
            assert 0 <= pos < n
            covered[pos] += 1
            assert word[pos] == ch
    assert all(c == 1 for c in covered)


def find_proper_subtiler_direct(a_supp: tuple[int, ...], word) -> tuple[tuple[int, ...], tuple[int, ...]] | None:
    """Direct subset search (no cyclotomic assumption) for any proper tiling period of tiler (A, word|A)."""
    m = len(a_supp)
    assert a_supp[0] == 0

    def greedy_complement(part: tuple[int, ...]) -> tuple[int, ...] | None:
        rem = set(a_supp)
        comp = []
        while rem:
            x = min(rem)
            comp.append(x)
            for p in part:
                if (p + x) not in rem:
                    return None
                rem.remove(p + x)
        return tuple(comp)

    for sz in range(1, m):
        if m % sz != 0:
            continue
        k = exact_div(m, sz)
        if sz <= k:
            for rest in itertools.combinations(a_supp[1:], sz - 1):
                c_supp = (0,) + rest
                d_shifts = greedy_complement(c_supp)
                if d_shifts is not None:
                    if all(word[c + d] == word[c] for c in c_supp for d in d_shifts):
                        return c_supp, d_shifts
        else:
            for rest in itertools.combinations(a_supp[1:], k - 1):
                d_shifts = (0,) + rest
                c_supp = greedy_complement(d_shifts)
                if c_supp is not None:
                    if all(word[c + d] == word[c] for c in c_supp for d in d_shifts):
                        return c_supp, d_shifts
    return None


def find_proper_subtiler_cyclo(
    a_supp: tuple[int, ...],
    mask_a: int,
    word,
    divs: list[int],
    phi: dict[int, list[int]],
) -> tuple[tuple[int, ...], tuple[int, ...]] | None:
    """Find a proper sub-tiler (C, D) of (A, word|A) via cyclotomic factors of P_A(x)."""
    # Size-1 tiler C = {0} iff all letters on A are equal
    if len({word[a] for a in a_supp}) == 1 and len(a_supp) > 1:
        return (0,), a_supp
    sub_idx = [i for i in range(len(divs)) if (mask_a >> i) & 1]
    for sm in range(1, (1 << len(sub_idx)) - 1):
        cp = [1]
        dp = [1]
        for j, i in enumerate(sub_idx):
            if (sm >> j) & 1:
                cp = poly_mul(cp, phi[divs[i]])
            else:
                dp = poly_mul(dp, phi[divs[i]])
        if all(c in (0, 1) for c in cp) and all(c in (0, 1) for c in dp):
            c_supp = tuple(idx for idx, c in enumerate(cp) if c == 1)
            d_shifts = tuple(idx for idx, c in enumerate(dp) if c == 1)
            if all(word[c + d] == word[c] for c in c_supp for d in d_shifts):
                # Explicitly verify C + D = A direct sum
                assert len(c_supp) * len(d_shifts) == len(a_supp)
                assert {c + d for c in c_supp for d in d_shifts} == set(a_supp)
                return c_supp, d_shifts
    return None


def build_wm(m: int) -> tuple[str, tuple[int, ...], tuple[int, ...], tuple[int, ...], tuple[int, ...]]:
    q = 2 * m + 1
    u = "a" + "b" * (m - 1) + "a" + "b" * m
    v = "b" * m + "a" + "b" * (m - 1) + "a"
    assert v == u[::-1] and len(u) == q
    w = u * m + v * m
    assert len(w) == 2 * m * q and w == w[::-1]
    a1 = tuple(range(q)) + tuple(range(m * q, m * q + q))
    d1 = tuple(j * q for j in range(m))
    a2 = tuple(2 * m * t + r for t in range(q) for r in range(m))
    d2 = (0, m)
    return w, a1, d1, a2, d2


def has_multiperiod(w: str, a: int, b: int) -> bool:
    n = len(w)
    if n % b != 0 or b % a != 0 or a >= b:
        return False
    for start in range(0, n, b):
        for i in range(b - a):
            if w[start + i] != w[start + i + a]:
                return False
    return True


def main() -> None:
    ast_self_audit(Path(__file__).resolve())
    print("AST_SELF_AUDIT=PASS")

    # ------------------------------------------------------------------
    # Suite 1: Explicit n = 42 binary counterexample w_3
    # ------------------------------------------------------------------
    w3, a1_3, d1_3, a2_3, d2_3 = build_wm(3)
    assert w3 == "abbabbbabbabbbabbabbbbbbabbabbbabbabbbabba"
    assert len(w3) == 42
    assert len(a1_3) == 14 and d1_3 == (0, 7, 14)
    assert len(a2_3) == 21 and d2_3 == (0, 3)
    verify_tiling_exact(w3, a1_3, d1_3)
    verify_tiling_exact(w3, a2_3, d2_3)

    # Enumerate ALL L(42) = 26 tiling supports of {0..41} and verify TILERS(w_3) = {w_3, S_1, S_2}
    facts42, _, _ = cyclotomic_factorizations(42)
    assert len(facts42) == 26
    valid_w3 = []
    for a_supp, b_supp, _ in facts42:
        if all(w3[a + b] == w3[a] for a in a_supp for b in b_supp):
            valid_w3.append((len(a_supp), a_supp, b_supp))
    valid_w3.sort()
    assert len(valid_w3) == 3
    assert valid_w3[0] == (14, a1_3, d1_3)
    assert valid_w3[1] == (21, a2_3, d2_3)
    assert valid_w3[2] == (42, tuple(range(42)), (0,))

    # Direct subset-decomposition primitivity check (zero reliance on cyclotomics/Thm. 4)
    assert find_proper_subtiler_direct(a1_3, w3) is None
    assert find_proper_subtiler_direct(a2_3, w3) is None
    print("SUITE1_OK n=42 tilers=3 sizes=(14,21,42) s1_prim=True s2_prim=True")

    # ------------------------------------------------------------------
    # Suite 2: Infinite binary family w_m for m = 3..12 (lengths 42..600)
    # ------------------------------------------------------------------
    fam_checked = 0
    for m in range(3, 13):
        w, a1, d1, a2, d2 = build_wm(m)
        n = len(w)
        q = 2 * m + 1
        assert n == 2 * m * q
        # Verify letter counts and gcd identities from proof
        cnt_a_w = sum(1 for ch in w if ch == "a")
        cnt_b_w = sum(1 for ch in w if ch == "b")
        assert cnt_a_w == 4 * m and cnt_b_w == 2 * m * (2 * m - 1)
        assert gcd_int(cnt_a_w, cnt_b_w) == 2 * m
        cnt_a_s2 = sum(1 for pos in a2 if w[pos] == "a")
        cnt_b_s2 = sum(1 for pos in a2 if w[pos] == "b")
        assert cnt_a_s2 == 2 * m and cnt_b_s2 == m * (2 * m - 1)
        assert gcd_int(cnt_a_s2, cnt_b_s2) == m
        assert gcd_int(m, q) == 1

        # Verify S_1^(m) and S_2^(m) are valid tiling periods of w_m
        verify_tiling_exact(w, a1, d1)
        verify_tiling_exact(w, a2, d2)
        assert len(a1) == 4 * m + 2 and len(a2) == m * q
        assert len(a1) < len(a2)

        # Compute ALL multi-periods of w_m and ALL embedded chains in the DAG
        divs = [d for d in range(1, n + 1) if n % d == 0]
        mps = [(a, b) for b in divs for a in divs if a < b and b % a == 0 and has_multiperiod(w, a, b)]
        assert (m, 2 * m) in mps
        assert (q, m * q) in mps
        # Verify NO multi-period has b | m or 2m | a (so (m, 2m) is completely isolated in the DAG!)
        for a, b in mps:
            assert m % b != 0
            assert a % (2 * m) != 0

        # Compute max path weight in the multi-period DAG (Algorithm Compute-Minimal-Tilers, Sec. 3)
        memo: dict[tuple[int, int], int] = {}

        def max_wt(node: tuple[int, int]) -> int:
            if node in memo:
                return memo[node]
            a_cur, b_cur = node
            best = exact_div(b_cur, a_cur)
            for nxt in mps:
                if a_cur % nxt[1] == 0:
                    cand = exact_div(b_cur, a_cur) * max_wt(nxt)
                    if cand > best:
                        best = cand
            memo[node] = best
            return best

        overall_max_wt = max(max_wt(node) for node in mps)
        assert overall_max_wt == m
        min_tiler_size = exact_div(n, overall_max_wt)
        assert min_tiler_size == 4 * m + 2 == len(a1)

        # Verify no multi-period can chain above or below (m, 2m), so S_2^(m) is primitive
        assert max_wt((m, 2 * m)) == 2
        assert all(a_cur % (2 * m) != 0 for a_cur, _ in mps)

        # For m = 3, 4, 5 also verify primitivity of S_2^(m) via cyclotomic sub-tilers directly
        if m <= 5:
            facts_n, divs_n, phi_n = cyclotomic_factorizations(n)
            m2_hits = [mask for a_s, _, mask in facts_n if a_s == a2]
            assert len(m2_hits) == 1
            assert find_proper_subtiler_cyclo(a2, m2_hits[0], w, divs_n, phi_n) is None
        fam_checked += 1
    print(f"SUITE2_OK m_range=3..12 checked={fam_checked} max_n=600 ratios=3/2..6/1")

    # ------------------------------------------------------------------
    # Suite 3: Exact length-minimality over every alphabet (1 <= n <= 42)
    # ------------------------------------------------------------------
    l_rec: dict[int, int] = {1: 1}
    for n in range(2, 43):
        l_rec[n] = 1 + sum(l_rec[d] for d in range(1, n) if n % d == 0)

    total_pairs_le_41 = 0
    subtilers_verified_le_41 = 0
    counterexample_lengths: list[int] = []

    for n in range(1, 43):
        facts, divs, phi = cyclotomic_factorizations(n)
        hier = hierarchical_supports(n)
        cyclo_set = {a_s for a_s, _, _ in facts}
        assert cyclo_set == hier
        assert len(facts) == l_rec[n]

        has_ce = False
        for a1, b1, _ in facts:
            for a2, b2, m2 in facts:
                if len(a1) >= len(a2):
                    continue
                if n <= 41:
                    total_pairs_le_41 += 1
                # Build finest word w* compatible with both (A1, B1) and (A2, B2) via union-find
                par = list(range(n))

                def find(x: int) -> int:
                    while par[x] != x:
                        par[x] = par[par[x]]
                        x = par[x]
                    return x

                for a_s, b_s in ((a1, b1), (a2, b2)):
                    for a in a_s:
                        for b in b_s:
                            rx = find(a)
                            ry = find(a + b)
                            if rx != ry:
                                par[rx] = ry
                w_star = tuple(find(i) for i in range(n))
                wit = find_proper_subtiler_cyclo(a2, m2, w_star, divs, phi)
                if wit is None:
                    has_ce = True
                else:
                    if n <= 41:
                        subtilers_verified_le_41 += 1
        if has_ce:
            counterexample_lengths.append(n)

    assert counterexample_lengths == [42]
    assert total_pairs_le_41 == subtilers_verified_le_41
    print(
        f"SUITE3_OK n_range=1..42 L42={l_rec[42]} pairs_le_41={total_pairs_le_41} "
        f"all_subtiled={subtilers_verified_le_41} min_counterexample_n={counterexample_lengths[0]}"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
