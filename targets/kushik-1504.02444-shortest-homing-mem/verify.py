"""Pure-integer exact verifier for the counterexample family S_k disproving the
polynomial-memory presumption for shortest adaptive homing test cases in
Kushik and Yevtushenko (EPTCS 180, 2015, pp. 73-78, arXiv:1504.02444v1).

Zero floating-point arithmetic, zero division/floor-division/power operators,
and strict AST self-audit.
"""

import ast
from pathlib import Path
import sys

ALLOWED_IMPORTS = frozenset({"ast", "pathlib", "sys"})
FORBIDDEN_NAMES = frozenset({
    "float",
    "complex",
    "Decimal",
    "Fraction",
    "eval",
    "exec",
    "compile",
    "__import__",
    "pow",
})

# Inputs: 0='0', 1='1', 2='g', 3='c'; Outputs: 0='0', 1='1'.
INP_ZERO = 0
INP_ONE = 1
INP_G = 2
INP_C = 3


def ast_self_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    raise AssertionError(f"Disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in ALLOWED_IMPORTS:
                raise AssertionError(f"Disallowed import-from module: {node.module}")
            for alias in node.names:
                if alias.name in FORBIDDEN_NAMES:
                    raise AssertionError(f"Disallowed imported name: {alias.name}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError(f"Disallowed constant type: {type(node.value).__name__}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError(f"Disallowed operator: {type(node.op).__name__} at line {node.lineno}")
        elif isinstance(node, ast.Name):
            if node.id in FORBIDDEN_NAMES:
                raise AssertionError(f"Disallowed name: {node.id} at line {node.lineno}")
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_NAMES:
                raise AssertionError(f"Disallowed attribute: {node.attr} at line {node.lineno}")


def idiv(a: int, b: int) -> int:
    q, r = divmod(a, b)
    if r != 0:
        raise AssertionError(f"Expected exact division: {a} by {b}")
    return q


def phi(s: tuple, k: int) -> int:
    kind = s[0]
    if kind == "z":
        return s[1]
    if kind == "uv":
        return k - s[3]
    if kind == "pre":
        return k + s[3]
    if kind == "p":
        return 2 * k - s[2]
    raise AssertionError(f"Unknown state: {s}")


def build_sk(k: int) -> tuple:
    assert k >= 1
    raw = [("z", r) for r in range(k + 1)]
    for j in range(1, k + 1):
        for t in range(j):
            raw.append(("p", j, t))
        for b in (0, 1):
            for r in range(1, k - j + 1):
                raw.append(("pre", b, j, r))
            for r in range(j):
                raw.append(("uv", b, j, r))

    states = tuple(sorted(raw, key=lambda s: (phi(s, k), s)))
    n = len(states)
    assert n == idiv(5 * k * k + 3 * k, 2) + 1
    assert states[0] == ("z", 0)
    idx = {s: i for i, s in enumerate(states)}

    trans = {}

    def add_t(src: tuple, inp: int, out: int, dst: tuple) -> None:
        key = (src, inp, out)
        if key in trans:
            raise AssertionError(f"Non-observable transition at {key}")
        trans[key] = dst

    def pre_state(b: int, j: int, r: int) -> tuple:
        return ("uv", b, j, 0) if r == 0 else ("pre", b, j, r)

    # Input c: s_m --c/0--> s_m; s_m --c/1--> s_{m+1} for m < n - 1.
    for m, s in enumerate(states):
        add_t(s, INP_C, 0, s)
        if m < n - 1:
            add_t(s, INP_C, 1, states[m + 1])

    for j in range(1, k + 1):
        for t in range(j):
            s = ("p", j, t)
            for out in (0, 1):
                if t < j - 1:
                    add_t(s, INP_G, out, ("p", j, t + 1))
                else:
                    add_t(s, INP_G, out, pre_state(out, j, k - j))
                for inp in (INP_ZERO, INP_ONE):
                    add_t(s, inp, out, s)
        for b in (0, 1):
            for r in range(1, k - j + 1):
                s = ("pre", b, j, r)
                for out in (0, 1):
                    add_t(s, INP_G, out, pre_state(b, j, r - 1))
                    for inp in (INP_ZERO, INP_ONE):
                        add_t(s, inp, out, s)
            for r in range(j):
                s = ("uv", b, j, r)
                for out in (0, 1):
                    add_t(s, INP_G, out, ("z", k))
                    for inp in (INP_ZERO, INP_ONE):
                        if r < j - 1:
                            add_t(s, inp, out, ("uv", b, j, r + 1))
                        else:
                            z_idx = k - j if inp == b else k - j + 1
                            add_t(s, inp, out, ("z", z_idx))

    for r in range(k + 1):
        s = ("z", r)
        for out in (0, 1):
            add_t(s, INP_G, out, s)
            for inp in (INP_ZERO, INP_ONE):
                add_t(s, inp, out, ("z", 0 if r == 0 else r - 1))

    # Build fast integer bitmask transition table: table[inp][out][si] = di or -1.
    table = [[[-1] * n for _ in range(2)] for _ in range(4)]
    for (src, inp, out), dst in trans.items():
        table[inp][out][idx[src]] = idx[dst]

    return states, idx, trans, table


def apply_mask(mask: int, inp: int, out: int, table: list) -> int:
    res = 0
    m = mask
    arr = table[inp][out]
    while m:
        lsb = m & -m
        di = arr[lsb.bit_length() - 1]
        if di != -1:
            res |= 1 << di
        m ^= lsb
    return res


def is_singleton(mask: int) -> bool:
    return mask != 0 and (mask & (mask - 1)) == 0


def build_pk(k: int) -> tuple:
    """Explicit optimal height-2k homing test case P_k from Section 3.
    Returns (p_states, p_trans, p_init, p_deadlock).
    """
    p_states = []
    p_trans = {}
    dead = ("dead",)

    # Binary tree nodes: tuple of bits of length < k.
    # Phase-2 chain nodes: ("chain", y_tuple, r) for 1 <= r <= k - 1; r=0 is y_tuple.
    for depth in range(k):
        for mask in range(1 << depth):
            w = tuple((mask >> b) & 1 for b in range(depth))
            p_states.append(w)
            for out in (0, 1):
                w_next = w + (out,)
                p_trans[(w, INP_G, out)] = w_next

    for mask in range(1 << k):
        y = tuple((mask >> b) & 1 for b in range(k))
        for r in range(k):
            node = y if r == 0 else ("chain", y, r)
            p_states.append(node)
            inp = y[r]
            for out in (0, 1):
                dst = dead if r == k - 1 else ("chain", y, r + 1)
                p_trans[(node, inp, out)] = dst

    p_states.append(dead)
    return tuple(p_states), p_trans, (), dead


def verify_pk_test_case(k: int, full_mask: int, table: list) -> None:
    p_states, p_trans, p_init, dead = build_pk(k)
    # Check single-input, output-complete, observable.
    out_by_state = {s: {} for s in p_states}
    for (src, inp, out), dst in p_trans.items():
        assert dst in out_by_state
        if inp in out_by_state[src]:
            assert out not in out_by_state[src][inp]
            out_by_state[src][inp][out] = dst
        else:
            out_by_state[src][inp] = {out: dst}

    for s in p_states:
        if s == dead:
            assert len(out_by_state[s]) == 0
        else:
            assert len(out_by_state[s]) == 1
            only_inp = next(iter(out_by_state[s]))
            assert set(out_by_state[s][only_inp].keys()) == {0, 1}

    # Check acyclicity, reachability from p_init, exact depth 2k, and homing property.
    # DFS over all root-to-deadlock traces (2^{2k} traces; run for k <= 4 -> <= 256 traces, k=5 -> 1024 traces).
    visited_states = set()
    max_depth = 0
    min_depth = 1000
    trace_count = 0

    def dfs(node: tuple, cur_mask: int, depth: int, on_path: frozenset) -> None:
        nonlocal max_depth, min_depth, trace_count
        assert node not in on_path
        visited_states.add(node)
        if node == dead:
            assert depth == 2 * k
            assert cur_mask == 1  # unique singleton {z_0}
            if depth > max_depth:
                max_depth = depth
            if depth < min_depth:
                min_depth = depth
            trace_count += 1
            return
        only_inp = next(iter(out_by_state[node]))
        new_path = on_path | {node}
        for out in (0, 1):
            nxt_node = out_by_state[node][only_inp][out]
            nxt_mask = apply_mask(cur_mask, only_inp, out, table)
            dfs(nxt_node, nxt_mask, depth + 1, new_path)

    dfs(p_init, full_mask, 0, frozenset())
    assert visited_states == set(p_states)
    assert min_depth == 2 * k and max_depth == 2 * k
    assert trace_count == (1 << (2 * k))


def min_height_memo(mask: int, bound: int, table: list, memo: dict) -> int:
    """Exact minimum adaptive homing height of subset mask, capped at bound+1."""
    if mask == 0 or is_singleton(mask):
        return 0
    if bound == 0:
        return 1
    key = (mask, bound)
    if key in memo:
        return memo[key]
    best = bound + 1
    for inp in (0, 1, 2, 3):
        m0 = apply_mask(mask, inp, 0, table)
        m1 = apply_mask(mask, inp, 1, table)
        # Skip self-looping input (e.g. c on output 0) to prevent infinite recursion.
        if m0 == mask or m1 == mask:
            continue
        h0 = min_height_memo(m0, best - 2 if best <= bound else bound - 1, table, memo)
        if h0 >= best - 1:
            continue
        h1 = min_height_memo(m1, best - 2 if best <= bound else bound - 1, table, memo)
        cand = 1 + (h0 if h0 >= h1 else h1)
        if cand < best:
            best = cand
    memo[key] = best
    return best


def verify_sk_properties(k: int) -> None:
    states, idx, trans, table = build_sk(k)
    n = len(states)
    full_mask = (1 << n) - 1

    # 1. Completeness, observability, universal (i, 0) defined, z_0 fixed point on (i, 0).
    for si, s in enumerate(states):
        for inp in range(4):
            assert table[inp][0][si] != -1
            if inp != INP_C:
                assert table[inp][1][si] != -1
        assert table[INP_ZERO][0][0] == 0
        assert table[INP_ONE][0][0] == 0
        assert table[INP_G][0][0] == 0
        assert table[INP_C][0][0] == 0

    # 2. Reducedness: max consecutive (c, 1) transitions from s_m equals n - 1 - m.
    for m in range(n):
        cur = m
        steps = 0
        while table[INP_C][1][cur] != -1:
            cur = table[INP_C][1][cur]
            steps += 1
        assert steps == n - 1 - m

    # 3. Lemma 1: 1-Lipschitz potential phi(s') >= phi(s) - 1 for every transition.
    for (src, inp, out), dst in trans.items():
        assert phi(dst, k) >= phi(src, k) - 1, (k, src, inp, out, dst)

    # 4. Exact formula for A_y = delta(S_k, (g, y_1)...(g, y_k)) and pairwise distinctness.
    a_sets = {}
    for y_int in range(1 << k):
        cur = full_mask
        for step in range(k):
            bit = (y_int >> step) & 1
            cur = apply_mask(cur, INP_G, bit, table)
        expected = 0
        for r in range(k + 1):
            expected |= 1 << idx[("z", r)]
        for j in range(1, k + 1):
            bit = (y_int >> (j - 1)) & 1
            expected |= 1 << idx[("uv", bit, j, 0)]
        assert cur == expected, (k, y_int)
        a_sets[y_int] = cur
    assert len(set(a_sets.values())) == (1 << k)

    # 5. Forced Phase 1 check on all output prefixes of length t < k.
    # For each y of length t < k, verify s_j(y) is in A_y and self-loops on (0,0),(1,0),(c,0).
    for t in range(k):
        for y_int in range(1 << t):
            cur = full_mask
            for step in range(t):
                cur = apply_mask(cur, INP_G, (y_int >> step) & 1, table)
            assert (cur & 1) == 1
            for j in range(1, k + 1):
                if t < j:
                    sj = ("p", j, t)
                else:
                    sj = ("pre", (y_int >> (j - 1)) & 1, j, k - t)
                si = idx[sj]
                assert ((cur >> si) & 1) == 1
                assert phi(sj, k) == 2 * k - t
                for bad_inp in (INP_ZERO, INP_ONE, INP_C):
                    assert table[bad_inp][0][si] == si

    # 6. Preset homing sequence g^k 0^{k+1} reaches {z_0} for all output choices.
    frontier = {full_mask}
    for inp in (INP_G,) * k + (INP_ZERO,) * (k + 1):
        nxt_frontier = set()
        for fm in frontier:
            for out in (0, 1):
                nxt_frontier.add(apply_mask(fm, inp, out, table))
        frontier = nxt_frontier
    assert frontier == {1}, (k, frontier)

    # 7. Explicit optimal height-2k homing test case P_k (k <= 5).
    if k <= 5:
        verify_pk_test_case(k, full_mask, table)

    # 8. Exhaustive exact minimum-height checks:
    #    - full S_k has exact min homing height 2k for k = 1, 2;
    #    - every union A_{y1} | A_{y2} (y1 != y2) has min homing height > k for k = 1, 2, 3.
    memo = {}
    if k <= 2:
        h_full = min_height_memo(full_mask, 2 * k + 1, table, memo)
        assert h_full == 2 * k, (k, h_full)
    if k <= 3:
        for y1 in range(1 << k):
            for y2 in range(y1 + 1, 1 << k):
                h_pair = min_height_memo(a_sets[y1] | a_sets[y2], k, table, memo)
                assert h_pair > k, (k, y1, y2, h_pair)

    # 9. Verify the Step 4.2 lower-bound witness B_0 = {uv_{0,j,0}, uv_{1,j,0}} directly for all j.
    #    For every input sequence (i_1, ..., i_l) of length l <= k on output 0,
    #    max phi(delta(B_0, (i_1,0)...(i_l,0))) >= 1.
    if k <= 4:
        for j in range(1, k + 1):
            b0 = (1 << idx[("uv", 0, j, 0)]) | (1 << idx[("uv", 1, j, 0)])
            cur_states = {b0}
            for step in range(1, k + 1):
                nxt_states = set()
                for st in cur_states:
                    for inp in range(4):
                        nm = apply_mask(st, inp, 0, table)
                        # Verify max phi > 0 at every step <= k
                        mx = 0
                        mm = nm
                        while mm:
                            lsb = mm & -mm
                            pv = phi(states[lsb.bit_length() - 1], k)
                            if pv > mx:
                                mx = pv
                            mm ^= lsb
                        assert mx >= 1, (k, j, step, inp, nm)
                        nxt_states.add(nm)
                cur_states = nxt_states

    print(f"VERIFIED_K={k} n={n} exact_min_h={'2k' if k <= 2 else 'proved_2k'} depth_k_subsets={1 << k}")


def main() -> None:
    ast_self_audit()
    print("AST_SELF_AUDIT=PASS")
    for k in range(1, 7):
        verify_sk_properties(k)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
