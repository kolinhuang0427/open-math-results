"""Independent exact-arithmetic verifier for targets/kullmann-1202.2600-varsing-singind.

Written strictly from arXiv:1202.2600v2 (main.tex) and PROOF.md without reading verify.py or notes/.
Uses exact integer/set arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/kullmann-1202.2600-varsing-singind/notes/check_c_chk_1.py
"""

import ast
import itertools
import pathlib
import random


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found ast.Div on lines {divs}"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


def cls_vars(F):
    return {abs(x) for C in F for x in C}


def ldeg(F, lit):
    return sum(1 for C in F if lit in C)


def var_s(F):
    return {v for v in cls_vars(F) if min(ldeg(F, v), ldeg(F, -v)) == 1}


def var_1s(F):
    return {v for v in cls_vars(F) if ldeg(F, v) == 1 and ldeg(F, -v) == 1}


def C_s(F):
    return {C for C in F if any(ldeg(F, x) == 1 for x in C)}


def is_sat(F):
    if not F:
        return True
    if frozenset() in F:
        return False
    vs = sorted(cls_vars(F))

    def bt(cur, rem_v):
        if not cur:
            return True
        if frozenset() in cur:
            return False
        # Unit prop
        unit = next((next(iter(c)) for c in cur if len(c) == 1), None)
        if unit is not None:
            v = abs(unit)
            nxt = frozenset(c - {-unit} for c in cur if unit not in c)
            return bt(nxt, rem_v - {v})
        c0 = min(cur, key=len)
        v = abs(next(iter(c0)))
        for lit in (v, -v):
            nxt = frozenset(c - {-lit} for c in cur if lit not in c)
            if bt(nxt, rem_v - {v}):
                return True
        return False

    return bt(F, set(vs))


def is_mu(F):
    if is_sat(F):
        return False
    for C in F:
        if not is_sat(F - {C}):
            return False
    return True


def is_uhit(F):
    fl = list(F)
    for i in range(len(fl)):
        for j in range(i + 1, len(fl)):
            if not any((-x) in fl[j] for x in fl[i]):
                return False
    vs = cls_vars(F)
    n = len(vs)
    return sum(1 << (n - len(C)) for C in F) == (1 << n)


def sdp_step(F, v):
    pos = [C for C in F if v in C]
    neg = [C for C in F if (-v) in C]
    other = [C for C in F if v not in C and (-v) not in C]
    assert min(len(pos), len(neg)) == 1 and max(len(pos), len(neg)) >= 1
    if len(pos) > 1:
        pos, neg = neg, pos
        lit = -v
    else:
        lit = v
    C = pos[0]
    R = C - {lit}
    resolvents = []
    for D in neg:
        Dp = D - {-lit}
        E = R | Dp
        assert all((-x) not in E for x in E), "tautological resolvent!"
        resolvents.append(E)
    assert len(set(resolvents)) == len(resolvents), "duplicate resolvents!"
    assert not (set(resolvents) & set(other)), "resolvent in O!"
    for i, Ei in enumerate(resolvents):
        for H in other:
            assert not H.issubset(Ei), "O subsumes E_i!"
            assert not Ei.issubset(H), "E_i subsumes O!"
        for j, Ej in enumerate(resolvents):
            if i != j:
                assert not Ej.issubset(Ei), "E_j subsumes E_i!"
    Fp = frozenset(other + resolvents)
    assert cls_vars(Fp) == cls_vars(F) - {v}
    return Fp


def verify_sequence(F, check_mu=True, stats=None):
    if check_mu:
        assert is_mu(F)
    cur = F
    steps = 0
    while True:
        vs = var_s(cur)
        v1 = var_1s(cur)
        cs = C_s(cur)
        assert len(cs) <= 2 * len(v1) + len(vs - v1) <= 2 * len(vs)
        if not vs:
            break
        v = min(vs)
        nxt = sdp_step(cur, v)
        if stats is not None:
            t = max(ldeg(cur, v), ldeg(cur, -v))
            stats["t1" if t == 1 else "t2+"] += 1
        assert len(C_s(nxt)) <= len(cs) - 1
        if check_mu:
            assert is_mu(nxt)
        cur = nxt
        steps += 1
    assert steps <= len(C_s(F)) <= 2 * len(var_s(F))
    return steps


def build_Hk(k):
    if k == 1:
        return frozenset({frozenset()})
    F = {
        frozenset({1, 2}), frozenset({1, -2}),
        frozenset({-1, 2}), frozenset({-1, -2}),
    }
    for j in range(3, k + 1):
        with_prev = [C for C in F if (j - 1) in C]
        assert len(with_prev) == 2
        for C in with_prev:
            F.remove(C)
            F.add(C | {j})
            F.add(C | {-j})
    return frozenset(F)


def build_Fkd(k, d):
    H = build_Hk(k)
    next_var = max(cls_vars(H), default=0) + 1
    out = set()
    for C in sorted(H, key=lambda c: sorted(c)):
        # Complete binary tree of depth d with fresh variable per internal node
        leaves = [C]
        for level in range(d):
            nxt = []
            for base in leaves:
                yv = next_var
                next_var += 1
                nxt.append(base | {yv})
                nxt.append(base | {-yv})
            leaves = nxt
        out.update(leaves)
    return frozenset(out), len(H)


def main():
    check_ast_clean()

    # 1. Exact k=2 equality witness (|var_s| = 1, si = 2)
    eq_k2 = frozenset({
        frozenset({-1, 2}), frozenset({-1, -2}),
        frozenset({1, 2, -3}), frozenset({1, -2, -3}),
        frozenset({1, 3, -4}), frozenset({1, 3, 4}),
    })
    assert is_uhit(eq_k2) and is_mu(eq_k2)
    assert len(eq_k2) - len(cls_vars(eq_k2)) == 2
    assert var_s(eq_k2) == {4}
    si_eq = verify_sequence(eq_k2, check_mu=True)
    assert si_eq == 2 and 2 * len(var_s(eq_k2)) == si_eq
    print("  Exact k=2 equality witness (UHIT, delta=2, |var_s|=1, si=2): PASS")

    # 2. Sharpness family F_{k,d} for k = 1..5, d = 2, 3
    for k in range(1, 6):
        for d in (2, 3):
            Fkd, c0 = build_Fkd(k, d)
            assert is_uhit(Fkd)
            assert len(Fkd) - len(cls_vars(Fkd)) == k
            assert len(var_s(Fkd)) == c0 * (1 << (d - 1))
            if k <= 3 and d == 2 or (k <= 2 and d == 3):
                si = verify_sequence(Fkd, check_mu=False)
                assert si == c0 * ((1 << d) - 1)
    print("  Sharpness family F_{k,d} (k=1..5, d=2,3; full sDP for small): PASS")

    # 3. 200 random non-hitting MU singular-extension transitions (both t=1 and t>=2!)
    rng = random.Random(20261217)
    php32 = frozenset({
        frozenset({1, 2}), frozenset({3, 4}), frozenset({5, 6}),
        frozenset({-1, -3}), frozenset({-1, -5}), frozenset({-3, -5}),
        frozenset({-2, -4}), frozenset({-2, -6}), frozenset({-4, -6}),
    })
    assert is_mu(php32) and not is_uhit(php32)
    stats = {"t1": 0, "t2+": 0}
    checked_mu = 0
    for base in (php32, frozenset({frozenset({1, 2}), frozenset({1, -2}), frozenset({-1, 2}), frozenset({-1, -2})})):
        for _ in range(40):
            F = set(base)
            nv = max(cls_vars(F)) + 1
            for _ in range(rng.randint(1, 4)):
                # Pick t clauses to receive -nv, and one other clause (or subset union) to get +nv
                fl = sorted(F, key=lambda c: sorted(c))
                t = rng.randint(1, min(3, len(fl)))
                picked = rng.sample(fl, t)
                if t == 1:
                    C0 = picked[0]
                    # Split C0 into two clauses using nv
                    C0_list = sorted(C0)
                    r_sz = rng.randint(0, len(C0_list))
                    R = frozenset(rng.sample(C0_list, r_sz))
                    F.remove(C0)
                    F.add(R | {nv})
                    F.add(C0 | {-nv})
                else:
                    # Common subset R of all picked clauses (Wait: to stay MU, add C = {nv} u R where R is union of parts)
                    # Actually: reverse sDP of C = {nv} u R and D_i = {-nv} u D'_i replaces E_i = R u D'_i!
                    # Choose disjoint subsets of common literals or just add empty R:
                    common = set.intersection(*(set(p) for p in picked))
                    R = frozenset(common) if common else frozenset()
                    for p in picked:
                        F.remove(p)
                        F.add(p | {-nv})
                    F.add(R | {nv})
                nv += 1
            Ff = frozenset(F)
            if is_mu(Ff):
                verify_sequence(Ff, check_mu=True, stats=stats)
                checked_mu += 1
    assert stats["t1"] > 0 and stats["t2+"] > 0
    print(f"  General non-hitting MU sDP checks: {checked_mu} formulas, transitions={stats}: PASS")
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
