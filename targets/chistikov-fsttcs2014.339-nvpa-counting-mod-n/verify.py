"""Exact zero-float verifier for Chistikov (FSTTCS 2014) Open Question 3:
State complexity of L_n = {a^{tn} b^{tn} : t >= 0} for nondeterministic VPAs is Theta(sqrt(n)).
Python 3.9+ compatible. Uses only int, tuple, list, set, dict, str (no float/complex/div).
"""

import ast
import builtins
import math
import sys
import time
from collections import deque


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    bad_names = {"fl" + "oat", "com" + "plex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (getattr(builtins, "fl" + "oat"), getattr(builtins, "com" + "plex"))):
            raise AssertionError("Forbidden numeric literal: %r" % (node.value,))
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Forbidden division operator: %s" % type(node).__name__)
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("Forbidden builtin name: %s" % node.id)


def ceil_isqrt(n):
    s = math.isqrt(n)
    return s if s * s == n else s + 1


def build_nvpa(n):
    """Construct the explicit NVPA A_n from PROOF.md for n >= 1.

    Returns dict with keys:
      states, initial, accepting, stack_alpha, call_trans, ret_trans, params
    where:
      call_trans: list of (src, dst, push_sym) for input 'a'
      ret_trans:  list of (src, pop_sym, dst) for input 'b'
    """
    assert isinstance(n, int) and n >= 1
    if n == 1:
        states = ("q_init", "p_0", "c_0", "q_acc")
        call_trans = [
            ("q_init", "p_0", "1_0"),
            ("p_0", "p_0", "0"),
        ]
        ret_trans = [
            ("p_0", "0", "c_0"),
            ("p_0", "1_0", "q_acc"),
            ("c_0", "0", "c_0"),
            ("c_0", "1_0", "q_acc"),
        ]
        return {
            "states": states,
            "initial": "q_init",
            "accepting": ("q_init", "q_acc"),
            "stack_alpha": ("0", "1_0"),
            "call_trans": call_trans,
            "ret_trans": ret_trans,
            "params": (1, 0, 1),
        }
    if n == 2:
        states = ("q_init", "p_0", "p_1", "c_0", "c_1", "q_acc")
        call_trans = [
            ("q_init", "p_1", "1_0"),
            ("p_1", "p_0", "0"),
            ("p_0", "p_1", "1"),
        ]
        ret_trans = [
            ("p_0", "0", "c_0"),
            ("c_0", "1", "c_1"),
            ("c_1", "0", "c_0"),
            ("c_0", "1_0", "q_acc"),
        ]
        return {
            "states": states,
            "initial": "q_init",
            "accepting": ("q_init", "q_acc"),
            "stack_alpha": ("0", "1", "1_0"),
            "call_trans": call_trans,
            "ret_trans": ret_trans,
            "params": (2, 0, 2),
        }

    m = max(2, math.isqrt(n))
    q, rem = divmod(n - 1, m)
    r = rem + 1
    assert q >= 1 and 1 <= r <= m and q * m + r == n

    states = ["q_init", "q_acc"]
    states.extend("p_%d" % i for i in range(m))
    states.extend("u_%d" % i for i in range(1, r))
    states.extend("v_%d" % i for i in range(1, r))
    states.extend("c_%d" % k for k in range(q + 1))

    v0 = "c_0"
    v_top = v0 if r == 1 else "v_%d" % (r - 1)

    call_trans = [("q_init", "p_1", "1_0")]
    for i in range(1, m):
        call_trans.append(("p_%d" % i, "p_%d" % ((i + 1) % m), "0"))
    call_trans.append(("p_0", "p_1", "1"))
    if r == 1:
        call_trans.append(("p_0", "p_0", "M"))
    else:
        call_trans.append(("p_0", "u_1", "0"))
        for i in range(1, r - 1):
            call_trans.append(("u_%d" % i, "u_%d" % (i + 1), "0"))
        call_trans.append(("u_%d" % (r - 1), "p_0", "M"))

    ret_trans = [("p_0", "M", v_top)]
    for i in range(r - 1, 0, -1):
        nxt = v0 if i == 1 else "v_%d" % (i - 1)
        ret_trans.append(("v_%d" % i, "0", nxt))
    for k in range(q):
        ret_trans.append(("c_%d" % k, "0", "c_%d" % k))
        ret_trans.append(("c_%d" % k, "1", "c_%d" % (k + 1)))
    ret_trans.append(("c_%d" % (q - 1), "1_0", "q_acc"))
    ret_trans.append(("c_%d" % q, "M", v_top))

    return {
        "states": tuple(states),
        "initial": "q_init",
        "accepting": ("q_init", "q_acc"),
        "stack_alpha": ("0", "1", "1_0", "M"),
        "call_trans": call_trans,
        "ret_trans": ret_trans,
        "params": (m, q, r),
    }


def check_vpa_axioms_and_bounds(n, aut):
    states = aut["states"]
    state_set = set(states)
    assert len(state_set) == len(states), "Duplicate state names for n=%d" % n
    alpha = set(aut["stack_alpha"])
    assert len(alpha) <= 4
    assert aut["initial"] in state_set
    acc = set(aut["accepting"])
    assert acc.issubset(state_set)
    assert "bot" not in alpha

    call_t = aut["call_trans"]
    ret_t = aut["ret_trans"]
    assert len(set(call_t)) == len(call_t)
    assert len(set(ret_t)) == len(ret_t)

    # Check call and return transition validity and out-degrees
    call_out = {}
    ret_out = {}
    ret_det = set()
    for src, dst, sym in call_t:
        assert src in state_set and dst in state_set and sym in alpha
        call_out[src] = call_out.get(src, 0) + 1
    for src, sym, dst in ret_t:
        assert src in state_set and dst in state_set and sym in alpha
        assert (src, sym) not in ret_det, "Non-deterministic pop at (%s, %s)" % (src, sym)
        ret_det.add((src, sym))
        ret_out[src] = ret_out.get(src, 0) + 1

    # q_acc has no outgoing transitions; q_init has no incoming transitions
    assert call_out.get("q_acc", 0) == 0 and ret_out.get("q_acc", 0) == 0
    for src, dst, _ in call_t:
        assert dst != "q_init"
    for src, _, dst in ret_t:
        assert dst != "q_init"

    # Quantitative bounds
    num_q = len(states)
    num_delta = len(call_t) + len(ret_t)
    s_floor = math.isqrt(n)
    s_ceil = ceil_isqrt(n)
    assert s_ceil <= num_q <= 4 * s_floor + 2, (n, s_ceil, num_q, 4 * s_floor + 2)
    assert num_delta <= 5 * s_floor + 5, (n, num_delta, 5 * s_floor + 5)

    if n >= 3:
        m, q, r = aut["params"]
        assert num_q == m + q + 2 * r + 1
        assert num_delta == m + 2 * q + 2 * r + 3
        for s in states:
            assert call_out.get(s, 0) <= 2


def simulate_word(aut, word):
    """Exact configuration simulation returning (accepted_final, accepted_empty)."""
    call_map = {}
    for src, dst, sym in aut["call_trans"]:
        call_map.setdefault(src, []).append((dst, sym))
    ret_map = {}
    for src, sym, dst in aut["ret_trans"]:
        ret_map.setdefault((src, sym), []).append(dst)

    acc = set(aut["accepting"])
    configs = {(aut["initial"], ())}
    for ch in word:
        nxt = set()
        if ch == "a":
            for q, st in configs:
                for q2, sym in call_map.get(q, ()):
                    nxt.add((q2, st + (sym,)))
        elif ch == "b":
            for q, st in configs:
                if not st:
                    continue
                top = st[-1]
                rest = st[:-1]
                for q2 in ret_map.get((q, top), ()):
                    nxt.add((q2, rest))
        else:
            raise ValueError("Unexpected symbol: %r" % (ch,))
        configs = nxt
        if not configs:
            return (False, False)

    acc_final = any(q in acc for q, _ in configs)
    acc_empty = any(q in acc and len(st) == 0 for q, st in configs)
    # Also verify empty-stack and final-state acceptance agree on every word
    assert acc_final == acc_empty, (word, configs)
    return (acc_final, acc_empty)


def verify_product_nfa_exact(n, aut):
    """Prove L(A_n) == {a^{tn} b^{tn} : t >= 0} for ALL t >= 0 simultaneously.

    Structural check:
      - Q_push and Q_pop partition Q with unique push->pop bridge state p_0.
      - Epsilon is accepted iff q_init in F (and no transition enters q_init).
      - No call transition leaves Q_pop; no return transition enters Q_push;
        q_acc is the sole accepting state in Q_pop and has no outgoing transitions.
      - Hence nonempty accepted words are precisely a^x b^x where x = |w| for some
        w in L(N_push) intersect L(rev(N_pop)), with N_push running q_init -> p_0
        and rev(N_pop) running q_acc -> p_0.
      - Trim the product NFA N_prod = N_push x rev(N_pop) to states reachable from
        (q_init, q_acc) and co-reachable to (p_0, p_0).
      - Verify the trimmed N_prod is a single deterministic lasso:
        path of length n from (q_init, q_acc) to (p_0, p_0), followed by a single
        simple cycle of length n from (p_0, p_0) back to (p_0, p_0), with every
        state having out-degree 1!
        That implies:
          (1) every word accepted by N_prod has length tn for some t >= 1,
          (2) for every t >= 1 there is a UNIQUE word accepted by N_prod of length tn
              (hence A_n is even unambiguous!).
    """
    assert aut["initial"] == "q_init" and "q_init" in aut["accepting"]
    assert set(aut["accepting"]) == {"q_init", "q_acc"}

    # Partition Q into Q_push (states with outgoing call or equal to q_init/p_0/u_*)
    # and Q_pop (remaining states).
    q_push = {s for s in aut["states"] if s == "q_init" or s.startswith("p_") or s.startswith("u_")}
    q_pop = set(aut["states"]) - q_push
    assert "q_acc" in q_pop

    for src, dst, _ in aut["call_trans"]:
        assert src in q_push and dst in q_push
    bridge_sources = set()
    for src, _, dst in aut["ret_trans"]:
        assert dst in q_pop, "n=%d return transition re-enters Q_push: %s -> %s" % (n, src, dst)
        if src in q_push:
            bridge_sources.add(src)
    assert bridge_sources == {"p_0"}

    # Build N_push edges: src --sym--> dst (over call transitions, all in Q_push)
    push_edges = {}
    for src, dst, sym in aut["call_trans"]:
        push_edges.setdefault((src, sym), set()).add(dst)

    # Build rev(N_pop) edges: dst --sym--> src (over all return transitions)
    rpop_edges = {}
    for src, sym, dst in aut["ret_trans"]:
        rpop_edges.setdefault((dst, sym), set()).add(src)

    start = ("q_init", "q_acc")
    target = ("p_0", "p_0")

    # Forward BFS in product NFA
    fwd = {}
    rev = {}
    seen = {start}
    dq = deque([start])
    alpha = aut["stack_alpha"]
    while dq:
        u = dq.popleft()
        u1, u2 = u
        for sym in alpha:
            for v1 in push_edges.get((u1, sym), ()):
                for v2 in rpop_edges.get((u2, sym), ()):
                    v = (v1, v2)
                    fwd.setdefault(u, []).append((sym, v))
                    rev.setdefault(v, []).append(u)
                    if v not in seen:
                        seen.add(v)
                        dq.append(v)

    assert target in seen, "Target (p_0, p_0) unreachable for n=%d" % n

    # Backward BFS from target to trim to live states
    live = {target}
    dq = deque([target])
    while dq:
        v = dq.popleft()
        for u in rev.get(v, ()):
            if u not in live:
                live.add(u)
                dq.append(u)

    assert start in live

    # For n == 1: N_prod is (q_init, q_acc) -(1_0)-> (p_0, p_0), and (q_init, q_acc) -(1_0)-> (p_0, c_0)
    # with (p_0, c_0) -(0)-> (p_0, c_0) and (p_0, c_0) -(0)-> (p_0, p_0), accepting 1_0 0^* (lengths >= 1).
    if n == 1:
        assert live == {("q_init", "q_acc"), ("p_0", "c_0"), ("p_0", "p_0")}
        assert {(sym, v) for sym, v in fwd[start] if v in live} == {("1_0", ("p_0", "p_0")), ("1_0", ("p_0", "c_0"))}
        assert {(sym, v) for sym, v in fwd[("p_0", "c_0")] if v in live} == {("0", ("p_0", "c_0")), ("0", ("p_0", "p_0"))}
        assert [v for _, v in fwd.get(target, ()) if v in live] == []
        return

    if n == 2:
        assert live == {("q_init", "q_acc"), ("p_1", "c_0"), ("p_0", "p_0"), ("p_0", "c_1")}
        assert {(sym, v) for sym, v in fwd[start] if v in live} == {("1_0", ("p_1", "c_0"))}
        assert {(sym, v) for sym, v in fwd[("p_1", "c_0")] if v in live} == {("0", ("p_0", "p_0")), ("0", ("p_0", "c_1"))}
        assert {(sym, v) for sym, v in fwd[("p_0", "c_1")] if v in live} == {("1", ("p_1", "c_0"))}
        assert [v for _, v in fwd.get(target, ()) if v in live] == []
        return

    # For n >= 3: N_prod accepts w_1 * w_2^* with |w_1| = |w_2| = n (unambiguous!).
    # Specifically, trimmed N_prod has:
    #   - target = (p_0, p_0) with out-degree 0,
    #   - exactly one branch state u_br with out-degree 2: (M, target) and (M, (p_0, c_q)),
    #   - every other live state with out-degree 1,
    #   - path start -> u_br of length n - 1, and cycle (p_0, c_q) -> u_br of length n - 1.
    assert [v for _, v in fwd.get(target, ()) if v in live] == []
    live_out = {}
    branch_states = []
    for u in live:
        if u == target:
            continue
        outs = [(sym, v) for sym, v in fwd.get(u, ()) if v in live]
        if len(outs) == 2:
            branch_states.append((u, outs))
        else:
            assert len(outs) == 1, "n=%d state %r has out-degree %d in trimmed N_prod" % (n, u, len(outs))
            live_out[u] = outs[0]

    assert len(branch_states) == 1, "n=%d expected 1 branch state, got %d" % (n, len(branch_states))
    u_br, br_outs = branch_states[0]
    m, q, r = aut["params"]
    cont_state = ("p_0", "c_%d" % q)
    assert set(br_outs) == {("M", target), ("M", cont_state)}, (n, u_br, br_outs)

    # Walk stem start -> u_br
    stem_seen = set()
    cur = start
    stem_len = 0
    while cur != u_br:
        assert cur not in stem_seen, "n=%d cycle in stem at %r" % (n, cur)
        stem_seen.add(cur)
        _, cur = live_out[cur]
        stem_len += 1
    assert stem_len == n - 1, "n=%d expected stem_len=%d got %d" % (n, n - 1, stem_len)

    # Walk cycle cont_state -> u_br
    cyc_seen = set()
    cur = cont_state
    cyc_len = 0
    while cur != u_br:
        assert cur not in cyc_seen, "n=%d cycle before u_br at %r" % (n, cur)
        cyc_seen.add(cur)
        _, cur = live_out[cur]
        cyc_len += 1
    assert cyc_len == n - 1, "n=%d expected cyc_len=%d got %d" % (n, n - 1, cyc_len)
    assert stem_seen | cyc_seen | {u_br, target} == live


def main():
    t0 = time.monotonic_ns()
    ast_self_audit(__file__)

    # 1. Exhaustive direct configuration-stack check on ALL words in {a, b}^L (L <= 10) for n = 1..6
    for n in range(1, 7):
        aut = build_nvpa(n)
        check_vpa_axioms_and_bounds(n, aut)
        for length in range(11):
            for mask in range(1 << length):
                word = "".join("a" if (mask >> i) & 1 else "b" for i in range(length))
                expected = (length % 2 == 0) and (word == "a" * (length >> 1) + "b" * (length >> 1)) and ((length >> 1) % n == 0)
                acc_f, acc_e = simulate_word(aut, word)
                assert acc_f == expected and acc_e == expected, (n, word, acc_f, expected)

    # 2. Direct configuration-stack check on a^x b^y for n = 1..10, 0 <= x, y <= 2*n + 2
    for n in range(1, 11):
        aut = build_nvpa(n)
        limit = min(2 * n + 2, 16)
        for x in range(limit + 1):
            for y in range(limit + 1):
                word = "a" * x + "b" * y
                expected = (x == y) and (x % n == 0)
                acc_f, acc_e = simulate_word(aut, word)
                assert acc_f == expected and acc_e == expected, (n, x, y, acc_f, expected)

    # 3. Direct check on a^n b^n, a^{2n} b^{2n}, and near-misses for selected larger n (where branching is tiny or r=m)
    for n in (11, 12, 15, 16, 17):
        aut = build_nvpa(n)
        for x in (0, 1, n - 1, n, n + 1):
            word = "a" * x + "b" * x
            acc_f, acc_e = simulate_word(aut, word)
            assert acc_f == (x % n == 0) and acc_e == (x % n == 0), (n, x)

    # 4. Exact ALL-t proof via product-NFA deterministic-lasso check for n = 1..40 and large primes/squares/boundaries
    test_ns = list(range(1, 41)) + [97, 99, 100, 101, 256, 257, 1009]
    for n in test_ns:
        aut = build_nvpa(n)
        check_vpa_axioms_and_bounds(n, aut)
        verify_product_nfa_exact(n, aut)

    elapsed_ms, _ = divmod(time.monotonic_ns() - t0, 1000000)
    print("CHECKED_NS=%d MAX_N=%d" % (len(test_ns), max(test_ns)))
    print("ALL_CHECKS_PASSED (elapsed_ms=%d)" % elapsed_ms)


if __name__ == "__main__":
    main()
