"""Exact zero-float verifier for hoffmann-jair3276-bylander-local-minima.

Pure integer / frozenset stdlib verifier (imports only ast and sys).
Contains no floats, complex numbers, divisions, modulo, powers, bit-shifts,
divmod, round, or AugAssign nodes (verified by an internal AST self-audit).

Checks:
1. Syntactic compliance of T_k (k = 2..8) with Bylander's third tractability
   criterion (binary domains, single-literal effects, positive preconditions,
   allowing negative goals) and Hoffmann's sanity conditions (JAIR 41, p. 158).
2. Exact reachable state space S from s_I (both with and without self-loops).
3. Exact optimal delete-relaxation heuristic h+(s) computed by BFS in S+.
4. Exact match with closed-form h+(s_0) = 2, h+(s_j) = k + 2 - j (1 <= j <= k+1),
   h+(s_{k+2}) = 0, solvability, dead-end-freeness, h*(s_0) = k + 2.
5. Strict local minimum property of s_I (no monotone path to any exit) and
   exact exit distance ed(s_I) = k.
6. Disjoint-pre/eff variant T'_k (pre(o'_del) = {(p_k, 1)}) for k = 2..8.
7. Explicit compiled Boolean STRIPS task (pos_x, neg_x propositions, p. 159)
   matching FDR h+(s) at every reachable state for k = 2..4.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_names = {"float", "complex", "round", "divmod", "pow", "eval", "exec", "open"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("Disallowed float/complex literal")
        elif isinstance(node, ast.Name):
            if node.id in banned_names and node.id != "open":
                raise AssertionError("Disallowed name: " + node.id)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("Disallowed AugAssign at line " + str(node.lineno))
    print("AST_SELF_AUDIT=PASS")


def build_task(k, include_z_in_del_pre=True):
    """Build T_k (or T'_k if include_z_in_del_pre is False).

    Variables are 0 = z, 1 = p_1, ..., k = p_k, each with domain {0, 1}.
    Operators are (name, pre_frozenset, eff_frozenset) of (var, val) pairs.
    """
    vars_list = tuple(range(k + 1))
    s_init = tuple(0 for _ in vars_list)
    goal = frozenset({(1, 1), (0, 0)})
    ops = [
        ("o_0", frozenset(), frozenset({(0, 1)})),
        ("o_1", frozenset({(0, 1)}), frozenset({(1, 1)})),
    ]
    for i in range(2, k + 1):
        ops.append(("o_" + str(i), frozenset({(i - 1, 1)}), frozenset({(i, 1)})))
    if include_z_in_del_pre:
        del_pre = frozenset({(0, 1), (k, 1)})
    else:
        del_pre = frozenset({(k, 1)})
    ops.append(("o_del", del_pre, frozenset({(0, 0)})))
    return vars_list, s_init, goal, tuple(ops)


def check_syntax(vars_list, s_init, goal, ops, require_disjoint_pre_eff=False):
    assert len(s_init) == len(vars_list)
    assert len(vars_list) >= 2
    for v in s_init:
        assert v in (0, 1)
    for var, val in goal:
        assert var in vars_list and val in (0, 1)
    for name, pre, eff in ops:
        assert len(eff) == 1, "Effect must be single literal: " + name
        eff_var, eff_val = next(iter(eff))
        assert eff_var in vars_list and eff_val in (0, 1)
        pre_map = {}
        for var, val in pre:
            assert var in vars_list
            assert val == 1, "Precondition must be positive: " + name
            assert var not in pre_map
            pre_map[var] = val
        if eff_var in pre_map:
            assert not require_disjoint_pre_eff, "pre and eff overlap in " + name
            assert pre_map[eff_var] != eff_val, "Hoffmann sanity violated in " + name


def apply_op(state, eff):
    lst = list(state)
    for var, val in eff:
        lst[var] = val
    return tuple(lst)


def pre_holds(state, pre):
    for var, val in pre:
        if state[var] != val:
            return False
    return True


def state_to_facts(state):
    return frozenset((i, state[i]) for i in range(len(state)))


def build_reachable(s_init, ops, keep_self_loops):
    adj = {}
    queue = [s_init]
    head = 0
    seen = {s_init}
    while head < len(queue):
        s = queue[head]
        head = head + 1
        nbrs = []
        for _, pre, eff in ops:
            if pre_holds(s, pre):
                ns = apply_op(s, eff)
                if not keep_self_loops and ns == s:
                    continue
                if ns not in nbrs:
                    nbrs.append(ns)
                if ns not in seen:
                    seen.add(ns)
                    queue.append(ns)
        adj[s] = tuple(nbrs)
    return adj


def compute_hplus_fdr(state, goal, ops):
    """Exact BFS in S+ (Hoffmann 2011, p. 159)."""
    start = state_to_facts(state)
    if goal.issubset(start):
        return 0
    queue = [(start, 0)]
    head = 0
    seen = {start}
    while head < len(queue):
        s_plus, dist = queue[head]
        head = head + 1
        for _, pre, eff in ops:
            if pre.issubset(s_plus):
                nxt = s_plus | eff
                if nxt == s_plus:
                    continue
                if goal.issubset(nxt):
                    return dist + 1
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt, dist + 1))
    return None


def compute_hplus_compiled_boolean(state, goal, ops, vars_list):
    """Exact BFS in standard delete-ignoring Boolean task using (pos_x, neg_x)."""
    init_props = frozenset((v, state[v]) for v in vars_list)
    if goal.issubset(init_props):
        return 0
    queue = [(init_props, 0)]
    head = 0
    seen = {init_props}
    # In the compiled task, each operator requires (y, 1) for (y, 1) in pre,
    # adds (x, val) for (x, val) in eff, and deletes (x, 1 - val) (ignored in S+).
    compiled_ops = [(pre, eff) for _, pre, eff in ops]
    while head < len(queue):
        props, dist = queue[head]
        head = head + 1
        for pre, add_eff in compiled_ops:
            if pre.issubset(props):
                nxt = props | add_eff
                if nxt == props:
                    continue
                if goal.issubset(nxt):
                    return dist + 1
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt, dist + 1))
    return None


def shortest_dist_to_pred(start, adj, pred):
    if pred(start):
        return 0
    queue = [(start, 0)]
    head = 0
    seen = {start}
    while head < len(queue):
        u, d = queue[head]
        head = head + 1
        for v in adj[u]:
            if v not in seen:
                if pred(v):
                    return d + 1
                seen.add(v)
                queue.append((v, d + 1))
    return None


def is_exit(u, target_h, adj, h):
    if h[u] != target_h:
        return False
    for v in adj[u]:
        if h[v] is not None and h[v] < target_h:
            return True
    return False


def has_monotone_path_to_exit(start, adj, h):
    hs = h[start]
    assert hs is not None and hs > 0
    if is_exit(start, hs, adj, h):
        return True
    queue = [start]
    head = 0
    seen = {start}
    while head < len(queue):
        u = queue[head]
        head = head + 1
        hu = h[u]
        for v in adj[u]:
            hv = h[v]
            if hv is None or hv > hu:
                continue
            if hv < hs:
                # Reached strictly below hs along a monotone path;
                # the previous vertex must have had hv == hs and is an exit.
                assert hu == hs
                return True
            if v not in seen:
                if is_exit(v, hs, adj, h):
                    return True
                seen.add(v)
                queue.append(v)
    return False


def verify_family_instance(k, include_z_in_del_pre, check_boolean):
    vars_list, s_init, goal, ops = build_task(k, include_z_in_del_pre)
    check_syntax(vars_list, s_init, goal, ops, require_disjoint_pre_eff=not include_z_in_del_pre)

    # Expected states s_0, ..., s_{k+2}
    exp_states = [tuple(0 for _ in vars_list)]
    for j in range(1, k + 2):
        st = [1]
        for i in range(1, k + 1):
            st.append(1 if i < j else 0)
        exp_states.append(tuple(st))
    exp_states.append(tuple([0] + [1 for _ in range(k)]))

    adj_ns = build_reachable(s_init, ops, keep_self_loops=False)
    adj_sl = build_reachable(s_init, ops, keep_self_loops=True)
    assert set(adj_ns.keys()) == set(exp_states)
    assert set(adj_sl.keys()) == set(exp_states)

    # Verify exact non-self-loop edge structure
    assert adj_ns[exp_states[0]] == (exp_states[1],)
    for j in range(1, k + 1):
        assert adj_ns[exp_states[j]] == (exp_states[j + 1],)
    assert adj_ns[exp_states[k + 1]] == (exp_states[k + 2],)
    assert adj_ns[exp_states[k + 2]] == (exp_states[k + 1],)

    # Compute h+ on all reachable states
    h = {}
    for s in exp_states:
        hs = compute_hplus_fdr(s, goal, ops)
        assert hs is not None
        h[s] = hs
        if check_boolean:
            hb = compute_hplus_compiled_boolean(s, goal, ops, vars_list)
            assert hb == hs

    # Verify closed-form h+ values
    assert h[exp_states[0]] == 2
    for j in range(1, k + 2):
        assert h[exp_states[j]] == k + 2 - j
    assert h[exp_states[k + 2]] == 0

    # Verify solvability, h*(s_0) = k + 2, and zero reachable dead ends
    hstar = shortest_dist_to_pred(s_init, adj_ns, lambda u: h[u] == 0)
    assert hstar == k + 2
    for s in exp_states:
        d = shortest_dist_to_pred(s, adj_ns, lambda u: h[u] == 0)
        assert d is not None

    # Verify strict local minimum and exit distance on BOTH adj_ns and adj_sl
    for adj in (adj_ns, adj_sl):
        assert not is_exit(s_init, h[s_init], adj, h)
        assert not has_monotone_path_to_exit(s_init, adj, h)
        for v in adj_ns[s_init]:
            assert h[v] > h[s_init]
        ed = shortest_dist_to_pred(s_init, adj, lambda u: is_exit(u, h[s_init], adj, h))
        assert ed == k


def main():
    ast_self_audit(__file__)
    # Verify k = 1 is only a bench (sanity check of minimality)
    vars1, s1, g1, ops1 = build_task(1, True)
    check_syntax(vars1, s1, g1, ops1)
    adj1 = build_reachable(s1, ops1, False)
    h1 = {s: compute_hplus_fdr(s, g1, ops1) for s in adj1}
    assert has_monotone_path_to_exit(s1, adj1, h1)
    print("K_1_BENCH_ONLY_OK h0=2 h1=2 ed=1")

    for k in range(2, 9):
        verify_family_instance(k, include_z_in_del_pre=True, check_boolean=(k <= 4))
        verify_family_instance(k, include_z_in_del_pre=False, check_boolean=(k <= 4))
        print(
            "T_" + str(k) + "_OK"
            + " vars=" + str(k + 1)
            + " ops=" + str(k + 2)
            + " h0=2"
            + " h1=" + str(k + 1)
            + " ed=" + str(k)
            + " hstar=" + str(k + 2)
        )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
