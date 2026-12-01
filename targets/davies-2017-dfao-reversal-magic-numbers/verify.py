#!/usr/bin/env python3
"""Independent exact verification of the settlement for davies-2017-dfao-reversal-magic-numbers.

Strict integer/combinatorial arithmetic only (no float literals, no `/`, no random).
"""
import ast
from collections import deque
from itertools import permutations, product
import os


def compose(g, f):
    """Return g o f as a tuple: (g o f)(i) = g[f[i]]."""
    return tuple(g[f[i]] for i in range(len(f)))


def monoid_closure(n, gens):
    """Exact closure of transformation monoid on {0..n-1} containing identity."""
    ident = tuple(range(n))
    M = {ident}
    q = deque([ident])
    while q:
        f = q.popleft()
        for g in gens:
            nf1 = compose(g, f)
            if nf1 not in M:
                M.add(nf1)
                q.append(nf1)
            nf2 = compose(f, g)
            if nf2 not in M:
                M.add(nf2)
                q.append(nf2)
    return frozenset(M)


def is_trim_monoid(n, M):
    return len({f[0] for f in M}) == n


def suite_0_ast():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    floats = [nd.lineno for nd in ast.walk(tree) if isinstance(nd, ast.Constant) and isinstance(nd.value, float)]
    truedivs = [nd.lineno for nd in ast.walk(tree) if isinstance(nd, ast.Div)]
    float_calls = [
        nd.lineno
        for nd in ast.walk(tree)
        if isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id == "float"
    ]
    rand_imports = []
    for nd in ast.walk(tree):
        if isinstance(nd, ast.Import) and any("random" in a.name for a in nd.names):
            rand_imports.append(nd.lineno)
        if isinstance(nd, ast.ImportFrom) and nd.module and "random" in nd.module:
            rand_imports.append(nd.lineno)
    assert not floats and not truedivs and not float_calls and not rand_imports, (
        f"AST check failed: floats={floats} divs={truedivs} fcalls={float_calls} rand={rand_imports}"
    )
    print(f"Suite 0 PASS: AST audit clean ({len(src.splitlines())} lines, floats=[], truedivs=[])")


def suite_1_T3_exhaustive_lattice():
    """Enumerate all 699 submonoids of T_3 and verify exact trim sizes + 6 magic numbers."""
    all_t3 = list(product(range(3), repeat=3))
    ident = (0, 1, 2)
    subs = {frozenset([ident])}
    q = deque([frozenset([ident])])
    witness_by_size = {}
    while q:
        M = q.popleft()
        if is_trim_monoid(3, M) and len(M) not in witness_by_size:
            witness_by_size[len(M)] = M
        for t in all_t3:
            if t not in M:
                nM = monoid_closure(3, list(M) + [t])
                if nM not in subs:
                    subs.add(nM)
                    q.append(nM)
    assert len(subs) == 699, f"Expected 699 submonoids of T_3, got {len(subs)}"
    trim_sizes = sorted(witness_by_size.keys())
    expected_trim = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 22, 23, 24, 27]
    assert trim_sizes == expected_trim, f"got {trim_sizes} != {expected_trim}"
    magic = [a for a in range(3, 28) if a not in witness_by_size]
    assert magic == [18, 19, 20, 21, 25, 26], f"magic={magic}"
    # Independently check every witness in witness_by_size is closed, trim, and has claimed cardinality
    for sz, M in witness_by_size.items():
        assert len(M) == sz and ident in M and is_trim_monoid(3, M)
        for f in M:
            for g in M:
                assert compose(f, g) in M
    print("Suite 1 PASS: All 699 submonoids of T_3 enumerated; 19 trim sizes + 6 magic numbers {18,19,20,21,25,26} verified")


def suite_2_lemma1_generation():
    """Verify Lemma 1: S_n + ANY single rank-(n-1) map generates all of T_n (for n=3, 4)."""
    # Exhaustive for n=3: all 18 rank-2 maps
    s3 = list(permutations(range(3)))
    r2_3 = [t for t in product(range(3), repeat=3) if len(set(t)) == 2]
    assert len(r2_3) == 18
    for beta in r2_3:
        M = monoid_closure(3, s3 + [beta])
        assert len(M) == 27, f"S_3 + {beta} gave {len(M)} != 27"

    # Representative check for n=4 across all 6 collision kernels and sample images
    s4 = list(permutations(range(4)))
    all_t4 = list(product(range(4), repeat=4))
    r3_4 = [t for t in all_t4 if len(set(t)) == 3]
    assert len(r3_4) == 6 * 24  # C(4,2) * 4! = 144
    # Test one representative for each of the 6 kernels and each of the 4 missing images
    seen_types = set()
    for beta in r3_4:
        # Find collision pair and missing image
        miss = tuple(sorted(set(range(4)) - set(beta)))
        coll = tuple((i, j) for i in range(4) for j in range(i + 1, 4) if beta[i] == beta[j])
        tp = (coll, miss)
        if tp not in seen_types:
            seen_types.add(tp)
            M = monoid_closure(4, s4 + [beta])
            assert len(M) == 256, f"S_4 + {beta} gave {len(M)} != 256"
    assert len(seen_types) == 24
    print("Suite 2 PASS: Lemma 1 verified (all 18 rank-2 maps for n=3; all 24 (kernel, image) rank-3 types for n=4)")


def suite_3_inequalities():
    """Verify all integer bounds of Lemma 2 and Theorem 1 for n = 3..25 without '/'."""
    fact = 1
    for n in range(1, 26):
        fact *= n
        if n < 3:
            continue
        # 1) 2 * (n^n - (n-1)^n) > n!
        lhs1 = 2 * ((n ** n) - ((n - 1) ** n))
        assert lhs1 > fact, f"n={n}: 2*(n^n-(n-1)^n)={lhs1} <= n!={fact}"
        # 2) n*(n-1) > 1 (rank-(n-1) count > n!/2)
        assert n * (n - 1) > 1
        # 3) Interval (n^n - n!/2, n^n) is nonempty and > n: n^n - n!/2 >= n (in fact > n)
        assert 2 * (n ** n) - fact > 2 * n
    print("Suite 3 PASS: Theorem 1 & Lemma 2 exact integer inequalities verified for n=3..25")


def suite_4_explicit_n4_k4_window():
    """Verify at n=4, k=4 that magic window (244, 256) has 11 integers and is strictly above 3^4=81."""
    n = 4
    fact4 = 24
    half_fact4 = 12  # 4! // 2
    low = (n ** n) - half_fact4
    high = n ** n
    assert low == 244 and high == 256
    assert (n - 1) ** n == 81 < low
    magic_window = list(range(low + 1, high))
    assert magic_window == list(range(245, 256)) and len(magic_window) == 11
    print("Suite 4 PASS: (n=4, k=4) magic window (244, 256) has 11 consecutive magic numbers above 3^4=81")


def main():
    suite_0_ast()
    suite_1_T3_exhaustive_lattice()
    suite_2_lemma1_generation()
    suite_3_inequalities()
    suite_4_explicit_n4_k4_window()
    print("ALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
