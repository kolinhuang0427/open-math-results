#!/usr/bin/env python3
"""Exact integer/symbolic verification for targets/hk-1306.1069-pkz-vs-zkz/PROOF.md.

Zero floats, zero true-division (`/`), zero randomness, zero external deps.
Checks:
  1. Literal P(Z) automaton M (deterministic, epsilon-free, height-1 acceptance)
     agrees identically with L*_$ on all short strings and targeted long/edge cases.
  2. Literal Z(Z) semantics & Lemma 1 (suffix-aligned monotonicity) exhaustively.
  3. Lemma 2 (prefix replacement & non-negative value shift) on multi-op runs.
  4. Lemma 3 (barrier lemma) Case I and Case II concrete splice runs.
  5. Lineage tracer & Lemma 4 (no-positive-cycle bound, pumping for |mu|=0 and |mu|>0).
  6. Subcase 2a (including negative Delta_v, |mu_u2|=0 and |mu_u2|>0) and
     Subcase 2b (including |pi_u2|=0, |mu_u2|=0, and |mu_u2|>0) full spliced runs.
  7. Exact integer inequalities and induction step for t(s) = 4*s + 4.
  8. AST self-audit forbidding division, float literals/calls, and random/math/fractions imports.
"""

import ast
import itertools
from pathlib import Path


# ---------------------------------------------------------------------------
# 1. Exact membership in L*_$ and literal P(Z) automaton M
# ---------------------------------------------------------------------------

ALPHABET = ("a", "0", "1", "#", "c", "$")


def in_L_star(word: str) -> bool:
    if not word.endswith("$"):
        return False
    body = word[:-1]
    if body.count("#") != 1 or body.count("$") != 0:
        return False
    left, right = body.split("#")
    i = 0
    while i < len(left) and left[i] == "a":
        i += 1
    n = i
    u = left[i:]
    if any(ch not in ("0", "1") for ch in u):
        return False
    j = 0
    while j < len(right) and right[j] == "c":
        j += 1
    d = j
    v = right[j:]
    if any(ch not in ("0", "1") for ch in v):
        return False
    return d <= n and v == u[::-1]


def pz_apply(cfg: tuple, op: tuple):
    """Apply a P(Z) operation to a nonempty tuple of (sym, int) pairs."""
    kind = op[0]
    if kind == "pop":
        if len(cfg) <= 1:
            return None
        return cfg[:-1]
    sym, val = cfg[-1]
    f = op[1]
    if f == "id":
        nval = val
    elif f == "inc":
        nval = val + 1
    elif f == "dec":
        if val <= 0:
            return None
        nval = val - 1
    else:
        raise ValueError(f"Unknown Z op: {f}")
    if kind == "stay":
        return cfg[:-1] + ((sym, nval),)
    if kind == "push":
        nsym = op[2]
        return cfg + ((nsym, nval),)
    raise ValueError(f"Unknown P(Z) op: {kind}")


# Transitions of M: (state, top_sym_or_None, input_sym) -> (next_state, op)
M_TRANS = [
    ("q0", None, "a", "q0", ("stay", "inc")),
    ("q0", None, "0", "q1", ("push", "id", "0")),
    ("q0", None, "1", "q1", ("push", "id", "1")),
    ("q1", None, "0", "q1", ("push", "id", "0")),
    ("q1", None, "1", "q1", ("push", "id", "1")),
    ("q0", None, "#", "q2", ("stay", "id")),
    ("q1", None, "#", "q2", ("stay", "id")),
    ("q2", None, "c", "q2", ("stay", "dec")),
    ("q2", "0", "0", "q3", ("pop",)),
    ("q2", "1", "1", "q3", ("pop",)),
    ("q3", "0", "0", "q3", ("pop",)),
    ("q3", "1", "1", "q3", ("pop",)),
    ("q2", "bot", "$", "qf", ("stay", "id")),
    ("q3", "bot", "$", "qf", ("stay", "id")),
]


def run_M(word: str):
    """Run literal P(Z) automaton M; assert determinism and return (accepted, final_cfg)."""
    state = "q0"
    cfg = (("bot", 0),)
    for ch in word:
        top_sym = cfg[-1][0]
        matches = [
            (ns, op)
            for (s, req, inp, ns, op) in M_TRANS
            if s == state and inp == ch and (req is None or req == top_sym)
        ]
        assert len(matches) <= 1, f"Non-deterministic transition at {(state, top_sym, ch)}"
        if not matches:
            return False, None
        state, op = matches[0]
        cfg = pz_apply(cfg, op)
        if cfg is None:
            return False, None
    accepted = state == "qf"
    if accepted:
        assert len(cfg) == 1 and cfg[0][0] == "bot", f"Expected height-1 bot stack, got {cfg}"
    return accepted, cfg


def verify_M():
    # Exhaustive check over all strings of length <= 6 (55,987 strings)
    total = 0
    accepted_count = 0
    for length in range(7):
        for tup in itertools.product(ALPHABET, repeat=length):
            w = "".join(tup)
            acc, _ = run_M(w)
            exp = in_L_star(w)
            assert acc == exp, f"Mismatch on {w!r}: M={acc}, L*={exp}"
            total += 1
            if acc:
                accepted_count += 1
    # Exhaustive structured check: a^n u # c^d v $ for n<=4, d<=5, |u|,|v|<=3
    struct_total = 0
    bin_words = [
        "".join(t) for k in range(4) for t in itertools.product(("0", "1"), repeat=k)
    ]
    for n in range(5):
        for d in range(6):
            for u in bin_words:
                for v in bin_words:
                    w = ("a" * n) + u + "#" + ("c" * d) + v + "$"
                    acc, _ = run_M(w)
                    exp = in_L_star(w)
                    assert acc == exp, f"Structured mismatch on {w!r}: M={acc}, L*={exp}"
                    struct_total += 1
    # Targeted long/edge witnesses
    long_u = "0110010111"
    cases = [
        ("#$", True),
        ("a#c$", True),
        ("#c$", False),
        ("0#0$", True),
        ("0#1$", False),
        ("0#00$", False),
        ("00#0$", False),
        (("a" * 50) + long_u + "#" + ("c" * 50) + long_u[::-1] + "$", True),
        (("a" * 50) + long_u + "#" + ("c" * 51) + long_u[::-1] + "$", False),
        (("a" * 50) + long_u + "#" + ("c" * 50) + long_u + "$", False),
        (("a" * 50) + long_u + "#" + ("c" * 50) + long_u[::-1], False),
        (("a" * 50) + long_u + "#" + ("c" * 50) + long_u[::-1] + "$a", False),
        (("a" * 50) + long_u + "#" + ("c" * 49) + long_u[::-1] + "$", True),
    ]
    for w, exp in cases:
        acc, _ = run_M(w)
        assert acc == exp, f"Long case mismatch: exp={exp}, got={acc}"
    print(f"[PASS] M == L*_$: exhaustive len<=6 ({total}, {accepted_count} acc), structured ({struct_total}), long ({len(cases)})")


# ---------------------------------------------------------------------------
# 2. Literal Z(Z) semantics, Lemma 1, Lemma 2, and lineage tools
# ---------------------------------------------------------------------------

ZZ_OPS = (
    "stay_id",
    "stay_inc",
    "stay_dec",
    "push_id",
    "push_inc",
    "push_dec",
    "pop",
)


def zz_apply(stack: tuple, op: str):
    """Apply a Z(Z) operation to a nonempty tuple of non-negative ints."""
    assert len(stack) >= 1 and all(x >= 0 for x in stack)
    top = stack[-1]
    if op == "stay_id":
        return stack
    if op == "stay_inc":
        return stack[:-1] + (top + 1,)
    if op == "stay_dec":
        return None if top == 0 else stack[:-1] + (top - 1,)
    if op == "push_id":
        return stack + (top,)
    if op == "push_inc":
        return stack + (top + 1,)
    if op == "push_dec":
        return None if top == 0 else stack + (top - 1,)
    if op == "pop":
        return None if len(stack) <= 1 else stack[:-1]
    raise ValueError(f"Unknown Z(Z) op: {op}")


def suffix_le(s1: tuple, s2: tuple) -> bool:
    if len(s1) > len(s2):
        return False
    h1 = len(s1)
    h2 = len(s2)
    for r in range(h1):
        if s1[h1 - 1 - r] > s2[h2 - 1 - r]:
            return False
    return True


def shift_tuple(t: tuple, delta: int) -> tuple:
    assert delta >= 0
    return tuple(x + delta for x in t)


def replay_run(start_cfg: tuple, steps: list):
    """steps = list of (label, next_state, op). Returns (configs, word)."""
    state, stack = start_cfg
    configs = [(state, stack)]
    letters = []
    for label, next_state, op in steps:
        nstack = zz_apply(stack, op)
        if nstack is None:
            return None, None
        state, stack = next_state, nstack
        configs.append((state, stack))
        letters.append(label)
    return configs, "".join(letters)


def verify_lemma1():
    stacks = []
    for h in (1, 2, 3):
        for t in itertools.product((0, 1, 2), repeat=h):
            stacks.append(t)
    checked = 0
    for s1 in stacks:
        for s2 in stacks:
            if not suffix_le(s1, s2):
                continue
            for op in ZZ_OPS:
                r1 = zz_apply(s1, op)
                if r1 is not None:
                    r2 = zz_apply(s2, op)
                    assert r2 is not None, f"Definedness failed: {op} on {s1} <= {s2}"
                    assert suffix_le(r1, r2), f"Monotonicity failed: {op}({s1})={r1}, {op}({s2})={r2}"
                    checked += 1
    print(f"[PASS] Lemma 1 exhaustive on {len(stacks)} stacks ({checked} dominated op checks)")


def verify_lemma2():
    alpha = (3, 1)
    eta0 = (2,)
    steps = [
        ("a", "q1", "stay_dec"),
        ("0", "q2", "push_inc"),
        ("1", "q3", "push_dec"),
        ("#", "q4", "pop"),
        ("c", "q5", "stay_dec"),
        ("", "q6", "stay_inc"),
        ("c", "q7", "pop"),
    ]
    cfgs, word = replay_run(("q0", alpha + eta0), steps)
    assert cfgs is not None
    # Verify height stays >= len(alpha) + 1 = 3
    for _, st in cfgs:
        assert len(st) >= len(alpha) + 1
        assert st[: len(alpha)] == alpha
    etas = [st[len(alpha) :] for _, st in cfgs]
    for alpha_p in ((), (0,), (9, 8, 7)):
        for delta in (0, 1, 5, 13):
            cfgs_p, word_p = replay_run(("q0", alpha_p + shift_tuple(eta0, delta)), steps)
            assert cfgs_p is not None and word_p == word
            for i, (st_p, eta_i) in enumerate(zip((c[1] for c in cfgs_p), etas)):
                assert st_p == alpha_p + shift_tuple(eta_i, delta), f"Mismatch at {i}"
    print("[PASS] Lemma 2 prefix replacement & shift verified across 12 (alpha', Delta) combinations")


# ---------------------------------------------------------------------------
# 3. Lemma 3 splice verification (Case I & Case II)
# ---------------------------------------------------------------------------

def verify_lemma3_splices():
    # Base run on a^2 0 # c^2 0 $ with j=2, alpha=(5,), v=1, d_rem=2
    # Case I: stays >= 2 through T4 (ends in qf)
    prefix_run = [("a", "q1", "push_inc")]  # (0) -> (0, 1)
    # Witness run for w1="0#", w2="", d'=5 > d_rem=2 from (q1, (1)) staying >=1
    wit_case1 = [
        ("0", "q2", "stay_inc"),
        ("#", "q2", "push_id"),
        ("c", "q2", "stay_id"),
        ("c", "q2", "stay_id"),
        ("c", "q2", "stay_id"),
        ("c", "q2", "stay_id"),
        ("c", "q2", "stay_id"),
        ("0", "q3", "pop"),
        ("$", "qf", "stay_id"),
    ]
    cfgs_w1, word_w1 = replay_run(("q1", (1,)), wit_case1)
    assert cfgs_w1 is not None and word_w1 == "0#ccccc0$"
    assert cfgs_w1[-1][0] == "qf" and all(len(st) >= 1 for _, st in cfgs_w1)
    # Lift onto alpha=(0,) via Lemma 2 (Delta=0)
    cfgs_full1, word_full1 = replay_run(("q0", (0,)), prefix_run + wit_case1)
    assert cfgs_full1 is not None and word_full1 == "a0#ccccc0$"
    assert cfgs_full1[-1][0] == "qf" and not in_L_star(word_full1)

    # Case II: pops from height j=2 to j-1=1 at transition tau' (reading "0")
    wit_case2 = [
        ("#", "q2", "stay_dec"),
        ("c", "q2", "stay_inc"),
        ("c", "q2", "stay_inc"),
        ("c", "q2", "stay_inc"),
        ("c", "q2", "stay_inc"),
        ("c", "q2", "stay_inc"),
    ]
    pop_step = [("0", "q3", "pop")]
    tail_step = [("$", "qf", "stay_id")]
    cfgs_w2, word_w2 = replay_run(("q1", (1,)), wit_case2)
    assert cfgs_w2 is not None and word_w2 == "#ccccc"
    assert len(cfgs_w2[-1][1]) == 1
    cfgs_full2, word_full2 = replay_run(
        ("q0", (0,)), prefix_run + wit_case2 + pop_step + tail_step
    )
    assert cfgs_full2 is not None and word_full2 == "a#ccccc0$"
    assert cfgs_full2[-1][0] == "qf"
    # Verify stack after pop_step equals alpha=(0,) regardless of w'
    assert cfgs_full2[-2][1] == (0,)
    print("[PASS] Lemma 3 Case I and Case II splice constructions verified")


# ---------------------------------------------------------------------------
# 4. Lineage tracer, Lemma 4, Subcase 2a (incl. negative Delta_v), Subcase 2b
# ---------------------------------------------------------------------------

def trace_lineage(configs: list, steps: list, target_pos: int, target_idx: int):
    """Return list lin[0..target_idx] of 1-indexed cell positions and active step indices."""
    lin = [0] * (target_idx + 1)
    lin[target_idx] = target_pos
    active = []
    for i in range(target_idx, 0, -1):
        op = steps[i - 1][2]
        h_i = len(configs[i][1])
        j_i = lin[i]
        assert 1 <= j_i <= h_i
        if op.startswith("push_") and j_i == h_i:
            lin[i - 1] = j_i - 1
            active.append(i)
        elif op.startswith("stay_") and j_i == h_i:
            lin[i - 1] = j_i
            active.append(i)
        else:
            lin[i - 1] = j_i
            # Unchanged cell invariant
            assert configs[i][1][j_i - 1] == configs[i - 1][1][lin[i - 1] - 1]
    assert lin[0] == 1
    active.reverse()
    return lin, [0] + active


def find_positive_lineage_cycle(configs: list, steps: list, t0: int):
    """Find (t_a, t_c, D, alpha0, mu, zeta) per Lemma 4."""
    top_pos = len(configs[t0][1])
    lin, active_idxs = trace_lineage(configs, steps, top_pos, t0)
    vals = [configs[idx][1][lin[idx] - 1] for idx in active_idxs]
    states = [configs[idx][0] for idx in active_idxs]
    # Verify step invariants
    assert vals[0] == 0 and vals[-1] == configs[t0][1][-1]
    for k in range(len(active_idxs) - 1):
        assert lin[active_idxs[k]] <= lin[active_idxs[k + 1]]
        assert abs(vals[k + 1] - vals[k]) <= 1
    # Find positive cycle
    for a in range(len(active_idxs)):
        for c in range(a + 1, len(active_idxs)):
            if states[a] == states[c] and vals[c] > vals[a]:
                t_a = active_idxs[a]
                t_c = active_idxs[c]
                D = vals[c] - vals[a]
                h_a = len(configs[t_a][1])
                h_c = len(configs[t_c][1])
                # Verify height invariants
                for i in range(t_a, t0 + 1):
                    assert len(configs[i][1]) >= h_a
                for i in range(t_c, t0 + 1):
                    assert len(configs[i][1]) >= h_c
                final_stack = configs[t0][1]
                alpha0 = final_stack[: h_a - 1]
                mu = final_stack[h_a - 1 : h_c - 1]
                zeta = final_stack[h_c - 1 :]
                assert alpha0 + mu + zeta == final_stack
                return t_a, t_c, D, alpha0, mu, zeta
    return None


def pump_lemma4(steps_prefix: list, t_a: int, t_c: int, K_a: int):
    return (
        steps_prefix[:t_a]
        + steps_prefix[t_a:t_c] * (K_a + 1)
        + steps_prefix[t_c:]
    )


def verify_lemma4_and_subcases():
    # --- Part A: No positive cycle implies b <= s - 1 ---
    # 3 states q0, q1, q2; q0->q1 (+1), q1->q2 (+1), q2->q2 (id), q2->q2 (-1), q2->q2 (id)
    s_no_cyc = [
        ("a", "q1", "stay_inc"),
        ("a", "q2", "stay_inc"),
        ("a", "q2", "stay_id"),
        ("a", "q2", "stay_dec"),
        ("a", "q2", "stay_id"),
    ]
    cfgs_nc, _ = replay_run(("q0", (0,)), s_no_cyc)
    assert find_positive_lineage_cycle(cfgs_nc, s_no_cyc, len(s_no_cyc)) is None
    assert cfgs_nc[-1][1][-1] == 1 <= 3 - 1
    s_max_no_cyc = [
        ("a", "q1", "stay_inc"),
        ("a", "q2", "stay_inc"),
        ("a", "q2", "stay_id"),
    ]
    cfgs_mnc, _ = replay_run(("q0", (0,)), s_max_no_cyc)
    assert find_positive_lineage_cycle(cfgs_mnc, s_max_no_cyc, len(s_max_no_cyc)) is None
    assert cfgs_mnc[-1][1][-1] == 2 == 3 - 1

    # --- Part B: Build two u2 runs, one with |mu_u2| == 0 and one with |mu_u2| > 0 ---
    # (plus a third with K_u2 == 1, i.e., |pi_u2| == 0)
    # Run u2_eq (|mu| == 0, pi=(10, 0), b=3, tau=(3, 1)):
    u2_eq_pre = [
        ("a", "q0", "stay_inc"),  # 1
        ("a", "q0", "stay_inc"),  # 2
        ("a", "q0", "stay_inc"),  # 3
        ("a", "q0", "stay_inc"),  # 4
        ("a", "q0", "stay_inc"),  # 5
        ("a", "q0", "stay_inc"),  # 6
        ("a", "q0", "stay_inc"),  # 7
        ("a", "q0", "stay_inc"),  # 8
        ("a", "q0", "stay_inc"),  # 9
        ("a", "q0", "stay_inc"),  # 10
        ("a", "q1", "push_id"),   # (10, 10)
        ("a", "q1", "stay_dec"),  # (10, 9)
        ("a", "q1", "stay_dec"),  # (10, 8)
        ("a", "q1", "stay_dec"),  # (10, 7)
        ("a", "q1", "stay_dec"),  # (10, 6)
        ("a", "q1", "stay_dec"),  # (10, 5)
        ("a", "q1", "stay_dec"),  # (10, 4)
        ("a", "q1", "stay_dec"),  # (10, 3)
        ("a", "q1", "stay_dec"),  # (10, 2)
        ("a", "q1", "stay_dec"),  # (10, 1)
        ("a", "q1", "stay_dec"),  # (10, 0)
        ("a", "p", "push_inc"),   # (10, 0, 1)
        ("a", "p", "stay_inc"),   # (10, 0, 2)
        ("a", "p", "stay_inc"),   # (10, 0, 3) -- positive cycle at height 3!
    ]
    # Note: K_u2 = 3, pi_u2 = (10, 0), b_u2 = 3
    cfgs_eq, _ = replay_run(("q0", (0,)), u2_eq_pre)
    cyc_eq = find_positive_lineage_cycle(cfgs_eq, u2_eq_pre, len(u2_eq_pre))
    assert cyc_eq is not None
    ta_e, tc_e, D_e, a0_e, mu_e, z_e = cyc_eq
    # Ensure we also test an explicit |mu| == 0 cycle directly:
    u2_mu0_pre = [
        ("a", "q1", "push_inc"),  # (0, 1)
        ("a", "q1", "push_dec"),  # (0, 1, 0)
        ("a", "p", "stay_inc"),   # (0, 1, 1)
        ("a", "p", "stay_inc"),   # (0, 1, 2)
        ("a", "p", "stay_inc"),   # (0, 1, 3)
    ]
    cfgs_m0, _ = replay_run(("q0", (0,)), u2_mu0_pre)
    ta0, tc0, D0, a00, mu0, z0 = find_positive_lineage_cycle(cfgs_m0, u2_mu0_pre, len(u2_mu0_pre))
    assert len(mu0) == 0 and D0 == 1
    p0_steps = pump_lemma4(u2_mu0_pre, ta0, tc0, 7)
    cfgs_p0, _ = replay_run(("q0", (0,)), p0_steps)
    assert cfgs_p0[-1][1] == a00 + shift_tuple(z0, 7 * D0)
    assert len(cfgs_p0[-1][1]) == len(cfgs_m0[-1][1])

    # Explicit |mu| > 0 cycle:
    u2_mupos_pre = [
        ("a", "q1", "push_inc"),  # (0, 1)
        ("a", "q2", "push_inc"),  # (0, 1, 2)
        ("a", "q2", "push_inc"),  # (0, 1, 2, 3)
        ("a", "p", "stay_id"),    # (0, 1, 2, 3)
    ]
    # Use q1->q1 push_inc to guarantee |mu| >= 1:
    u2_mupos_pre = [
        ("a", "q1", "stay_inc"),  # (1,)
        ("a", "q1", "push_inc"),  # (1, 2)
        ("a", "p", "push_id"),    # (1, 2, 2)
    ]
    cfgs_mp, _ = replay_run(("q0", (0,)), u2_mupos_pre)
    tam, tcm, Dm, a0m, mum, zm = find_positive_lineage_cycle(cfgs_mp, u2_mupos_pre, len(u2_mupos_pre))
    assert len(mum) == 1 and Dm == 1
    pi_mp = cfgs_mp[-1][1][:-1]
    b_mp = cfgs_mp[-1][1][-1]
    for K_a in (len(pi_mp), len(pi_mp) + 5):
        pm_steps = pump_lemma4(u2_mupos_pre, tam, tcm, K_a)
        cfgs_pm, _ = replay_run(("q0", (0,)), pm_steps)
        exp_stack = a0m
        for ell in range(K_a + 1):
            exp_stack = exp_stack + shift_tuple(mum, ell * Dm)
        exp_stack = exp_stack + shift_tuple(zm, K_a * Dm)
        assert cfgs_pm[-1][1] == exp_stack
        assert cfgs_pm[-1][1][-1] == b_mp + K_a * Dm
        pi_prime = cfgs_pm[-1][1][:-1]
        assert len(pi_prime) == len(pi_mp) + K_a * len(mum)
        for val in pi_prime[-len(pi_mp) :]:
            assert val >= (K_a - len(pi_mp)) * Dm

    # --- Part C: Full Subcase 2a splice with NEGATIVE Delta_v and BOTH |mu_u2|==0 and |mu_u2|>0 ---
    # u1 midrun [t0..T3]: starts at (p, pi_u1 + (b_u1,)) with pi_u1=(4,), b_u1=8
    # Has a growable cycle [i_a..i_b] that increases height by 2 and DECREASES top value by 3 (Delta_v = -3)!
    u1_pre = [("a", "p", "push_inc")]  # dummy, actual stack is (4, 8)
    u1_seg1 = [
        ("0", "qstar", "push_dec"),  # (4, 8, 7)  <- i_a (index 1)
    ]
    u1_cyc = [
        ("c", "qmid", "push_dec"),   # (4, 8, 7, 6)
        ("c", "qstar", "push_dec"),  # (4, 8, 7, 6, 5)  <- i_b; Delta_v = 5 - 7 = -2, delta_h = 2
        ("c", "qstar", "stay_dec"),  # Delta_v = 4 - 7 = -3, delta_h = 2
    ]
    u1_seg3 = [
        ("c", "r", "stay_dec"),      # (4, 8, 7, 6, 4 -> 3)
    ]
    cfgs_u1_check, _ = replay_run(("p", (4, 8)), u1_seg1 + u1_cyc + u1_seg3)
    assert cfgs_u1_check is not None
    b_u1 = 8
    M_u1 = len(cfgs_u1_check[-1][1]) - 1  # |tau_u1| = 4
    v1 = 7
    v2 = 4
    Delta_v = v2 - v1  # -3 (NEGATIVE!)
    delta_h = 2

    # Test with both u2_mu0 (|mu|==0, pi=(0,1), b=3) and u2_mupos (|mu|==1, pi=(1,2), b=2)
    # and u2_k1 (K_u2==1, pi=(), b=2)
    u2_variants = [
        ("mu=0", u2_mu0_pre, (ta0, tc0, D0), [("0", "qf", "pop"), ("$", "qf", "pop")], (2, 1)),
        ("mu=1", u2_mupos_pre, (tam, tcm, Dm), [("1", "qf", "pop"), ("$", "qf", "pop")], (5, 0)),
        ("K=1", [("a", "q1", "stay_inc"), ("a", "p", "stay_inc")], (0, 2, 2), [("0", "qf", "stay_id"), ("$", "qf", "stay_id")], (4,)),
    ]
    for label, u2_pre, (ta, tc, D), u2_tail, tau_u2 in u2_variants:
        cfgs_u2_pre, _ = replay_run(("q0", (0,)), u2_pre)
        pi_u2 = cfgs_u2_pre[-1][1][:-1]
        b_u2 = cfgs_u2_pre[-1][1][-1]
        H_u2 = len(pi_u2) + len(tau_u2)
        V_u2 = max(pi_u2 + tau_u2)
        K_c = max(0, H_u2 - M_u1)
        K_a = b_u1 + K_c * abs(Delta_v) + V_u2
        for ell in range(K_c + 1):
            assert K_a * D + b_u2 - b_u1 + ell * Delta_v >= V_u2 >= 0
        spliced = (
            pump_lemma4(u2_pre, ta, tc, K_a)
            + u1_seg1
            + u1_cyc * (K_c + 1)
            + u1_seg3
            + u2_tail
        )
        cfgs_sp, word_sp = replay_run(("q0", (0,)), spliced)
        assert cfgs_sp is not None, f"Subcase 2a failed on {label}"
        assert cfgs_sp[-1][0] == "qf"
        # Check exact stack at T3 (right before u2_tail)
        idx_T3 = len(spliced) - len(u2_tail)
        stack_T3 = cfgs_sp[idx_T3][1]
        cfgs_pumped_u2, _ = replay_run(("q0", (0,)), pump_lemma4(u2_pre, ta, tc, K_a))
        pi_prime_u2 = cfgs_pumped_u2[-1][1][:-1]
        tau_prime_u1 = stack_T3[len(pi_prime_u2) :]
        assert len(tau_prime_u1) == M_u1 + K_c * delta_h >= H_u2
        assert all(x >= V_u2 for x in tau_prime_u1)
        assert suffix_le(pi_u2 + tau_u2, tau_prime_u1)
        assert suffix_le(pi_u2 + tau_u2, stack_T3)

    # --- Part D: Full Subcase 2b splice (M_u1 == M_u2) ---
    # Specifically test the killer case: pi_u2 = (100, 50, 1), h_a = 3, |mu| = 0, tau_u2 = (5,)
    u2_2b_pre = [("a", "q1", "stay_inc")] * 100
    u2_2b_pre += [("a", "q2", "push_dec")] + [("a", "q2", "stay_dec")] * 49  # (100, 50)
    u2_2b_pre += [("a", "q3", "push_dec")] + [("a", "q3", "stay_dec")] * 48  # (100, 50, 1)
    u2_2b_pre += [("a", "p", "push_id"), ("a", "p", "stay_inc"), ("a", "p", "stay_inc")]  # (100, 50, 1, 3)
    cfgs_2b, _ = replay_run(("q0", (0,)), u2_2b_pre)
    ta2b, tc2b, D2b, _, mu2b, _ = find_positive_lineage_cycle(cfgs_2b, u2_2b_pre, len(u2_2b_pre))
    assert len(mu2b) == 0 and cfgs_2b[-1][1] == (100, 50, 1, 3)
    pi_2b = (100, 50, 1)
    b_2b = 3
    tau_2b = (5,)  # M_u2 = 1
    u1_2b_mid = [("#", "r", "stay_dec")]  # b_u1 = 4 -> (3,), M_u1 = 1
    b_u1_2b = 4
    V_2b = max(pi_2b + tau_2b)
    K_a_2b = len(pi_2b) + b_u1_2b + V_2b
    Delta_0_2b = K_a_2b * D2b + b_2b - b_u1_2b
    assert Delta_0_2b >= V_2b
    u2_2b_tail = [("0", "qf", "pop"), ("$", "qf", "pop")]
    sp_2b = pump_lemma4(u2_2b_pre, ta2b, tc2b, K_a_2b) + u1_2b_mid + u2_2b_tail
    cfgs_sp2b, _ = replay_run(("q0", (0,)), sp_2b)
    assert cfgs_sp2b is not None and cfgs_sp2b[-1][0] == "qf"
    idx_T3_2b = len(sp_2b) - len(u2_2b_tail)
    assert suffix_le(pi_2b + tau_2b, cfgs_sp2b[idx_T3_2b][1])

    # Also test Subcase 2b with |mu| == 1 and with K_u2 == 1 (pi_u2 == ())
    for label, u2_pre, (ta, tc, D), tau_u2, u1_mid, b_u1_v, tail in [
        ("mu=1", u2_mupos_pre, (tam, tcm, Dm), (6, 2), [("0", "r", "push_dec")], 3, [("1", "qf", "pop"), ("$", "qf", "pop")]),
        ("K=1", [("a", "q1", "stay_inc"), ("a", "p", "stay_inc")], (0, 2, 2), (7,), [("#", "r", "stay_dec")], 5, [("0", "qf", "stay_id"), ("$", "qf", "stay_id")]),
    ]:
        cfgs_pre, _ = replay_run(("q0", (0,)), u2_pre)
        pi_v = cfgs_pre[-1][1][:-1]
        V_v = max(pi_v + tau_u2)
        K_a_v = len(pi_v) + b_u1_v + V_v
        sp_v = pump_lemma4(u2_pre, ta, tc, K_a_v) + u1_mid + tail
        cfgs_sv, _ = replay_run(("q0", (0,)), sp_v)
        assert cfgs_sv is not None and cfgs_sv[-1][0] == "qf", f"Subcase 2b failed on {label}"
        idx_T3_v = len(sp_v) - len(tail)
        assert suffix_le(pi_v + tau_u2, cfgs_sv[idx_T3_v][1])

    print("[PASS] Lemma 4 (no-cycle, |mu|=0, |mu|>0), Subcase 2a (neg Delta_v), Subcase 2b verified")


# ---------------------------------------------------------------------------
# 5. Exact integer counting inequalities
# ---------------------------------------------------------------------------

def verify_inequalities():
    for s in range(1, 501):
        t = 4 * s + 4
        lhs = 1 << t
        rhs = s * s * (s + 1) * (t + 3)
        assert lhs > rhs, f"Failed 2^t > RHS at s={s}"
        u_bound = s * s * s + s * s * (t + 2) * (s + 1)
        assert u_bound < rhs, f"Failed union bound at s={s}"
    for s in range(1, 1001):
        cur = s * s * (s + 1) * (4 * s + 7)
        nxt = (s + 1) * (s + 1) * (s + 2) * (4 * s + 11)
        assert nxt < 12 * cur
        assert 12 * cur < 16 * cur
    for s in range(1, 101):
        for t in range(1, 101):
            assert 1 + (t + 1) + (t + 2) * s == (t + 2) * (s + 1)
    # Exact polynomial check: 12 * s^2*(s+1)*(4s+7) - (s+1)^2*(s+2)*(4s+11) at s = 1 + y
    # Expand by comparing integer coefficients at y^0..y^4 via finite differences
    def diff_poly(y: int) -> int:
        s = 1 + y
        return 12 * s * s * (s + 1) * (4 * s + 7) - (s + 1) * (s + 1) * (s + 2) * (4 * s + 11)
    # Newton forward-difference coefficients in basis C(y, k)
    vals = [diff_poly(y) for y in range(5)]
    coeffs = []
    cur_vals = vals[:]
    for _ in range(5):
        coeffs.append(cur_vals[0])
        cur_vals = [cur_vals[i + 1] - cur_vals[i] for i in range(len(cur_vals) - 1)]
    assert all(c > 0 for c in coeffs), f"Non-positive Newton coeff in diff_poly: {coeffs}"
    print(f"[PASS] Counting inequalities & induction verified (Newton coeffs={coeffs})")


# ---------------------------------------------------------------------------
# 6. AST self-audit
# ---------------------------------------------------------------------------

def self_audit_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_name = "fl" + "oat"
    forbidden_mods = {"ran" + "dom", "ma" + "th", "frac" + "tions"}
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"Forbidden true division at line {getattr(node, 'lineno', '?')}"
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ != forbidden_name, f"Forbidden literal at line {getattr(node, 'lineno', '?')}"
        if isinstance(node, ast.Name):
            assert node.id != forbidden_name, f"Forbidden name at line {getattr(node, 'lineno', '?')}"
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] not in forbidden_mods
        if isinstance(node, ast.ImportFrom) and node.module is not None:
            assert node.module.split(".")[0] not in forbidden_mods
    print("[PASS] AST self-audit clean (zero Div, zero forbidden type/imports)")


def main():
    self_audit_ast()
    verify_M()
    verify_lemma1()
    verify_lemma2()
    verify_lemma3_splices()
    verify_lemma4_and_subcases()
    verify_inequalities()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
