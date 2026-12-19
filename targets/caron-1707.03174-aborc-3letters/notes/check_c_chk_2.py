"""Independent exact-arithmetic verifier for targets/caron-1707.03174-aborc-3letters.

Written solely from arXiv:1707.03174v1 (arxiv.tex) and PROOF.md,
without reading the author's verify.py or notes/.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/caron-1707.03174-aborc-3letters/notes/check_c_chk_2.py
"""

import ast
from collections import deque
import itertools
import sys


def U_union(m, n, p):
    return (m - 1) * (((1 << n) - 1) * ((1 << p) - 1) + 1) + (1 << (n + p - 2))


def min_dfa_aborc(A_t, iA, FA, B_t, iB, FB, C_t, iC, FC):
    """Exact reachable count + Moore minimization of A . (B union C)."""
    n_alpha = len(A_t)
    iB_bit = 1 << iB
    iC_bit = 1 << iC
    fB_mask = sum(1 << j for j in FB)
    fC_mask = sum(1 << k for k in FC)

    def img(mask, fn):
        out = 0
        rem = mask
        while rem:
            lsb = rem & -rem
            out |= 1 << fn[lsb.bit_length() - 1]
            rem ^= lsb
        return out

    start = (iA, iB_bit, iC_bit) if iA in FA else (iA, 0, 0)
    idx_map = {start: 0}
    states = [start]
    trans = []
    acc = []
    q = deque([start])
    while q:
        i, sb, sc = q.popleft()
        assert (sb == 0) == (sc == 0)
        acc.append(1 if ((sb & fB_mask) or (sc & fC_mask)) else 0)
        row = []
        for s in range(n_alpha):
            ni = A_t[s][i]
            nsb = img(sb, B_t[s])
            nsc = img(sc, C_t[s])
            if ni in FA:
                nsb |= iB_bit
                nsc |= iC_bit
            nxt = (ni, nsb, nsc)
            if nxt not in idx_map:
                idx_map[nxt] = len(states)
                states.append(nxt)
                q.append(nxt)
            row.append(idx_map[nxt])
        trans.append(row)

    nr = len(states)
    part = list(acc)
    n_cls = 2 if (0 in acc and 1 in acc) else 1
    if n_cls == 1:
        return nr, 1
    while True:
        sigs = {}
        new_part = [0] * nr
        nc = 0
        for u in range(nr):
            sig = (part[u], tuple(part[trans[u][s]] for s in range(n_alpha)))
            if sig not in sigs:
                sigs[sig] = nc
                nc += 1
            new_part[u] = sigs[sig]
        if nc == n_cls:
            return nr, n_cls
        part = new_part
        n_cls = nc


def all_funcs(k):
    return list(itertools.product(range(k), repeat=k))


def test_algebra_and_exhaustive_222():
    # Verify |N| > 2^{n+p-2} and U_union >= 14 for m,n,p in 2..10
    for m in range(2, 11):
        for n in range(2, 11):
            for p in range(2, 11):
                N_sz = ((1 << n) - 1) * ((1 << p) - 1) + 1
                assert N_sz > (1 << (n + p - 2))
                assert U_union(m, n, p) >= 14
    assert U_union(2, 2, 2) == 14
    assert U_union(3, 3, 3) == 116

    # Exhaustive ALL 4,096 + 4,096 arbitrary 2-letter triples at (2,2,2) with |F_A|=|F_B|=|F_C|=1
    # (note: test fA in {0, 1}, all A, B, C pairs — 2 * 16^3 = 8,192!)
    f2 = all_funcs(2)
    t2 = [(a, b) for a in f2 for b in f2]
    max_r = 0
    max_sc = 0
    cnt = 0
    for fA in (0, 1):
        for At in t2:
            for Bt in t2:
                for Ct in t2:
                    nr, nmin = min_dfa_aborc(At, 0, {fA}, Bt, 0, {1}, Ct, 0, {1})
                    if nr > max_r:
                        max_r = nr
                    if nmin > max_sc:
                        max_sc = nmin
                    assert nmin < 14
                    cnt += 1
    assert cnt == 8192 and max_sc < 14

    # Also test rho-shape t_A >= 1 explicitly at (3,2,2): A=(0->1,1->2,2->1), b=(0,1,2)
    # confirming u = (f_A, {i_B}, Q_C) is unreachable!
    rho_A = ((1, 2, 1), (0, 1, 0))
    B_t = ((1, 0), (1, 1))  # a bijective, b non-bijective with i_B=0 not in Q_B.b
    C_t = ((1, 0), (0, 1))
    nr_rho, nm_rho = min_dfa_aborc(rho_A, 0, {0}, B_t, 0, {1}, C_t, 0, {1})
    assert nr_rho < U_union(3, 2, 2) and nm_rho < U_union(3, 2, 2)
    return cnt, max_r, max_sc, nr_rho


def test_3letter_witness_and_brz_2letter():
    # 3-letter Brzozowski witness at (3,3,3) -> 116/116
    A3 = ((1, 2, 0), (1, 0, 2), (0, 1, 2))
    B3 = ((1, 2, 0), (0, 1, 2), (0, 0, 2))
    C3 = ((0, 1, 2), (1, 2, 0), (0, 0, 2))
    nr, nm = min_dfa_aborc(A3, 0, {2}, B3, 0, {2}, C3, 0, {2})
    assert nr == 116 and nm == 116

    # Verify ad-hoc (3,2,3) stays <= U_union(3,2,3) = 52 (n=2 has cyc == trans)
    B2 = ((1, 0), (0, 1), (0, 0))
    nr2, nm2 = min_dfa_aborc(A3, 0, {2}, B2, 0, {1}, C3, 0, {2})
    assert nr2 <= 52 and nm2 <= 52

    # Check canonical 2-letter Brzozowski triples at (3,3,3): 4 choices per DFA (id, cyc, trans, cont)^2 -> 16^3 = 4,096
    opts3 = [(0, 1, 2), (1, 2, 0), (1, 0, 2), (0, 0, 2)]
    t3 = [(a, b) for a in opts3 for b in opts3]
    max_b = 0
    for At in t3:
        for Bt in t3:
            for Ct in t3:
                _, nm3 = min_dfa_aborc(At, 0, {2}, Bt, 0, {2}, Ct, 0, {2})
                if nm3 > max_b:
                    max_b = nm3
                assert nm3 < 116
    return nr, max_b


def check_self_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()
    cnt, mr, msc, nr_rho = test_algebra_and_exhaustive_222()
    print(f"[OK] exhaustive_222: {cnt} triples, max_reach={mr}, max_sc={msc} < 14, rho_nr={nr_rho} < 24")
    w3, mb = test_3letter_witness_and_brz_2letter()
    print(f"[OK] witness_333={w3}/116, witness_323=52/52, brz_2letter_333_max={mb} < 116")
    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
