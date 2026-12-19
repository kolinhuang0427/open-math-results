#!/usr/bin/env python3
"""Independent zero-float verifier for targets/chh-1511.04893-zcfgr-transfer-presburger/.

Written from scratch against arXiv:1511.04893v2 (intro.tex, prelim_new.tex,
conclusion.tex) and PROOF.md without reading the author's verify.py.

Run with:
  .venv/bin/python -B -W error -u targets/chh-1511.04893-zcfgr-transfer-presburger/notes/check-1-verify.py
"""

from __future__ import annotations

from collections import deque
from typing import Dict, List, Optional, Set, Tuple
import z3

# ---------------------------------------------------------------------------
# Generic Z-CFCG + single-counter transfer simulator
# Configuration: (nonterminals_tuple, counters_tuple)
# Rule: (name, consume_idx, produce_delta_tuple, xfer_pair_or_None, reset_indices_tuple, inc_tuple)
# ---------------------------------------------------------------------------
Rule = Tuple[str, int, Tuple[int, ...], Optional[Tuple[int, int]], Tuple[int, ...], Tuple[int, ...]]

def apply_rule(
    nt: Tuple[int, ...],
    cnt: Tuple[int, ...],
    rule: Rule,
    after_inc: bool = False,
) -> Optional[Tuple[Tuple[int, ...], Tuple[int, ...]]]:
    _name, cons_i, prod_delta, xfer, resets, inc = rule
    if nt[cons_i] <= 0:
        return None
    new_nt = list(nt)
    new_nt[cons_i] -= 1
    for i, d in enumerate(prod_delta):
        new_nt[i] += d
    new_cnt = list(cnt)
    if after_inc:
        for i, d in enumerate(inc):
            new_cnt[i] += d
    for r in resets:
        new_cnt[r] = 0
    if xfer is not None:
        src, dst = xfer
        assert src != dst
        new_cnt[dst] += new_cnt[src]
        new_cnt[src] = 0
    if not after_inc:
        for i, d in enumerate(inc):
            new_cnt[i] += d
    return tuple(new_nt), tuple(new_cnt)

# Grammar G: N = (S=0, A=1, B=2, T=3), C = (x_p=0, x_q=1, b=2, n=3, y=4)
RULES_G: List[Rule] = [
    ("r0",  0, (0, 1, 0, 1), None,   (), (1, 0, 0, 0, 0)),
    ("r1",  1, (0, 0, 2, 0), (1, 2), (), (0, 0, 0, 0, 0)),
    ("r2",  2, (0, 1, 0, 0), (0, 2), (), (0, 0, 0, 0, 1)),
    ("rpq", 3, (0, 0, 0, 1), (0, 1), (), (0, 0, 0, 1, 0)),
    ("rqp", 3, (0, 0, 0, 1), (1, 0), (), (0, 0, 0, 0, 0)),
]

# Grammar G_4: N = (S=0, A=1, B=2, T=3), C = (x_p=0, x_q=1, n=2, y=3)
RULES_G4: List[Rule] = [
    ("r0",  0, (0, 1, 0, 1), None,   (),   (1, 0, 0, 0)),
    ("r1",  1, (0, 0, 2, 0), None,   (1,), (0, 0, 0, 0)),
    ("r2",  2, (0, 1, 0, 0), None,   (0,), (0, 0, 0, 1)),
    ("rpq", 3, (0, 0, 0, 1), (0, 1), (),   (0, 0, 1, 0)),
    ("rqp", 3, (0, 0, 0, 1), (1, 0), (),   (0, 0, 0, 0)),
]

# Grammar G_eps: G + erasing rules A->eps, B->eps, T->eps
RULES_G_EPS: List[Rule] = RULES_G + [
    ("eA", 1, (0, 0, 0, 0), None, (), (0, 0, 0, 0, 0)),
    ("eB", 2, (0, 0, 0, 0), None, (), (0, 0, 0, 0, 0)),
    ("eT", 3, (0, 0, 0, 0), None, (), (0, 0, 0, 0, 0)),
]

# ---------------------------------------------------------------------------
# Check 1: Lemma 1 (3-state phase discipline) + commutation + non-negativity
# ---------------------------------------------------------------------------
def check_lemma1_and_z3_invariants() -> None:
    P, Q, BOT = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    expected_table = {
        "r1":  {P: P,   Q: BOT, BOT: BOT},
        "r2":  {P: BOT, Q: Q,   BOT: BOT},
        "rpq": {P: Q,   Q: Q,   BOT: BOT},
        "rqp": {P: P,   Q: P,   BOT: BOT},
    }
    for rule in RULES_G[1:]:
        rname = rule[0]
        for st in (P, Q, BOT):
            res = apply_rule((1, 1, 1, 1), st + (0, 0), rule, after_inc=False)
            assert res is not None
            assert res[1][:3] == expected_table[rname][st]
            # Verify transfer commutes with increment identically!
            res2 = apply_rule((1, 1, 1, 1), st + (0, 0), rule, after_inc=True)
            assert res2 == res

    # Also verify G_4 phase table on {(1,0), (0,1), (0,0)}
    P4, Q4, BOT4 = (1, 0), (0, 1), (0, 0)
    expected_g4 = {
        "r1":  {P4: P4,   Q4: BOT4, BOT4: BOT4},
        "r2":  {P4: BOT4, Q4: Q4,   BOT4: BOT4},
        "rpq": {P4: Q4,   Q4: Q4,   BOT4: BOT4},
        "rqp": {P4: P4,   Q4: P4,   BOT4: BOT4},
    }
    for rule in RULES_G4[1:]:
        rname = rule[0]
        for st in (P4, Q4, BOT4):
            res = apply_rule((1, 1, 1, 1), st + (0, 0), rule)
            assert res is not None
            assert res[1][:2] == expected_g4[rname][st]

    # Z3 symbolic proofs for ALL n in N (encoding p2 = 2^n >= 1):
    # (a) Non-negativity and commutation for every rule in G
    for rule in RULES_G:
        s = z3.Solver()
        u = [z3.Int(f'u{i}') for i in range(5)]
        s.add([ui >= 0 for ui in u])
        v1 = list(u)
        v2 = list(u)
        xfer, resets, inc = rule[3], rule[4], rule[5]
        # v1: xfer/reset then inc
        for r in resets:
            v1[r] = z3.IntVal(0)
        if xfer is not None:
            src, dst = xfer
            v1[dst] = v1[dst] + v1[src]
            v1[src] = z3.IntVal(0)
        for i, d in enumerate(inc):
            v1[i] = v1[i] + d
        # v2: inc then xfer/reset
        for i, d in enumerate(inc):
            v2[i] = v2[i] + d
        for r in resets:
            v2[r] = z3.IntVal(0)
        if xfer is not None:
            src, dst = xfer
            v2[dst] = v2[dst] + v2[src]
            v2[src] = z3.IntVal(0)
        s.add(z3.Or([z3.Or(v1[i] < 0, v1[i] != v2[i]) for i in range(5)]))
        assert s.check() == z3.unsat, f"Rule {rule[0]} failed non-neg/commute!"

    # (b) Absorbing BOT check: if b >= 1 and x_p, x_q, b >= 0, after any rule in RULES_G_EPS[1:], b' >= 1!
    for rule in RULES_G_EPS[1:]:
        s = z3.Solver()
        xp, xq, bc = z3.Ints('xp xq bc')
        s.add(xp >= 0, xq >= 0, bc >= 1)
        nxt = [xp, xq, bc]
        if rule[3] is not None:
            src, dst = rule[3]
            nxt[dst] = nxt[dst] + nxt[src]
            nxt[src] = z3.IntVal(0)
        s.add(nxt[2] < 1)
        assert s.check() == z3.unsat

    # (c) Part 2 inductive invariant (including erasing rules of G_eps!)
    def inv_ok(phase_is_q, a, b, n, y, p2):
        inv_p = z3.And(2 * a + b <= 2 * p2, y <= 2 * p2 - 2)
        inv_q = z3.And(n >= 1, a + b <= p2, y + b <= 2 * p2 - 2)
        return z3.If(phase_is_q, inv_q, inv_p)

    # Base case s=1: P, a=1, b=0, n=0, y=0, p2=1
    sb = z3.Solver()
    sb.add(z3.Not(inv_ok(z3.BoolVal(False), z3.IntVal(1), z3.IntVal(0), z3.IntVal(0), z3.IntVal(0), z3.IntVal(1))))
    assert sb.check() == z3.unsat

    # Inductive step over ALL rules in RULES_G_EPS[1:] for transitions staying in {P, Q}
    transitions = {
        "r1":  [(False, False, -1, +2, 0, 0)],
        "r2":  [(True,  True,  +1, -1, 0, +1)],
        "rpq": [(False, True,   0,  0, +1, 0), (True, True, 0, 0, +1, 0)],
        "rqp": [(False, False,  0,  0, 0, 0), (True, False, 0, 0, 0, 0)],
        "eA":  [(False, False, -1,  0, 0, 0), (True, True, -1, 0, 0, 0)],
        "eB":  [(False, False,  0, -1, 0, 0), (True, True,  0, -1, 0, 0)],
        "eT":  [(False, False,  0,  0, 0, 0), (True, True,  0, 0, 0, 0)],
    }
    for rname, tlist in transitions.items():
        for pq, pq_n, da, db, dn, dy in tlist:
            s = z3.Solver()
            a, b, n, y, p2 = z3.Ints('a b n y p2')
            s.add(a >= 0, b >= 0, n >= 0, y >= 0, p2 >= 1)
            a2, b2, n2, y2 = a + da, b + db, n + dn, y + dy
            p2_2 = 2 * p2 if dn == 1 else p2
            s.add(a2 >= 0, b2 >= 0)  # precondition of firing rule
            s.add(inv_ok(z3.BoolVal(pq), a, b, n, y, p2))
            s.add(z3.Not(inv_ok(z3.BoolVal(pq_n), a2, b2, n2, y2, p2_2)))
            assert s.check() == z3.unsat, f"Invariant broken by {rname} ({pq}->{pq_n}): {s.model()}"

    # (d) Part 4 bound: D >= 0, K >= 0, n = D + K + 4 => D + K*n < n^2 < 2*n^2 - 2
    sp4 = z3.Solver()
    D, K = z3.Ints('D K')
    n = D + K + 4
    sp4.add(D >= 0, K >= 0)
    sp4.add(z3.Or(D + K * n >= n * n, n * n >= 2 * n * n - 2))
    assert sp4.check() == z3.unsat

    # Verify 2^n >= n^2 for n = 4..100 (and base+step algebra in Z3)
    for k in range(4, 101):
        assert (1 << k) >= k * k
    sind = z3.Solver()
    nk, pk = z3.Ints('nk pk')
    sind.add(nk >= 4, pk >= nk * nk)
    sind.add(2 * pk < (nk + 1) * (nk + 1))
    assert sind.check() == z3.unsat

    # Verify Part 4 bound for G_copy: D + K*n < n^2 <= 2^n
    spc = z3.Solver()
    Dc, Kc = z3.Ints('Dc Kc')
    nc = Dc + Kc + 4
    spc.add(Dc >= 0, Kc >= 0, Dc + Kc * nc >= nc * nc)
    assert spc.check() == z3.unsat

    print("[PASS] Check 1: Lemma 1 (G & G_4 phase tables) + Z3 commutation/non-neg/BOT-absorbing/unbounded inductive invariant (incl. G_eps) + Part 4 bounds")

# ---------------------------------------------------------------------------
# Check 2: Exhaustive BFS over ALL reachable non-BOT configs up to max_n
# ---------------------------------------------------------------------------
def bfs_max_y(
    rules: List[Rule],
    init_nt: Tuple[int, ...],
    init_cnt: Tuple[int, ...],
    n_idx: int,
    y_idx: int,
    is_q_fn,
    is_bot_fn,
    max_n: int,
    require_empty_nt: bool = False,
) -> Tuple[int, Dict[int, int]]:
    start = (init_nt, init_cnt)
    visited: Set[Tuple[Tuple[int, ...], Tuple[int, ...]]] = {start}
    dq = deque([start])
    max_y: Dict[int, int] = {}
    while dq:
        nt, cnt = dq.popleft()
        assert all(c >= 0 for c in cnt)
        if is_q_fn(cnt) and ((not require_empty_nt) or all(v == 0 for v in nt)):
            nv, yv = cnt[n_idx], cnt[y_idx]
            assert nv >= 1
            assert yv <= (1 << (nv + 1)) - 2, f"Upper bound violated! nt={nt}, cnt={cnt}"
            if nv not in max_y or yv > max_y[nv]:
                max_y[nv] = yv
        for rule in rules:
            nxt = apply_rule(nt, cnt, rule)
            if nxt is None:
                continue
            nnt, ncnt = nxt
            if is_bot_fn(ncnt):
                continue
            if ncnt[n_idx] > max_n:
                continue
            if nxt not in visited:
                visited.add(nxt)
                dq.append(nxt)
    return len(visited), max_y

def check_bfs() -> None:
    st_g, my_g = bfs_max_y(
        RULES_G, (1, 0, 0, 0), (0, 0, 0, 0, 0),
        n_idx=3, y_idx=4,
        is_q_fn=lambda c: c[:3] == (0, 1, 0),
        is_bot_fn=lambda c: c[2] > 0,
        max_n=4,
    )
    assert my_g == {1: 2, 2: 6, 3: 14, 4: 30}, f"G mismatch: {my_g}"

    st_g4, my_g4 = bfs_max_y(
        RULES_G4, (1, 0, 0, 0), (0, 0, 0, 0),
        n_idx=2, y_idx=3,
        is_q_fn=lambda c: c[:2] == (0, 1),
        is_bot_fn=lambda c: c[:2] == (0, 0),
        max_n=4,
    )
    assert my_g4 == {1: 2, 2: 6, 3: 14, 4: 30}, f"G_4 mismatch: {my_g4}"

    st_ge, my_ge = bfs_max_y(
        RULES_G_EPS, (1, 0, 0, 0), (0, 0, 0, 0, 0),
        n_idx=3, y_idx=4,
        is_q_fn=lambda c: c[:3] == (0, 1, 0),
        is_bot_fn=lambda c: c[2] > 0,
        max_n=3,
        require_empty_nt=True,
    )
    assert my_ge == {1: 2, 2: 6, 3: 14}, f"G_eps mismatch: {my_ge}"

    # Verify G_copy exact reachability set for n <= 8: {(0,0)} U {(n, 2^n) : 0 <= n <= 8}
    seen: Set[Tuple[int, int, int]] = {(0, 0, 0)}  # (st: 0=S0,1=S, n, y)
    dq = deque([(0, 0, 0)])
    while dq:
        st, nv, yv = dq.popleft()
        if st == 0:
            nxt = (1, nv, yv + 1)
            if nxt not in seen:
                seen.add(nxt)
                dq.append(nxt)
        else:
            if nv + 1 <= 8:
                nxt = (1, nv + 1, yv + yv)
                if nxt not in seen:
                    seen.add(nxt)
                    dq.append(nxt)
    vecs = {(nv, yv) for _st, nv, yv in seen}
    exp_vecs = {(0, 0)} | {(nv, 1 << nv) for nv in range(9)}
    assert vecs == exp_vecs

    print(f"[PASS] Check 2: Exact BFS G ({st_g} states, n<=4 -> {my_g}), G_4 ({st_g4} states, n<=4 -> {my_g4}), G_eps ({st_ge} states, n<=3 -> {my_ge}), G_copy (n<=8)")

# ---------------------------------------------------------------------------
# Check 3: Literal step-by-step witness executions for n = 1..12
# ---------------------------------------------------------------------------
def exec_witness(rules: List[Rule], init_nt: Tuple[int, ...], init_cnt: Tuple[int, ...], target_n: int, erase: bool = False) -> Tuple[int, Tuple[int, ...], Tuple[int, ...]]:
    rmap = {r[0]: r for r in rules}
    nt, cnt = init_nt, init_cnt
    steps = 0
    def step(rname: str):
        nonlocal nt, cnt, steps
        res = apply_rule(nt, cnt, rmap[rname])
        assert res is not None, f"Rule {rname} not enabled at {nt}, {cnt}"
        nt, cnt = res
        assert all(c >= 0 for c in cnt)
        steps += 1

    # n = 1
    step("r0")
    step("r1")
    step("rpq")
    step("r2")
    step("r2")
    for k in range(1, target_n):
        step("rqp")
        for _ in range(1 << k):
            step("r1")
        step("rpq")
        for _ in range(1 << (k + 1)):
            step("r2")
    if erase:
        step("eT")
        for _ in range(1 << target_n):
            step("eA")
    return steps, nt, cnt

def check_witnesses() -> None:
    for n in range(1, 13):
        exp_y = (1 << (n + 1)) - 2
        exp_steps = 3 * (1 << n) + 2 * n - 3

        s_g, nt_g, cnt_g = exec_witness(RULES_G, (1, 0, 0, 0), (0, 0, 0, 0, 0), n)
        assert s_g == exp_steps
        assert nt_g == (0, 1 << n, 0, 1)
        assert cnt_g == (0, 1, 0, n, exp_y)

        s_g4, nt_g4, cnt_g4 = exec_witness(RULES_G4, (1, 0, 0, 0), (0, 0, 0, 0), n)
        assert s_g4 == exp_steps
        assert nt_g4 == (0, 1 << n, 0, 1)
        assert cnt_g4 == (0, 1, n, exp_y)

        s_ge, nt_ge, cnt_ge = exec_witness(RULES_G_EPS, (1, 0, 0, 0), (0, 0, 0, 0, 0), n, erase=True)
        assert s_ge == exp_steps + (1 << n) + 1
        assert nt_ge == (0, 0, 0, 0)
        assert cnt_ge == (0, 1, 0, n, exp_y)

    print(f"[PASS] Check 3: Literal step-by-step witnesses n=1..12 on G, G_4, G_eps (n=12 -> y={(1<<13)-2} in {3*(1<<12)+24-3} steps)")

if __name__ == "__main__":
    check_lemma1_and_z3_invariants()
    check_bfs()
    check_witnesses()
    print("PASS")
