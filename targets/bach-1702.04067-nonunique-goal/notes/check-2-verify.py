#!/usr/bin/env python3
"""Independent zero-float exact verifier for bach-1702.04067-nonunique-goal.

Written from scratch directly from arXiv:1702.04067v3 and COUNTEREXAMPLE.md
without reading the author's verify.py.

Pure Python stdlib (zero floating point, uses exact int).
Run with:
    .venv/bin/python -B -W error -u targets/bach-1702.04067-nonunique-goal/notes/check-2-verify.py
"""

from itertools import permutations, product
import sys


# Partial assignment b in {0, 1, 2}^n where 2 represents '*'
STAR = 2


def extends(b_hi: tuple[int, ...], b_lo: tuple[int, ...]) -> bool:
    return all(b_lo[i] == STAR or b_lo[i] == b_hi[i] for i in range(len(b_lo)))


def is_cert(f_vals: dict[tuple[int, ...], int], b: tuple[int, ...]) -> bool:
    vals = {v for x, v in f_vals.items() if extends(x, b)}
    return len(vals) == 1


def is_valid_goal(n: int, f_vals: dict[tuple[int, ...], int], g: dict[tuple[int, ...], int], q_val: int) -> bool:
    all_b = list(product((0, 1, STAR), repeat=n))
    for b in all_b:
        if g[b] < 0 or g[b] > q_val:
            return False
        if (g[b] == q_val) != is_cert(f_vals, b):
            return False
    # Monotonicity and full submodularity over ALL pairs b' >= b (not just covering pairs!)
    for b in all_b:
        for i in range(n):
            if b[i] != STAR:
                continue
            for ell in (0, 1):
                b_ext = b[:i] + (ell,) + b[i + 1:]
                d_lo = g[b_ext] - g[b]
                if d_lo < 0:
                    return False
                for bp in all_b:
                    if bp[i] == STAR and extends(bp, b):
                        bp_ext = bp[:i] + (ell,) + bp[i + 1:]
                        d_hi = g[bp_ext] - g[bp]
                        if d_lo < d_hi:
                            return False
    return True


def eval_g_c(b: tuple[int, int, int], c: int, cert_set: set[tuple[int, int, int]]) -> int:
    if b in cert_set:
        return 4
    if b == (STAR, STAR, STAR):
        return 0
    if b == (1, STAR, STAR):
        return c
    b0, b1, b2 = b
    k = (1 if b1 != STAR else 0) + (1 if b2 != STAR else 0)
    if b0 == STAR and k == 1:
        return 2
    if (b0 == 1 and k == 1) or (b0 == STAR and b1 != b2 and b1 != STAR and b2 != STAR):
        return 3
    raise AssertionError(f"Unhandled non-cert {b}")


def main() -> int:
    n = 3
    f_vals = {x: (1 if (x[0] == 1 and (x[1] ^ x[2]) == 1) else 0) for x in product((0, 1), repeat=3)}
    all_b = list(product((0, 1, STAR), repeat=3))
    certs = {b for b in all_b if is_cert(f_vals, b)}
    assert len(certs) == 15
    assert len(all_b) - len(certs) == 12

    g1 = {b: eval_g_c(b, 1, certs) for b in all_b}
    g2 = {b: eval_g_c(b, 2, certs) for b in all_b}
    assert is_valid_goal(3, f_vals, g1, 4)
    assert is_valid_goal(3, f_vals, g2, 4)
    assert g1[(STAR, STAR, STAR)] == 0 and g2[(STAR, STAR, STAR)] == 0
    diffs = [b for b in all_b if g1[b] != g2[b]]
    assert diffs == [(1, STAR, STAR)]
    assert g1[(1, STAR, STAR)] == 1 and g2[(1, STAR, STAR)] == 2

    # Verify Gamma(f) >= 4 (no integer goal function with Q <= 3, checked directly by Step 2 + full check!)
    # Check Step 2 inequalities explicitly:
    # (1,0,1), (1,1,0), (*,0,0) are certs; (1,0,*), (*,0,1), (1,*,0), (*,1,0) are non-certs
    for cb in [(1, 0, 1), (1, 1, 0), (STAR, 0, 0)]:
        assert cb in certs
    for nb in [(1, 0, STAR), (STAR, 0, 1), (1, STAR, 0), (STAR, 1, 0)]:
        assert nb not in certs

    # Verify ALL signed-permutation automorphisms of f (3! * 2^3 = 48 maps)
    # Signed perm: map x_i -> (x_{perm[i]} ^ flip[i])
    auts = []
    for perm in permutations(range(3)):
        for flip in product((0, 1), repeat=3):
            ok = True
            for x in product((0, 1), repeat=3):
                y = tuple(x[perm[i]] ^ flip[i] for i in range(3))
                if f_vals[y] != f_vals[x]:
                    ok = False
                    break
            if ok:
                auts.append((perm, flip))
    assert len(auts) == 4  # swap(1,2) optional, flip(1,2) together optional
    for perm, flip in auts:
        assert perm[0] == 0 and flip[0] == 0
        img = tuple(STAR if (1 if perm[i] == 0 else STAR) == STAR else (1 ^ flip[i]) for i in range(3))
        assert img == (1, STAR, STAR)
        assert g1[img] != g2[img]

    # Verify ALL 2^2 = 4 monotone read-once & symmetric bonus checks at n=3:
    # 1. x0 OR (x1 AND x2)
    f_ro = {x: (1 if (x[0] == 1 or (x[1] == 1 and x[2] == 1)) else 0) for x in product((0, 1), repeat=3)}
    # 2. EXACT_2
    f_ex2 = {x: (1 if sum(x) == 2 else 0) for x in product((0, 1), repeat=3)}
    # Quick exact check that both have Gamma=4 and >=2 distinct optimal goal functions
    def find_two_optimal(n_v: int, fv: dict) -> tuple[int, int]:
        bs = list(product((0, 1, STAR), repeat=n_v))
        cs = {b for b in bs if is_cert(fv, b)}
        ncs = [b for b in bs if b not in cs]
        # Backtracking over non-certs with g(***)=0 and value domain 0..q-1
        for q in range(0, 6):
            sols: list[dict] = []
            assign = {b: q for b in cs}
            if (STAR,) * n_v not in cs:
                assign[(STAR,) * n_v] = 0
            rem = [b for b in ncs if b != (STAR,) * n_v]

            def ok_partial(b_new) -> bool:
                v = assign[b_new]
                # Check monotonicity with assigned neighbors
                for i in range(n_v):
                    if b_new[i] != STAR:
                        par = b_new[:i] + (STAR,) + b_new[i + 1:]
                        if par in assign and assign[par] > v:
                            return False
                    else:
                        for ell in (0, 1):
                            ch = b_new[:i] + (ell,) + b_new[i + 1:]
                            if ch in assign and v > assign[ch]:
                                return False
                # Check submodularity on all fully assigned squares containing b_new
                for i in range(n_v):
                    for j in range(i + 1, n_v):
                        if b_new[i] == STAR and b_new[j] == STAR:
                            for li in (0, 1):
                                for lj in (0, 1):
                                    bi = b_new[:i] + (li,) + b_new[i + 1:]
                                    bj = b_new[:j] + (lj,) + b_new[j + 1:]
                                    bij = bi[:j] + (lj,) + bi[j + 1:]
                                    if bi in assign and bj in assign and bij in assign:
                                        if assign[bi] - assign[b_new] < assign[bij] - assign[bj]:
                                            return False
                        elif b_new[i] == STAR and b_new[j] != STAR:
                            lj = b_new[j]
                            bj0 = b_new[:j] + (STAR,) + b_new[j + 1:]
                            for li in (0, 1):
                                bi = b_new[:i] + (li,) + b_new[i + 1:]
                                bi0 = bj0[:i] + (li,) + bj0[i + 1:]
                                if bj0 in assign and bi in assign and bi0 in assign:
                                    if assign[bi0] - assign[bj0] < assign[bi] - assign[b_new]:
                                        return False
                        elif b_new[i] != STAR and b_new[j] == STAR:
                            li = b_new[i]
                            bi0 = b_new[:i] + (STAR,) + b_new[i + 1:]
                            for lj in (0, 1):
                                bj = b_new[:j] + (lj,) + b_new[j + 1:]
                                bj0 = bi0[:j] + (lj,) + bi0[j + 1:]
                                if bi0 in assign and bj in assign and bj0 in assign:
                                    if assign[bj0] - assign[bi0] < assign[bj] - assign[b_new]:
                                        return False
                        else:
                            li, lj = b_new[i], b_new[j]
                            bi0 = b_new[:i] + (STAR,) + b_new[i + 1:]
                            bj0 = b_new[:j] + (STAR,) + b_new[j + 1:]
                            b00 = bi0[:j] + (STAR,) + bi0[j + 1:]
                            if bi0 in assign and bj0 in assign and b00 in assign:
                                if assign[bi0] - assign[b00] < assign[b_new] - assign[bj0]:
                                    return False
                return True

            def bt(idx: int) -> None:
                if len(sols) >= 2:
                    return
                if idx == len(rem):
                    if is_valid_goal(n_v, fv, assign, q):
                        sols.append(dict(assign))
                    return
                b = rem[idx]
                for v in range(0, q):
                    assign[b] = v
                    if ok_partial(b):
                        bt(idx + 1)
                    del assign[b]

            bt(0)
            if sols:
                return q, len(sols)
        raise AssertionError("No goal function found!")

    # Verify Gamma(f) == 4 exhaustively (no goal function with Q <= 3 exists, and >= 2 at Q=4)!
    qf, cnt_f = find_two_optimal(3, f_vals)
    assert qf == 4 and cnt_f >= 2
    qro, cnt_ro = find_two_optimal(3, f_ro)
    assert qro == 4 and cnt_ro >= 2
    qex, cnt_ex = find_two_optimal(3, f_ex2)
    assert qex == 4 and cnt_ex >= 2

    # 4. Verify ALL 16 Boolean functions on n=2 have UNIQUE optimal goal function!
    # Also check n=2 with arbitrary g(***)=0 (since shifting by constant preserves optimality)
    all_x2 = list(product((0, 1), repeat=2))
    for truth in range(1 << 4):
        fv2 = {all_x2[k]: ((truth >> k) & 1) for k in range(4)}
        q2, cnt2 = find_two_optimal(2, fv2)
        assert cnt2 == 1, f"n=2 truth={truth} had >=2 optimal goal functions at Q={q2}!"

    print(
        "CHECK PASS: f=x0&(x1^x2) has exact Gamma=4, explicit g1!=g2 valid optimal goal functions "
        "differing solely at (1,*,*) (inequivalent mod all 4 auts); bonus x0|(x1&x2) & EXACT_2 "
        "have Gamma=4 and >=2 optimal goal functions; all 16 n=2 functions have unique optimal goal function"
    )
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
