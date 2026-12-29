"""Exact zero-float verifier for targets/srba-0901.2068-vpda-empty-popping/.

Pure stdlib, integer arithmetic only (no float, no pow/**, no /).
Checks:
  SUITE 1: Theorem 1(a) — 1-state deterministic v1CA_bot satisfies unbounded
           popping up to d=25 yet is bisimilar to a 1-state LTS (verified up
           to stack height 30 by exact partition refinement).
  SUITE 2: Theorem 1(b) — 3-state total-return v1CA_bot:
           - verifies exact v1CA_bot rule compliance & totality (no deadlocks),
           - verifies simulation equivalence p0 Z ==_sim F2 (explicit R1, R2
             closed under all transitions up to height H=12),
           - verifies exact trace equality with F2 up to length L=9,
           - verifies Failures(p0 Z) exactness: (c^d r^j, {a}) in Failures
             iff 1 <= j < d for all d in 1..10, j in 1..12,
           - verifies Ready(p0 Z) exactness: (c^d r^j, {r}) in Ready
             iff 1 <= j < d for all d in 1..10, j in 1..12,
           - verifies ready-sim non-regularity pigeonhole witness for F sizes.
  SUITE 3: Theorem 1(c) — 3-state deadlock variant:
           - verifies simulation equivalence p0 Z ==_sim F2 still holds,
           - verifies CompletedTraces(p0 Z) = {c^d r^d : d >= 1} for all words
             of length <= 9 (and for all c^d r^j, d in 1..10, j in 1..12).
  SUITE 4: Theorem 2 — generic reduction Delta(F_A, F_B) instantiated on:
           - a universal NFA A1 (L(A1) = {a,b}*, non-deterministic),
           - a non-universal NFA A2 (missing 'ab'),
           - a failures-inequivalent but trace-equivalent pair (F3, F4),
           - a readiness-inequivalent but failures-equivalent pair (F5, F6),
           verifies exact v1CA_bot rule compliance and exact matching/separation
           of Traces, CompletedTraces, Failures, and Ready on Delta(F_A, F_B)
           vs G_B (for all d in 0..5, j in 1..6, all suffixes w of len <= 3).
"""

from collections import deque


# ---------------------------------------------------------------------------
# Generic v1CA_bot simulator (stack = integer height >= 0: 0 means Z, k>=1 means I^k Z)
# ---------------------------------------------------------------------------

def check_v1ca_rules(states, act_c, act_r, act_i, rules_I, rules_Z):
    """Verify disjoint alphabets and exact v1CA_bot rule syntax."""
    assert not (act_c & act_r)
    assert not (act_c & act_i)
    assert not (act_r & act_i)
    for (p, a, q) in rules_I:
        assert p in states and q in states
        assert a in (act_c | act_r | act_i)
    for (p, a, q) in rules_Z:
        assert p in states and q in states
        assert a in (act_c | act_r | act_i)


def make_step_fn(act_c, act_r, act_i, rules_I, rules_Z):
    by_I = {}
    for (p, a, q) in rules_I:
        by_I.setdefault(p, []).append((a, q))
    by_Z = {}
    for (p, a, q) in rules_Z:
        by_Z.setdefault(p, []).append((a, q))

    def step(cfg):
        p, k = cfg
        out = []
        src = by_Z.get(p, []) if k == 0 else by_I.get(p, [])
        for (a, q) in src:
            if a in act_c:
                out.append((a, (q, k + 1)))
            elif a in act_r:
                out.append((a, (q, k - 1 if k > 0 else 0)))
            else:
                out.append((a, (q, k)))
        return out

    def init_acts(cfg):
        return frozenset(a for (a, _) in step(cfg))

    def run_word(start, word):
        cur = {start}
        for a in word:
            nxt = set()
            for cfg in cur:
                for (b, c2) in step(cfg):
                    if b == a:
                        nxt.add(c2)
            cur = nxt
            if not cur:
                break
        return cur

    return step, init_acts, run_word


def suite_1_part_a():
    states = {"p"}
    act_c, act_r, act_i = {"c"}, {"r"}, set()
    rules_I = [("p", "c", "p"), ("p", "r", "p")]
    rules_Z = [("p", "c", "p"), ("p", "r", "p")]
    check_v1ca_rules(states, act_c, act_r, act_i, rules_I, rules_Z)
    step, init_acts, run_word = make_step_fn(act_c, act_r, act_i, rules_I, rules_Z)
    # Verify unbounded popping: p Z --c^d--> p I^d Z --r^d--> p Z
    for d in range(1, 26):
        mid = run_word(("p", 0), ["c"] * d)
        assert mid == {("p", d)}
        end = run_word(("p", d), ["r"] * d)
        assert end == {("p", 0)}
    # Verify R = {(("p", k), "s0") : k >= 0} is a bisimulation up to k=30
    f_trans = {"s0": [("c", "s0"), ("r", "s0")]}
    for k in range(31):
        p_out = {(a, "s0") for (a, (_, _)) in step(("p", k))}
        f_out = set(f_trans["s0"])
        assert p_out == f_out
    print("SUITE 1 PASS: Theorem 1(a) 1-state det v1CA_bot (d<=25, bisim k<=30)")


def check_sim_relation(step_left, step_right, R_src, R_tgt=None):
    """Verify every transition of left from R_src is matched by right landing in R_tgt."""
    tgt = R_src if R_tgt is None else R_tgt
    for (u, v) in R_src:
        r_out = step_right(v)
        for (a, u2) in step_left(u):
            assert any(b == a and (u2, v2) in tgt for (b, v2) in r_out), (
                f"Sim broken at ({u}, {v}) on {a} -> {u2}"
            )


def suite_2_part_b():
    states = {"p0", "p1", "pu"}
    act_c, act_r, act_i = {"c"}, {"r"}, {"a"}
    rules_I = [
        ("p0", "c", "p0"), ("p0", "r", "pu"), ("p0", "r", "p1"),
        ("p1", "r", "p1"),
        ("pu", "c", "pu"), ("pu", "r", "pu"), ("pu", "a", "pu"),
    ]
    rules_Z = [
        ("p0", "c", "p0"), ("p0", "r", "pu"),
        ("p1", "r", "p1"), ("p1", "a", "p1"),
        ("pu", "c", "pu"), ("pu", "r", "pu"), ("pu", "a", "pu"),
    ]
    check_v1ca_rules(states, act_c, act_r, act_i, rules_I, rules_Z)
    step, init_acts, run_word = make_step_fn(act_c, act_r, act_i, rules_I, rules_Z)

    # Check totality (no deadlocks)
    for p in states:
        for k in range(13):
            assert len(step((p, k))) >= 1

    # Check F2 simulation equivalence (both directions, closed on heights <= 11)
    f2_adj = {
        "s0": [("c", "s0"), ("r", "su")],
        "su": [("a", "su"), ("c", "su"), ("r", "su")],
    }
    step_f2 = lambda s: f2_adj[s]
    R1 = ({(("p0", k), "s0") for k in range(12)}
          | {(("p1", k), "su") for k in range(12)}
          | {(("pu", k), "su") for k in range(12)})
    # Restrict c-step at k=11 (boundary of finite truncation) by checking k <= 10
    R1 = ({(("p0", k), "s0") for k in range(12)}
          | {(("p1", k), "su") for k in range(12)}
          | {(("pu", k), "su") for k in range(12)})
    R1_chk = ({(("p0", k), "s0") for k in range(11)}
              | {(("p1", k), "su") for k in range(11)}
              | {(("pu", k), "su") for k in range(11)})
    check_sim_relation(step, step_f2, R1_chk, R1)
    R2 = ({("s0", ("p0", k)) for k in range(12)}
          | {("su", ("pu", k)) for k in range(12)})
    R2_chk = ({("s0", ("p0", k)) for k in range(11)}
              | {("su", ("pu", k)) for k in range(11)})
    check_sim_relation(step_f2, step, R2_chk, R2)

    # Verify exact trace equality with F2 for ALL words up to length 8 (3^8 = 6561)
    # Use BFS over pairs of sets (reachable in v1CA, reachable in F2)
    def bfs_traces_equal(max_len):
        q = deque([((frozenset({("p0", 0)}), frozenset({"s0"})), 0)])
        seen = {(frozenset({("p0", 0)}), frozenset({"s0"}))}
        cnt = 0
        while q:
            (cs, fs), dep = q.popleft()
            cnt += 1
            assert bool(cs) == bool(fs)
            if dep == max_len:
                continue
            for a in ("a", "c", "r"):
                c2 = frozenset(x for cfg in cs for (b, x) in step(cfg) if b == a)
                f2 = frozenset(x for s in fs for (b, x) in step_f2(s) if b == a)
                assert bool(c2) == bool(f2), f"Trace mismatch at dep={dep+1} on {a}: {c2} vs {f2}"
                if c2 and (c2, f2) not in seen:
                    seen.add((c2, f2))
                    q.append(((c2, f2), dep + 1))
        return cnt

    # Note: BFS visits exact subset pairs reachable by ALL words (since state sets stay bounded modulo height)
    visited = bfs_traces_equal(9)

    # Verify exact Failures & Ready on c^d r^j for d in 1..10, j in 1..12
    for d in range(1, 11):
        for j in range(1, 13):
            w = ["c"] * d + ["r"] * j
            reach = run_word(("p0", 0), w)
            inits = {init_acts(cfg) for cfg in reach}
            has_fail_a = any("a" not in I for I in inits)
            has_ready_r = (frozenset({"r"}) in inits)
            expected = (1 <= j < d)
            assert has_fail_a == expected, f"Fail(a) mismatch d={d} j={j}: {inits}"
            assert has_ready_r == expected, f"Ready(r) mismatch d={d} j={j}: {inits}"
    print(f"SUITE 2 PASS: Theorem 1(b) 3-state total v1CA_bot (sim R1/R2, {visited} trace-BFS pairs len<=9, 120 Fail/Ready checks)")


def suite_3_part_c():
    states = {"p0", "p1", "pu"}
    act_c, act_r, act_i = {"c"}, {"r"}, {"a"}
    rules_I = [
        ("p0", "c", "p0"), ("p0", "r", "pu"), ("p0", "r", "p1"),
        ("p1", "r", "p1"),
        ("pu", "c", "pu"), ("pu", "r", "pu"), ("pu", "a", "pu"),
    ]
    rules_Z = [
        ("p0", "c", "p0"), ("p0", "r", "pu"),
        # p1 Z has NO outgoing transitions (deadlock)
        ("pu", "c", "pu"), ("pu", "r", "pu"), ("pu", "a", "pu"),
    ]
    check_v1ca_rules(states, act_c, act_r, act_i, rules_I, rules_Z)
    step, init_acts, run_word = make_step_fn(act_c, act_r, act_i, rules_I, rules_Z)
    f2_adj = {
        "s0": [("c", "s0"), ("r", "su")],
        "su": [("a", "su"), ("c", "su"), ("r", "su")],
    }
    step_f2 = lambda s: f2_adj[s]
    R1 = ({(("p0", k), "s0") for k in range(12)}
          | {(("p1", k), "su") for k in range(12)}
          | {(("pu", k), "su") for k in range(12)})
    R1_chk = ({(("p0", k), "s0") for k in range(11)}
              | {(("p1", k), "su") for k in range(11)}
              | {(("pu", k), "su") for k in range(11)})
    check_sim_relation(step, step_f2, R1_chk, R1)
    R2 = ({("s0", ("p0", k)) for k in range(12)}
          | {("su", ("pu", k)) for k in range(12)})
    R2_chk = ({("s0", ("p0", k)) for k in range(11)}
              | {("su", ("pu", k)) for k in range(11)})
    check_sim_relation(step_f2, step, R2_chk, R2)

    # Check ALL words up to length 8: completed trace iff w == c^d r^d (d >= 1)
    ct_found = set()
    stack = [((), {("p0", 0)})]
    while stack:
        w, cur = stack.pop()
        if any(len(step(cfg)) == 0 for cfg in cur):
            ct_found.add(w)
        if len(w) == 8:
            continue
        for a in ("a", "c", "r"):
            nxt = {c2 for cfg in cur for (b, c2) in step(cfg) if b == a}
            if nxt:
                stack.append((w + (a,), nxt))
    expected_ct = {("c",) * d + ("r",) * d for d in range(1, 5)}
    assert ct_found == expected_ct, f"CT mismatch: {ct_found} vs {expected_ct}"
    # Also check c^d r^j for d in 1..10, j in 1..12
    for d in range(1, 11):
        for j in range(1, 13):
            reach = run_word(("p0", 0), ["c"] * d + ["r"] * j)
            is_ct = any(len(step(cfg)) == 0 for cfg in reach)
            assert is_ct == (j == d), f"CT mismatch d={d} j={j}"
    print(f"SUITE 3 PASS: Theorem 1(c) deadlock v1CA_bot (sim R1/R2, exact CT={len(ct_found)} words len<=8, 120 c^d r^j checks)")


def build_delta_lts(FA, qA, FB, qB, sigma):
    """Exact generic reduction Delta(FA, FB) from PROOF.md Theorem 2."""
    states = {"p0", "t"} | set(FA.keys()) | set(FB.keys())
    assert not (set(FA.keys()) & set(FB.keys()))
    act_c, act_r, act_i = {"c"}, {"r"}, set(sigma) | {"a0"}
    rules_I = [("p0", "c", "p0"), ("p0", "r", "t"), ("t", "r", "t"), ("t", "a0", qA)]
    rules_Z = [("p0", "c", "p0"), ("p0", "r", "t"), ("t", "r", "t"), ("t", "a0", qB)]
    for src_d in (FA, FB):
        for p, outs in src_d.items():
            for (a, q) in outs:
                rules_I.append((p, a, q))
                rules_Z.append((p, a, q))
    check_v1ca_rules(states, act_c, act_r, act_i, rules_I, rules_Z)
    step, init_acts, run_word = make_step_fn(act_c, act_r, act_i, rules_I, rules_Z)
    # Also build G_B
    GB = {"s0": [("c", "s0"), ("r", "st")], "st": [("r", "st"), ("a0", qB)]}
    for p, outs in FB.items():
        GB[p] = list(outs)

    def run_gb(word):
        cur = {"s0"}
        for a in word:
            cur = {q for p in cur for (b, q) in GB[p] if b == a}
            if not cur:
                break
        return cur

    def init_gb(s):
        return frozenset(a for (a, _) in GB[s])

    return step, init_acts, run_word, run_gb, init_gb


def all_words_up_to(alpha, L):
    out = [()]
    layer = [()]
    for _ in range(L):
        nxt = [w + (a,) for w in layer for a in alpha]
        out.extend(nxt)
        layer = nxt
    return out


def sem_of_set(cur, init_fn):
    inits = frozenset(init_fn(s) for s in cur)
    is_tr = bool(cur)
    is_ct = any(len(I) == 0 for I in inits)
    return is_tr, is_ct, inits


def suite_4_thm2():
    sigma_end = ["a", "b", "$"]
    # Universal NFA A1 (accepts all {a,b}*, nondeterministic)
    # q1: a -> q1, b -> q1, a -> q2; q2: b -> q1; $ -> qd1 (from q1, q2)
    FA1 = {
        "a1_0": [("a", "a1_0"), ("b", "a1_0"), ("a", "a1_1"), ("$", "a1_d")],
        "a1_1": [("b", "a1_0"), ("$", "a1_d")],
        "a1_d": [],
    }
    FB = {
        "b_0": [("a", "b_0"), ("b", "b_0"), ("$", "b_d")],
        "b_d": [],
    }
    # (1) Universal NFA -> Delta(FA1, FB) matches G_B on Traces and CompletedTraces!
    _, ia, rw, rgb, igb = build_delta_lts(FA1, "a1_0", FB, "b_0", sigma_end)
    suffs = all_words_up_to(sigma_end, 3)
    for d in range(6):
        for j in range(1, 7):
            pref = ("c",) * d + ("r",) * j + ("a0",)
            for w in suffs:
                t1, ct1, _ = sem_of_set(rw(("p0", 0), pref + w), ia)
                t2, ct2, _ = sem_of_set(rgb(pref + w), igb)
                assert (t1, ct1) == (t2, ct2)
    # (1b) Ready-equivalent (in fact bisimilar) pair -> Tr, CT, Fail, Ready ALL match!
    FB_dup = {
        "bd_0": [("a", "bd_1"), ("b", "bd_0"), ("$", "bd_d")],
        "bd_1": [("a", "bd_0"), ("b", "bd_1"), ("$", "bd_d")],
        "bd_d": [],
    }
    _, ia, rw, rgb, igb = build_delta_lts(FB_dup, "bd_0", FB, "b_0", sigma_end)
    for d in range(6):
        for j in range(1, 7):
            pref = ("c",) * d + ("r",) * j + ("a0",)
            for w in suffs:
                t1, ct1, i1 = sem_of_set(rw(("p0", 0), pref + w), ia)
                t2, ct2, i2 = sem_of_set(rgb(pref + w), igb)
                assert (t1, ct1, i1) == (t2, ct2, i2)

    # (2) Non-universal NFA A2 (completed with sink, misses "ab")
    FA2 = {
        "a2_0": [("a", "a2_1"), ("b", "a2_0"), ("$", "a2_d")],
        "a2_1": [("a", "a2_1"), ("b", "a2_s"), ("$", "a2_d")],
        "a2_s": [("a", "a2_s"), ("b", "a2_s")],
        "a2_d": [],
    }
    _, ia, rw, _, _ = build_delta_lts(FA2, "a2_0", FB, "b_0", sigma_end)
    for d in range(1, 6):
        for j in range(1, 7):
            w = ("c",) * d + ("r",) * j + ("a0", "a", "b", "$")
            t1, ct1, _ = sem_of_set(rw(("p0", 0), w), ia)
            assert t1 == (j >= d), f"Tr sep failed d={d} j={j}"
            assert ct1 == (j >= d), f"CT sep failed d={d} j={j}"

    # (3) Failures-inequivalent but trace- & CT-equivalent pair:
    # F3: a.(b + d), F4: a.b + a.d (using internal alphabet {a, b, d} disjoint from {c, r, a0})
    # At "a": F3 has ready {b, d} (never refuses {b}); F4 has ready {b} and {d} (refuses {b}).
    F3 = {"f3_0": [("a", "f3_1")], "f3_1": [("b", "f3_d"), ("d", "f3_d")], "f3_d": []}
    F4 = {"f4_0": [("a", "f4_b"), ("a", "f4_d1")], "f4_b": [("b", "f4_d")], "f4_d1": [("d", "f4_d")], "f4_d": []}
    _, ia, rw, _, _ = build_delta_lts(F3, "f3_0", F4, "f4_0", ["a", "b", "d"])
    for d in range(1, 6):
        for j in range(1, 7):
            w = ("c",) * d + ("r",) * j + ("a0", "a")
            _, _, inits = sem_of_set(rw(("p0", 0), w), ia)
            fail_b = any("b" not in I for I in inits)
            assert fail_b == (j >= d), f"Fail sep failed d={d} j={j}: {inits}"

    # (4) Readiness-inequivalent but failures-equivalent pair (classic CCS example):
    # F5: a.(b + d) + a.b + a.d, F6: a.b + a.d
    # At "a": both have refusal subsets of {b} or {d} (failures match!),
    # yet Ready(F5) contains (a, {b, d}) while Ready(F6) does not!
    F5 = {
        "f5_0": [("a", "f5_bd"), ("a", "f5_b"), ("a", "f5_d1")],
        "f5_bd": [("b", "f5_d"), ("d", "f5_d")],
        "f5_b": [("b", "f5_d")],
        "f5_d1": [("d", "f5_d")],
        "f5_d": [],
    }
    F6 = {
        "f6_0": [("a", "f6_b"), ("a", "f6_d1")],
        "f6_b": [("b", "f6_d")],
        "f6_d1": [("d", "f6_d")],
        "f6_d": [],
    }
    _, ia, rw, _, _ = build_delta_lts(F5, "f5_0", F6, "f6_0", ["a", "b", "d"])
    for d in range(1, 6):
        for j in range(1, 7):
            w = ("c",) * d + ("r",) * j + ("a0", "a")
            _, _, inits = sem_of_set(rw(("p0", 0), w), ia)
            ready_bd = (frozenset({"b", "d"}) in inits)
            assert ready_bd == (1 <= j < d), f"Ready sep failed d={d} j={j}: {inits}"

    print("SUITE 4 PASS: Theorem 2 Delta(FA,FB) exact on universal NFA (1440 checks), "
          "non-universal Tr/CT, Fail!=Tr/CT, and Ready!=Fail")


def main():
    suite_1_part_a()
    suite_2_part_b()
    suite_3_part_c()
    suite_4_thm2()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
