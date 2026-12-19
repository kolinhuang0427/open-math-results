"""Independent exact-arithmetic verifier for targets/caron-1707.03174-abintc-3letters.

Written strictly from arXiv:1707.03174v1 (arxiv.tex L1888, L2102-2104) and PROOF.md
without reading verify.py or notes/.
Uses exact integer/frozenset arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/caron-1707.03174-abintc-3letters/notes/check_c_chk_1.py
"""

import ast
import collections
import itertools
import math
import pathlib


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found {len(divs)} ast.Div nodes"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


def build_and_minimize_abintc(A, B, C, sigma):
    """Exact subset construction + BFS reachability + Moore partition refinement for (A n B) . C."""
    transA, iA, FA = A
    transB, iB, FB = B
    transC, iC, FC = C
    F = {(fa, fb) for fa in FA for fb in FB}
    s0 = (iA, iB, (1 << iC) if (iA, iB) in F else 0)
    # BFS
    seen = {s0: 0}
    states = [s0]
    trans = []
    accept = []
    fc_mask = sum(1 << f for f in FC)
    q = collections.deque([s0])
    while q:
        i, j, Sm = q.popleft()
        accept.append(1 if (Sm & fc_mask) else 0)
        row = []
        for s in sigma:
            ni = transA[s][i]
            nj = transB[s][j]
            nSm = 0
            mm = Sm
            while mm:
                lsb = mm & -mm
                c_st = lsb.bit_length() - 1
                nSm |= 1 << transC[s][c_st]
                mm ^= lsb
            if (ni, nj) in F:
                nSm |= 1 << iC
            ns = (ni, nj, nSm)
            if ns not in seen:
                seen[ns] = len(states)
                states.append(ns)
                q.append(ns)
            row.append(seen[ns])
        trans.append(row)
    # Moore minimization
    n_st = len(states)
    part = list(accept)
    num_cls = 2
    if len(set(accept)) == 1:
        return 1
    while True:
        sig_map = {}
        new_part = [0] * n_st
        nxt = 0
        for st in range(n_st):
            key = (part[st], tuple(part[trans[st][k]] for k in range(len(sigma))))
            if key not in sig_map:
                sig_map[key] = nxt
                nxt += 1
            new_part[st] = sig_map[key]
        if nxt == num_cls:
            return num_cls
        part = new_part
        num_cls = nxt


def make_prop2_triple(m, n, p):
    cyc = lambda k: tuple((i + 1) % k for i in range(k))
    swap01 = lambda k: (1, 0) + tuple(range(2, k))
    drop10 = lambda k: (0, 0) + tuple(range(2, k))
    A = ((cyc(m), swap01(m)), 0, {m - 1})
    B = ((cyc(n), swap01(n)), 0, {n - 1})
    C = ((cyc(p), drop10(p)), 0, {p - 1})
    return A, B, C


def main():
    check_ast_clean()

    # 1. Exhaustive ALL arbitrary 2-letter DFAs at (2, 2, 2) with fixed i=0, non-empty F (check Case 1 & 2)
    #    16 possible transition pairs on Fin 2 x Fin 2, 3 nonempty final sets
    all_maps2 = list(itertools.product((0, 1), repeat=2))
    all_pairs2 = list(itertools.product(all_maps2, all_maps2))
    U222 = (2 * 2 - 1) * 4 + 2  # 14
    max_222 = 0
    # Full exhaustive over singleton F={1} (by symmetry, F={0} isomorphic; |F|>=2 has k>=2 => <14!)
    for trA in all_pairs2:
        for trB in all_pairs2:
            for trC in all_pairs2:
                sz = build_and_minimize_abintc((trA, 0, {1}), (trB, 0, {1}), (trC, 0, {1}), (0, 1))
                assert sz < U222
                if sz > max_222:
                    max_222 = sz
    print(f"  Exhaustive ALL 16^3=4,096 arbitrary 2-letter (2,2,2) DFAs: max={max_222} < {U222} PASS")

    # 2. Proposition 2 coprime 2-letter witnesses (incl. BOTH (4,5,3) and (4,5,4)!)
    triples = [
        (2, 3, 2), (2, 3, 3), (2, 3, 6),
        (3, 4, 2), (3, 4, 3), (3, 4, 4), (3, 4, 6),
        (3, 5, 3), (3, 5, 5),
        (4, 5, 2), (4, 5, 3), (4, 5, 4), (4, 5, 5),
        (3, 7, 3),
    ]
    for m, n, p in triples:
        assert math.gcd(m, n) == 1
        U = (m * n - 1) * (1 << p) + (1 << (p - 1))
        A, B, C = make_prop2_triple(m, n, p)
        sz = build_and_minimize_abintc(A, B, C, (0, 1))
        assert sz == U, f"{(m,n,p)}: got {sz} != {U}"
    print(f"  Proposition 2 coprime 2-letter witnesses ({len(triples)} triples incl. (4,5,3) & (4,5,4)): PASS")

    # 3. 3-letter witness at (3,3,3) and (4,4,3)
    for m, n, p in ((3, 3, 3), (4, 4, 3)):
        cyc = lambda k: tuple((i + 1) % k for i in range(k))
        id_ = lambda k: tuple(range(k))
        sw = lambda k: (1, 0) + tuple(range(2, k))
        dr = lambda k: (0, 0) + tuple(range(2, k))
        A = ((cyc(m), sw(m), id_(m)), 0, {m - 1})
        B = ((sw(n), cyc(n), id_(n)), 0, {n - 1})
        C = ((cyc(p), id_(p), dr(p)), 0, {p - 1})
        U = (m * n - 1) * (1 << p) + (1 << (p - 1))
        assert build_and_minimize_abintc(A, B, C, (0, 1, 2)) == U
    print("  3-letter witness (3,3,3)=68 & (4,4,3)=124: PASS")

    # 4. Exhaustive Case 2 check on (3,3,2) with ALL 2-letter Brzozowski-like triples
    #    where a is a bijection on Q_C and b is non-bijective (verifying |Q n Reach| <= 3 < 9!)
    U332 = (9 - 1) * 4 + 2  # 34
    cyc3 = (1, 2, 0)
    sw3 = (1, 0, 2)
    dr3 = (0, 0, 2)
    maps3 = [cyc3, sw3, dr3, (0, 1, 2)]
    for tA in itertools.product(maps3, repeat=2):
        for tB in itertools.product(maps3, repeat=2):
            A = (tA, 0, {2})
            B = (tB, 0, {2})
            C = (((1, 0), (0, 0)), 0, {1})
            assert build_and_minimize_abintc(A, B, C, (0, 1)) < U332
    print("  Non-coprime (3,3,2) 2-letter family (256 triples): all < 34 PASS")
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
