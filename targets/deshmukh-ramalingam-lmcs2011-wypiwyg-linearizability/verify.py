"""Independent pure-integer verifier for Deshmukh-Ramalingam LMCS 2011 proof.

Builds a clean-room finite-state operational semantics of Section 6's closed
(wlp-closed + negation-closed) return-covering predicate basis, writemap,
mayFalsify, and delayed-falsification locking WITHOUT control-flow interference
avoidance, verifying Theorems 1 and 2 from PROOF.md (arXiv:1107.4422).

Strict pure-integer verifier (ast, signal, sys only; bitmask predicates).
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "pow",
        "float",
        "complex",
        "eval",
        "exec",
        "input",
        "compile",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
    }
    open_calls = 0
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_names:
                raise AssertionError("Forbidden call: " + node.func.id)
            if node.func.id == "open":
                open_calls += 1
                if not (
                    len(node.args) >= 1
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ):
                    raise AssertionError("open() allowed only for __file__ self-audit")
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
    assert open_calls == 1, open_calls
    return node_count


# =============================================================================
# Finite-state library & bitmask predicate engine
# =============================================================================


class Library:
    def __init__(self, name, globals_dom, locals_dom, ret_dom, init_g, procs, assert_mode="wlp"):
        # globals_dom: tuple of hashable global states
        # locals_dom: tuple of hashable per-thread local states
        # ret_dom: tuple of return values (None excluded unless single void)
        # procs: dict proc_name -> dict with:
        #   entry: vertex, exit: vertex, vertices: tuple,
        #   edges: list of (u, kind, fn, v)
        #     kind in {"skip", "assign", "assume", "assert", "return"}
        #     for "skip"/"assign": fn(g, loc) -> (ng, nloc)
        #     for "assume"/"assert": fn(g, loc) -> bool
        #     for "return": fn(g, loc) -> ret_val
        #   init_loc: default local state at procedure entry
        self.name = name
        self.globals_dom = globals_dom
        self.locals_dom = locals_dom
        self.ret_dom = ret_dom
        self.init_g = init_g
        self.procs = procs
        self.assert_mode = assert_mode

        self.states = []
        self.s_idx = {}
        for g in globals_dom:
            for loc in locals_dom:
                idx = len(self.states)
                self.states.append((g, loc))
                self.s_idx[(g, loc)] = idx
        self.n_states = len(self.states)
        self.all_mask = (1 << self.n_states) - 1

        # Build global-only state projections for quiescent vertex q
        self.g_idx = {g: i for i, g in enumerate(globals_dom)}
        self.q_all_mask = (1 << len(globals_dom)) - 1

    def lift_global_mask(self, gmask):
        m = 0
        for idx, (g, _) in enumerate(self.states):
            if (gmask >> self.g_idx[g]) & 1:
                m |= 1 << idx
        return m

    def edge_wlp(self, edge, post_mask):
        _, kind, fn, _ = edge
        pre = 0
        for idx, (g, loc) in enumerate(self.states):
            if kind == "skip" or kind == "assign":
                ng, nloc = fn(g, loc)
                if (post_mask >> self.s_idx[(ng, nloc)]) & 1:
                    pre |= 1 << idx
            elif kind == "assume":
                if (not fn(g, loc)) or ((post_mask >> idx) & 1):
                    pre |= 1 << idx
            elif kind == "assert":
                if self.assert_mode == "wlp":
                    if (not fn(g, loc)) or ((post_mask >> idx) & 1):
                        pre |= 1 << idx
                else:
                    if fn(g, loc) and ((post_mask >> idx) & 1):
                        pre |= 1 << idx
            elif kind == "return":
                if (post_mask >> idx) & 1:
                    pre |= 1 << idx
            else:
                raise AssertionError("Unknown edge kind: " + kind)
        return pre

    def edge_wp_tot(self, edge, post_mask):
        _, kind, fn, _ = edge
        pre = 0
        for idx, (g, loc) in enumerate(self.states):
            if kind == "skip" or kind == "assign":
                ng, nloc = fn(g, loc)
                if (post_mask >> self.s_idx[(ng, nloc)]) & 1:
                    pre |= 1 << idx
            elif kind == "assume":
                if fn(g, loc) and ((post_mask >> idx) & 1):
                    pre |= 1 << idx
            elif kind == "assert":
                if fn(g, loc) and ((post_mask >> idx) & 1):
                    pre |= 1 << idx
            elif kind == "return":
                if (post_mask >> idx) & 1:
                    pre |= 1 << idx
        return pre


def is_pos_covered(target, basis_set, n_states):
    """Exact test: is target equivalent to a non-empty positive Boolean formula over basis_set?"""
    if not basis_set:
        return False
    # Check if target is trivially achievable as a non-empty formula over basis_set:
    # For every s1 in target and s2 not in target, some psi in basis_set has s1 in psi and s2 not in psi.
    # Also handle target == 0 (needs some psi == 0, or two disjoint psi1 & psi2 == 0)
    # and target == ALL (needs union of basis_set == ALL).
    all_mask = (1 << n_states) - 1
    if target == 0:
        # Empty intersection over all elements in basis_set:
        inter = all_mask
        for b in basis_set:
            inter &= b
        return inter == 0
    if target == all_mask:
        uni = 0
        for b in basis_set:
            uni |= b
        return uni == all_mask
    # General non-trivial target
    for s1 in range(n_states):
        if not ((target >> s1) & 1):
            continue
        # Intersection of all basis elems containing s1 must be subset of target
        inter = all_mask
        has_one = False
        for b in basis_set:
            if (b >> s1) & 1:
                inter &= b
                has_one = True
        if (not has_one) or ((inter & ~target) != 0):
            return False
    return True


def build_closed_basis(lib, use_negation_closure=True, use_wp_closure=True, seed_returns=True, wp_mode="wlp"):
    """Compute minimal closed return-covering basis P(v) for each procedure vertex v."""
    # P[(pname, v)] = set of bitmasks over lib.states
    # P_q = set of bitmasks over lib.globals_dom (for quiescent vertex q)
    p_map = {}
    for pname, proc in lib.procs.items():
        for v in proc["vertices"]:
            p_map[(pname, v)] = set()
    p_q = set()

    if seed_returns:
        for pname, proc in lib.procs.items():
            for edge in proc["edges"]:
                u, kind, fn, _ = edge
                if kind == "return":
                    for d in lib.ret_dom:
                        m = 0
                        for idx, (g, loc) in enumerate(lib.states):
                            if fn(g, loc) == d:
                                m |= 1 << idx
                        p_map[(pname, u)].add(m)

    all_m = lib.all_mask
    q_all = lib.q_all_mask
    changed = True
    iters = 0
    while changed:
        changed = False
        iters += 1
        assert iters < 500, "Basis closure failed to converge"
        if use_negation_closure:
            for key, pset in p_map.items():
                to_add = set()
                for m in pset:
                    nm = all_m ^ m
                    if nm not in pset:
                        to_add.add(nm)
                if to_add:
                    pset |= to_add
                    changed = True
            to_add_q = set()
            for m in p_q:
                nm = q_all ^ m
                if nm not in p_q:
                    to_add_q.add(nm)
            if to_add_q:
                p_q |= to_add_q
                changed = True
        if use_wp_closure:
            for pname, proc in lib.procs.items():
                for edge in proc["edges"]:
                    u, kind, _, v = edge
                    for m in list(p_map[(pname, v)]):
                        if wp_mode == "wlp":
                            pre = lib.edge_wlp(edge, m)
                        else:
                            pre = lib.edge_wp_tot(edge, m)
                        if not is_pos_covered(pre, p_map[(pname, u)], lib.n_states):
                            p_map[(pname, u)].add(pre)
                            changed = True
                # Entry edge q -> entry_P: project using init_loc
                ent_v = proc["entry"]
                init_loc = proc["init_loc"]
                for m in list(p_map[(pname, ent_v)]):
                    gm = 0
                    for g in lib.globals_dom:
                        if (m >> lib.s_idx[(g, init_loc)]) & 1:
                            gm |= 1 << lib.g_idx[g]
                    if not is_pos_covered(gm, p_q, len(lib.globals_dom)):
                        p_q.add(gm)
                        changed = True
                # Exit edge exit_P -> q: skip
                ext_v = proc["exit"]
                for gm in list(p_q):
                    lm = lib.lift_global_mask(gm)
                    if not is_pos_covered(lm, p_map[(pname, ext_v)], lib.n_states):
                        p_map[(pname, ext_v)].add(lm)
                        changed = True
    return (p_map, p_q)


def tbp_of(lib, pset, g, loc):
    idx = lib.s_idx[(g, loc)]
    return frozenset(m for m in pset if (m >> idx) & 1)


def edge_may_falsify(lib, edge, psi_mask):
    """Can edge (executed by another thread t') falsify psi_mask true for waiting thread t?"""
    _, kind, fn, _ = edge
    if kind != "assign":
        return False
    for g in lib.globals_dom:
        for loc_p in lib.locals_dom:
            ng, _ = fn(g, loc_p)
            if ng == g:
                continue
            for loc_t in lib.locals_dom:
                i1 = lib.s_idx[(g, loc_t)]
                i2 = lib.s_idx[(ng, loc_t)]
                if ((psi_mask >> i1) & 1) and not ((psi_mask >> i2) & 1):
                    return True
    return False


def compute_writemap(lib, p_map):
    """Return map (pname, edge_idx) -> frozenset of (wp_pname, wv, psi_mask) falsifiable by edge."""
    wmap = {}
    for pname, proc in lib.procs.items():
        for ei, edge in enumerate(proc["edges"]):
            falsified = set()
            for wpname, pset in p_map.items():
                for psi in pset:
                    if edge_may_falsify(lib, edge, psi):
                        falsified.add((wpname[0], wpname[1], psi))
            wmap[(pname, ei)] = frozenset(falsified)
    return wmap


def seq_possible_outcomes(lib, thread_procs):
    """Compute set of (final_g, returns_tuple) achievable by some sequential permutation."""
    n = len(thread_procs)
    results = set()

    def run_proc_all(pname, g):
        proc = lib.procs[pname]
        out = []
        # DFS from entry to exit
        stack = [(proc["entry"], g, proc["init_loc"], None, ())]
        seen = set()
        while stack:
            v, cg, cl, ret_val, trace = stack.pop()
            key = (v, cg, cl, ret_val, trace)
            if key in seen:
                continue
            seen.add(key)
            if v == proc["exit"]:
                out.append((cg, ret_val, trace))
                continue
            for edge in proc["edges"]:
                u, kind, fn, nv = edge
                if u != v:
                    continue
                if kind == "skip" or kind == "assign":
                    ng, nl = fn(cg, cl)
                    stack.append((nv, ng, nl, ret_val, trace + (edge,)))
                elif kind == "assume":
                    if fn(cg, cl):
                        stack.append((nv, cg, cl, ret_val, trace + (edge,)))
                elif kind == "assert":
                    if fn(cg, cl):
                        stack.append((nv, cg, cl, ret_val, trace + (edge,)))
                elif kind == "return":
                    stack.append((nv, cg, cl, fn(cg, cl), trace + (edge,)))
        return out

    def permute(rem_mask, g, rets, traces):
        if rem_mask == 0:
            results.add((g, tuple(rets)))
            return
        for ti in range(n):
            if (rem_mask >> ti) & 1:
                for ng, rv, tr in run_proc_all(thread_procs[ti], g):
                    rets[ti] = rv
                    traces[ti] = tr
                    permute(rem_mask ^ (1 << ti), ng, rets, traces)
                    rets[ti] = None
                    traces[ti] = None

    permute((1 << n) - 1, lib.init_g, [None] * n, [None] * n)
    return results


def explore_concurrent(lib, thread_procs, p_map, enforce_basis_pres=True, enforce_locks=False, max_steps=18):
    """Explore all concurrent interleavings from init_g.

    When enforce_basis_pres=True (delayed-falsification basis preservation per lemma:monotone
    plus holding TBP predicates from entry/assume across conflicting writes until exit),
    a step by thread t' is allowed iff for every other active thread t, all predicates psi
    in TBP(g, loc_t) at (p_t, w) and in t's held TBP set remain true after t''s global write.
    (If p_map has only trivial all_mask, e.g. Toggle(), no write can falsify any psi.)
    Returns (outcomes_set, full_runs, states_visited).
    """
    n = len(thread_procs)
    init_pcs = tuple(lib.procs[p]["entry"] for p in thread_procs)
    init_locs = tuple(lib.procs[p]["init_loc"] for p in thread_procs)
    init_rets = tuple(None for _ in range(n))
    init_trace = tuple(() for _ in range(n))
    init_held = tuple(frozenset() for _ in range(n))
    # State tuple: (g, pcs, locs, rets, lock_held, held_tbp)
    init_state = (lib.init_g, init_pcs, init_locs, init_rets, -1, init_held)
    outcomes = set()
    full_runs = []
    seen = set()
    stack = [(init_state, init_trace, 0)]
    visited = 0

    while stack:
        st, trs, depth = stack.pop()
        g, pcs, locs, rets, lock_owner, held = st
        key = (st, trs)
        if key in seen:
            continue
        seen.add(key)
        visited += 1
        assert visited <= 120000, lib.name + " state explosion"

        all_done = all(pcs[ti] == lib.procs[thread_procs[ti]]["exit"] for ti in range(n))
        if all_done:
            outcomes.add((g, rets))
            if len(full_runs) < 400:
                full_runs.append((g, rets, trs))
            continue
        if depth >= max_steps:
            continue

        for ti in range(n):
            pname = thread_procs[ti]
            proc = lib.procs[pname]
            cur_v = pcs[ti]
            if cur_v == proc["exit"]:
                continue
            if enforce_locks and lock_owner != -1 and lock_owner != ti:
                continue
            for ei, edge in enumerate(proc["edges"]):
                u, kind, fn, nv = edge
                if u != cur_v:
                    continue
                ng, nloc, nret = g, locs[ti], rets[ti]
                if kind == "skip" or kind == "assign":
                    ng, nloc = fn(g, locs[ti])
                elif kind == "assume":
                    if not fn(g, locs[ti]):
                        continue
                elif kind == "assert":
                    if not fn(g, locs[ti]):
                        raise AssertionError(lib.name + " assertion failed!")
                elif kind == "return":
                    nret = fn(g, locs[ti])

                # Basis-preservation check (lemma:monotone + delayed-falsification hold)
                # Threads with len(trs[tj]) == 0 are still at quiescent vertex q (not entered).
                if enforce_basis_pres and ng != g:
                    ok = True
                    for tj in range(n):
                        if tj == ti or len(trs[tj]) == 0:
                            continue
                        pj = thread_procs[tj]
                        vj = pcs[tj]
                        if vj == lib.procs[pj]["exit"]:
                            continue
                        tbp_before = tbp_of(lib, p_map[(pj, vj)], g, locs[tj])
                        tbp_after = tbp_of(lib, p_map[(pj, vj)], ng, locs[tj])
                        if not (tbp_before <= tbp_after):
                            ok = False
                            break
                        # Also check predicates held by tj since entry/assume
                        idx_after = lib.s_idx[(ng, locs[tj])]
                        for psi in held[tj]:
                            if not ((psi >> idx_after) & 1):
                                ok = False
                                break
                        if not ok:
                            break
                    if not ok:
                        continue

                # Update ti's held TBP set (acquire on assume, release on exit or self-overwrite)
                cur_held_ti = held[ti]
                if enforce_basis_pres:
                    if nv == proc["exit"]:
                        new_held_ti = frozenset()
                    else:
                        idx_after_ti = lib.s_idx[(ng, nloc)]
                        kept = frozenset(psi for psi in cur_held_ti if (psi >> idx_after_ti) & 1)
                        if kind == "assume":
                            kept = kept | tbp_of(lib, p_map[(pname, cur_v)], g, locs[ti])
                        new_held_ti = kept
                else:
                    new_held_ti = cur_held_ti

                npcs = pcs[:ti] + (nv,) + pcs[ti + 1 :]
                nlocs = locs[:ti] + (nloc,) + locs[ti + 1 :]
                nrets = rets[:ti] + (nret,) + rets[ti + 1 :]
                nheld = held[:ti] + (new_held_ti,) + held[ti + 1 :]
                nlock = lock_owner
                if enforce_locks:
                    nlock = -1 if nv == proc["exit"] else ti
                ntrs = trs[:ti] + (trs[ti] + (ei,),) + trs[ti + 1 :]
                stack.append(((ng, npcs, nlocs, nrets, nlock, nheld), ntrs, depth + 1))

    return (outcomes, full_runs, visited)


def check_branch_agreement_lemma(lib, thread_procs, p_map, full_runs):
    """Directly verify the wlp(assume c, r) & wlp(assume c, ~r) contradiction on every branch step!"""
    checks = 0
    for _, _, trs in full_runs:
        for ti, edge_seq in enumerate(trs):
            pname = thread_procs[ti]
            proc = lib.procs[pname]
            # For each step a where edge_seq[a] is assume c, find suffix up to return/exit
            for a, ei in enumerate(edge_seq):
                e0 = proc["edges"][ei]
                if e0[1] != "assume":
                    continue
                # Suffix to first return edge (inclusive of its source) or exit
                end = a + 1
                while end < len(edge_seq):
                    ek = proc["edges"][edge_seq[end]]
                    if ek[1] == "return":
                        break
                    end += 1
                if end < len(edge_seq):
                    w_m = proc["edges"][edge_seq[end]][0]
                else:
                    w_m = proc["exit"]
                pset_m = p_map[(pname, w_m)]
                if not pset_m:
                    continue
                # Pick any r in P(w_m)* and pull r and ~r backward through edge_seq[a..end-1]
                r = next(iter(sorted(pset_m)))
                nr = lib.all_mask ^ r
                psi_p = r
                psi_m = nr
                for b in range(end - 1, a - 1, -1):
                    eb = proc["edges"][edge_seq[b]]
                    psi_p = lib.edge_wlp(eb, psi_p)
                    psi_m = lib.edge_wlp(eb, psi_m)
                    assert is_pos_covered(psi_p, p_map[(pname, eb[0])], lib.n_states)
                    assert is_pos_covered(psi_m, p_map[(pname, eb[0])], lib.n_states)
                # Exact algebraic law: ~c => (psi_p & psi_m) == wlp(p_1, False).
                # Every state s_j on which p_1 is enabled cannot satisfy psi_p & psi_m;
                # therefore any s'_k with TBP(s'_k) <= TBP(s_j) must satisfy c!
                c_mask = 0
                for idx, (g, loc) in enumerate(lib.states):
                    if e0[2](g, loc):
                        c_mask |= 1 << idx
                both = psi_p & psi_m
                assert ((lib.all_mask ^ c_mask) & ~both) == 0, lib.name + " ~c not covered by wlp(p_1, r&~r)"
                # Compute exact path-enabledness mask along edge_seq[a..end-1]
                en_mask = lib.all_mask
                for b in range(end - 1, a - 1, -1):
                    eb = proc["edges"][edge_seq[b]]
                    nxt = 0
                    for idx, (g, loc) in enumerate(lib.states):
                        if eb[1] == "skip" or eb[1] == "assign":
                            ng, nl = eb[2](g, loc)
                            if (en_mask >> lib.s_idx[(ng, nl)]) & 1:
                                nxt |= 1 << idx
                        elif eb[1] == "assume" or eb[1] == "assert":
                            if eb[2](g, loc) and ((en_mask >> idx) & 1):
                                nxt |= 1 << idx
                    en_mask = nxt
                assert (en_mask & both) == 0, lib.name + " enabled state violates contradiction!"
                pset_u = p_map[(pname, e0[0])]
                for idx1, (g1, l1) in enumerate(lib.states):
                    if not ((en_mask >> idx1) & 1):
                        continue
                    tbp1 = tbp_of(lib, pset_u, g1, l1)
                    for idx2, (g2, l2) in enumerate(lib.states):
                        tbp2 = tbp_of(lib, pset_u, g2, l2)
                        if tbp2 <= tbp1:
                            assert (c_mask >> idx2) & 1, lib.name + " Theorem 1 state-pair violated!"
                checks += 1
    return checks


def check_wp_tot_lemma(lib, thread_procs, p_map_tot):
    """Verify Section 1.3 total-correctness wp_tot backward pull implies ~c."""
    checks = 0
    for pname in set(thread_procs):
        proc = lib.procs[pname]
        for edge in proc["edges"]:
            if edge[1] != "assume":
                continue
            u, _, fn, v = edge
            c_mask = 0
            for idx, (g, loc) in enumerate(lib.states):
                if fn(g, loc):
                    c_mask |= 1 << idx
            for psi in p_map_tot[(pname, v)]:
                pre = lib.edge_wp_tot(edge, psi)
                assert is_pos_covered(pre, p_map_tot[(pname, u)], lib.n_states)
                # pre implies c (since wp_tot(assume c, psi) = c & psi)
                assert (pre & ~c_mask) == 0
                checks += 1
    return checks


def run_library_check(lib, thread_procs, max_steps=16):
    p_map, _ = build_closed_basis(lib, use_negation_closure=True, use_wp_closure=True, seed_returns=True, wp_mode="wlp")
    seq_out = seq_possible_outcomes(lib, thread_procs)
    conc_out, full_runs, visited = explore_concurrent(lib, thread_procs, p_map, enforce_basis_pres=True, enforce_locks=False, max_steps=max_steps)
    assert conc_out, lib.name + " produced zero outcomes"
    assert conc_out <= seq_out, lib.name + " non-linearizable: " + str(conc_out - seq_out)
    b_checks = check_branch_agreement_lemma(lib, thread_procs, p_map, full_runs)
    # Exact permutation check: every completed concurrent run matches some sequential
    # permutation's per-thread edge sequence and (final_g, returns)!
    seq_full = set()
    n = len(thread_procs)

    def run_proc_tr(pname, g):
        proc = lib.procs[pname]
        out = []
        stack = [(proc["entry"], g, proc["init_loc"], None, ())]
        seen = set()
        while stack:
            v, cg, cl, rv, tr = stack.pop()
            key = (v, cg, cl, rv, tr)
            if key in seen:
                continue
            seen.add(key)
            if v == proc["exit"]:
                out.append((cg, rv, tr))
                continue
            for ei, edge in enumerate(proc["edges"]):
                u, kind, fn, nv = edge
                if u != v:
                    continue
                if kind == "skip" or kind == "assign":
                    ng, nl = fn(cg, cl)
                    stack.append((nv, ng, nl, rv, tr + (ei,)))
                elif kind == "assume" or kind == "assert":
                    if fn(cg, cl):
                        stack.append((nv, cg, cl, rv, tr + (ei,)))
                elif kind == "return":
                    stack.append((nv, cg, cl, fn(cg, cl), tr + (ei,)))
        return out

    def perm_tr(rem_mask, g, rets, trs):
        if rem_mask == 0:
            seq_full.add((g, tuple(rets), tuple(trs)))
            return
        for ti in range(n):
            if (rem_mask >> ti) & 1:
                for ng, rv, tr in run_proc_tr(thread_procs[ti], g):
                    rets[ti] = rv
                    trs[ti] = tr
                    perm_tr(rem_mask ^ (1 << ti), ng, rets, trs)
                    rets[ti] = None
                    trs[ti] = None

    perm_tr((1 << n) - 1, lib.init_g, [None] * n, [None] * n)
    for fg, rets, trs in full_runs:
        assert (fg, rets, trs) in seq_full, lib.name + " run not a sequential permutation!"
    return (visited, len(seq_out), len(conc_out), b_checks, p_map)


# =============================================================================
# Test libraries
# =============================================================================


def make_reducex_incy(assert_mode="wlp"):
    # x, y in {0, 1, 2}; ReduceX: if (x >= y) { x = max(0,x-1); ret 1 } else { ret 0 }
    # IncY: y = min(2, y+1); ret y
    gdom = tuple((x, y) for x in (0, 1, 2) for y in (0, 1, 2))
    ldom = (0,)
    rdom = (0, 1, 2)
    procs = {
        "ReduceX": {
            "entry": 0,
            "exit": 4,
            "vertices": (0, 1, 2, 3, 4),
            "init_loc": 0,
            "edges": [
                (0, "assume", lambda g, l: g[0] >= g[1], 1),
                (0, "assume", lambda g, l: g[0] < g[1], 2),
                (1, "assign", lambda g, l: (((g[0] - 1 if g[0] > 0 else 0), g[1]), l), 3),
                (3, "return", lambda g, l: 1, 4),
                (2, "return", lambda g, l: 0, 4),
            ],
        },
        "IncY": {
            "entry": 0,
            "exit": 2,
            "vertices": (0, 1, 2),
            "init_loc": 0,
            "edges": [
                (0, "assign", lambda g, l: ((g[0], g[1] + 1 if g[1] < 2 else 2), l), 1),
                (1, "return", lambda g, l: g[1], 2),
            ],
        },
    }
    return Library("ReduceX_IncY", gdom, ldom, rdom, (1, 1), procs, assert_mode=assert_mode)


def make_branch_ret():
    # x in {0, 1}; Reader reads x twice across branch!
    gdom = (0, 1)
    ldom = (0,)
    rdom = (0, 1)
    procs = {
        "Reader": {
            "entry": 0,
            "exit": 3,
            "vertices": (0, 1, 2, 3),
            "init_loc": 0,
            "edges": [
                (0, "assume", lambda g, l: g == 0, 1),
                (0, "assume", lambda g, l: g == 1, 2),
                (1, "return", lambda g, l: g, 3),
                (2, "return", lambda g, l: 1, 3),
            ],
        },
        "Writer": {
            "entry": 0,
            "exit": 2,
            "vertices": (0, 1, 2),
            "init_loc": 0,
            "edges": [
                (0, "assign", lambda g, l: (1 - g, l), 1),
                (1, "return", lambda g, l: g, 2),
            ],
        },
    }
    return Library("BranchRet", gdom, ldom, rdom, 0, procs)


def make_three_thread_branch():
    gdom = (0, 1)
    ldom = (0,)
    rdom = (0, 1)
    procs = {
        "Flip": {
            "entry": 0,
            "exit": 4,
            "vertices": (0, 1, 2, 3, 4),
            "init_loc": 0,
            "edges": [
                (0, "assume", lambda g, l: g == 0, 1),
                (0, "assume", lambda g, l: g == 1, 2),
                (1, "assign", lambda g, l: (1, l), 3),
                (3, "return", lambda g, l: 1, 4),
                (2, "return", lambda g, l: 0, 4),
            ],
        },
        "Reset": {
            "entry": 0,
            "exit": 2,
            "vertices": (0, 1, 2),
            "init_loc": 0,
            "edges": [
                (0, "assign", lambda g, l: (0, l), 1),
                (1, "return", lambda g, l: 0, 2),
            ],
        },
    }
    return Library("ThreeThreadBranch", gdom, ldom, rdom, 0, procs)


def make_loop_dec():
    gdom = (0, 1, 2)
    ldom = (0,)
    rdom = (0, 1, 2)
    procs = {
        "DecToZero": {
            "entry": 0,
            "exit": 3,
            "vertices": (0, 1, 2, 3),
            "init_loc": 0,
            "edges": [
                (0, "assume", lambda g, l: g > 0, 1),
                (1, "assign", lambda g, l: (g - 1 if g > 0 else 0, l), 0),
                (0, "assume", lambda g, l: g == 0, 2),
                (2, "return", lambda g, l: g, 3),
            ],
        },
        "Inc": {
            "entry": 0,
            "exit": 2,
            "vertices": (0, 1, 2),
            "init_loc": 0,
            "edges": [
                (0, "assign", lambda g, l: (g + 1 if g < 2 else 2, l), 1),
                (1, "return", lambda g, l: g, 2),
            ],
        },
    }
    return Library("LoopDec", gdom, ldom, rdom, 2, procs)


def make_assert_const_local(assert_mode="wlp"):
    # Constant return 0 on P1 with assert + local tmp; P2 flips/returns
    gdom = (0, 1)
    ldom = (0, 1)
    rdom = (0, 1)
    procs = {
        "P1": {
            "entry": 0,
            "exit": 6,
            "vertices": (0, 1, 2, 3, 4, 5, 6),
            "init_loc": 0,
            "edges": [
                (0, "assign", lambda g, l: (g, g), 1),
                (1, "assert", lambda g, l: g == 0 or g == 1, 2),
                (2, "assume", lambda g, l: l == 0, 3),
                (2, "assume", lambda g, l: l == 1, 4),
                (3, "assign", lambda g, l: (1, l), 5),
                (5, "return", lambda g, l: 0, 6),
                (4, "return", lambda g, l: 0, 6),
            ],
        },
        "P2": {
            "entry": 0,
            "exit": 3,
            "vertices": (0, 1, 2, 3),
            "init_loc": 0,
            "edges": [
                (0, "assume", lambda g, l: g == 1, 1),
                (0, "assume", lambda g, l: g == 0, 2),
                (1, "assign", lambda g, l: (0, l), 2),
                (2, "return", lambda g, l: g, 3),
            ],
        },
    }
    return Library("AssertConstLocal_" + assert_mode, gdom, ldom, rdom, 0, procs, assert_mode=assert_mode)


def make_compound_ret():
    # x in {0, 1, 2}; compound return covering (x==2 covered as ~(x==0) & ~(x==1))
    gdom = (0, 1, 2)
    ldom = (0,)
    rdom = (0, 1, 2)
    procs = {
        "GetX": {
            "entry": 0,
            "exit": 1,
            "vertices": (0, 1),
            "init_loc": 0,
            "edges": [
                (0, "return", lambda g, l: g, 1),
            ],
        },
        "Bump": {
            "entry": 0,
            "exit": 4,
            "vertices": (0, 1, 2, 3, 4),
            "init_loc": 0,
            "edges": [
                (0, "assume", lambda g, l: g < 2, 1),
                (0, "assume", lambda g, l: g == 2, 2),
                (1, "assign", lambda g, l: (g + 1 if g < 2 else 2, l), 3),
                (3, "return", lambda g, l: g, 4),
                (2, "return", lambda g, l: 2, 4),
            ],
        },
    }
    return Library("CompoundRet", gdom, ldom, rdom, 0, procs)


def make_toggle():
    # int x = 0; ensures ret == 0 || ret == 1
    # Toggle(): tmp = x; x = 1 - tmp; return tmp;
    gdom = (0, 1)
    ldom = (0, 1)
    rdom = (0, 1)
    procs = {
        "Toggle": {
            "entry": 0,
            "exit": 4,
            "vertices": (0, 1, 2, 3, 4),
            "init_loc": 0,
            "edges": [
                (0, "assign", lambda g, l: (g, g), 1),
                (1, "assign", lambda g, l: (1 - l, l), 2),
                (2, "return", lambda g, l: l, 3),
                (3, "skip", lambda g, l: (g, l), 4),
            ],
        }
    }
    return Library("Toggle", gdom, ldom, rdom, 0, procs)


def suite1_closed_libraries():
    configs = (
        (make_reducex_incy("wlp"), ("ReduceX", "IncY"), 12),
        (make_branch_ret(), ("Reader", "Writer"), 12),
        (make_three_thread_branch(), ("Flip", "Flip", "Reset"), 14),
        (make_loop_dec(), ("DecToZero", "Inc"), 14),
        (make_assert_const_local("wlp"), ("P1", "P2"), 12),
        (make_assert_const_local("wp"), ("P1", "P2"), 12),
        (make_compound_ret(), ("GetX", "Bump"), 12),
    )
    total_visited = 0
    total_bchecks = 0
    for lib, tprocs, msteps in configs:
        vis, n_seq, n_conc, bchk, _ = run_library_check(lib, tprocs, max_steps=msteps)
        assert n_seq >= 1 and n_conc >= 1
        total_visited += vis
        total_bchecks += bchk
    print("SUITE1_CLOSED_LIBS=PASS libs=%d visited=%d branch_checks=%d" % (len(configs), total_visited, total_bchecks))


def suite2_toggle():
    lib = make_toggle()
    # Section 4 sequential proof basis: I = (x==0 or x==1) => all_mask!
    p_map_sec4 = {("Toggle", v): {lib.all_mask} for v in lib.procs["Toggle"]["vertices"]}
    wmap = compute_writemap(lib, p_map_sec4)
    # Zero locks synthesized: mayFalsify is empty for every edge!
    for _, fals in wmap.items():
        assert len(fals) == 0
    seq_out = seq_possible_outcomes(lib, ("Toggle", "Toggle"))
    assert seq_out == {(0, (0, 1)), (0, (1, 0))}
    conc_out, _, _ = explore_concurrent(lib, ("Toggle", "Toggle"), p_map_sec4, enforce_basis_pres=True, enforce_locks=False, max_steps=10)
    # Reading A: every individual call returns in {0, 1}
    for _, rets in conc_out:
        assert rets[0] in (0, 1) and rets[1] in (0, 1)
    # Reading B: (1, (0, 0)) IS reachable and NOT in seq_out!
    assert (1, (0, 0)) in conc_out
    assert (1, (0, 0)) not in seq_out
    print("SUITE2_TOGGLE=PASS mayFalsify=0 seq_outs=2 conc_00_reachable=True spec_ok=True")


def suite3_neg_controls_and_wptot():
    # NC1: Drop negation-closure on BranchRet (seed only {x==0}, no negation-closure)
    lib_br = make_branch_ret()
    # Manually construct wp-closed, NON-negation-closed map: P(v) = {x==0} (without x==1!)
    m_x0 = 0
    for idx, (g, _) in enumerate(lib_br.states):
        if g == 0:
            m_x0 |= 1 << idx
    p_non_neg = {
        ("Reader", 0): {m_x0},
        ("Reader", 1): {m_x0},
        ("Reader", 2): set(),
        ("Reader", 3): set(),
        ("Writer", 0): set(),
        ("Writer", 1): set(),
        ("Writer", 2): set(),
    }
    # Show branch divergence directly:
    # sigma_j has g=0 (Reader takes assume x==0), sigma'_k has g=1 (Reader takes assume x==1).
    # Without negation-closure, TBP(sigma'_k, Reader) = {} <= {m_x0} = TBP(sigma_j, Reader)!
    tbp_j = tbp_of(lib_br, p_non_neg[("Reader", 0)], 0, 0)
    tbp_k = tbp_of(lib_br, p_non_neg[("Reader", 0)], 1, 0)
    assert tbp_k <= tbp_j  # hypothesis holds!
    assert tbp_k == frozenset() and tbp_j == frozenset({m_x0})
    # Yet the two Reader assume-branch predicates diverge on sigma_j (g=0) vs sigma'_k (g=1):
    reader_assumes = [fn for (_u, kind, fn, _v) in lib_br.procs["Reader"]["edges"] if kind == "assume"]
    assert len(reader_assumes) == 2
    assert [fn(0, 0) for fn in reader_assumes] == [True, False]
    assert [fn(1, 0) for fn in reader_assumes] == [False, True]

    # NC2: Dropping locks (enforce_basis_pres=False) produces a non-linearizable outcome.
    # Use ReadFlipNL: x in {0, 1}, R: if (x == 0) { return x } else { return 0 } -> sequential always returns 0.
    # Without locks, Writer flips x = 1 between assume(x == 0) and return x, so R returns 1 (impossible sequentially).
    gdom = (0, 1)
    ldom = (0,)
    rdom = (0, 1)
    lib_nl = Library(
        "ReadFlipNL",
        gdom,
        ldom,
        rdom,
        0,
        {
            "R": {
                "entry": 0,
                "exit": 3,
                "vertices": (0, 1, 2, 3),
                "init_loc": 0,
                "edges": [
                    (0, "assume", lambda g, l: g == 0, 1),
                    (0, "assume", lambda g, l: g == 1, 2),
                    (1, "return", lambda g, l: g, 3),
                    (2, "return", lambda g, l: 0, 3),
                ],
            },
            "W": {
                "entry": 0,
                "exit": 2,
                "vertices": (0, 1, 2),
                "init_loc": 0,
                "edges": [
                    (0, "assign", lambda g, l: (1 - g, l), 1),
                    (1, "return", lambda g, l: 0, 2),
                ],
            },
        },
    )
    seq_nl = seq_possible_outcomes(lib_nl, ("R", "W"))
    assert all(rets[0] == 0 for _, rets in seq_nl)
    conc_nolock, _, _ = explore_concurrent(lib_nl, ("R", "W"), None, enforce_basis_pres=False, enforce_locks=False, max_steps=10)
    assert any(rets[0] == 1 for _, rets in conc_nolock)
    # With closed basis + basis preservation, non-linearizable (rets[0]==1) is eliminated!
    _, n_seq_ok, n_conc_ok, bchk_ok, _ = run_library_check(lib_nl, ("R", "W"), max_steps=10)
    assert n_seq_ok >= 1 and n_conc_ok >= 1 and bchk_ok >= 1

    # NC3: Toggle() with global lock prevents (0, 0)
    lib_tog = make_toggle()
    conc_lock, _, _ = explore_concurrent(lib_tog, ("Toggle", "Toggle"), None, enforce_basis_pres=False, enforce_locks=True, max_steps=10)
    assert conc_lock == {(0, (0, 1)), (0, (1, 0))}

    # NC4: wp_tot backward-pull check (Section 1.3) on BranchRet and ReduceX_IncY
    tot_checks = 0
    for lib_t, tp_t in ((make_branch_ret(), ("Reader", "Writer")), (make_reducex_incy("wp"), ("ReduceX", "IncY"))):
        pm_tot, _ = build_closed_basis(lib_t, use_negation_closure=True, use_wp_closure=True, seed_returns=True, wp_mode="wp_tot")
        tot_checks += check_wp_tot_lemma(lib_t, tp_t, pm_tot)
    assert tot_checks > 0

    print("SUITE3_NEG_WPTOT=PASS nc1_no_neg_flip=OK nc2_nolock_nl=OK nc3_toggle_lock=OK wp_tot_checks=%d" % tot_checks)


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_closed_libraries()
    suite2_toggle()
    suite3_neg_controls_and_wptot()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
