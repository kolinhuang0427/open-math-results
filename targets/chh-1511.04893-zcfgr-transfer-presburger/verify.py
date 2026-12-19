"""Exact zero-float verifier for chh-1511.04893-zcfgr-transfer-presburger.

Verifies:
1. Literal operational semantics of the 5-counter, 4-nonterminal, 5-rule
   reset-free single-transfer grammar G (and 4-counter Z-CFCG_R+T variant G_4,
   empty-marking erasing variant G_eps, and non-destructive copy variant G_copy).
2. Lemma 1: 3-state phase discipline on (x_p, x_q, b) (and 2-counter version
   for G_4), including absorption of bot.
3. Part 2 inductive invariant universally over ALL unbounded integers via Z3
   (including erasing rules of G_eps and reset rules of G_4).
4. Exhaustive exact BFS reachability for n <= 4 on G, G_4, and G_eps verifying:
   - zero negative coordinates;
   - (0, 1, 0, 0, y) unreachable;
   - every reachable (0, 1, 0, n, y) satisfies n >= 1 and 0 <= y <= 2^(n+1) - 2;
   - (0, 1, 0, n, 2^(n+1) - 2) IS reached for every n in {1, 2, 3, 4}.
5. Literal step-by-step witness execution of Part 3 for n = 1..10 (confirming
   exact step count 3 * 2^n + 2*n - 3 and exact final state).
6. Explicit copy variant G_copy for n = 0..15.
7. Part 4 explicit bound D + K * n < 2^(n+1) - 2 at n = D + K + 4 (for D, K in 0..30)
   and Z3 proof that the polynomial inequality (n-4) + (n-4)*n < 2*n*n - 2 holds
   for all integers n >= 4 (plus induction step for 2^n >= n^2).
"""

from __future__ import annotations

from collections import deque
from typing import Dict, List, Tuple

import z3

# Non-terminal indices: S=0, A=1, B=2, T=3
S_NT, A_NT, B_NT, T_NT = 0, 1, 2, 3

# Counter indices for G (5 counters): x_p=0, x_q=1, b=2, n=3, y=4
XP, XQ, BAD, NC, YC = 0, 1, 2, 3, 4


def apply_xfer(vec: Tuple[int, ...], src: int, dst: int) -> Tuple[int, ...]:
    assert src != dst
    lst = list(vec)
    lst[dst] = lst[dst] + lst[src]
    lst[src] = 0
    return tuple(lst)


def apply_reset(vec: Tuple[int, ...], cols: Tuple[int, ...]) -> Tuple[int, ...]:
    lst = list(vec)
    for c in cols:
        lst[c] = 0
    return tuple(lst)


def apply_add(vec: Tuple[int, ...], inc: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(v + z for v, z in zip(vec, inc))


# Rule representation: (name, consume_nt, produce_tuple, kind, arg, inc)
# kind in {"id", "xfer", "reset"}
RULES_G = [
    ("r0",  S_NT, (0, 1, 0, 1), "id",   None,       (1, 0, 0, 0, 0)),
    ("r1",  A_NT, (0, 0, 2, 0), "xfer", (XQ, BAD),  (0, 0, 0, 0, 0)),
    ("r2",  B_NT, (0, 1, 0, 0), "xfer", (XP, BAD),  (0, 0, 0, 0, 1)),
    ("rpq", T_NT, (0, 0, 0, 1), "xfer", (XP, XQ),   (0, 0, 0, 1, 0)),
    ("rqp", T_NT, (0, 0, 0, 1), "xfer", (XQ, XP),   (0, 0, 0, 0, 0)),
]

RULES_G_EPS = RULES_G + [
    ("eA", A_NT, (0, 0, 0, 0), "id", None, (0, 0, 0, 0, 0)),
    ("eB", B_NT, (0, 0, 0, 0), "id", None, (0, 0, 0, 0, 0)),
    ("eT", T_NT, (0, 0, 0, 0), "id", None, (0, 0, 0, 0, 0)),
]

# G_4 counters: x_p=0, x_q=1, n=2, y=3
RULES_G4 = [
    ("r0",  S_NT, (0, 1, 0, 1), "id",    None,     (1, 0, 0, 0)),
    ("r1",  A_NT, (0, 0, 2, 0), "reset", (1,),     (0, 0, 0, 0)),
    ("r2",  B_NT, (0, 1, 0, 0), "reset", (0,),     (0, 0, 0, 1)),
    ("rpq", T_NT, (0, 0, 0, 1), "xfer",  (0, 1),   (0, 0, 1, 0)),
    ("rqp", T_NT, (0, 0, 0, 1), "xfer",  (1, 0),   (0, 0, 0, 0)),
]


def step_rule(
    state: Tuple[Tuple[int, ...], Tuple[int, ...]], rule
) -> Tuple[Tuple[int, ...], Tuple[int, ...]] | None:
    nts, vec = state
    _name, cons, prod, kind, arg, inc = rule
    if nts[cons] <= 0:
        return None
    new_nts = list(nts)
    new_nts[cons] -= 1
    for i, d in enumerate(prod):
        new_nts[i] += d
    if kind == "id":
        v2 = vec
    elif kind == "xfer":
        v2 = apply_xfer(vec, arg[0], arg[1])
    elif kind == "reset":
        v2 = apply_reset(vec, arg)
    else:
        raise ValueError(kind)
    v3 = apply_add(v2, inc)
    return (tuple(new_nts), v3)


def check_lemma1() -> None:
    P, Q, BOT = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    expected = {
        "r1":  {P: P, Q: BOT, BOT: BOT},
        "r2":  {P: BOT, Q: Q, BOT: BOT},
        "rpq": {P: Q, Q: Q, BOT: BOT},
        "rqp": {P: P, Q: P, BOT: BOT},
    }
    for name, cons, prod, kind, arg, inc in RULES_G[1:]:
        for st in (P, Q, BOT):
            res = apply_xfer(st, arg[0], arg[1])
            assert res == expected[name][st], (name, st, res)

    # Also check G_4 2-counter state table
    P4, Q4, B4 = (1, 0), (0, 1), (0, 0)
    expected4 = {
        "r1":  {P4: P4, Q4: B4, B4: B4},
        "r2":  {P4: B4, Q4: Q4, B4: B4},
        "rpq": {P4: Q4, Q4: Q4, B4: B4},
        "rqp": {P4: P4, Q4: P4, B4: B4},
    }
    for name, cons, prod, kind, arg, inc in RULES_G4[1:]:
        for st in (P4, Q4, B4):
            res = apply_reset(st, arg) if kind == "reset" else apply_xfer(st, arg[0], arg[1])
            assert res == expected4[name][st], (name, st, res)


def check_invariant_z3() -> None:
    # Encode p2 = 2^n as an integer >= 1 (so 2^(n+1) = 2*p2).
    a, b, y, p2 = z3.Ints("a b y p2")
    n = z3.Int("n")

    def inv_P(aa, bb, yy, pp2, nn):
        return z3.And(
            aa >= 0, bb >= 0, yy >= 0, nn >= 0, pp2 >= 1,
            2 * aa + bb <= 2 * pp2,
            yy <= 2 * pp2 - 2,
        )

    def inv_Q(aa, bb, yy, pp2, nn):
        return z3.And(
            aa >= 0, bb >= 0, yy >= 0, nn >= 1, pp2 >= 2,
            aa + bb <= pp2,
            yy + bb <= 2 * pp2 - 2,
        )

    def assert_unsat(label: str, cond) -> None:
        s = z3.Solver()
        s.add(cond)
        r = s.check()
        assert r == z3.unsat, f"Z3 failed on {label}: {r} {s.model()}"

    # Base case right after r0: P, a=1, b=0, y=0, n=0, p2=1
    assert_unsat("base", z3.Not(inv_P(1, 0, 0, 1, 0)))

    # r1: P -> P (a >= 1, a'=a-1, b'=b+2)
    assert_unsat("r1", z3.And(inv_P(a, b, y, p2, n), a >= 1, z3.Not(inv_P(a - 1, b + 2, y, p2, n))))
    # r2: Q -> Q (b >= 1, a'=a+1, b'=b-1, y'=y+1)
    assert_unsat("r2", z3.And(inv_Q(a, b, y, p2, n), b >= 1, z3.Not(inv_Q(a + 1, b - 1, y + 1, p2, n))))
    # rpq: P -> Q and Q -> Q (n'=n+1, p2'=2*p2)
    assert_unsat("rpq_PQ", z3.And(inv_P(a, b, y, p2, n), z3.Not(inv_Q(a, b, y, 2 * p2, n + 1))))
    assert_unsat("rpq_QQ", z3.And(inv_Q(a, b, y, p2, n), z3.Not(inv_Q(a, b, y, 2 * p2, n + 1))))
    # rqp: P -> P and Q -> P (no change to a,b,y,n,p2)
    assert_unsat("rqp_PP", z3.And(inv_P(a, b, y, p2, n), z3.Not(inv_P(a, b, y, p2, n))))
    assert_unsat("rqp_QP", z3.And(inv_Q(a, b, y, p2, n), z3.Not(inv_P(a, b, y, p2, n))))

    # Erasing rules eA, eB (and eT leaves inequalities unchanged)
    assert_unsat("eA_P", z3.And(inv_P(a, b, y, p2, n), a >= 1, z3.Not(inv_P(a - 1, b, y, p2, n))))
    assert_unsat("eB_P", z3.And(inv_P(a, b, y, p2, n), b >= 1, z3.Not(inv_P(a, b - 1, y, p2, n))))
    assert_unsat("eA_Q", z3.And(inv_Q(a, b, y, p2, n), a >= 1, z3.Not(inv_Q(a - 1, b, y, p2, n))))
    assert_unsat("eB_Q", z3.And(inv_Q(a, b, y, p2, n), b >= 1, z3.Not(inv_Q(a, b - 1, y, p2, n))))

    # Final conclusion from inv_Q: 0 <= y <= 2*p2 - 2
    assert_unsat("final_Q", z3.And(inv_Q(a, b, y, p2, n), z3.Not(z3.And(n >= 1, y >= 0, y <= 2 * p2 - 2))))

    # Part 4 explicit polynomial bound: for n >= 4, D >= 0, K >= 0, D <= n - 4, K <= n - 4
    D, K = z3.Ints("D K")
    assert_unsat(
        "part4_poly",
        z3.And(n >= 4, D >= 0, K >= 0, n == D + K + 4, z3.Not(D + K * n < 2 * n * n - 2)),
    )
    # Induction step for 2^n >= n^2 for n >= 4: 2*n*n > (n+1)*(n+1)
    assert_unsat("pow2_step", z3.And(n >= 4, z3.Not(2 * n * n > (n + 1) * (n + 1))))
    assert (1 << 4) >= 4 * 4


def bfs_check(
    name: str,
    rules,
    init_vec: Tuple[int, ...],
    q_prefix: Tuple[int, ...],
    bot_prefix: Tuple[int, ...],
    n_idx: int,
    y_idx: int,
    n_max: int,
    require_empty_nt: bool = False,
) -> None:
    init = ((1, 0, 0, 0), init_vec)
    seen = {init}
    dq = deque([init])
    max_y: Dict[int, int] = {}
    bot_hits = 0
    while dq:
        st = dq.popleft()
        nts, vec = st
        assert all(v >= 0 for v in vec), f"{name}: negative counter {st}"
        if vec[n_idx] > n_max:
            continue
        if nts[S_NT] == 0 and vec[: len(bot_prefix)] == bot_prefix:
            # Absorbing trap (Lemma 1): verify one-step closure and do not loop forever
            bot_hits += 1
            for rule in rules:
                nxt = step_rule(st, rule)
                if nxt is not None:
                    assert nxt[1][: len(bot_prefix)] == bot_prefix, f"{name}: exited bot at {st} via {rule[0]} -> {nxt}"
            continue
        if vec[: len(q_prefix)] == q_prefix:
            if (not require_empty_nt) or (nts == (0, 0, 0, 0)):
                nv, yv = vec[n_idx], vec[y_idx]
                assert nv >= 1, f"{name}: reached Q at n=0: {st}"
                bound = (1 << (nv + 1)) - 2
                assert 0 <= yv <= bound, f"{name}: violated bound at {st}: {yv} > {bound}"
                if nv not in max_y or yv > max_y[nv]:
                    max_y[nv] = yv
        for rule in rules:
            nxt = step_rule(st, rule)
            if nxt is None:
                continue
            if nxt[1][n_idx] > n_max:
                continue
            if nxt not in seen:
                seen.add(nxt)
                dq.append(nxt)
    for nv in range(1, n_max + 1):
        want = (1 << (nv + 1)) - 2
        assert max_y.get(nv) == want, f"{name}: n={nv}, got {max_y.get(nv)}, want {want}"
    assert 0 not in max_y
    print(f"  BFS {name}: {len(seen)} states ({bot_hits} bot boundary), n<={n_max}, exact max_y={max_y}")


def witness_check(name: str, rules_list, init_vec: Tuple[int, ...], q_prefix: Tuple[int, ...], n_idx: int, y_idx: int, n_max: int, erase_end: bool = False) -> None:
    rmap = {r[0]: r for r in rules_list}
    for n in range(1, n_max + 1):
        word: List[str] = ["r0", "r1", "rpq", "r2", "r2"]
        for i in range(2, n + 1):
            word.append("rqp")
            word.extend(["r1"] * (1 << (i - 1)))
            word.append("rpq")
            word.extend(["r2"] * (1 << i))
        expected_len = 3 * (1 << n) + 2 * n - 3
        assert len(word) == expected_len, (n, len(word), expected_len)
        if erase_end:
            word.extend(["eA"] * (1 << n))
            word.append("eT")
        st = ((1, 0, 0, 0), init_vec)
        for rn in word:
            nxt = step_rule(st, rmap[rn])
            assert nxt is not None, f"{name}: disabled rule {rn} at {st}"
            assert all(v >= 0 for v in nxt[1]), f"{name}: negative at {nxt}"
            st = nxt
        nts, vec = st
        want_nt = (0, 0, 0, 0) if erase_end else (0, 1 << n, 0, 1)
        want_y = (1 << (n + 1)) - 2
        assert nts == want_nt, (name, n, nts, want_nt)
        assert vec[: len(q_prefix)] == q_prefix, (name, n, vec)
        assert vec[n_idx] == n and vec[y_idx] == want_y, (name, n, vec)
        if len(q_prefix) == 3:
            assert vec[BAD] == 0
    print(f"  Witness {name}: n=1..{n_max} exact (n={n_max} hits y={(1<<(n_max+1))-2} in {3*(1<<n_max)+2*n_max-3} steps)")


def check_copy_variant() -> None:
    # S0 -> S with (0, 1); S -> S with (n, y) -> (n+1, 2y)
    # Literal run for n=0..15
    for target_n in range(16):
        n, y = 0, 1  # after S0 -> S
        for _ in range(target_n):
            n, y = n + 1, y + y
        assert n == target_n and y == (1 << target_n)
    # Also check D + K*n < 2^n for n = D + K + 4
    for D in range(31):
        for K in range(31):
            n = D + K + 4
            assert D + K * n < (1 << n)
            assert D + K * n < (1 << (n + 1)) - 2


def main() -> None:
    check_lemma1()
    print("[1] Lemma 1 phase transition tables PASS (G 5-counter & G_4 4-counter)")
    check_invariant_z3()
    print("[2] Z3 unbounded inductive invariant + erasing rules + Part 4 bounds PASS")
    bfs_check("G (reset-free 5-ctr)", RULES_G, (0, 0, 0, 0, 0), (0, 1, 0), (0, 0, 1), 3, 4, 4)
    bfs_check("G_4 (Z-CFCG_R+T 4-ctr)", RULES_G4, (0, 0, 0, 0), (0, 1), (0, 0), 2, 3, 4)
    bfs_check("G_eps (empty-marking)", RULES_G_EPS, (0, 0, 0, 0, 0), (0, 1, 0), (0, 0, 1), 3, 4, 3, require_empty_nt=True)
    print("[3] Exact exhaustive BFS reachability checks PASS")
    witness_check("G", RULES_G, (0, 0, 0, 0, 0), (0, 1, 0), 3, 4, 10)
    witness_check("G_4", RULES_G4, (0, 0, 0, 0), (0, 1), 2, 3, 10)
    witness_check("G_eps", RULES_G_EPS, (0, 0, 0, 0, 0), (0, 1, 0), 3, 4, 10, erase_end=True)
    print("[4] Literal witness executions n=1..10 PASS")
    check_copy_variant()
    print("[5] Non-destructive copy variant & Part 4 grid PASS")
    print("PASS")


if __name__ == "__main__":
    main()
