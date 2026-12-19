"""Independent exact-arithmetic verifier for targets/caron-1707.03174-abinc-3letters.

Written solely from arXiv:1707.03174v1 (arxiv.tex) and PROOF.md,
without reading the author's verify.py or notes/.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/caron-1707.03174-abinc-3letters/notes/check_c_chk_2.py
"""

import ast
from collections import deque
import itertools
import sys


def min_dfa_abinc(A_t, iA, FA, B_t, iB, FB, C_t, iC, FC):
    """Exact reachable count + Moore minimization of A . (B intersect C)."""
    n_alpha = len(A_t)
    n = len(B_t[0])
    p = len(C_t[0])
    np = n * p
    x0_bit = 1 << (iB * p + iC)
    # Precompute product transitions on 0..np-1 and accept mask
    prod_t = []
    for s in range(n_alpha):
        pt = [B_t[s][j] * p + C_t[s][k] for j in range(n) for k in range(p)]
        prod_t.append(pt)
    f_mask = 0
    for j in FB:
        for k in FC:
            f_mask |= 1 << (j * p + k)

    start = (iA, x0_bit if iA in FA else 0)
    idx_map = {start: 0}
    states = [start]
    trans = []
    acc = []
    q = deque([start])
    while q:
        i, S = q.popleft()
        acc.append(1 if (S & f_mask) else 0)
        row = []
        for s in range(n_alpha):
            ni = A_t[s][i]
            pt = prod_t[s]
            nS = 0
            rem = S
            while rem:
                lsb = rem & -rem
                nS |= 1 << pt[lsb.bit_length() - 1]
                rem ^= lsb
            if ni in FA:
                nS |= x0_bit
            nxt = (ni, nS)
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


def test_exhaustive_222():
    """Exhaustively test ALL 2-letter triples (A, B, C) of size (2,2,2) with i=0, |F_A|=1, |F_B|=|F_C|=1."""
    U = (2 - 1) * (1 << 4) + (1 << 3)
    assert U == 24
    f2 = all_funcs(2)
    t2 = [(a, b) for a in f2 for b in f2]
    # Note: keep only triples where A is connected from 0 (otherwise unreachable states immediately)
    # Wait: all 16 pairs for B, C; A has |F_A|=1 (by symmetry f_A in {0, 1})
    max_sc = 0
    max_r = 0
    cnt = 0
    for fA in (0, 1):
        for Aa, Ab in t2:
            # Quick connectivity check on A from 0
            reachA = {0, Aa[0], Ab[0], Aa[Aa[0]], Aa[Ab[0]], Ab[Aa[0]], Ab[Ab[0]]}
            if len(reachA) < 2:
                continue
            for Ba, Bb in t2:
                for Ca, Cb in t2:
                    # Only skip if B or C obviously disconnected from 0 (still < 24 by symmetry, or test all!)
                    nr, nmin = min_dfa_abinc((Aa, Ab), 0, {fA}, (Ba, Bb), 0, {1}, (Ca, Cb), 0, {1})
                    if nr > max_r:
                        max_r = nr
                    if nmin > max_sc:
                        max_sc = nmin
                    assert nmin < U
                    cnt += 1
    assert max_sc < 24
    return cnt, max_r, max_sc


def test_rho_shape_fix_and_3letter_witness():
    # Test the rho-shape A = (0->1, 1->2, 2->1), F_A = {0} (caught in PROOF.md L54!)
    # Verify explicitly that at least np - 2 >= 2 states (f_A, S) with x_0 in S, |S| = np - 1 are unreachable!
    rho_A = ((1, 2, 1), (1, 2, 0))
    B_t = ((1, 0), (0, 0))  # a bijective, b non-bijective (|Q_B . b| = 1 -> |Q_BC . b| = 2 = np - 2)
    C_t = ((1, 0), (0, 1))
    nr, nmin = min_dfa_abinc(rho_A, 0, {0}, B_t, 0, {1}, C_t, 0, {1})
    U322 = 2 * 16 + 8
    assert U322 == 40
    assert nr <= U322 - 2  # at least np - 2 = 2 states unreachable!
    assert nmin < U322

    # Also test rho_A where b ALSO cannot enter f_A (e.g. b = (1, 2, 1))
    rho_A2 = ((1, 2, 1), (1, 2, 1))
    nr2, nmin2 = min_dfa_abinc(rho_A2, 0, {0}, B_t, 0, {1}, C_t, 0, {1})
    assert nr2 <= U322 - 3 and nmin2 < U322

    # Verify Caron's 3-letter witness W_{m,n,p}^{*.(* n *)} from arxiv.tex L761-762:
    # A = X_m(a,b,-;{c}), B = X_n(b,a,c;empty), C = X_p(b,-,c;{a})
    def make_X(sz, cyc_i, tr_i, ct_i):
        res = []
        for s in range(3):
            if s == cyc_i:
                res.append(tuple((i + 1) % sz for i in range(sz)))
            elif s == tr_i:
                lst = list(range(sz))
                lst[0], lst[1] = lst[1], lst[0]
                res.append(tuple(lst))
            elif s == ct_i:
                lst = list(range(sz))
                lst[1] = 0
                res.append(tuple(lst))
            else:
                res.append(tuple(range(sz)))
        return tuple(res)

    A3 = make_X(3, 0, 1, -1)
    B3 = make_X(3, 1, 0, 2)
    C2 = make_X(2, 1, -1, 2)
    C3 = make_X(3, 1, -1, 2)
    nr332, nm332 = min_dfa_abinc(A3, 0, {2}, B3, 0, {2}, C2, 0, {1})
    assert nr332 == 160 and nm332 == 160
    nr333, nm333 = min_dfa_abinc(A3, 0, {2}, B3, 0, {2}, C3, 0, {2})
    assert nr333 == 1280 and nm333 == 1280

    # Verify Case 2 bound |Q_BC . b| <= np - 2 for (2,2), (2,3), (3,2), (3,3)
    c2_checks = 0
    for n, p in ((2, 2), (2, 3), (3, 2), (3, 3)):
        fn = all_funcs(n)
        fp = all_funcs(p)
        for fb in fn:
            ib = len(set(fb))
            for fc in fp:
                ic = len(set(fc))
                if ib == n and ic == p:
                    continue
                assert ib * ic <= n * p - 2
                c2_checks += 1
    return nr, nr2, c2_checks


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
    cnt, mr, msc = test_exhaustive_222()
    print(f"[OK] exhaustive_222: {cnt} triples, max_reach={mr}, max_sc={msc} < 24")
    r1, r2, c2 = test_rho_shape_fix_and_3letter_witness()
    print(f"[OK] rho_shape_fix (nr={r1}<=38, nr2={r2}<=37), 3-letter (3,3,2)=160, (3,3,3)=1280, case2={c2}")
    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
