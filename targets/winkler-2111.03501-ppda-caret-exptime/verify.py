#!/usr/bin/env python3
"""Exact zero-float verifier for Singly-Exponential Probabilistic CaRet Model Checking on pVPA.

Implements the stratified caller-depth qualitative (EXPTIME) and quantitative (EXPSPACE)
model-checking algorithm for probabilistic visibly pushdown automata (pVPA) against full
CaRet specifications (global X^g/U^g, abstract X^a/U^a, caller X^-/U^-), adhering literally
to the pVPA and CaRet definitions of Winkler, Gehnen, and Katoen (arXiv:2111.03501v6,
LMCS 19(4:24), 2023).

Verifies:
  - Strict AST zero-float / zero-true-division hygiene;
  - Direct literal CaRet semantics cross-check on ultimately periodic words;
  - Exact qualitative (P=1 and P>0) and quantitative (exact rational & irrational algebraic
    probabilities via Z3 QF_NRA, with uniqueness of the ETR solution checked explicitly and
    all graph/constraint constructions canonically ordered independent of PYTHONHASHSEED)
    across 24 test cases covering caller depths 0..2, unmatched/matched calls, golden-ratio
    irrational return probabilities, bottom returns, infinite abstract paths, Ug/Ua
    fulfillment strictly inside unbounded matched calls, and BSCC caller-latch splitting.
"""

import ast
from collections import deque
import math
import pathlib
import sys
import z3


def verify_ast_strict_zero_float(script_path: pathlib.Path) -> None:
    tree = ast.parse(script_path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Forbidden float literal: {node.value}")
        if isinstance(node, ast.Name) and node.id in {"float", "Decimal", "Fraction"}:
            raise AssertionError(f"Forbidden numeric type name: {node.id}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("Forbidden true-division operator '/'")


# Pure-integer exact rational pairs (num, den) with den > 0, gcd(|num|, den) == 1
def q_make(num: int, den: int = 1) -> tuple[int, int]:
    assert isinstance(num, int) and isinstance(den, int) and den != 0
    if den < 0:
        num, den = -num, -den
    g = math.gcd(abs(num), den)
    return (num // g, den // g)


def q_add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return q_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_mul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return q_make(a[0] * b[0], a[1] * b[1])


def q_sum(vals) -> tuple[int, int]:
    acc = (0, 1)
    for v in vals:
        acc = q_add(acc, v)
    return acc


def q_pos(a: tuple[int, int]) -> bool:
    return a[0] > 0


def zq(a: tuple[int, int]):
    return z3.Q(a[0], a[1])


def canon_key(obj):
    """Hash-seed-independent total-order sort key for nested tuples, sets, frozensets, and atoms."""
    if obj is None:
        return (0,)
    if isinstance(obj, bool):
        return (1, int(obj))
    if isinstance(obj, int):
        return (2, obj)
    if isinstance(obj, str):
        return (3, obj)
    if isinstance(obj, tuple):
        return (4, tuple(canon_key(x) for x in obj))
    if isinstance(obj, (set, frozenset)):
        return (5, tuple(sorted(canon_key(x) for x in obj)))
    if isinstance(obj, list):
        return (6, tuple(canon_key(x) for x in obj))
    raise TypeError(f"Unsupported type for canon_key: {type(obj)}")


def make_qfnra_solver():
    s = z3.SolverFor("QF_NRA")
    s.set("random_seed", 0)
    return s


# --- CaRet Syntax ---
def Fg(a):
    return ("UG", ("T",), a)


def Gg(a):
    return ("NOT", Fg(("NOT", a)))


def Imp(a, b):
    return ("OR", ("NOT", a), b)


def caller_depth(phi) -> int:
    op = phi[0]
    if op in ("P", "T", "F"):
        return 0
    if op in ("NOT", "XG", "XA"):
        return caller_depth(phi[1])
    if op in ("OR", "AND", "UG", "UA"):
        return max(caller_depth(phi[1]), caller_depth(phi[2]))
    if op == "XC":
        return caller_depth(phi[1]) + 1
    if op == "UC":
        return max(caller_depth(phi[1]), caller_depth(phi[2])) + 1
    raise AssertionError(f"Unknown operator {phi}")


def collect_subformulas(phi) -> list:
    seen = set()
    order = []

    def dfs(f):
        if f in seen:
            return
        seen.add(f)
        op = f[0]
        if op in ("NOT", "XG", "XA", "XC"):
            dfs(f[1])
        elif op in ("OR", "AND", "UG", "UA", "UC"):
            dfs(f[1])
            dfs(f[2])
        order.append(f)

    dfs(phi)
    return order


def caller_summary_formulas(sub_d: list) -> list:
    cs = []
    seen = set()
    for f in sub_d:
        if f[0] == "XC":
            if f[1] not in seen:
                seen.add(f[1])
                cs.append(f[1])
        elif f[0] == "UC":
            if f not in seen:
                seen.add(f)
                cs.append(f)
    return cs


def eval_atom(
    sub_d: list,
    lbl: frozenset,
    q_type: str,
    K,
    mode: str,
    A_next=None,
    A_ret=None,
    next_is_ret: bool = False,
) -> tuple:
    val = {}
    idx_map = {f: i for i, f in enumerate(sub_d)}
    for f in sub_d:
        op = f[0]
        if op == "T":
            v = True
        elif op == "F":
            v = False
        elif op == "P":
            p = f[1]
            v = (p == q_type) if p in ("call", "int", "ret") else (p in lbl)
        elif op == "NOT":
            v = not val[f[1]]
        elif op == "OR":
            v = val[f[1]] or val[f[2]]
        elif op == "AND":
            v = val[f[1]] and val[f[2]]
        elif op == "XC":
            v = (K is not None) and (f[1] in K)
        elif op == "UC":
            v = val[f[2]] or (val[f[1]] and (K is not None) and (f in K))
        elif op == "XG":
            v = A_next[idx_map[f[1]]]
        elif op == "UG":
            v = val[f[2]] or (val[f[1]] and A_next[idx_map[f]])
        elif op == "XA":
            if mode == "call_match":
                v = A_ret[idx_map[f[1]]]
            elif mode == "call_unm":
                v = False
            else:
                v = (not next_is_ret) and A_next[idx_map[f[1]]]
        elif op == "UA":
            if mode == "call_match":
                v = val[f[2]] or (val[f[1]] and A_ret[idx_map[f]])
            elif mode == "call_unm":
                v = val[f[2]]
            else:
                v = val[f[2]] or (val[f[1]] and (not next_is_ret) and A_next[idx_map[f]])
        else:
            raise AssertionError(f"Unknown operator {f}")
        val[f] = v
    return tuple(val[f] for f in sub_d)


def step_caller(cs_d: list, sub_prev: list, A_prev: tuple, K_d):
    idx_prev = {f: i for i, f in enumerate(sub_prev)}
    res = set()
    for f in cs_d:
        if f[0] == "UC":
            v_a = A_prev[idx_prev[f[1]]]
            v_b = A_prev[idx_prev[f[2]]]
            if v_b or (v_a and (K_d is not None) and (f in K_d)):
                res.add(f)
        else:
            if A_prev[idx_prev[f]]:
                res.add(f)
    return frozenset(res)


def proj_atom(sub_big: list, A_big: tuple, sub_small: list) -> tuple:
    idx = {f: i for i, f in enumerate(sub_big)}
    return tuple(A_big[idx[f]] for f in sub_small)


def proj_K(K_big, cs_small: list):
    if K_big is None:
        return None
    s = set(cs_small)
    return frozenset(f for f in K_big if f in s)


class pVPA:
    def __init__(
        self,
        states_call,
        states_int,
        states_ret,
        q0,
        stack_syms,
        delta_call,
        delta_int,
        delta_ret,
        labels,
    ):
        self.Q_call = set(states_call)
        self.Q_int = set(states_int)
        self.Q_ret = set(states_ret)
        self.Q = sorted(self.Q_call | self.Q_int | self.Q_ret)
        assert (
            self.Q_call.isdisjoint(self.Q_int)
            and self.Q_call.isdisjoint(self.Q_ret)
            and self.Q_int.isdisjoint(self.Q_ret)
        )
        self.q0 = q0
        self.Gamma_nobot = sorted(stack_syms)
        self.delta_call = delta_call
        self.delta_int = delta_int
        self.delta_ret = delta_ret
        self.labels = {q: frozenset(labels.get(q, ())) for q in self.Q}
        for q in self.Q_call:
            assert q_sum(self.delta_call[q].values()) == (1, 1)
        for q in self.Q_int:
            assert q_sum(self.delta_int[q].values()) == (1, 1)
        for q in self.Q_ret:
            for Z in list(self.Gamma_nobot) + ["BOT"]:
                assert q_sum(self.delta_ret[(q, Z)].values()) == (1, 1)

    def qtype(self, q) -> str:
        if q in self.Q_call:
            return "call"
        if q in self.Q_int:
            return "int"
        return "ret"


def atoms_for_state(M: pVPA, sub_d: list, all_atoms_d: list, q) -> list:
    lbl = M.labels[q]
    qt = M.qtype(q)
    checks = []
    for i, f in enumerate(sub_d):
        if f[0] == "P":
            p = f[1]
            exp = (p == qt) if p in ("call", "int", "ret") else (p in lbl)
            checks.append((i, exp))
    return [A for A in all_atoms_d if all(A[i] == exp for i, exp in checks)]


def compute_ret_and_div(M: pVPA):
    ret_ext = set()
    changed = True
    while changed:
        changed = False
        for Z in M.Gamma_nobot:
            for q in M.Q:
                if q in M.Q_ret:
                    for r, p in sorted(M.delta_ret[(q, Z)].items(), key=canon_key):
                        if q_pos(p) and (q, Z, q, r) not in ret_ext:
                            ret_ext.add((q, Z, q, r))
                            changed = True
                elif q in M.Q_int:
                    for q1, p in sorted(M.delta_int[q].items(), key=canon_key):
                        if q_pos(p):
                            for (qq, ZZ, qret, r) in sorted(ret_ext, key=canon_key):
                                if qq == q1 and ZZ == Z and (q, Z, qret, r) not in ret_ext:
                                    ret_ext.add((q, Z, qret, r))
                                    changed = True
                else:
                    for (q1, Y), p in sorted(M.delta_call[q].items(), key=canon_key):
                        if q_pos(p):
                            r1s = sorted(
                                {r1 for (qq, YY, _qr, r1) in ret_ext if qq == q1 and YY == Y},
                                key=canon_key,
                            )
                            for r1 in r1s:
                                for (qq, ZZ, qret, r) in sorted(ret_ext, key=canon_key):
                                    if qq == r1 and ZZ == Z and (q, Z, qret, r) not in ret_ext:
                                        ret_ext.add((q, Z, qret, r))
                                        changed = True

    ret_pairs = {(q, Z, r) for (q, Z, _qr, r) in ret_ext}
    div_set = set()
    if not M.Gamma_nobot:
        return ret_ext, ret_pairs, div_set

    Z0 = M.Gamma_nobot[0]
    for q_test in M.Q:
        if q_test in M.Q_ret:
            continue
        s = make_qfnra_solver()
        v = {}
        for q in M.Q:
            for Z in M.Gamma_nobot:
                for r in M.Q:
                    if (q, Z, r) in ret_pairs:
                        var = z3.Real(f"v_{q}_{Z}_{r}")
                        s.add(var >= 0)
                        v[(q, Z, r)] = var
        for (q, Z, r), var in v.items():
            terms = []
            if q in M.Q_ret:
                p = M.delta_ret[(q, Z)].get(r, (0, 1))
                if q_pos(p):
                    terms.append(zq(p))
            elif q in M.Q_int:
                for q1, p in sorted(M.delta_int[q].items(), key=canon_key):
                    if q_pos(p) and (q1, Z, r) in v:
                        terms.append(zq(p) * v[(q1, Z, r)])
            else:
                for (q1, Y), p in sorted(M.delta_call[q].items(), key=canon_key):
                    if q_pos(p):
                        for r1 in M.Q:
                            if (q1, Y, r1) in v and (r1, Z, r) in v:
                                terms.append(zq(p) * v[(q1, Y, r1)] * v[(r1, Z, r)])
            rhs = z3.Sum(terms) if terms else z3.RealVal(0)
            s.add(rhs <= var)
        sum_terms = [v[(q_test, Z0, r)] for r in M.Q if (q_test, Z0, r) in v]
        total = z3.Sum(sum_terms) if sum_terms else z3.RealVal(0)
        s.add(total < 1)
        res = s.check()
        assert res in (z3.sat, z3.unsat)
        if res == z3.sat:
            div_set.add(q_test)
    return ret_ext, ret_pairs, div_set


def tarjan_scc(nodes, adj):
    index = {}
    lowlink = {}
    on_stack = set()
    stack = []
    sccs = []
    idx_counter = [0]
    for start in sorted(nodes, key=canon_key):
        if start in index:
            continue
        call_stack = [(start, iter(sorted(adj.get(start, ()), key=canon_key)))]
        index[start] = lowlink[start] = idx_counter[0]
        idx_counter[0] += 1
        stack.append(start)
        on_stack.add(start)
        while call_stack:
            v, it = call_stack[-1]
            try:
                w = next(it)
                if w not in index:
                    index[w] = lowlink[w] = idx_counter[0]
                    idx_counter[0] += 1
                    stack.append(w)
                    on_stack.add(w)
                    call_stack.append((w, iter(sorted(adj.get(w, ()), key=canon_key))))
                elif w in on_stack:
                    if index[w] < lowlink[v]:
                        lowlink[v] = index[w]
            except StopIteration:
                call_stack.pop()
                if call_stack:
                    parent = call_stack[-1][0]
                    if lowlink[v] < lowlink[parent]:
                        lowlink[parent] = lowlink[v]
                if lowlink[v] == index[v]:
                    comp = set()
                    while True:
                        w = stack.pop()
                        on_stack.remove(w)
                        comp.add(w)
                        if w == v:
                            break
                    sccs.append(comp)
    return sccs


def build_step_chain_graph(M: pVPA, ret_pairs, div_set):
    init = (M.q0, True)
    adj = {}
    vis = {init}
    q_bfs = deque([init])
    while q_bfs:
        u = q_bfs.popleft()
        q, is_bot = u
        adj.setdefault(u, {})
        outs = []
        if q in M.Q_int:
            for r, p in sorted(M.delta_int[q].items(), key=canon_key):
                if q_pos(p):
                    if is_bot:
                        outs.append(((r, True), ("int",)))
                    elif r in div_set:
                        outs.append(((r, False), ("int",)))
        elif q in M.Q_ret:
            assert is_bot
            for r, p in sorted(M.delta_ret[(q, "BOT")].items(), key=canon_key):
                if q_pos(p):
                    outs.append(((r, True), ("ret_bot",)))
        else:
            for (q1, Z), p in sorted(M.delta_call[q].items(), key=canon_key):
                if q_pos(p):
                    if q1 in div_set:
                        outs.append(((q1, False), ("unm", Z)))
                    for r in M.Q:
                        if (q1, Z, r) in ret_pairs:
                            if is_bot:
                                outs.append(((r, True), ("match", q1, Z)))
                            elif r in div_set:
                                outs.append(((r, False), ("match", q1, Z)))
        for v, info in outs:
            adj[u].setdefault(v, set()).add(info)
            if v not in vis:
                vis.add(v)
                q_bfs.append(v)
    return vis, adj


def compute_matched_summaries_level(
    M: pVPA, ret_ext, d: int, sub_d: list, sub_prev: list, cs_d: list, all_atoms_d: list, all_K_d: list
):
    idx_d = {f: i for i, f in enumerate(sub_d)}
    ug_list = [f for f in sub_d if f[0] == "UG"]
    atoms_by_q = {q: atoms_for_state(M, sub_d, all_atoms_d, q) for q in M.Q}
    proj_prev_map = {A: proj_atom(sub_d, A, sub_prev) for A in all_atoms_d}

    Q_ret_sorted = sorted(M.Q_ret, key=canon_key)
    Q_int_sorted = sorted(M.Q_int, key=canon_key)
    Q_call_sorted = sorted(M.Q_call, key=canon_key)

    ret_match_atom = {}
    for q_ret in Q_ret_sorted:
        lbl = M.labels[q_ret]
        for K_in in all_K_d:
            if K_in is None:
                continue
            for r in M.Q:
                nxt_ret = r in M.Q_ret
                for A_r in atoms_by_q[r]:
                    ret_match_atom[(q_ret, K_in, r, A_r)] = eval_atom(
                        sub_d, lbl, "ret", K_in, "ret_match", A_next=A_r, next_is_ret=nxt_ret
                    )

    back_int_map = {}
    for q in Q_int_sorted:
        lbl = M.labels[q]
        for K_in in all_K_d:
            if K_in is None:
                continue
            for q1, p in sorted(M.delta_int[q].items(), key=canon_key):
                if not q_pos(p):
                    continue
                nxt_ret = q1 in M.Q_ret
                for A1 in atoms_by_q[q1]:
                    back_int_map[(q, K_in, q1, A1)] = eval_atom(
                        sub_d, lbl, "int", K_in, "int", A_next=A1, next_is_ret=nxt_ret
                    )

    step_caller_cache = {}

    def get_K_child(A, K_in):
        ap = proj_prev_map[A]
        key = (ap, K_in)
        if key not in step_caller_cache:
            step_caller_cache[key] = step_caller(cs_d, sub_prev, ap, K_in)
        return step_caller_cache[key]

    rev_int = {q: [] for q in M.Q}
    for q in Q_int_sorted:
        for q1, p in sorted(M.delta_int[q].items(), key=canon_key):
            if q_pos(p):
                rev_int[q1].append(q)

    calls_from_q1Y = {}
    for q in Q_call_sorted:
        for (q1, Y), p in sorted(M.delta_call[q].items(), key=canon_key):
            if q_pos(p):
                calls_from_q1Y.setdefault((q1, Y), []).append(q)

    def run_reach(chi_ug=None):
        if chi_ug is not None:
            ci = idx_d[chi_ug]
            bi = idx_d[chi_ug[2]]

            def atom_fulfills(A):
                return (not A[ci]) or A[bi]
        else:
            def atom_fulfills(A):
                return False

        known = set()
        by_inner = {}
        by_outer = {}
        queue = deque()

        def add_item(item):
            if item in known:
                return
            known.add(item)
            queue.append(item)
            q, Z, K_in, A, q_ret, r, A_r, flg = item
            by_inner.setdefault((q, Z, r, A_r), set()).add((K_in, A, q_ret, flg))
            by_outer.setdefault((q, Z, K_in, A), set()).add((q_ret, r, A_r, flg))

        for q_ret in Q_ret_sorted:
            for Z in M.Gamma_nobot:
                for r, p in sorted(M.delta_ret[(q_ret, Z)].items(), key=canon_key):
                    if not q_pos(p):
                        continue
                    for K_in in all_K_d:
                        if K_in is None:
                            continue
                        for A_r in atoms_by_q[r]:
                            A_ret = ret_match_atom[(q_ret, K_in, r, A_r)]
                            flg = atom_fulfills(A_ret) if chi_ug is not None else False
                            add_item((q_ret, Z, K_in, A_ret, q_ret, r, A_r, flg))

        while queue:
            item = queue.popleft()
            q_cur, Z_cur, K_cur, A_cur, qret_cur, r_cur, Ar_cur, flg_cur = item

            for q_prev in rev_int[q_cur]:
                A_prev = back_int_map[(q_prev, K_cur, q_cur, A_cur)]
                flg_new = (flg_cur or atom_fulfills(A_prev)) if chi_ug is not None else False
                add_item((q_prev, Z_cur, K_cur, A_prev, qret_cur, r_cur, Ar_cur, flg_new))

            for q_call in calls_from_q1Y.get((q_cur, Z_cur), ()):
                lbl_c = M.labels[q_call]
                A_ret_inner = ret_match_atom[(qret_cur, K_cur, r_cur, Ar_cur)]
                for Z_out in M.Gamma_nobot:
                    for K_out in all_K_d:
                        if K_out is None:
                            continue
                        outers = by_outer.get((r_cur, Z_out, K_out, Ar_cur))
                        if not outers:
                            continue
                        A_call = eval_atom(
                            sub_d, lbl_c, "call", K_out, "call_match", A_next=A_cur, A_ret=A_ret_inner
                        )
                        if get_K_child(A_call, K_out) != K_cur:
                            continue
                        f_call = atom_fulfills(A_call) if chi_ug is not None else False
                        for (qret_out, r_out, Ar_out, flg_out) in sorted(outers, key=canon_key):
                            flg_new = (f_call or flg_cur or flg_out) if chi_ug is not None else False
                            add_item((q_call, Z_out, K_out, A_call, qret_out, r_out, Ar_out, flg_new))

            for q_call in Q_call_sorted:
                lbl_c = M.labels[q_call]
                for (q1, Y), p in sorted(M.delta_call[q_call].items(), key=canon_key):
                    if not q_pos(p):
                        continue
                    inners = by_inner.get((q1, Y, q_cur, A_cur))
                    if not inners:
                        continue
                    for (K_in, A1, qret_in, flg_in) in sorted(inners, key=canon_key):
                        A_ret_in = ret_match_atom[(qret_in, K_in, q_cur, A_cur)]
                        A_call = eval_atom(
                            sub_d, lbl_c, "call", K_cur, "call_match", A_next=A1, A_ret=A_ret_in
                        )
                        if get_K_child(A_call, K_cur) != K_in:
                            continue
                        f_call = atom_fulfills(A_call) if chi_ug is not None else False
                        flg_new = (f_call or flg_in or flg_cur) if chi_ug is not None else False
                        add_item((q_call, Z_cur, K_cur, A_call, qret_cur, r_cur, Ar_cur, flg_new))

        if chi_ug is None:
            return {(q, Z, K_in, A, q_ret, r, A_r) for (q, Z, K_in, A, q_ret, r, A_r, _) in known}
        return {(q, Z, K_in, A, q_ret, r, A_r) for (q, Z, K_in, A, q_ret, r, A_r, flg) in known if flg}

    base = run_reach(None)
    ug_map = {chi: run_reach(chi) for chi in ug_list}
    return base, ug_map, ret_match_atom


def solve_stratified(M: pVPA, phi, do_quantitative: bool = True, verify_uniqueness: bool = True):
    all_subs = collect_subformulas(phi)
    D = caller_depth(phi)
    ret_ext, ret_pairs, div_set = compute_ret_and_div(M)
    step_nodes, step_adj = build_step_chain_graph(M, ret_pairs, div_set)
    Q_ret_sorted = sorted(M.Q_ret, key=canon_key)

    H_nodes = {(v, None if v[1] else frozenset(), ()) for v in step_nodes}
    H_adj = {}
    for u in sorted(H_nodes, key=canon_key):
        v, _K, _A = u
        H_adj[u] = {}
        for v2, infos in sorted(step_adj[v].items(), key=lambda kv: canon_key(kv[0])):
            u2 = (v2, None if v2[1] else frozenset(), ())
            H_adj[u][u2] = set(infos)

    level_data = []
    sub_prev = []
    cs_prev = []

    for d in range(D + 1):
        sub_d = [f for f in all_subs if caller_depth(f) <= d]
        cs_d = caller_summary_formulas(sub_d)
        idx_d = {f: i for i, f in enumerate(sub_d)}

        free = [f for f in sub_d if f[0] not in ("T", "F", "NOT", "OR", "AND")]
        all_atoms_d = []
        for mask in range(1 << len(free)):
            val = {free[i]: bool((mask >> i) & 1) for i in range(len(free))}
            for f in sub_d:
                op = f[0]
                if op == "T":
                    val[f] = True
                elif op == "F":
                    val[f] = False
                elif op == "NOT":
                    val[f] = not val[f[1]]
                elif op == "OR":
                    val[f] = val[f[1]] or val[f[2]]
                elif op == "AND":
                    val[f] = val[f[1]] and val[f[2]]
            all_atoms_d.append(tuple(val[f] for f in sub_d))

        all_K_d = [None]
        for mask in range(1 << len(cs_d)):
            all_K_d.append(frozenset(cs_d[i] for i in range(len(cs_d)) if (mask >> i) & 1))

        # Step d.1: Forward-deterministic caller extension H^{(d-1)} -> H_tilde_d
        init_prev_nodes = sorted([u for u in H_nodes if u[0] == (M.q0, True)], key=canon_key)
        Ht_nodes = set()
        Ht_adj = {}
        q_bfs = deque()
        for (v, _Kp, A_prev) in init_prev_nodes:
            w0 = (v, None, A_prev)
            if w0 not in Ht_nodes:
                Ht_nodes.add(w0)
                q_bfs.append(w0)

        while q_bfs:
            w = q_bfs.popleft()
            v, K_d, A_prev = w
            u_prev = (v, proj_K(K_d, cs_prev), A_prev)
            Ht_adj.setdefault(w, {})
            for u2_prev, infos in sorted(H_adj.get(u_prev, {}).items(), key=lambda kv: canon_key(kv[0])):
                v2, K2_prev, A2_prev = u2_prev
                for info in sorted(infos, key=canon_key):
                    K2_d = step_caller(cs_d, sub_prev, A_prev, K_d) if info[0] == "unm" else K_d
                    assert proj_K(K2_d, cs_prev) == K2_prev
                    w2 = (v2, K2_d, A2_prev)
                    Ht_adj[w].setdefault(w2, set()).add(info)
                    if w2 not in Ht_nodes:
                        Ht_nodes.add(w2)
                        q_bfs.append(w2)

        Ht_sccs = tarjan_scc(Ht_nodes, Ht_adj)
        Ht_bsccs = [
            scc for scc in Ht_sccs if all(w2 in scc for w in scc for w2 in Ht_adj.get(w, ()))
        ]

        # Step d.2: Pushdown reachability for matched-call summaries at level d
        summary_body, summary_ug, ret_match_atom = compute_matched_summaries_level(
            M, ret_ext, d, sub_d, sub_prev, cs_d, all_atoms_d, all_K_d
        )
        body_idx = {}
        for (q1, Z, K_in, A1, q_ret, r, A_r) in sorted(summary_body, key=canon_key):
            body_idx.setdefault((q1, Z, K_in, r, A_r), []).append((A1, q_ret))

        ug_list = [f for f in sub_d if f[0] == "UG"]
        ua_list = [f for f in sub_d if f[0] == "UA"]
        buchi_reqs = [("UG", f) for f in ug_list] + [("UA", f) for f in ua_list]

        atoms_by_q_prev = {}
        for q in M.Q:
            for A_d in atoms_for_state(M, sub_d, all_atoms_d, q):
                ap = proj_atom(sub_d, A_d, sub_prev)
                atoms_by_q_prev.setdefault((q, ap), []).append(A_d)

        Ht_nodes_sorted = sorted(Ht_nodes, key=canon_key)
        G_nodes = {(w, A_d) for w in Ht_nodes_sorted for A_d in atoms_by_q_prev.get((w[0][0], w[2]), ())}
        G_adj = {gn: {} for gn in sorted(G_nodes, key=canon_key)}

        def atom_fulfills(A_d, f):
            return (not A_d[idx_d[f]]) or A_d[idx_d[f[2]]]

        for w1 in Ht_nodes_sorted:
            v1, K1_d, A1_prev = w1
            q1_state, _b1 = v1
            lbl1 = M.labels[q1_state]
            qt1 = M.qtype(q1_state)
            for w2, infos in sorted(Ht_adj[w1].items(), key=lambda kv: canon_key(kv[0])):
                v2, _K2_d, A2_prev = w2
                q2_state, _b2 = v2
                nxt_is_ret = q2_state in M.Q_ret
                cand_A2 = atoms_by_q_prev.get((q2_state, A2_prev), ())
                for info in sorted(infos, key=canon_key):
                    kind = info[0]
                    if kind in ("int", "ret_bot", "unm"):
                        mode = "call_unm" if kind == "unm" else kind
                        for A2_d in cand_A2:
                            A1_d = eval_atom(
                                sub_d, lbl1, qt1, K1_d, mode, A_next=A2_d, next_is_ret=nxt_is_ret
                            )
                            if proj_atom(sub_d, A1_d, sub_prev) != A1_prev:
                                continue
                            gn1 = (w1, A1_d)
                            gn2 = (w2, A2_d)
                            ful = set()
                            for f in ug_list:
                                if atom_fulfills(A1_d, f):
                                    ful.add(("UG", f))
                            for f in ua_list:
                                if kind == "unm" or nxt_is_ret or atom_fulfills(A1_d, f):
                                    ful.add(("UA", f))
                            if gn2 not in G_adj[gn1]:
                                G_adj[gn1][gn2] = (set(), set())
                            G_adj[gn1][gn2][0].add(info)
                            G_adj[gn1][gn2][1].update(ful)
                    else:
                        _, q_body, Z = info
                        K_in = step_caller(cs_d, sub_prev, A1_prev, K1_d)
                        for A2_d in cand_A2:
                            for (A_body, q_ret) in body_idx.get((q_body, Z, K_in, q2_state, A2_d), ()):
                                A_ret = ret_match_atom[(q_ret, K_in, q2_state, A2_d)]
                                A1_d = eval_atom(
                                    sub_d, lbl1, "call", K1_d, "call_match", A_next=A_body, A_ret=A_ret
                                )
                                if proj_atom(sub_d, A1_d, sub_prev) != A1_prev:
                                    continue
                                gn1 = (w1, A1_d)
                                gn2 = (w2, A2_d)
                                ful = set()
                                for f in ug_list:
                                    if atom_fulfills(A1_d, f) or (
                                        (q_body, Z, K_in, A_body, q_ret, q2_state, A2_d) in summary_ug[f]
                                    ):
                                        ful.add(("UG", f))
                                for f in ua_list:
                                    if nxt_is_ret or atom_fulfills(A1_d, f) or atom_fulfills(A_ret, f):
                                        ful.add(("UA", f))
                                if gn2 not in G_adj[gn1]:
                                    G_adj[gn1][gn2] = (set(), set())
                                G_adj[gn1][gn2][0].add(info)
                                G_adj[gn1][gn2][1].update(ful)

        # Unique good SCC per BSCC B_tilde of H_tilde_d
        good_sccs = []
        for B_tilde in Ht_bsccs:
            sub_G_nodes = {gn for gn in G_nodes if gn[0] in B_tilde}
            sub_G_adj = {
                gn: {gn2: val for gn2, val in G_adj[gn].items() if gn2 in sub_G_nodes}
                for gn in sorted(sub_G_nodes, key=canon_key)
            }
            sccs = tarjan_scc(sub_G_nodes, sub_G_adj)
            node_to_scc = {gn: si for si, comp in enumerate(sccs) for gn in comp}
            full_proj_idx = {si for si, comp in enumerate(sccs) if {gn[0] for gn in comp} == B_tilde}
            scc_adj = {si: set() for si in range(len(sccs))}
            for gn in sorted(sub_G_nodes, key=canon_key):
                si = node_to_scc[gn]
                for gn2 in sorted(sub_G_adj[gn], key=canon_key):
                    sj = node_to_scc[gn2]
                    if si != sj:
                        scc_adj[si].add(sj)

            def has_full_proj_ancestor(target_si):
                for src in sorted(full_proj_idx):
                    if src == target_si:
                        continue
                    vis_s = {src}
                    q_s = deque([src])
                    while q_s:
                        cur = q_s.popleft()
                        for nxt in sorted(scc_adj[cur]):
                            if nxt == target_si:
                                return True
                            if nxt not in vis_s:
                                vis_s.add(nxt)
                                q_s.append(nxt)
                return False

            found_for_B = []
            for si in sorted(full_proj_idx):
                if has_full_proj_ancestor(si):
                    continue
                comp = sccs[si]
                ful_in_comp = set()
                for gn1 in sorted(comp, key=canon_key):
                    for gn2, (_infos, ful) in sorted(sub_G_adj[gn1].items(), key=lambda kv: canon_key(kv[0])):
                        if gn2 in comp:
                            ful_in_comp.update(ful)
                if all(req in ful_in_comp for req in buchi_reqs):
                    found_for_B.append(comp)
            assert len(found_for_B) == 1, f"Non-unique good SCC at level {d}: {len(found_for_B)}"
            good_sccs.append(found_for_B[0])

        good_union = set().union(*good_sccs)
        rev_G = {gn: [] for gn in sorted(G_nodes, key=canon_key)}
        for gn1 in sorted(G_nodes, key=canon_key):
            for gn2 in sorted(G_adj[gn1], key=canon_key):
                rev_G[gn2].append(gn1)
        H_d_g_nodes = set(good_union)
        q_rev = deque(sorted(good_union, key=canon_key))
        while q_rev:
            cur = q_rev.popleft()
            for prv in rev_G[cur]:
                if prv not in H_d_g_nodes:
                    H_d_g_nodes.add(prv)
                    q_rev.append(prv)

        for comp in good_sccs:
            for gn1 in sorted(comp, key=canon_key):
                for gn2 in sorted(G_adj[gn1], key=canon_key):
                    if gn2 in H_d_g_nodes:
                        assert gn2 in comp, f"Leakage out of good SCC at level {d}"

        new_H_nodes = {(gn[0][0], gn[0][1], gn[1]) for gn in H_d_g_nodes}
        new_H_adj = {u: {} for u in sorted(new_H_nodes, key=canon_key)}
        for gn1 in sorted(H_d_g_nodes, key=canon_key):
            u1 = (gn1[0][0], gn1[0][1], gn1[1])
            for gn2, (infos, _ful) in sorted(G_adj[gn1].items(), key=lambda kv: canon_key(kv[0])):
                if gn2 in H_d_g_nodes:
                    u2 = (gn2[0][0], gn2[0][1], gn2[1])
                    new_H_adj[u1][u2] = set(infos)

        level_data.append(
            {
                "d": d,
                "sub_d": sub_d,
                "sub_prev": sub_prev,
                "cs_d": cs_d,
                "cs_prev": cs_prev,
                "Ht_nodes": Ht_nodes,
                "H_nodes": new_H_nodes,
                "H_adj": new_H_adj,
                "summary_body": summary_body,
                "ret_match_atom": ret_match_atom,
            }
        )
        H_nodes = new_H_nodes
        H_adj = new_H_adj
        sub_prev = sub_d
        cs_prev = cs_d

    top_sub = level_data[-1]["sub_d"]
    phi_idx = top_sub.index(phi)
    init_top = sorted([u for u in H_nodes if u[0] == (M.q0, True) and u[1] is None], key=canon_key)
    assert len(init_top) >= 1
    qual_prob1 = all(u[2][phi_idx] for u in init_top)
    qual_prob_gt0 = any(u[2][phi_idx] for u in init_top)

    if not do_quantitative:
        return qual_prob1, qual_prob_gt0, None

    # --- Quantitative ETR System (canonically ordered independent of PYTHONHASHSEED) ---
    solver = make_qfnra_solver()

    v_ret = {}
    for (q, Z, r) in sorted(ret_pairs, key=canon_key):
        var = z3.Real(f"vret_{q}_{Z}_{r}")
        solver.add(var >= 0)
        v_ret[(q, Z, r)] = var
    for (q, Z, r), var in v_ret.items():
        terms = []
        if q in M.Q_ret:
            p = M.delta_ret[(q, Z)].get(r, (0, 1))
            if q_pos(p):
                terms.append(zq(p))
        elif q in M.Q_int:
            for q1, p in sorted(M.delta_int[q].items(), key=canon_key):
                if q_pos(p) and (q1, Z, r) in v_ret:
                    terms.append(zq(p) * v_ret[(q1, Z, r)])
        else:
            for (q1, Y), p in sorted(M.delta_call[q].items(), key=canon_key):
                if q_pos(p):
                    for r1 in M.Q:
                        if (q1, Y, r1) in v_ret and (r1, Z, r) in v_ret:
                            terms.append(zq(p) * v_ret[(q1, Y, r1)] * v_ret[(r1, Z, r)])
        solver.add(var == (z3.Sum(terms) if terms else z3.RealVal(0)))

    y_div = {}
    for q in M.Q:
        var = z3.Real(f"div_{q}")
        y_div[q] = var
        if q in div_set:
            solver.add(var > 0)
        else:
            solver.add(var == 0)
        for Z in M.Gamma_nobot:
            s_terms = [v_ret[(q, Z, r)] for r in M.Q if (q, Z, r) in v_ret]
            solver.add(var == 1 - (z3.Sum(s_terms) if s_terms else z3.RealVal(0)))

    v_ext = {}
    for key in sorted(ret_ext, key=canon_key):
        var = z3.Real(f"vext_{key[0]}_{key[1]}_{key[2]}_{key[3]}")
        solver.add(var >= 0)
        v_ext[key] = var
    for (q, Z, qret, r), var in v_ext.items():
        terms = []
        if q in M.Q_ret:
            if q == qret:
                p = M.delta_ret[(q, Z)].get(r, (0, 1))
                if q_pos(p):
                    terms.append(zq(p))
        elif q in M.Q_int:
            for q1, p in sorted(M.delta_int[q].items(), key=canon_key):
                if q_pos(p) and (q1, Z, qret, r) in v_ext:
                    terms.append(zq(p) * v_ext[(q1, Z, qret, r)])
        else:
            for (q1, Y), p in sorted(M.delta_call[q].items(), key=canon_key):
                if q_pos(p):
                    for r1 in M.Q:
                        if (q1, Y, r1) in v_ret and (r1, Z, qret, r) in v_ext:
                            terms.append(zq(p) * v_ret[(q1, Y, r1)] * v_ext[(r1, Z, qret, r)])
        solver.add(var == (z3.Sum(terms) if terms else z3.RealVal(0)))
    for (q, Z, r), vr in v_ret.items():
        qrets = [v_ext[(q, Z, qret, r)] for qret in Q_ret_sorted if (q, Z, qret, r) in v_ext]
        solver.add(z3.Sum(qrets) == vr)

    x_vars = {}
    for ld in level_data:
        d = ld["d"]
        sub_d = ld["sub_d"]
        sub_prev = ld["sub_prev"]
        cs_d = ld["cs_d"]
        cs_prev = ld["cs_prev"]
        summary_body = ld["summary_body"]
        ret_match_atom = ld["ret_match_atom"]
        H_d_nodes = ld["H_nodes"]
        H_d_adj = ld["H_adj"]
        H_d_nodes_sorted = sorted(H_d_nodes, key=canon_key)
        Ht_nodes_sorted = sorted(ld["Ht_nodes"], key=canon_key)

        needed_groups = set()
        q_need = deque()
        for u in H_d_nodes_sorted:
            v, K_d, A_d = u
            q, _b = v
            if q not in M.Q_call:
                continue
            A_prev = proj_atom(sub_d, A_d, sub_prev)
            K_child = step_caller(cs_d, sub_prev, A_prev, K_d)
            for u2, infos in sorted(H_d_adj[u].items(), key=lambda kv: canon_key(kv[0])):
                (r, _b2), _K2, A2_d = u2
                for info in sorted(infos, key=canon_key):
                    if info[0] == "match":
                        _, q_body, Z = info
                        for q_ret in Q_ret_sorted:
                            grp = (q_body, Z, K_child, q_ret, r, A2_d)
                            if (q_body, Z, q_ret, r) in ret_ext and grp not in needed_groups:
                                needed_groups.add(grp)
                                q_need.append(grp)

        sb_by_grp = {}
        sb_by_inner = {}
        for key in sorted(summary_body, key=canon_key):
            q, Z, K_in, A, q_ret, r, A_r = key
            sb_by_grp.setdefault((q, Z, K_in, q_ret, r, A_r), []).append(key)
            sb_by_inner.setdefault((q, Z, r, A_r), []).append((K_in, A, q_ret))

        while q_need:
            grp = q_need.popleft()
            q, Z, K_in, q_ret, r, A_r = grp
            if q in M.Q_int:
                for q1, p in sorted(M.delta_int[q].items(), key=canon_key):
                    if q_pos(p):
                        g2 = (q1, Z, K_in, q_ret, r, A_r)
                        if g2 in sb_by_grp and g2 not in needed_groups:
                            needed_groups.add(g2)
                            q_need.append(g2)
            elif q in M.Q_call:
                for key in sb_by_grp.get(grp, ()):
                    A = key[3]
                    A_prev = proj_atom(sub_d, A, sub_prev)
                    K_child = step_caller(cs_d, sub_prev, A_prev, K_in)
                    for (q1, Y), p in sorted(M.delta_call[q].items(), key=canon_key):
                        if not q_pos(p):
                            continue
                        for r1 in M.Q:
                            g_out = (r1, Z, K_in, q_ret, r, A_r)
                            if g_out not in sb_by_grp:
                                continue
                            for out_k in sb_by_grp[g_out]:
                                Ar1 = out_k[3]
                                for (K_in_c, A1, qret_in) in sb_by_inner.get((q1, Y, r1, Ar1), ()):
                                    if K_in_c != K_child:
                                        continue
                                    g_in = (q1, Y, K_child, qret_in, r1, Ar1)
                                    if g_out not in needed_groups:
                                        needed_groups.add(g_out)
                                        q_need.append(g_out)
                                    if g_in not in needed_groups:
                                        needed_groups.add(g_in)
                                        q_need.append(g_in)

        active_sb = [k for grp in sorted(needed_groups, key=canon_key) for k in sb_by_grp.get(grp, ())]
        h_d = {}
        for idx_i, key in enumerate(sorted(active_sb, key=canon_key)):
            var = z3.Real(f"h_{d}_{idx_i}")
            solver.add(var >= 0)
            h_d[key] = var

        h_groups = {}
        h_by_outer = {}
        h_by_inner = {}
        for key, var in h_d.items():
            q, Z, K_in, A, q_ret, r, A_r = key
            h_groups.setdefault((q, Z, K_in, q_ret, r, A_r), []).append(var)
            h_by_outer.setdefault((q, Z, K_in, q_ret, r, A_r), []).append((A, var))
            h_by_inner.setdefault((q, Z, r, A_r), []).append((K_in, A, q_ret, var))

        for (q, Z, K_in, A, q_ret, r, A_r), var in h_d.items():
            terms = []
            if q in M.Q_ret:
                if q == q_ret and ret_match_atom[(q_ret, K_in, r, A_r)] == A:
                    p = M.delta_ret[(q, Z)].get(r, (0, 1))
                    if q_pos(p):
                        terms.append(zq(p))
            elif q in M.Q_int:
                lbl = M.labels[q]
                for q1, p in sorted(M.delta_int[q].items(), key=canon_key):
                    if not q_pos(p):
                        continue
                    nxt_ret = q1 in M.Q_ret
                    for (A1, v1) in h_by_outer.get((q1, Z, K_in, q_ret, r, A_r), ()):
                        if eval_atom(sub_d, lbl, "int", K_in, "int", A_next=A1, next_is_ret=nxt_ret) == A:
                            terms.append(zq(p) * v1)
            else:
                lbl = M.labels[q]
                A_prev = proj_atom(sub_d, A, sub_prev)
                K_child = step_caller(cs_d, sub_prev, A_prev, K_in)
                for (q1, Y), p in sorted(M.delta_call[q].items(), key=canon_key):
                    if not q_pos(p):
                        continue
                    for r1 in M.Q:
                        for (Ar1, v_out) in h_by_outer.get((r1, Z, K_in, q_ret, r, A_r), ()):
                            for (K_in_c, A1, qret_in, v_in) in h_by_inner.get((q1, Y, r1, Ar1), ()):
                                if K_in_c != K_child:
                                    continue
                                A_ret_in = ret_match_atom[(qret_in, K_child, r1, Ar1)]
                                if (
                                    eval_atom(
                                        sub_d, lbl, "call", K_in, "call_match", A_next=A1, A_ret=A_ret_in
                                    )
                                    == A
                                ):
                                    terms.append(zq(p) * v_in * v_out)
            solver.add(var == (z3.Sum(terms) if terms else z3.RealVal(0)))

        for (q, Z, K_in, q_ret, r, A_r), vlist in h_groups.items():
            solver.add(z3.Sum(vlist) == v_ext[(q, Z, q_ret, r)])

        for idx_u, u in enumerate(H_d_nodes_sorted):
            var = z3.Real(f"x_{d}_{idx_u}")
            x_vars[(d, u)] = var

        for w in Ht_nodes_sorted:
            v, K_d, A_prev = w
            matching = [
                x_vars[(d, u)]
                for u in H_d_nodes_sorted
                if u[0] == v and u[1] == K_d and proj_atom(sub_d, u[2], sub_prev) == A_prev
            ]
            assert len(matching) >= 1
            rhs_part = z3.RealVal(1) if d == 0 else x_vars[(d - 1, (v, proj_K(K_d, cs_prev), A_prev))]
            solver.add(z3.Sum(matching) == rhs_part)

        for u in H_d_nodes_sorted:
            v, K_d, A_d = u
            q, is_bot = v
            lbl = M.labels[q]
            lhs_factor = z3.RealVal(1) if is_bot else y_div[q]
            terms = []
            if q in M.Q_int:
                for u2 in sorted(H_d_adj[u], key=canon_key):
                    (r, is_bot2), _K2, _A2 = u2
                    p = M.delta_int[q][r]
                    f2 = z3.RealVal(1) if is_bot2 else y_div[r]
                    terms.append(zq(p) * f2 * x_vars[(d, u2)])
            elif q in M.Q_ret:
                assert is_bot
                for u2 in sorted(H_d_adj[u], key=canon_key):
                    (r, _b2), _K2, _A2 = u2
                    p = M.delta_ret[(q, "BOT")][r]
                    terms.append(zq(p) * x_vars[(d, u2)])
            else:
                A_prev = proj_atom(sub_d, A_d, sub_prev)
                K_child = step_caller(cs_d, sub_prev, A_prev, K_d)
                for u2, infos in sorted(H_d_adj[u].items(), key=lambda kv: canon_key(kv[0])):
                    (r, is_bot2), _K2, A2_d = u2
                    f2 = z3.RealVal(1) if is_bot2 else y_div[r]
                    for info in sorted(infos, key=canon_key):
                        if info[0] == "unm":
                            _, Z = info
                            p = M.delta_call[q][(r, Z)]
                            assert not is_bot2
                            terms.append(zq(p) * y_div[r] * x_vars[(d, u2)])
                        else:
                            _, q_body, Z = info
                            p = M.delta_call[q][(q_body, Z)]
                            h_terms = []
                            for (K_in_c, A_body, q_ret, v_h) in h_by_inner.get((q_body, Z, r, A2_d), ()):
                                if K_in_c != K_child:
                                    continue
                                A_ret = ret_match_atom[(q_ret, K_child, r, A2_d)]
                                if (
                                    eval_atom(
                                        sub_d, lbl, "call", K_d, "call_match", A_next=A_body, A_ret=A_ret
                                    )
                                    == A_d
                                ):
                                    h_terms.append(v_h)
                            if h_terms:
                                terms.append(zq(p) * z3.Sum(h_terms) * f2 * x_vars[(d, u2)])
            solver.add(lhs_factor * x_vars[(d, u)] == (z3.Sum(terms) if terms else z3.RealVal(0)))

    p_phi = z3.Real("P_phi")
    acc_terms = [x_vars[(D, u)] for u in init_top if u[2][phi_idx]]
    solver.add(p_phi == (z3.Sum(acc_terms) if acc_terms else z3.RealVal(0)))

    res = solver.check()
    assert res == z3.sat, f"ETR system UNSAT: {res}"
    m = solver.model()
    p_val = m.eval(p_phi, model_completion=True)

    # Confirm strict positivity of every x^{(d)}(u) in H^{(d)} and uniqueness of P_phi!
    for (d, u), xv in x_vars.items():
        val_x = m.eval(xv, model_completion=True)
        chk_pos = make_qfnra_solver()
        chk_pos.add(val_x <= 0)
        assert chk_pos.check() == z3.unsat, f"Non-positive x at level {d}, {u}: {val_x}"

    if verify_uniqueness:
        solver.push()
        solver.add(p_phi != p_val)
        assert solver.check() == z3.unsat, "Non-unique solution for P_phi!"
        solver.pop()

    return qual_prob1, qual_prob_gt0, p_val


# --- Independent direct CaRet semantics evaluator on ultimately constant words ---
def eval_caret_literal_ultimately_const(prefix: list[tuple[frozenset, str]], sink: tuple[frozenset, str], phi) -> bool:
    """Direct implementation of Definition def:caretSem on an infinite word prefix + sink^omega,
    assuming sink is an internal symbol (so no calls/returns occur in the sink tail)."""
    assert sink[1] == "int"
    # Pad enough sink symbols so any finite-lookahead/until resolves inside [0..N-1]
    N = len(prefix) + 4
    w = list(prefix) + [sink] * 4

    # Matching return and caller for positions 0..N-1
    match_ret = [None] * N
    caller = [None] * N
    stk = []
    for i in range(N):
        t = w[i][1]
        caller[i] = stk[-1] if stk else None
        if t == "call":
            stk.append(i)
        elif t == "ret" and stk:
            c = stk.pop()
            match_ret[c] = i

    def succ_a(i: int):
        if w[i][1] == "call":
            return match_ret[i]
        nxt = min(i + 1, N - 1)
        if w[nxt][1] == "ret":
            return None
        return nxt

    memo = {}

    def sat(f, i: int) -> bool:
        key = (f, i)
        if key in memo:
            return memo[key]
        op = f[0]
        if op == "T":
            r = True
        elif op == "F":
            r = False
        elif op == "P":
            p = f[1]
            r = (p == w[i][1]) if p in ("call", "int", "ret") else (p in w[i][0])
        elif op == "NOT":
            r = not sat(f[1], i)
        elif op == "OR":
            r = sat(f[1], i) or sat(f[2], i)
        elif op == "AND":
            r = sat(f[1], i) and sat(f[2], i)
        elif op == "XG":
            r = sat(f[1], min(i + 1, N - 1))
        elif op == "UG":
            r = False
            j = i
            while True:
                if sat(f[2], j):
                    r = True
                    break
                if not sat(f[1], j) or j == N - 1:
                    break
                j += 1
        elif op == "XA":
            sa = succ_a(i)
            r = (sa is not None) and sat(f[1], sa)
        elif op == "UA":
            r = False
            j = i
            seen_j = set()
            while j is not None and j not in seen_j:
                seen_j.add(j)
                if sat(f[2], j):
                    r = True
                    break
                if not sat(f[1], j):
                    break
                j = succ_a(j)
        elif op == "XC":
            c = caller[i]
            r = (c is not None) and sat(f[1], c)
        elif op == "UC":
            r = False
            j = i
            while j is not None:
                if sat(f[2], j):
                    r = True
                    break
                if not sat(f[1], j):
                    break
                j = caller[j]
        else:
            raise AssertionError(f)
        memo[key] = r
        return r

    return sat(phi, 0)


def check_eq_rat(p_z3, exp_q: tuple[int, int]) -> None:
    s = make_qfnra_solver()
    s.add(p_z3 != zq(exp_q))
    assert s.check() == z3.unsat, f"Expected {exp_q}, got {p_z3}"


def run_all_tests() -> int:
    test_count = 0

    def run_case(M, phi, do_quantitative: bool = True, verify_uniqueness: bool = True):
        nonlocal test_count
        test_count += 1
        return solve_stratified(M, phi, do_quantitative=do_quantitative, verify_uniqueness=verify_uniqueness)

    # Suite 1: Non-separable caller formula in BSCC with unmatched calls
    M1 = pVPA(
        states_call=["q0", "q1"],
        states_int=["q2"],
        states_ret=[],
        q0="q0",
        stack_syms=["Z"],
        delta_call={
            "q0": {("q1", "Z"): (1, 2), ("q2", "Z"): (1, 2)},
            "q1": {("q1", "Z"): (1, 2), ("q2", "Z"): (1, 2)},
        },
        delta_int={"q2": {"q0": (1, 2), "q1": (1, 2)}},
        delta_ret={},
        labels={"q0": ["p"], "q1": [], "q2": []},
    )
    q1, q0, pv = run_case(M1, Fg(("AND", ("P", "int"), ("XC", ("P", "p")))))
    assert q1 is True and q0 is True
    check_eq_rat(pv, (1, 1))

    q1, q0, pv = run_case(M1, ("XG", ("AND", ("P", "int"), ("XC", ("P", "p")))))
    assert q1 is False and q0 is True
    check_eq_rat(pv, (1, 2))

    # Suite 2: Caller-depth 2 mixed past+future latch (breaks naive unstratified no-ancestor)
    M2 = pVPA(
        states_call=["q2"],
        states_int=["q0", "q1"],
        states_ret=[],
        q0="q0",
        stack_syms=["Z"],
        delta_call={"q2": {("q0", "Z"): (1, 2), ("q1", "Z"): (1, 2)}},
        delta_int={
            "q0": {"q1": (1, 2), "q2": (1, 2)},
            "q1": {"q0": (1, 2), "q2": (1, 2)},
        },
        delta_ret={},
        labels={"q0": ["p"], "q1": [], "q2": ["a"]},
    )
    chi2 = ("UC", ("P", "a"), ("XG", ("P", "p")))
    phi2 = Fg(("AND", ("P", "p"), ("XC", chi2)))
    assert caller_depth(phi2) == 2
    q1, q0, pv = run_case(M2, phi2)
    assert q1 is True and q0 is True
    check_eq_rat(pv, (1, 1))

    q1, q0, pv = run_case(M2, ("NOT", phi2))
    assert q1 is False and q0 is False
    check_eq_rat(pv, (0, 1))

    # Suite 3: Irrational golden-ratio pVPA (arXiv:2111.03501 ex:nonRationalProbs)
    M3 = pVPA(
        states_call=["q1", "q2"],
        states_int=["q0"],
        states_ret=["q3"],
        q0="q0",
        stack_syms=["Z"],
        delta_call={"q1": {("q2", "Z"): (1, 1)}, "q2": {("q0", "Z"): (1, 1)}},
        delta_int={"q0": {"q1": (1, 2), "q3": (1, 2)}},
        delta_ret={("q3", "Z"): {"q0": (1, 1)}, ("q3", "BOT"): {"q0": (1, 1)}},
        labels={"q0": ["s"], "q1": ["c1"], "q2": ["c2"], "q3": ["r"]},
    )
    # Exact probability (3 - sqrt(5))/4
    phi3a = ("XG", ("AND", ("P", "c1"), ("XA", ("P", "r"))))
    q1, q0, pv3 = run_case(M3, phi3a)
    assert q1 is False and q0 is True
    chk_irrat = make_qfnra_solver()
    chk_irrat.add(z3.Not(z3.And((3 - 4 * pv3) ** 2 == 5, pv3 > 0, pv3 < z3.Q(1, 2))))
    assert chk_irrat.check() == z3.unsat

    # Qualitative check on caller inside matched call on golden-ratio M3
    phi3b = ("XG", ("AND", ("P", "c1"), ("XA", ("AND", ("P", "r"), ("XC", ("P", "c1"))))))
    q1b, q0b, _ = run_case(M3, phi3b, do_quantitative=False)
    assert q1b is False and q0b is True

    # Bottom return terminates abstract next: P(XA T) = 1/2
    q1, q0, pv = run_case(M3, ("XA", ("T",)))
    assert q1 is False and q0 is True
    check_eq_rat(pv, (1, 2))

    # Repeatedly bounded formula on transient golden-ratio random walk: P = 0
    phi_repbdd = Fg(Gg(Imp(("P", "call"), ("XA", ("P", "ret")))))
    q1, q0, pv = run_case(M3, phi_repbdd)
    assert q1 is False and q0 is False
    check_eq_rat(pv, (0, 1))

    # Suite 4: Infinite abstract path Ua on recurrent pVPA + zero-prob counterexample
    M4 = pVPA(
        states_call=["q0"],
        states_int=[],
        states_ret=["q1", "q2"],
        q0="q0",
        stack_syms=["Z"],
        delta_call={"q0": {("q1", "Z"): (1, 2), ("q2", "Z"): (1, 2)}},
        delta_int={},
        delta_ret={
            ("q1", "Z"): {"q0": (1, 1)},
            ("q1", "BOT"): {"q0": (1, 1)},
            ("q2", "Z"): {"q0": (1, 1)},
            ("q2", "BOT"): {"q0": (1, 1)},
        },
        labels={"q0": ["a"], "q1": ["b"], "q2": ["c"]},
    )
    for phi4, exp4 in [
        (("UA", ("OR", ("P", "a"), ("P", "b")), ("P", "c")), (1, 1)),
        (("UA", ("OR", ("P", "a"), ("P", "b")), ("P", "never")), (0, 1)),
        (("UA", ("P", "a"), ("P", "b")), (1, 2)),
        (Gg(Fg(("AND", ("P", "c"), ("XC", ("P", "a"))))), (1, 1)),
    ]:
        q1, q0, pv = run_case(M4, phi4)
        assert q1 == (exp4 == (1, 1)) and q0 == (exp4 != (0, 1))
        check_eq_rat(pv, exp4)

    # Suite 5: Nested matched calls + cd=2 + up-down XA/XC/XG/XA + XC(T) cross-checked
    # directly against literal def:caretSem evaluator on exact run tree!
    M5 = pVPA(
        states_call=["q0", "q1"],
        states_int=["q5"],
        states_ret=["q2", "q3", "q4"],
        q0="q0",
        stack_syms=["Z"],
        delta_call={
            "q0": {("q1", "Z"): (1, 1)},
            "q1": {("q2", "Z"): (1, 2), ("q3", "Z"): (1, 2)},
        },
        delta_int={"q5": {"q5": (1, 1)}},
        delta_ret={
            ("q2", "Z"): {"q4": (1, 1)},
            ("q2", "BOT"): {"q5": (1, 1)},
            ("q3", "Z"): {"q4": (1, 1)},
            ("q3", "BOT"): {"q5": (1, 1)},
            ("q4", "Z"): {"q5": (1, 1)},
            ("q4", "BOT"): {"q5": (1, 1)},
        },
        labels={"q0": ["p"], "q1": ["a"], "q2": ["b"], "q3": ["c"], "q4": ["d"], "q5": ["e"]},
    )
    run5_1 = [
        (frozenset(["p"]), "call"),
        (frozenset(["a"]), "call"),
        (frozenset(["b"]), "ret"),
        (frozenset(["d"]), "ret"),
    ]
    run5_2 = [
        (frozenset(["p"]), "call"),
        (frozenset(["a"]), "call"),
        (frozenset(["c"]), "ret"),
        (frozenset(["d"]), "ret"),
    ]
    sink5 = (frozenset(["e"]), "int")
    for phi5 in [
        Fg(("AND", ("P", "b"), ("XC", ("AND", ("P", "a"), ("XC", ("P", "p")))))),
        ("XA", ("AND", ("P", "d"), ("XC", ("XG", ("XA", ("P", "b")))))),
        Fg(("AND", ("P", "b"), ("UC", ("OR", ("P", "b"), ("P", "a")), ("XA", ("P", "d"))))),
        ("XC", ("T",)),
        ("XG", ("XC", ("T",))),
        ("XA", ("AND", ("XC", ("T",)), ("XG", ("NOT", ("XC", ("T",)))))),
    ]:
        lit1 = eval_caret_literal_ultimately_const(run5_1, sink5, phi5)
        lit2 = eval_caret_literal_ultimately_const(run5_2, sink5, phi5)
        exp5 = q_make(int(lit1) + int(lit2), 2)
        q1, q0, pv = run_case(M5, phi5)
        assert q1 == (exp5 == (1, 1)) and q0 == (exp5 != (0, 1))
        check_eq_rat(pv, exp5)

    # Suite 6: Unbounded nested matched calls with Ug fulfilled strictly inside matched calls
    M6 = pVPA(
        states_call=["q0", "q2"],
        states_int=["q1", "q4"],
        states_ret=["q3"],
        q0="q0",
        stack_syms=["Z"],
        delta_call={"q0": {("q1", "Z"): (1, 1)}, "q2": {("q1", "Z"): (1, 1)}},
        delta_int={
            "q1": {"q2": (1, 3), "q3": (2, 3)},
            "q4": {"q0": (1, 2), "q3": (1, 2)},
        },
        delta_ret={("q3", "Z"): {"q4": (1, 1)}, ("q3", "BOT"): {"q0": (1, 1)}},
        labels={"q0": ["c"], "q1": ["m"], "q2": ["n"], "q3": ["r"], "q4": ["e"]},
    )
    for phi6, exp6 in [
        (Gg(Fg(("P", "n"))), (1, 1)),
        (("UG", ("NOT", ("P", "r")), ("P", "n")), (1, 3)),
        (Fg(("AND", ("P", "n"), ("XC", ("XG", ("P", "m"))))), (1, 1)),
    ]:
        q1, q0, pv = run_case(M6, phi6)
        assert q1 == (exp6 == (1, 1)) and q0 == (exp6 != (0, 1))
        check_eq_rat(pv, exp6)

    # Suite 7: Single BSCC of M_M splitting into two disjoint BSCCs of H_tilde_1 via caller latch
    M7 = pVPA(
        states_call=["q0", "q1", "q2", "q3"],
        states_int=[],
        states_ret=[],
        q0="q0",
        stack_syms=["Z"],
        delta_call={
            "q0": {("q1", "Z"): (1, 2), ("q2", "Z"): (1, 2)},
            "q1": {("q3", "Z"): (1, 1)},
            "q2": {("q3", "Z"): (1, 1)},
            "q3": {("q3", "Z"): (1, 1)},
        },
        delta_int={},
        delta_ret={},
        labels={"q0": ["a"], "q1": ["a", "b"], "q2": ["a"], "q3": ["a"]},
    )
    q1, q0, pv = run_case(M7, Gg(Fg(("UC", ("P", "a"), ("P", "b")))))
    assert q1 is False and q0 is True
    check_eq_rat(pv, (1, 2))

    # Suite 8: Degenerate push-free pVPA (Gamma_nobot = empty, bottom returns & internal states)
    M8 = pVPA(
        states_call=[],
        states_int=["q0"],
        states_ret=["q1"],
        q0="q0",
        stack_syms=[],
        delta_call={},
        delta_int={"q0": {"q0": (1, 2), "q1": (1, 2)}},
        delta_ret={("q1", "BOT"): {"q0": (1, 1)}},
        labels={"q0": ["a"], "q1": ["b"]},
    )
    # From q0: XA a holds iff next is q0 (prob 1/2), since q1 is ret so succ^a = undef!
    q1, q0, pv = run_case(M8, ("XA", ("P", "a")))
    assert q1 is False and q0 is True
    check_eq_rat(pv, (1, 2))
    # Gg(NOT XC T) holds with prob 1 (stack always empty)!
    q1, q0, pv = run_case(M8, Gg(("NOT", ("XC", ("T",)))))
    assert q1 is True and q0 is True
    check_eq_rat(pv, (1, 1))

    assert test_count == 24, f"Expected 24 test cases, ran {test_count}"
    return test_count


def main() -> int:
    verify_ast_strict_zero_float(pathlib.Path(__file__))
    n_tests = run_all_tests()
    print(
        "PASS: Stratified singly-exponential probabilistic CaRet model checking verified "
        f"({n_tests} exact test cases across 8 pVPA families, cd=0..2, rational & golden-ratio "
        "irrational probabilities with Z3 QF_NRA uniqueness + direct literal def:caretSem "
        "cross-check; zero-float, AST-clean)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
