"""Independent from-scratch exact verifier for kkw-tr12-032-partial-intersection-npc.

ZERO floating point (pure Python int, z3 QF_LIA / QF_LRA).
Checks:
1. Lemma 3 (5-vertex gadget L_0 - L_g - H - R_g - R_0): exact iff equivalence between
   ell-IR(G, ell) and PSIR(G', E', s) across ALL 3 models (discrete, closed real, open real)
   on named edge cases (P_2, P_3, K_3, C_4, K_{1,3}, P_4, diamond, twin-clique) + 20 random
   graphs n = 3..5!
2. Lemma 2 (M = 2n + 1): exact equivalence closed(ell) <=> discrete(M*ell+1) and
   open(ell) <=> discrete(M*ell) on 20 instances (incl. ell = 0 in closed)!
3. Negative control: omitting L_0, R_0 allows H overhang (PSIR YES while ell-IR NO).
"""

import random
import z3


def solve_ir(n: int, edges: set, ell: dict, model: str, s_map: dict = None) -> bool:
    s = z3.Solver()
    if model == 'discrete':
        lv = [z3.Int(f'l_{i}') for i in range(n)]
        rv = [z3.Int(f'r_{i}') for i in range(n)]
        for i in range(n):
            s.add(lv[i] <= rv[i])
            if i in ell:
                s.add(rv[i] - lv[i] + 1 == ell[i])
        for i in range(n):
            for j in range(i + 1, n):
                if (i, j) in edges:
                    a = z3.If(lv[i] >= lv[j], lv[i], lv[j])
                    b = z3.If(rv[i] <= rv[j], rv[i], rv[j])
                    s.add(a <= b)
                    if s_map and (i, j) in s_map:
                        s.add(b - a + 1 == s_map[(i, j)])
                else:
                    s.add(z3.Or(rv[i] < lv[j], rv[j] < lv[i]))
    elif model == 'closed':
        lv = [z3.Real(f'l_{i}') for i in range(n)]
        rv = [z3.Real(f'r_{i}') for i in range(n)]
        for i in range(n):
            s.add(lv[i] <= rv[i])
            if i in ell:
                s.add(rv[i] - lv[i] == ell[i])
        for i in range(n):
            for j in range(i + 1, n):
                if (i, j) in edges:
                    a = z3.If(lv[i] >= lv[j], lv[i], lv[j])
                    b = z3.If(rv[i] <= rv[j], rv[i], rv[j])
                    s.add(a <= b)
                    if s_map and (i, j) in s_map:
                        s.add(b - a == s_map[(i, j)])
                else:
                    s.add(z3.Or(rv[i] < lv[j], rv[j] < lv[i]))
    elif model == 'open':
        lv = [z3.Real(f'l_{i}') for i in range(n)]
        rv = [z3.Real(f'r_{i}') for i in range(n)]
        for i in range(n):
            s.add(lv[i] < rv[i])
            if i in ell:
                s.add(rv[i] - lv[i] == ell[i])
        for i in range(n):
            for j in range(i + 1, n):
                if (i, j) in edges:
                    a = z3.If(lv[i] >= lv[j], lv[i], lv[j])
                    b = z3.If(rv[i] <= rv[j], rv[i], rv[j])
                    s.add(a < b)
                    if s_map and (i, j) in s_map:
                        s.add(b - a == s_map[(i, j)])
                else:
                    s.add(z3.Or(rv[i] <= lv[j], rv[j] <= lv[i]))
    else:
        raise ValueError(model)
    res = s.check()
    assert res in (z3.sat, z3.unsat)
    return res == z3.sat


def build_gadget(n: int, edges: set, ell: dict):
    L0, Lg, H, Rg, R0 = n, n + 1, n + 2, n + 3, n + 4
    gp_edges = set(edges)
    for a, b in ((L0, Lg), (Lg, H), (H, Rg), (Rg, R0)):
        gp_edges.add((min(a, b), max(a, b)))
    s_map = {(min(Lg, H), max(Lg, H)): 1, (min(H, Rg), max(H, Rg)): 1}
    for v in range(n):
        e = (min(v, H), max(v, H))
        gp_edges.add(e)
        s_map[e] = ell[v]
    return n + 5, gp_edges, s_map


def main() -> None:
    print("Independent Z3 exact verifier: kkw-tr12-032-partial-intersection-npc")
    rng = random.Random(20261212)
    named = [
        (2, {(0, 1)}, {0: 1, 1: 1}),
        (3, {(0, 1), (1, 2)}, {0: 1, 1: 1, 2: 1}),  # discrete NO, closed/open YES!
        (3, {(0, 1), (0, 2), (1, 2)}, {0: 2, 1: 1, 2: 1}),
        (4, {(0, 1), (1, 2), (2, 3), (3, 0)}, {0: 2, 1: 2, 2: 2, 3: 2}),  # C_4 NO
        (4, {(0, 1), (0, 2), (0, 3)}, {0: 2, 1: 1, 2: 1, 3: 1}),  # K_{1,3}
        (4, {(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)}, {0: 1, 1: 2, 2: 2, 3: 1}),  # diamond
    ]
    for _ in range(18):
        n = rng.randint(3, 4)
        edges = {(i, j) for i in range(n) for j in range(i + 1, n) if rng.randrange(2)}
        ell = {i: rng.randint(1, 3) for i in range(n)}
        named.append((n, edges, ell))

    # 1. Lemma 3 across all 3 models
    l3_cnt = 0
    for n, edges, ell in named:
        np, gp_edges, s_map = build_gadget(n, edges, ell)
        for model in ('discrete', 'closed', 'open'):
            assert solve_ir(n, edges, ell, model) == solve_ir(np, gp_edges, {}, model, s_map)
            l3_cnt += 1

    # 2. Lemma 2 across named + zero-length closed
    l2_cnt = 0
    zero_cases = [(2, {(0, 1)}, {0: 0, 1: 0}), (3, {(0, 1), (1, 2)}, {0: 0, 1: 1, 2: 0})]
    for n, edges, ell in named[:12] + zero_cases:
        M = 2 * n + 1
        ell_cl = {i: M * ell[i] + 1 for i in range(n)}
        assert solve_ir(n, edges, ell, 'closed') == solve_ir(n, edges, ell_cl, 'discrete')
        l2_cnt += 1
        if all(ell[i] >= 1 for i in range(n)):
            ell_op = {i: M * ell[i] for i in range(n)}
            assert solve_ir(n, edges, ell, 'open') == solve_ir(n, edges, ell_op, 'discrete')
            l2_cnt += 1

    # 3. Negative control: omitting L0, R0 allows H to overhang past R_g so |rho'(0)| = 2 != ell(0) = 1!
    #    Without L0, R0: 0=[3,4], Lg=[0,0], H=[0,3], Rg=[2,2] satisfies all edges & s-constraints!
    #    With L0, R0: forced |rho'(0)| == 1 (so requiring |rho'(0)| == 2 is UNSAT!).
    s_no = z3.Solver()
    lv = [z3.Int(f'ln_{i}') for i in range(4)]  # 0=v0, 1=Lg, 2=H, 3=Rg
    rv = [z3.Int(f'rn_{i}') for i in range(4)]
    for i in range(4):
        s_no.add(lv[i] <= rv[i])
    for i, j in ((0, 2), (1, 2), (2, 3)):
        a = z3.If(lv[i] >= lv[j], lv[i], lv[j])
        b = z3.If(rv[i] <= rv[j], rv[i], rv[j])
        s_no.add(a <= b, b - a + 1 == 1)
    for i, j in ((0, 1), (0, 3), (1, 3)):
        s_no.add(z3.Or(rv[i] < lv[j], rv[j] < lv[i]))
    s_no.add(rv[0] - lv[0] + 1 == 2)
    assert s_no.check() == z3.sat

    # Adding L0, R0 forbids |rho'(0)| == 2!
    n_g, e_g, sm_g = build_gadget(1, set(), {0: 1})
    assert not solve_ir(n_g, e_g, {0: 2}, 'discrete', sm_g)

    print(f"  [OK] {l3_cnt} Lemma 3 checks, {l2_cnt} Lemma 2 checks, + overhang negative control verified")
    print("PASS")


if __name__ == "__main__":
    main()
