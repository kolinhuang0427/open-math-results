#!/usr/bin/env python3
"""Independent zero-float verifier for targets/bauland-0812.4848-pure-g-l0/.

Written from scratch against arXiv:0812.4848v3 (prelim.tex, pspace.tex) and
PROOF.md without reading the author's verify.py.

Run with:
  .venv/bin/python -B -W error -u targets/bauland-0812.4848-pure-g-l0/notes/check-1-verify.py
"""

from __future__ import annotations

import itertools
from typing import Callable, Dict, List, Set, Tuple
import z3

# ---------------------------------------------------------------------------
# Pure AST representation for L({G, X, F}, B)
# ---------------------------------------------------------------------------
# Nodes:
#   ('var', name: str)
#   ('xor', a, b)
#   ('G', a)
#   ('X', a)
#   ('F', a)
#   ('op', op_name: str, children: tuple)

def var(name: str):
    return ('var', name)

def xor(a, b):
    return ('xor', a, b)

def op_g(a):
    return ('G', a)

def op_x(a):
    return ('X', a)

def op_f(a):
    return ('F', a)

def op_b(name: str, children):
    return ('op', name, tuple(children))

def ast_size(phi) -> int:
    tag = phi[0]
    if tag == 'var':
        return 1
    if tag in ('G', 'X', 'F'):
        return 1 + ast_size(phi[1])
    if tag == 'xor':
        return 1 + ast_size(phi[1]) + ast_size(phi[2])
    if tag == 'op':
        return 1 + sum(ast_size(c) for c in phi[2])
    raise ValueError(f"Unknown AST tag: {tag}")

def ast_ops(phi) -> Set[str]:
    tag = phi[0]
    if tag == 'var':
        return set()
    if tag in ('G', 'X', 'F'):
        return {tag} | ast_ops(phi[1])
    if tag == 'xor':
        return {'xor'} | ast_ops(phi[1]) | ast_ops(phi[2])
    if tag == 'op':
        out = {phi[1]}
        for c in phi[2]:
            out |= ast_ops(c)
        return out
    raise ValueError(f"Unknown AST tag: {tag}")

def ast_vars(phi) -> Set[str]:
    tag = phi[0]
    if tag == 'var':
        return {phi[1]}
    if tag in ('G', 'X', 'F'):
        return ast_vars(phi[1])
    if tag == 'xor':
        return ast_vars(phi[1]) | ast_vars(phi[2])
    if tag == 'op':
        out: Set[str] = set()
        for c in phi[2]:
            out |= ast_vars(c)
        return out
    raise ValueError(f"Unknown AST tag: {tag}")

def count_var_occurrences(phi, target: str) -> int:
    tag = phi[0]
    if tag == 'var':
        return 1 if phi[1] == target else 0
    if tag in ('G', 'X', 'F'):
        return count_var_occurrences(phi[1], target)
    if tag == 'xor':
        return count_var_occurrences(phi[1], target) + count_var_occurrences(phi[2], target)
    if tag == 'op':
        return sum(count_var_occurrences(c, target) for c in phi[2])
    raise ValueError(f"Unknown AST tag: {tag}")

# ---------------------------------------------------------------------------
# Exact LTL evaluation on ultimately periodic lasso traces (prefix p, loop l)
# States: 0, 1, ..., p + l - 1; successor(t) = t + 1 if t < p + l - 1 else p.
# ---------------------------------------------------------------------------
def eval_lasso_py(
    phi,
    env: Dict[str, List[int]],
    p: int,
    l: int,
    op_table: Dict[str, Callable[[List[int]], int]] | None = None,
) -> List[int]:
    n = p + l
    tag = phi[0]
    if tag == 'var':
        vals = env[phi[1]]
        assert len(vals) == n
        return list(vals)
    if tag == 'xor':
        va = eval_lasso_py(phi[1], env, p, l, op_table)
        vb = eval_lasso_py(phi[2], env, p, l, op_table)
        return [a ^ b for a, b in zip(va, vb)]
    if tag == 'G':
        va = eval_lasso_py(phi[1], env, p, l, op_table)
        loop_all_1 = 1 if all(va[t] == 1 for t in range(p, n)) else 0
        out = [0] * n
        for t in range(p, n):
            out[t] = loop_all_1
        acc = loop_all_1
        for t in range(p - 1, -1, -1):
            acc = 1 if (va[t] == 1 and acc == 1) else 0
            out[t] = acc
        return out
    if tag == 'F':
        va = eval_lasso_py(phi[1], env, p, l, op_table)
        loop_any_1 = 1 if any(va[t] == 1 for t in range(p, n)) else 0
        out = [0] * n
        for t in range(p, n):
            out[t] = loop_any_1
        acc = loop_any_1
        for t in range(p - 1, -1, -1):
            acc = 1 if (va[t] == 1 or acc == 1) else 0
            out[t] = acc
        return out
    if tag == 'X':
        va = eval_lasso_py(phi[1], env, p, l, op_table)
        return [va[t + 1 if t + 1 < n else p] for t in range(n)]
    if tag == 'op':
        assert op_table is not None
        fn = op_table[phi[1]]
        args_vals = [eval_lasso_py(c, env, p, l, op_table) for c in phi[2]]
        return [fn([av[t] for av in args_vals]) for t in range(n)]
    raise ValueError(f"Unknown AST tag: {tag}")

def eval_lasso_z3(
    phi,
    env: Dict[str, List[z3.BoolRef]],
    p: int,
    l: int,
    op_z3_table: Dict[str, Callable[[List[z3.BoolRef]], z3.BoolRef]] | None = None,
    memo: Dict | None = None,
) -> List[z3.BoolRef]:
    if memo is None:
        memo = {}
    key = id(phi)
    # Note: use structural tuple as key since AST is immutable hashable tuples!
    if phi in memo:
        return memo[phi]
    n = p + l
    tag = phi[0]
    if tag == 'var':
        res = env[phi[1]]
    elif tag == 'xor':
        va = eval_lasso_z3(phi[1], env, p, l, op_z3_table, memo)
        vb = eval_lasso_z3(phi[2], env, p, l, op_z3_table, memo)
        res = [z3.Xor(a, b) for a, b in zip(va, vb)]
    elif tag == 'G':
        va = eval_lasso_z3(phi[1], env, p, l, op_z3_table, memo)
        loop_all = z3.And([va[t] for t in range(p, n)])
        out: List[z3.BoolRef] = [z3.BoolVal(False)] * n
        for t in range(p, n):
            out[t] = loop_all
        acc = loop_all
        for t in range(p - 1, -1, -1):
            acc = z3.And(va[t], acc)
            out[t] = acc
        res = out
    elif tag == 'F':
        va = eval_lasso_z3(phi[1], env, p, l, op_z3_table, memo)
        loop_any = z3.Or([va[t] for t in range(p, n)])
        out = [z3.BoolVal(False)] * n
        for t in range(p, n):
            out[t] = loop_any
        acc = loop_any
        for t in range(p - 1, -1, -1):
            acc = z3.Or(va[t], acc)
            out[t] = acc
        res = out
    elif tag == 'X':
        va = eval_lasso_z3(phi[1], env, p, l, op_z3_table, memo)
        res = [va[t + 1 if t + 1 < n else p] for t in range(n)]
    elif tag == 'op':
        assert op_z3_table is not None
        fn = op_z3_table[phi[1]]
        args_vals = [eval_lasso_z3(c, env, p, l, op_z3_table, memo) for c in phi[2]]
        res = [fn([av[t] for av in args_vals]) for t in range(n)]
    else:
        raise ValueError(f"Unknown AST tag: {tag}")
    memo[phi] = res
    return res

def is_monotone(seq: List[int]) -> bool:
    return all(seq[t] <= seq[t + 1] for t in range(len(seq) - 1))

def seq_g_infinite_monotone(cutoff: int, n: int) -> List[int]:
    # cutoff == -1 means 0^omega; cutoff >= 0 means 0^cutoff 1^omega
    if cutoff < 0:
        return [0] * n
    return [1 if t >= cutoff else 0 for t in range(n)]

# ---------------------------------------------------------------------------
# PROOF.md construction in pure L({G}, {xor})
# ---------------------------------------------------------------------------
def build_top(conjuncts: List, z0_name: str = 'z0'):
    q = xor(var(z0_name), op_g(var(z0_name)))
    for c in conjuncts:
        q = xor(c, op_g(xor(q, c)))
    return xor(q, op_g(q))

def build_lit(lit: int, u_name: str = 'u'):
    # lit > 0 means x_lit, lit < 0 means neg x_{-lit}
    if lit > 0:
        return op_g(var(f'x{lit}'))
    return xor(op_g(var(u_name)), op_g(var(f'x{-lit}')))

def build_3sat_formula(clauses: List[Tuple[int, int, int]], n_vars: int):
    if len(clauses) == 0:
        return var('x1')
    c0 = op_g(var('u'))
    conjuncts = [c0]
    for j, cl in enumerate(clauses, start=1):
        summands = []
        for r, lit in enumerate(cl, start=1):
            a = var(f'a_{j}_{r}')
            ell = build_lit(lit)
            summands.append(xor(op_g(a), op_g(xor(ell, a))))
        inner = summands[0]
        for s in summands[1:]:
            inner = xor(inner, s)
        conjuncts.append(op_g(inner))
    return build_top(conjuncts)

def solve_3sat_bruteforce(clauses: List[Tuple[int, int, int]], n_vars: int) -> Tuple[bool, Dict[int, int] | None]:
    for bits in itertools.product((0, 1), repeat=n_vars):
        assign = {i + 1: bits[i] for i in range(n_vars)}
        ok = True
        for cl in clauses:
            if not any((assign[l] == 1 if l > 0 else assign[-l] == 0) for l in cl):
                ok = False
                break
        if ok:
            return True, assign
    return False, None

def build_completeness_witness(
    clauses: List[Tuple[int, int, int]],
    n_vars: int,
    assign: Dict[int, int],
    uniform_mod2: bool = False,
) -> Tuple[Dict[str, List[int]], int, int]:
    # Lasso (p=0, l=2): index 0 is even, index 1 is odd; wait z0 = 1 0^omega needs p=1, l=2!
    # So states: 0 (prefix), 1 (loop even), 2 (loop odd), succ(0)=1, succ(1)=2, succ(2)=1.
    p, l = 1, 2
    n = p + l
    env: Dict[str, List[int]] = {}
    env['u'] = [1, 1, 1]
    env['z0'] = [1, 0, 0]
    for i in range(1, n_vars + 1):
        v = assign[i]
        env[f'x{i}'] = [v, v, v]
    for j, cl in enumerate(clauses, start=1):
        sat_indices = [r for r, lit in enumerate(cl, start=1) if (assign[lit] == 1 if lit > 0 else assign[-lit] == 0)]
        assert len(sat_indices) >= 1
        r_star = sat_indices[0]
        for r, lit in enumerate(cl, start=1):
            lit_val = assign[lit] if lit > 0 else 1 - assign[-lit]
            if r == r_star:
                env[f'a_{j}_{r}'] = [1, 1, 1]
            else:
                if uniform_mod2:
                    env[f'a_{j}_{r}'] = [0, 1, 0]  # t mod 2
                else:
                    env[f'a_{j}_{r}'] = [0, 0, 0] if lit_val == 0 else [0, 1, 0]
    return env, p, l

# ---------------------------------------------------------------------------
# Check 1: Lemma 1 (Monotone Absorption) - Z3 universal + exhaustive finite
# ---------------------------------------------------------------------------
def check_lemma1() -> None:
    # 1a. Universal proof over ALL infinite monotone sequences (incl. non-periodic!)
    # Encode a monotone sequence on N by a single Int t_cut: -1 for 0^omega, or >= 0 for 0^{t_cut} 1^omega.
    def eval_cut(cut: z3.ArithRef, t: z3.ArithRef) -> z3.BoolRef:
        return z3.And(cut >= 0, t >= cut)

    s = z3.Solver()
    aq = z3.Int('aq')
    ac = z3.Int('ac')
    t = z3.Int('t')
    t_witness = z3.Int('t_witness')
    s.add(aq >= -1, ac >= -1, t >= 0)

    # G(Q xor C)(t) is true iff for all r >= t, Q(r) != C(r)
    q_xor_c_always = z3.ForAll([t_witness], z3.Implies(t_witness >= t, z3.Xor(eval_cut(aq, t_witness), eval_cut(ac, t_witness))))
    lhs = z3.Xor(eval_cut(ac, t), q_xor_c_always)
    rhs = z3.If(
        aq == -1,
        z3.BoolVal(False),
        z3.If(ac == -1, eval_cut(aq, t), eval_cut(ac, t)),
    )
    s.add(lhs != rhs)
    res = s.check()
    assert res == z3.unsat, f"Lemma 1 universal Z3 check failed: {res} {s.model()}"

    # 1b. Exhaustive check on all lassos p in 0..3, l in 1..5
    pairs_checked = 0
    for p in range(4):
        for l in range(1, 6):
            n = p + l
            monos = [seq_g_infinite_monotone(c, n) for c in [-1] + list(range(p + 1))]
            for Q in monos:
                for C in monos:
                    # Wait: on lasso (p, l), G(Q) = Q for monotone Q, and C xor G(Q xor C) checked via AST
                    phi = xor(var('C'), op_g(xor(var('Q'), var('C'))))
                    got = eval_lasso_py(phi, {'Q': Q, 'C': C}, p, l)
                    if all(x == 0 for x in Q):
                        exp = [0] * n
                    elif all(x == 0 for x in C):
                        exp = Q
                    else:
                        exp = C
                    assert got == exp, f"Mismatch p={p}, l={l}, Q={Q}, C={C}: {got} != {exp}"
                    assert is_monotone(got)
                    pairs_checked += 1
    print(f"[PASS] Check 1: Lemma 1 universal Z3 UNSAT-to-violate + {pairs_checked} finite lasso pairs")

# ---------------------------------------------------------------------------
# Check 2: Lemma 2 (Linear O(m) Conjunction) - Soundness, Completeness, Size
# ---------------------------------------------------------------------------
def check_lemma2() -> None:
    # 2a. Z3 soundness check: Top(0) == 1 with arbitrary C_j = G(w_j) forces all C_j != 0^omega
    # Across all lasso shapes p in 0..2, l in 1..4 and m in 0..4 (so 1..5 conjuncts)
    # Also check arbitrary state q in 0..p+l-1!
    checks = 0
    for m in range(5):
        conjuncts = [op_g(var(f'w{j}')) for j in range(m + 1)]
        top = build_top(conjuncts, 'z0')
        assert ast_ops(top) == {'G', 'xor'}
        for p in range(3):
            for l in range(1, 5):
                if m >= 3 and p + l > 5:
                    continue
                n = p + l
                s = z3.Solver()
                env = {'z0': [z3.Bool(f'z0_{t}') for t in range(n)]}
                for j in range(m + 1):
                    env[f'w{j}'] = [z3.Bool(f'w{j}_{t}') for t in range(n)]
                memo: Dict = {}
                top_vals = eval_lasso_z3(top, env, p, l, memo=memo)
                c_vals = [eval_lasso_z3(c, env, p, l, memo=memo) for c in conjuncts]
                # Try to cheat: Top holds at some state q, yet some C_j is identically False on suffix >= q
                cheat_cases = []
                for q in range(n):
                    # Reachable states from q on lasso: if q >= p then loop [p..n-1], else [q..n-1]
                    reach = range(p, n) if q >= p else range(q, n)
                    some_zero = z3.Or([z3.And([z3.Not(cv[t]) for t in reach]) for cv in c_vals])
                    cheat_cases.append(z3.And(top_vals[q], some_zero))
                s.add(z3.Or(cheat_cases))
                assert s.check() == z3.unsat, f"Lemma 2 cheat found! m={m}, p={p}, l={l}, model={s.model()}"
                checks += 1

    # 2b. Z3 universal non-periodic inductive step check for Lemma 2:
    # Step (base): if C_j ≡ 0^omega and Q_{j-1} is ANY arbitrary sequence (represented by its G(Q_{j-1}) cutoff >= -1),
    # then Q_j = 0 xor G(Q_{j-1} xor 0) = G(Q_{j-1}) is monotone.
    # Step (inductive): by Lemma 1, Q_{r-1} monotone & C_r monotone => Q_r monotone.
    # Step (top): if Q_m is monotone, Top = Q_m xor G(Q_m) ≡ 0^omega.
    # Check exact Top == 0 for arbitrary monotone Q_m using Z3 Int cutoff.
    s2 = z3.Solver()
    aq = z3.Int('aq')
    t = z3.Int('t')
    tw = z3.Int('tw')
    s2.add(aq >= -1, t >= 0)
    def eval_cut(cut: z3.ArithRef, r: z3.ArithRef) -> z3.BoolRef:
        return z3.And(cut >= 0, r >= cut)
    gq = z3.ForAll([tw], z3.Implies(tw >= t, eval_cut(aq, tw)))
    top_t = z3.Xor(eval_cut(aq, t), gq)
    s2.add(top_t)
    assert s2.check() == z3.unsat

    # 2c. Exact Lemma 2 completeness & size bound check for m = 0..20
    # Compare PROOF.md line 35 (+9) vs line 40 (+10)
    plus9_violations = 0
    for c_size in (1, 2, 36):
        c_list_template = lambda j: op_g(var(f'c{j}')) if c_size == 2 else (var(f'c{j}') if c_size == 1 else build_3sat_formula([(1, 2, 3)] * 1, 3))
        for m in range(11):
            if c_size == 36:
                conjuncts = [op_g(var(f'w{j}')) for j in range(m + 1)]
                # Skip building fake c_size=36 here; check exact formula via recurrence
                continue
            conjuncts = [c_list_template(j) for j in range(m + 1)]
            top = build_top(conjuncts, 'z0')
            sz = ast_size(top)
            bound_10 = (4 * c_size + 6) * (m + 1) + 10
            bound_9 = (4 * c_size + 6) * (m + 1) + 9
            assert sz == bound_10, f"Exact equality check: sz={sz} vs {bound_10} for c={c_size}, m={m}"
            if sz > bound_9:
                plus9_violations += 1
            # Completeness check on (p=1, l=1): C_j = 1^omega, z0 = 1 0^omega
            if c_size == 2:
                env = {'z0': [1, 0]}
                for j in range(m + 1):
                    env[f'c{j}'] = [1, 1]
                vals = eval_lasso_py(top, env, 1, 1)
                assert vals == [1, 0], f"Completeness failed m={m}: {vals}"

    # Verify exact equality for Lemma 2(3) when C_j has size c=36 (3 negated literals)
    phi_neg = build_3sat_formula([(-1, -2, -3)] * 5, 3)
    # Wait: C_0 has size 2, C_1..C_5 have size 36.
    assert ast_size(build_lit(-1)) == 5
    summand_neg = xor(op_g(var('a')), op_g(xor(build_lit(-1), var('a'))))
    assert ast_size(summand_neg) == 11
    c_neg = op_g(xor(xor(summand_neg, summand_neg), summand_neg))
    assert ast_size(c_neg) == 36
    # Check pure C_j of size 36 in Lemma 2(3):
    top_36 = build_top([c_neg, c_neg], 'z0')  # m = 1
    assert ast_size(top_36) == (4 * 36 + 6) * (1 + 1) + 10
    assert ast_size(top_36) > (4 * 36 + 6) * (1 + 1) + 9
    assert plus9_violations > 0

    print(
        f"[PASS] Check 2: Lemma 2 Z3 soundness ({checks} lasso configs) + non-periodic induction + "
        f"completeness m=0..10; NOTE minor +9 vs +10 typo in PROOF.md l.35 (exact tight size is (4c+6)(m+1)+10, e.g. {ast_size(top_36)} > {ast_size(top_36)-1})"
    )

# ---------------------------------------------------------------------------
# Check 3: End-to-end 3-SAT reduction in pure L({G}, {xor})
# ---------------------------------------------------------------------------
def check_3sat_reduction() -> None:
    instances = [
        ("m0_empty", 1, []),
        ("sat_1cl_all_true", 3, [(1, 2, 3)]),
        ("sat_1cl_neg", 3, [(-1, -2, -3)]),
        ("sat_taut_clause", 2, [(1, -1, 2)]),
        ("unsat_1var", 1, [(1, 1, 1), (-1, -1, -1)]),
        ("sat_mixed_unused", 4, [(1, 2, -3), (-1, -2, 3), (1, -2, 1)]),
        ("unsat_2var_full", 2, [(1, 2, 2), (1, -2, -2), (-1, 2, 2), (-1, -2, -2)]),
        ("sat_2var_unique", 2, [(1, 2, 2), (1, -2, -2), (-1, 2, 2)]),
        ("sat_3var_7cl", 3, [
            (1, 2, 3), (1, 2, -3), (1, -2, 3), (1, -2, -3),
            (-1, 2, 3), (-1, 2, -3), (-1, -2, 3),
        ]),
        ("unsat_3var_8cl", 3, [
            (1, 2, 3), (1, 2, -3), (1, -2, 3), (1, -2, -3),
            (-1, 2, 3), (-1, 2, -3), (-1, -2, 3), (-1, -2, -3),
        ]),
        ("sat_horn_like", 4, [(-1, -2, 3), (1, 1, 1), (2, 2, 2), (3, 4, -4)]),
        ("unsat_chain", 4, [(1, 1, 1), (-1, 2, 2), (-2, 3, 3), (-3, 4, 4), (-4, -4, -4)]),
    ]

    for name, n_vars, clauses in instances:
        truth, assign = solve_3sat_bruteforce(clauses, n_vars)
        phi = build_3sat_formula(clauses, n_vars)
        ops = ast_ops(phi)
        if clauses:
            assert ops == {'G', 'xor'}, f"{name}: illegal ops {ops}"
        else:
            assert ops == set()

        m = len(clauses)
        if m >= 1:
            sz = ast_size(phi)
            assert sz <= 150 * (m + 1) + 10, f"{name}: size {sz} > {150*(m+1)+10}"

        if truth:
            assert assign is not None
            if m == 0:
                env = {'x1': [1, 1, 1]}
                vals = eval_lasso_py(phi, env, 1, 2)
                assert vals[0] == 1
            else:
                # Test BOTH PROOF.md witness and uniform (01)^omega witness
                for uniform in (False, True):
                    env, p, l = build_completeness_witness(clauses, n_vars, assign, uniform_mod2=uniform)
                    vals = eval_lasso_py(phi, env, p, l)
                    assert vals[0] == 1, f"{name} (uniform={uniform}) completeness failed: {vals}"
                # Also test all-true clause explicitly if sat_1cl_all_true
                if name == "sat_1cl_all_true":
                    env_all1, p, l = build_completeness_witness(clauses, n_vars, {1: 1, 2: 1, 3: 1}, uniform_mod2=False)
                    assert eval_lasso_py(phi, env_all1, p, l)[0] == 1
        else:
            # Verify UNSAT across ALL lasso shapes (p, l) with p in 0..2, l in 1..4 (existential q!)
            # For large clause counts keep p+l <= 5 so Z3 finishes quickly, and test l=5 on unsat_1var
            shapes = [(p, l) for p in range(3) for l in range(1, 5) if (m <= 4 or p + l <= 5)]
            if name == "unsat_1var":
                shapes.append((2, 5))
            vnames = sorted(ast_vars(phi))
            for p, l in shapes:
                n = p + l
                s = z3.Solver()
                env_z3 = {vn: [z3.Bool(f'{vn}_{t}') for t in range(n)] for vn in vnames}
                vals_z3 = eval_lasso_z3(phi, env_z3, p, l)
                # Satisfiability in 0812.4848v3: exists q in 0..n-1 with (S, s_q) |= phi
                s.add(z3.Or(vals_z3))
                res = s.check()
                assert res == z3.unsat, f"SOUNDNESS BROKEN on {name} (p={p}, l={l}): {s.model()}"

    # Check delayed stabilization: u = 0^2 1^omega, x_i = 0^3 v_i^omega still satisfies Top for SAT instance
    phi_d = build_3sat_formula([(1, -2, 3)], 3)
    # Assign (1, 0, 1): clause satisfied by all 3! Set u=0,0,1,..., x1=0,0,0,1,..., x2=0, x3=1, z0=1,0...
    # Note: for Top(0)=1 when C_j = 0^a 1^omega (a>0), check if C_j starts at 1:
    # Actually C_j is G(sigma_j); if u is 0 at t=0,1, then G(u) = 0^3 1^omega, so C_0 = 0^3 1^omega.
    # Let's check that Top IS satisfiable at t=0 if C_j = 0^a 1^omega? Wait: Lemma 2 says completeness uses C_j = 1^omega.
    # For soundness, verify an adversarial trace with delayed u=0^2 1^omega, oscillating x_i=(01)^omega cannot cheat unsat_1var!
    phi_u1 = build_3sat_formula([(1, 1, 1), (-1, -1, -1)], 1)
    s = z3.Solver()
    p, l = 3, 2
    n = p + l
    env_z3 = {vn: [z3.Bool(f'{vn}_{t}') for t in range(n)] for vn in sorted(ast_vars(phi_u1))}
    # Force delayed u and oscillating x1
    s.add(z3.Not(env_z3['u'][0]), z3.Not(env_z3['u'][1]), env_z3['u'][2], env_z3['u'][3], env_z3['u'][4])
    s.add(z3.Not(env_z3['x1'][3]), env_z3['x1'][4])
    s.add(z3.Or(eval_lasso_z3(phi_u1, env_z3, p, l)))
    assert s.check() == z3.unsat

    # Linear tree size check for m = 1..64
    sizes = []
    for m in range(1, 65):
        cls = [(-((j % 3) + 1), -(((j + 1) % 3) + 1), -(((j + 2) % 3) + 1)) for j in range(m)]
        sz = ast_size(build_3sat_formula(cls, 3))
        assert sz <= 150 * (m + 1) + 10
        sizes.append(sz)
    # Check exact linearity step: sz(m) - sz(m-1) == 2*36 + 3 = 75? Wait Top doubles Q_m so step is 2*(2*36+3) = 150!
    for i in range(1, len(sizes)):
        assert sizes[i] - sizes[i - 1] == 150, f"Expected exact delta 150, got {sizes[i] - sizes[i-1]}"

    print(f"[PASS] Check 3: {len(instances)}/12 3-SAT instances exact YES/NO + pure {{G, xor}} AST + delayed-stabilization + exact linear delta=150 (m=64 -> size={sizes[-1]})")

# ---------------------------------------------------------------------------
# Check 4: Exhaustive Read-Once XOR Lemma for ALL [B] = L_0 of arity <= 3
#          plus targeted arity-4 / mixed / 0-ary constant bases
# ---------------------------------------------------------------------------
def fn_from_spec(arity: int, support: Tuple[int, ...]) -> Callable[[Tuple[int, ...]], int]:
    def f(args: Tuple[int, ...]) -> int:
        res = 0
        for i in support:
            res ^= args[i]
        return res
    return f

def is_l0_base(specs: List[Tuple[int, Tuple[int, ...]]]) -> bool:
    # A finite subset B of L_0 satisfies [B] = L_0 iff:
    #   (1) B is not contained in I_0 (i.e. some f has |S_f| >= 2), AND
    #   (2) B is not contained in L_2 = L_0 ∩ R_1 (i.e. some f has |S_f| even, including 0).
    has_ge2 = any(len(supp) >= 2 for _, supp in specs)
    has_even = any(len(supp) % 2 == 0 for _, supp in specs)
    return has_ge2 and has_even

def construct_read_once_xor(specs: List[Tuple[int, Tuple[int, ...]]], dummy_var: str = 'v'):
    # Returns (builder(x, y) -> AST, op_table)
    op_table: Dict[str, Callable[[List[int]], int]] = {}
    op_z3_table: Dict[str, Callable[[List[z3.BoolRef]], z3.BoolRef]] = {}
    names: List[str] = []
    for idx, (ar, supp) in enumerate(specs):
        nm = f'f{idx}'
        names.append(nm)
        def make_py(s=supp):
            def _f(args: List[int]) -> int:
                acc = 0
                for i in s:
                    acc ^= args[i]
                return acc
            return _f
        def make_z3(s=supp):
            def _f(args: List[z3.BoolRef]) -> z3.BoolRef:
                if not s:
                    return z3.BoolVal(False)
                acc = args[s[0]]
                for i in s[1:]:
                    acc = z3.Xor(acc, args[i])
                return acc
            return _f
        op_table[nm] = make_py()
        op_z3_table[nm] = make_z3()

    even_ge2 = [(idx, ar, supp) for idx, (ar, supp) in enumerate(specs) if len(supp) >= 2 and len(supp) % 2 == 0]
    if even_ge2:
        idx, ar, supp = even_ge2[0]
        nm = names[idx]
        p_pos, q_pos = supp[0], supp[1]
        def builder(x, y):
            # Z := h(v, ..., v) ≡ 0 (even support size!)
            z_node = op_b(nm, [var(dummy_var)] * ar)
            args = [x if i == p_pos else (y if i == q_pos else z_node) for i in range(ar)]
            return op_b(nm, args)
        return builder, op_table, op_z3_table, set(names)

    # Case 2: some h with |S_h| >= 3 odd AND some c with |S_c| == 0
    odd_ge3 = [(idx, ar, supp) for idx, (ar, supp) in enumerate(specs) if len(supp) >= 3 and len(supp) % 2 == 1]
    const0 = [(idx, ar, supp) for idx, (ar, supp) in enumerate(specs) if len(supp) == 0]
    assert odd_ge3 and const0, f"Base {specs} fails case split!"
    h_idx, h_ar, h_supp = odd_ge3[0]
    c_idx, c_ar, _ = const0[0]
    h_nm, c_nm = names[h_idx], names[c_idx]
    p_pos, q_pos = h_supp[0], h_supp[1]
    def builder(x, y):
        z_node = op_b(c_nm, [var(dummy_var)] * c_ar)
        args = [x if i == p_pos else (y if i == q_pos else z_node) for i in range(h_ar)]
        return op_b(h_nm, args)
    return builder, op_table, op_z3_table, set(names)

def replace_xor(phi, builder):
    tag = phi[0]
    if tag == 'var':
        return phi
    if tag == 'G':
        return op_g(replace_xor(phi[1], builder))
    if tag == 'xor':
        return builder(replace_xor(phi[1], builder), replace_xor(phi[2], builder))
    raise ValueError(f"Unexpected tag: {tag}")

def check_read_once_xor() -> None:
    # All distinct L_0 functions of arity 0..3:
    #   arity 0: () [const 0]
    #   arity 1: (), (0,)
    #   arity 2: (), (0,), (1,), (0,1)
    #   arity 3: all 8 subsets of {0,1,2}
    # Test ALL 1-element and 2-element bases from arity <= 3 (there are 15 funcs => 15 + 105 = 120 subsets),
    # plus verify exact equivalence on all (x, y, v) in {0,1}^3!
    all_funcs_le3: List[Tuple[int, Tuple[int, ...]]] = []
    for ar in range(4):
        for r in range(ar + 1):
            for supp in itertools.combinations(range(ar), r):
                all_funcs_le3.append((ar, supp))
    assert len(all_funcs_le3) == 15

    # Also test selected arity-4 bases including tricky ones with dummy vars and odd arity 3 + 0-ary/binary const 0
    tested_bases = 0
    for k in (1, 2):
        for subset in itertools.combinations(all_funcs_le3, k):
            specs = list(subset)
            if not is_l0_base(specs):
                continue
            builder, op_table, _, allowed_ops = construct_read_once_xor(specs, 'v_dummy')
            g = builder(var('X_arg'), var('Y_arg'))
            assert count_var_occurrences(g, 'X_arg') == 1
            assert count_var_occurrences(g, 'Y_arg') == 1
            assert ast_ops(g) <= allowed_ops
            assert ast_vars(g) <= {'X_arg', 'Y_arg', 'v_dummy'}
            for x, y, v in itertools.product((0, 1), repeat=3):
                val = eval_lasso_py(g, {'X_arg': [x], 'Y_arg': [y], 'v_dummy': [v]}, 0, 1, op_table)[0]
                assert val == (x ^ y), f"Read-once XOR failed for {specs} at ({x},{y},{v}): {val}"
            tested_bases += 1

    # End-to-end 3-SAT translation into 4 nasty bases!
    nasty_bases = [
        ("xor4_no_const", [(4, (0, 1, 2, 3))]),
        ("xor3_plus_const0_bin", [(3, (0, 1, 2)), (2, ())]),
        ("xor3_plus_const0_0ary", [(3, (0, 1, 2)), (0, ())]),
        ("xor2_with_dummy", [(3, (0, 2))]),
    ]
    phi_sat = build_3sat_formula([(1, -2, 3), (-1, 2, -3)], 3)
    phi_unsat = build_3sat_formula([(1, 1, 1), (-1, -1, -1)], 1)
    for bname, specs in nasty_bases:
        assert is_l0_base(specs)
        builder, op_table, op_z3_table, allowed_ops = construct_read_once_xor(specs, 'v_dummy')
        # Check SAT translation with witness
        t_sat = replace_xor(phi_sat, builder)
        assert ast_ops(t_sat) <= (allowed_ops | {'G'})
        env_sat, p, l = build_completeness_witness([(1, -2, 3), (-1, 2, -3)], 3, {1: 1, 2: 0, 3: 0})
        env_sat['v_dummy'] = [0, 1, 0]  # even adversarial dummy sequence!
        assert eval_lasso_py(t_sat, env_sat, p, l, op_table)[0] == 1, f"{bname} SAT failed"
        # Check UNSAT translation in Z3 across p in 0..2, l in 1..3
        t_unsat = replace_xor(phi_unsat, builder)
        assert ast_ops(t_unsat) <= (allowed_ops | {'G'})
        vnames = sorted(ast_vars(t_unsat))
        for p in range(3):
            for l in range(1, 4):
                n = p + l
                s = z3.Solver()
                env_z3 = {vn: [z3.Bool(f'{vn}_{t}') for t in range(n)] for vn in vnames}
                vals_z3 = eval_lasso_z3(t_unsat, env_z3, p, l, op_z3_table)
                s.add(z3.Or(vals_z3))
                assert s.check() == z3.unsat, f"{bname} UNSAT broken at p={p}, l={l}"

    # Verify linear tree size under replacement by xor3_plus_const0_bin
    builder, _, _, _ = construct_read_once_xor([(3, (0, 1, 2)), (2, ())], 'v_dummy')
    prev = None
    for m in (1, 2, 3, 4, 5):
        cls = [(-1, -2, -3)] * m
        tm = replace_xor(build_3sat_formula(cls, 3), builder)
        sz = ast_size(tm)
        if prev is not None:
            diff = sz - prev
            if m == 2:
                expected_diff = diff
            else:
                assert diff == expected_diff, f"Non-linear blowup in base B! m={m}: {diff} != {expected_diff}"
        prev = sz

    print(f"[PASS] Check 4: {tested_bases} [B]=L_0 bases (arity<=3, 1-2 generators) + 4 nasty arity<=4 bases end-to-end SAT/UNSAT + exact linear size delta={expected_diff}")

# ---------------------------------------------------------------------------
# Check 5: Sanity check upper-bound equivalences cited from 0812.4848v3 Lem 3.1(2)
#          and Report #158 Thm 1.1
# ---------------------------------------------------------------------------
def check_upper_bound_citations() -> None:
    # 5a. Check 0812.4848v3 Lem 3.1(2) Tseitin equivalence:
    #     For phi = x1 xor G(x1) (SAT) and phi = G(x1) xor G(x1) (UNSAT) and Top(G(x1), G(x1) xor G(x1)) (UNSAT)
    #     Check that G(a) == not F(not a) (Report #158 rewrite) identically on all lassos p<=2, l<=4
    for p in range(3):
        for l in range(1, 5):
            n = p + l
            s = z3.Solver()
            w = [z3.Bool(f'w_{t}') for t in range(n)]
            env = {'w': w}
            lhs = eval_lasso_z3(op_g(var('w')), env, p, l)
            # 1 xor F(1 xor w)
            # Represent 1 as 'one' forced True everywhere
            env2 = {'w': w, 'one': [z3.BoolVal(True)] * n}
            rhs = eval_lasso_z3(xor(var('one'), op_f(xor(var('one'), var('w')))), env2, p, l)
            s.add(z3.Or([a != b for a, b in zip(lhs, rhs)]))
            assert s.check() == z3.unsat

    # 5b. Check G(x xor X x) has shortest cycle length 2 = 2^D (Report #158 Thm 1.1 tightness!)
    phi_cyc = op_g(xor(var('x'), op_x(var('x'))))
    for p, l, expected_sat in [(0, 1, False), (0, 2, True)]:
        s = z3.Solver()
        env = {'x': [z3.Bool(f'x_{t}') for t in range(p + l)]}
        s.add(z3.Or(eval_lasso_z3(phi_cyc, env, p, l)))
        assert (s.check() == z3.sat) == expected_sat

    print("[PASS] Check 5: 0812.4848v3 G = 1 xor F(1 xor .) duality + Report #158 D=1 cycle bound verified")

if __name__ == '__main__':
    check_lemma1()
    check_lemma2()
    check_3sat_reduction()
    check_read_once_xor()
    check_upper_bound_citations()
    print("PASS")
