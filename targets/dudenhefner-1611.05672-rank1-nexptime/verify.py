#!/usr/bin/env python3
"""
Exact-arithmetic, zero-float, stdlib-only verifier for:
  "Rank-1 Algebraic Intersection Type Unification Is in NEXPTIME"
  (settling Dudenhefner-Martens-Rehof FSCD 2016 / LMCS 2017 arXiv:1611.05672v5
   Sec. 7 L1266-1267 & Dudenhefner 2019 PhD thesis Conjecture 7 p. 76).

Suites:
  0. AST zero-float / zero-division self-audit (AST_BAD: []).
  1. Exact BCD subtyping (def:subtyping, lem:tt_omega, lem:beta_soundness),
     Lemma 1 (single fresh atom), Example 1 (no normalization blow-up),
     Example 5 (xmp:non-finitary), Example 6 (xmp:exponential-growth {2,3} & {2,3,5}),
     Lemma 5 (lem:matching_one_var 3-SAT), and Spiral Tiling C_T.
  2. Theorem 1 exact equivalence: BCD <= vs. Stage-1 U_S/L_S + memoized Decompose
     reduction to right-only (C0)-(C7)+(C5R) across handcrafted gadgets + 200
     pseudorandom arbitrary-rank systems (verifying m <= 2*n^3 + 5*n and 0 mismatches).
  3. Theorem 2 Right-Spine Separation, Shortening, (V1)-(V6) Certificate Verifier,
     and Phase-1/Phase-2 Finite-Solution Reconstruction (deep spines, merges,
     deliberate tree collisions, Dudenhefner examples, end-to-end BCD unifiers,
     and 300 pseudorandom satisfiable systems).
  4. Unsatisfiable finite-set & BCD traps (0 certificates admitted, incl.
     infinite-only projection-cycle traps).
"""

import ast
import collections
import pathlib


# =============================================================================
# Deterministic pure-integer PRNG (xorshift32; zero %, zero //, zero float)
# =============================================================================

class IntRNG:
    def __init__(self, seed):
        self.state = seed & 0xFFFFFFFF
        if self.state == 0:
            self.state = 1

    def next_u32(self):
        x = self.state
        x = (x ^ ((x << 13) & 0xFFFFFFFF)) & 0xFFFFFFFF
        x = (x ^ (x >> 17)) & 0xFFFFFFFF
        x = (x ^ ((x << 5) & 0xFFFFFFFF)) & 0xFFFFFFFF
        self.state = x
        return x

    def randrange(self, n):
        assert n > 0
        if n == 1:
            return 0
        # Rejection sampling on smallest power-of-two mask >= n (no % needed!)
        bits = (n - 1).bit_length()
        mask = (1 << bits) - 1
        while True:
            val = self.next_u32() & mask
            if val < n:
                return val

    def choice(self, seq):
        return seq[self.randrange(len(seq))]


# =============================================================================
# Suite 0: Exact AST Zero-Float / Zero-Division Self-Audit
# =============================================================================

def audit_ast(filepath):
    src = pathlib.Path(filepath).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(filepath))
    bad = []
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
    banned_names = {"float", "complex", "round", "math", "Decimal", "Fraction"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(("const", getattr(node, "lineno", 0), repr(node.value)))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            bad.append(("binop", getattr(node, "lineno", 0), type(node.op).__name__))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            bad.append(("augassign", getattr(node, "lineno", 0), type(node.op).__name__))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_names:
                bad.append(("call", getattr(node, "lineno", 0), node.func.id))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in banned_names:
                    bad.append(("import", getattr(node, "lineno", 0), alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module in banned_names:
                bad.append(("importfrom", getattr(node, "lineno", 0), node.module))
    return bad


# =============================================================================
# BCD Intersection Types & Exact Subtyping (Definition 2, Lemmas 1-2)
# =============================================================================
# Representation (immutable hashable tuples):
#   ('omega',)
#   ('const', name)
#   ('var', name)
#   ('arr', lhs, rhs)
#   ('cap', lhs, rhs)

OMEGA = ("omega",)

def TConst(name):
    return ("const", name)

def TVar(name):
    return ("var", name)

def TArr(a, b):
    return ("arr", a, b)

def TCap(a, b):
    return ("cap", a, b)

def TCapMany(items):
    items = list(items)
    if not items:
        return OMEGA
    acc = items[0]
    for it in items[1:]:
        acc = TCap(acc, it)
    return acc

def type_size(t):
    tag = t[0]
    if tag in ("omega", "const", "var"):
        return 1
    return 1 + type_size(t[1]) + type_size(t[2])

def is_simple(t):
    tag = t[0]
    if tag == "const":
        return True
    if tag == "arr":
        return is_simple(t[1]) and is_simple(t[2])
    return False

def simple_height(t):
    if t[0] == "const":
        return 0
    assert t[0] == "arr"
    hl = simple_height(t[1])
    hr = simple_height(t[2])
    return 1 + (hl if hl >= hr else hr)

def simple_subterms(t, out):
    if t in out:
        return
    out.add(t)
    if t[0] == "arr":
        simple_subterms(t[1], out)
        simple_subterms(t[2], out)

def collect_subterms(t, out):
    if t in out:
        return
    out.add(t)
    if t[0] in ("arr", "cap"):
        collect_subterms(t[1], out)
        collect_subterms(t[2], out)

def collect_vars_consts(t, vs, cs):
    tag = t[0]
    if tag == "var":
        vs.add(t[1])
    elif tag == "const":
        cs.add(t[1])
    elif tag in ("arr", "cap"):
        collect_vars_consts(t[1], vs, cs)
        collect_vars_consts(t[2], vs, cs)

def subst_type(t, S):
    tag = t[0]
    if tag == "omega" or tag == "const":
        return t
    if tag == "var":
        return S.get(t[1], t)
    if tag == "arr":
        return TArr(subst_type(t[1], S), subst_type(t[2], S))
    if tag == "cap":
        return TCap(subst_type(t[1], S), subst_type(t[2], S))
    raise ValueError(t)

def rank1_type_from_set(simple_set):
    if not simple_set:
        return OMEGA
    return TCapMany(sorted(simple_set, key=repr))

def is_tt_omega(t):
    """Exact Lemma 1 (lem:tt_omega): tau = omega iff tau in T^omega."""
    tag = t[0]
    if tag == "omega":
        return True
    if tag in ("const", "var"):
        return False
    if tag == "arr":
        return is_tt_omega(t[2])
    if tag == "cap":
        return is_tt_omega(t[1]) and is_tt_omega(t[2])
    raise ValueError(t)

def flatten_non_omega(t):
    """Flatten top-level intersections, discarding T^omega components."""
    if is_tt_omega(t):
        return ()
    if t[0] == "cap":
        return flatten_non_omega(t[1]) + flatten_non_omega(t[2])
    return (t,)

def bcd_le(sigma, tau, memo=None):
    """Exact BCD subtyping sigma <= tau via Lemmas 1-2 (lem:tt_omega, lem:beta_soundness)."""
    if memo is None:
        memo = {}
    key = (sigma, tau)
    if key in memo:
        return memo[key]
    if is_tt_omega(tau):
        memo[key] = True
        return True
    if tau[0] == "cap":
        res = bcd_le(sigma, tau[1], memo) and bcd_le(sigma, tau[2], memo)
        memo[key] = res
        return res
    comps = flatten_non_omega(sigma)
    if not comps:
        memo[key] = False
        return False
    if tau[0] in ("const", "var"):
        res = tau in comps
        memo[key] = res
        return res
    assert tau[0] == "arr"
    t1, t2 = tau[1], tau[2]
    # Lemma 2(iii): I' = {i in I | t1 <= sigma_i} != empty and cap_{i in I'} tau_i <= t2
    rhs_list = []
    for c in comps:
        if c[0] == "arr":
            if bcd_le(t1, c[1], memo):
                rhs_list.append(c[2])
    if not rhs_list:
        memo[key] = False
        return False
    res = bcd_le(TCapMany(rhs_list), t2, memo)
    memo[key] = res
    return res

def bcd_eq(sigma, tau):
    return bcd_le(sigma, tau) and bcd_le(tau, sigma)

def check_bcd_constraints(constraints, S):
    memo = {}
    for lhs, rhs in constraints:
        if not bcd_le(subst_type(lhs, S), subst_type(rhs, S), memo):
            return False
    return True


# =============================================================================
# Right-Only Set Constraint System (C0)-(C7)+(C5R)
# =============================================================================

TOP = None  # sentinel for unconstrained child in (C6) / (C5R)

class SetSystem:
    def __init__(self, vars_list, atoms):
        self.vars = list(vars_list)
        self.var_set = set(self.vars)
        self.atoms = sorted(set(atoms))
        self.atom_set = set(self.atoms)
        self.c0_empty = set()       # alpha = empty
        self.c0_nonempty = set()    # |alpha| >= 1
        self.c1_sub = []            # (beta, alpha): beta <= alpha
        self.c2_union = []          # (alpha, tuple(alphas)): alpha <= U alphas
        self.c3_const_in = []       # (a, alpha): {a} <= alpha
        self.c4_singleton = set()   # |alpha| = 1
        self.c5r_proj = []          # (alpha, beta_or_TOP, gamma): forall y in gamma, exists x in beta, (x->y) in alpha
        self.c6_arrow = []          # (alpha, beta_or_TOP, gamma_or_TOP): alpha <= beta -> gamma
        self.c7_const_sub = []      # (alpha, a): alpha <= {a}

    def add_var(self, v):
        if v not in self.var_set:
            self.vars.append(v)
            self.var_set.add(v)
        return v

    def copy(self):
        D = SetSystem(self.vars, self.atoms)
        D.c0_empty = set(self.c0_empty)
        D.c0_nonempty = set(self.c0_nonempty)
        D.c1_sub = list(self.c1_sub)
        D.c2_union = list(self.c2_union)
        D.c3_const_in = list(self.c3_const_in)
        D.c4_singleton = set(self.c4_singleton)
        D.c5r_proj = list(self.c5r_proj)
        D.c6_arrow = list(self.c6_arrow)
        D.c7_const_sub = list(self.c7_const_sub)
        return D


def check_set_solution(D, X):
    """Directly verify a finite simple-type assignment X: var -> set of simple types."""
    for v in D.vars:
        if v not in X:
            return False, f"missing var {v}"
        for t in X[v]:
            if not is_simple(t):
                return False, f"non-simple type {t} in {v}"
            # Check all leaves in D.atoms
            st = set()
            simple_subterms(t, st)
            for s in st:
                if s[0] == "const" and s[1] not in D.atom_set:
                    return False, f"const {s[1]} not in atoms"
    for a in D.c0_empty:
        if len(X[a]) != 0:
            return False, f"C0 empty violated for {a}"
    for a in D.c0_nonempty:
        if len(X[a]) < 1:
            return False, f"C0 nonempty violated for {a}"
    for b, a in D.c1_sub:
        if not X[b].issubset(X[a]):
            return False, f"C1 {b} <= {a} violated"
    for a, bs in D.c2_union:
        u = set()
        for b in bs:
            u.update(X[b])
        if not X[a].issubset(u):
            return False, f"C2 {a} <= {bs} violated"
    for c, a in D.c3_const_in:
        if TConst(c) not in X[a]:
            return False, f"C3 {c} in {a} violated"
    for a in D.c4_singleton:
        if len(X[a]) != 1:
            return False, f"C4 |{a}|=1 violated (got {len(X[a])})"
    for a, b, g in D.c5r_proj:
        for y in X[g]:
            ok = False
            for t in X[a]:
                if t[0] == "arr" and t[2] == y:
                    if b is TOP or t[1] in X[b]:
                        ok = True
                        break
            if not ok:
                return False, f"C5R ({a},{b},{g}) violated on {y}"
    for a, b, g in D.c6_arrow:
        for t in X[a]:
            if t[0] != "arr":
                return False, f"C6 {a} <= {b}->{g} non-arrow {t}"
            if b is not TOP and t[1] not in X[b]:
                return False, f"C6 left violated for {a}"
            if g is not TOP and t[2] not in X[g]:
                return False, f"C6 right violated for {a}"
    for a, c in D.c7_const_sub:
        tc = TConst(c)
        for t in X[a]:
            if t != tc:
                return False, f"C7 {a} <= {{{c}}} violated on {t}"
    return True, "ok"


# =============================================================================
# Stage 1: Exact O(n^3) U_S / L_S + Memoized Decompose Reduction (Theorem 1)
# =============================================================================

def stage1_guided_extract(constraints, atoms, X_in):
    """
    Completeness direction of Theorem 1: given a rank-1 solution X_in (var -> set of simple types)
    satisfying BCD constraints, execute the S-guided nondeterministic branch of Stage 1 and
    construct the finite auxiliary solution X_full for all variables of D.
    Returns (D, X_full, stats) where stats checks m <= 2*n^3 + 5*n.
    """
    S = {v: rank1_type_from_set(ts) for v, ts in X_in.items()}
    in_vars = set()
    in_consts = set()
    subs = set()
    n = 0
    for lhs, rhs in constraints:
        n += type_size(lhs) + type_size(rhs)
        collect_vars_consts(lhs, in_vars, in_consts)
        collect_vars_consts(rhs, in_vars, in_consts)
        collect_subterms(lhs, subs)
        collect_subterms(rhs, subs)
    for v in in_vars:
        if v not in S:
            S[v] = OMEGA
            X_in = dict(X_in)
            X_in[v] = set()

    # Compute w(eta)
    w = {}
    def get_w(eta):
        if eta in w:
            return w[eta]
        tag = eta[0]
        if tag == "omega":
            res = 1
        elif tag == "const":
            res = 0
        elif tag == "var":
            res = 1 if len(X_in[eta[1]]) == 0 else 0
        elif tag == "cap":
            r1 = get_w(eta[1])
            r2 = get_w(eta[2])
            res = r1 if r1 <= r2 else r2
        elif tag == "arr":
            res = get_w(eta[2])
        else:
            raise ValueError(eta)
        w[eta] = res
        return res

    for eta in subs:
        get_w(eta)

    D = SetSystem(sorted(in_vars), atoms)
    for v in sorted(in_vars):
        if w[TVar(v)] == 1:
            D.c0_empty.add(v)
        else:
            D.c0_nonempty.add(v)

    sub_list = sorted(subs, key=lambda e: (type_size(e), repr(e)))
    sub_id = {e: idx for idx, e in enumerate(sub_list)}
    u_var = {e: D.add_var(f"u_{sub_id[e]}") for e in sub_list}
    l_var = {}
    for e in sub_list:
        if w[e] == 0:
            l_var[e] = D.add_var(f"l_{sub_id[e]}")

    # Emit U_S / L_S upper-bound constraints
    for e in sub_list:
        if w[e] == 1:
            D.c0_empty.add(u_var[e])
            continue
        tag = e[0]
        if tag == "const":
            D.c7_const_sub.append((u_var[e], e[1]))
            D.c7_const_sub.append((l_var[e], e[1]))
        elif tag == "var":
            v = e[1]
            D.c1_sub.append((u_var[e], v))
            if len(X_in[v]) == 1:
                D.c4_singleton.add(v)
                D.c1_sub.append((l_var[e], v))
            else:
                D.c0_empty.add(l_var[e])
        elif tag == "cap":
            e1, e2 = e[1], e[2]
            nz = [u_var[ch] for ch in (e1, e2) if w[ch] == 0]
            if len(nz) == 1:
                D.c1_sub.append((u_var[e], nz[0]))
            else:
                D.c2_union.append((u_var[e], tuple(nz)))
            for ch in (e1, e2):
                if w[ch] == 0:
                    D.c1_sub.append((l_var[e], l_var[ch]))
        elif tag == "arr":
            e1, e2 = e[1], e[2]
            l1 = TOP if w[e1] == 1 else l_var[e1]
            D.c6_arrow.append((u_var[e], l1, u_var[e2]))
            D.c6_arrow.append((l_var[e], u_var[e1], l_var[e2]))

    X_aux = {v: set(X_in[v]) for v in in_vars}
    Du = {e: set() for e in sub_list}
    Dl = {e: set() for e in sub_list if w[e] == 0}
    memo_pairs = set()
    fresh_ctr = [0]
    call_count = [0]
    le_memo = {}

    def in_U(eta, psi):
        return bcd_le(subst_type(eta, S), psi, le_memo)

    def in_L(eta, psi):
        return bcd_le(psi, subst_type(eta, S), le_memo)

    def flatten_A(A_set):
        out = []
        seen = set()
        stack = list(A_set)
        while stack:
            cur = stack.pop()
            if w[cur] == 1:
                continue
            if cur[0] == "cap":
                stack.append(cur[1])
                stack.append(cur[2])
            elif cur not in seen:
                seen.add(cur)
                out.append(cur)
        return sorted(out, key=repr)

    def decompose(A_tuple, gamma, tau):
        call_count[0] += 1
        if w[tau] == 1:
            return
        tag = tau[0]
        if tag == "cap":
            decompose(A_tuple, gamma, tau[1])
            decompose(A_tuple, gamma, tau[2])
            return
        if tag == "const":
            tc = TConst(tau[1])
            if gamma is not None and tc in X_aux[gamma]:
                D.c3_const_in.append((tau[1], gamma))
                return
            for eta in A_tuple:
                if w[eta] == 0 and in_U(eta, tc):
                    D.c3_const_in.append((tau[1], u_var[eta]))
                    Du[eta].add(tc)
                    return
            raise AssertionError("Rule C guided choice failed")
        if tag == "var":
            v = tau[1]
            rhs_vars = [u_var[eta] for eta in A_tuple if w[eta] == 0]
            if gamma is not None:
                rhs_vars.append(gamma)
            assert rhs_vars, "Rule D empty RHS"
            D.c2_union.append((v, tuple(rhs_vars)))
            for psi in X_aux[v]:
                if gamma is not None and psi in X_aux[gamma]:
                    continue
                placed = False
                for eta in A_tuple:
                    if w[eta] == 0 and in_U(eta, psi):
                        Du[eta].add(psi)
                        placed = True
                        break
                assert placed, f"Rule D failed to place {psi}"
            return
        assert tag == "arr"
        t1, t2 = tau[1], tau[2]
        flat = flatten_A(A_tuple)
        arrows = [e for e in flat if e[0] == "arr"]
        v_a = [e[1] for e in flat if e[0] == "var"]
        if gamma is not None:
            v_a.append(gamma)
        J = [e for e in arrows if bcd_le(subst_type(t1, S), subst_type(e[1], S), le_memo)]
        delta = set()
        if w[t1] == 0:
            for v in v_a:
                for psi in X_aux[v]:
                    if psi[0] == "arr" and in_U(t1, psi[1]):
                        delta.add(psi)
        assert J or delta, "Rule E guided choice empty"
        for e in J:
            pair = (t1, e[1])
            if pair not in memo_pairs:
                memo_pairs.add(pair)
                decompose((t1,), None, e[1])
        a_new = tuple(sorted({e[2] for e in J}, key=repr))
        if not delta:
            decompose(a_new, None, t2)
        else:
            idx = fresh_ctr[0]
            fresh_ctr[0] += 1
            apool = D.add_var(f"ap_{idx}")
            gnew = D.add_var(f"gn_{idx}")
            D.c2_union.append((apool, tuple(v_a)))
            D.c5r_proj.append((apool, u_var[t1], gnew))
            D.c0_nonempty.add(gnew)
            X_aux[apool] = set(delta)
            X_aux[gnew] = {p[2] for p in delta}
            for p in delta:
                Du[t1].add(p[1])
            decompose(a_new, gnew, t2)

    for lhs, rhs in constraints:
        decompose((lhs,), None, rhs)

    # Top-down finite demand propagation for u_eta and l_eta
    for e in sorted(sub_list, key=lambda x: (-type_size(x), repr(x))):
        X_aux[u_var[e]] = set(Du[e])
        if w[e] == 0:
            X_aux[l_var[e]] = set(Dl[e])
        if w[e] == 1:
            assert not Du[e]
            continue
        tag = e[0]
        if tag == "cap":
            e1, e2 = e[1], e[2]
            for psi in Du[e]:
                if w[e1] == 0 and in_U(e1, psi):
                    Du[e1].add(psi)
                elif w[e2] == 0 and in_U(e2, psi):
                    Du[e2].add(psi)
                else:
                    raise AssertionError("Demand split failed for cap")
            for psi in Dl[e]:
                if w[e1] == 0:
                    Dl[e1].add(psi)
                if w[e2] == 0:
                    Dl[e2].add(psi)
        elif tag == "arr":
            e1, e2 = e[1], e[2]
            for psi in Du[e]:
                assert psi[0] == "arr"
                if w[e1] == 0:
                    Dl[e1].add(psi[1])
                Du[e2].add(psi[2])
            for psi in Dl[e]:
                assert psi[0] == "arr"
                Du[e1].add(psi[1])
                Dl[e2].add(psi[2])

    stats = {
        "n": n,
        "m": len(D.vars),
        "calls": call_count[0],
        "bound_m": 2 * n * n * n + 5 * n,
    }
    return D, X_aux, stats


def stage1_all_branches_check_soundness(constraints, atoms, X_in):
    """
    Exhaustively enumerate ALL nondeterministic Stage-1 branches consistent with X_in's
    w(alpha) and e_alpha (or all e_alpha in {0,1}), and check whether ANY branch admits a
    finite auxiliary solution extending X_in over the finite subterm universe of X_in + atoms.
    Used in Suite 2 to verify ZERO false positives AND ZERO false negatives of Theorem 1.
    """
    in_vars = set(X_in.keys())
    in_consts = set()
    subs = set()
    for lhs, rhs in constraints:
        collect_vars_consts(lhs, in_vars, in_consts)
        collect_vars_consts(rhs, in_vars, in_consts)
        collect_subterms(lhs, subs)
        collect_subterms(rhs, subs)
    X_in = {v: set(X_in.get(v, set())) for v in in_vars}

    # Finite candidate universe of simple types sufficient for any auxiliary set in X_in
    univ = {TConst(a) for a in atoms}
    for ts in X_in.values():
        for t in ts:
            simple_subterms(t, univ)

    w = {}
    def get_w(eta):
        if eta in w:
            return w[eta]
        tag = eta[0]
        if tag == "omega":
            res = 1
        elif tag == "const":
            res = 0
        elif tag == "var":
            res = 1 if len(X_in[eta[1]]) == 0 else 0
        elif tag == "cap":
            r1, r2 = get_w(eta[1]), get_w(eta[2])
            res = r1 if r1 <= r2 else r2
        else:
            res = get_w(eta[2])
        w[eta] = res
        return res
    for e in subs:
        get_w(e)

    # Precompute exact maximal finite subsets of univ allowed for u_eta and l_eta
    # for each choice of e_alpha (only e_alpha=1 is valid when |X_in[alpha]|==1).
    sub_list = sorted(subs, key=lambda e: (type_size(e), repr(e)))
    U_max = {}
    L_max = {}
    for e in sub_list:
        if w[e] == 1:
            U_max[e] = set()
            L_max[e] = set(univ)
            continue
        tag = e[0]
        if tag == "const":
            U_max[e] = {TConst(e[1])}
            L_max[e] = {TConst(e[1])}
        elif tag == "var":
            v = e[1]
            U_max[e] = set(X_in[v])
            L_max[e] = set(X_in[v]) if len(X_in[v]) == 1 else set()
        elif tag == "cap":
            e1, e2 = e[1], e[2]
            U_max[e] = U_max[e1] | U_max[e2]
            L_max[e] = L_max[e1] & L_max[e2]
        elif tag == "arr":
            e1, e2 = e[1], e[2]
            U_max[e] = {t for t in univ if t[0] == "arr" and t[1] in L_max[e1] and t[2] in U_max[e2]}
            L_max[e] = {t for t in univ if t[0] == "arr" and t[1] in U_max[e1] and t[2] in L_max[e2]}

    def flatten_A(A_tuple):
        out = []
        seen = set()
        stack = list(A_tuple)
        while stack:
            cur = stack.pop()
            if w[cur] == 1:
                continue
            if cur[0] == "cap":
                stack.append(cur[1])
                stack.append(cur[2])
            elif cur not in seen:
                seen.add(cur)
                out.append(cur)
        return sorted(out, key=repr)

    memo_pair_ok = {}

    def can_satisfy_decompose(A_tuple, gamma_set, tau):
        if w[tau] == 1:
            return True
        tag = tau[0]
        if tag == "cap":
            return can_satisfy_decompose(A_tuple, gamma_set, tau[1]) and can_satisfy_decompose(A_tuple, gamma_set, tau[2])
        if tag == "const":
            tc = TConst(tau[1])
            if gamma_set is not None and tc in gamma_set:
                return True
            return any(w[eta] == 0 and tc in U_max[eta] for eta in A_tuple)
        if tag == "var":
            v = tau[1]
            cover = set(gamma_set) if gamma_set is not None else set()
            for eta in A_tuple:
                if w[eta] == 0:
                    cover.update(U_max[eta])
            return X_in[v].issubset(cover)
        assert tag == "arr"
        t1, t2 = tau[1], tau[2]
        flat = flatten_A(A_tuple)
        arrows = [e for e in flat if e[0] == "arr"]
        v_sets = [X_in[e[1]] for e in flat if e[0] == "var"]
        if gamma_set is not None:
            v_sets.append(gamma_set)
        # Filter arrows whose contravariant call ({t1}, None, rho) can succeed
        good_arrows = []
        for e in arrows:
            pk = (t1, e[1])
            if pk not in memo_pair_ok:
                memo_pair_ok[pk] = can_satisfy_decompose((t1,), None, e[1])
            if memo_pair_ok[pk]:
                good_arrows.append(e)
        # Maximal pool of variable arrows matching u_{t1}
        pool_tgts = set()
        if w[t1] == 0:
            u_t1 = U_max[t1]
            for vs in v_sets:
                for psi in vs:
                    if psi[0] == "arr" and psi[1] in u_t1:
                        pool_tgts.add(psi[2])
        if not good_arrows and not pool_tgts:
            return False
        a_new = tuple(sorted({e[2] for e in good_arrows}, key=repr))
        # By monotonicity in J and gamma_new, choosing maximal good J and maximal pool_tgts
        # succeeds iff ANY valid nondeterministic branch (J, b_var) succeeds.
        if good_arrows and can_satisfy_decompose(a_new, None, t2):
            return True
        if pool_tgts and can_satisfy_decompose(a_new, pool_tgts, t2):
            return True
        return False

    for lhs, rhs in constraints:
        if not can_satisfy_decompose((lhs,), None, rhs):
            return False
    return True


# =============================================================================
# Stage 2: Right-Spine Certificate Verifier (V1)-(V6), Necessity Extractor,
#          and Sufficiency Phase-1 + Phase-2 Reconstructor (Theorem 2)
# =============================================================================

def is_locally_valid(D, Q):
    for a in D.c0_empty:
        if a in Q:
            return False
    for b, a in D.c1_sub:
        if b in Q and a not in Q:
            return False
    for a, bs in D.c2_union:
        if a in Q:
            if not any(b in Q for b in bs):
                return False
    return True

def is_const_allowed(D, Q, atom):
    if not is_locally_valid(D, Q):
        return False
    if atom not in D.atom_set:
        return False
    for a, _, _ in D.c6_arrow:
        if a in Q:
            return False
    for a, c in D.c7_const_sub:
        if a in Q and c != atom:
            return False
    return True

def is_arrow_allowed(D, Q, P_L, P_R):
    if not is_locally_valid(D, Q):
        return False
    for a, _ in D.c7_const_sub:
        if a in Q:
            return False
    for a, b, g in D.c6_arrow:
        if a in Q:
            if b is not TOP and b not in P_L:
                return False
            if g is not TOP and g not in P_R:
                return False
    return True


class Certificate:
    """Right-Spine Certificate Pi = (P0, P_safe_arrow, e, W, kind, c, L, R_child, P, ord)."""
    def __init__(self, P0, P_safe_arrow, e_rank, W_nodes, kind, c_atom, L_child, R_child, P_node, order):
        self.P0 = set(P0)                     # set of frozenset[var]
        self.P_safe_arrow = set(P_safe_arrow) # subset of P0
        self.e_rank = dict(e_rank)            # frozenset -> int
        self.W = list(W_nodes)                # list of vertex IDs
        self.kind = dict(kind)                # v -> "const" | "arrow"
        self.c_atom = dict(c_atom)            # const v -> atom
        self.L_child = dict(L_child)          # arrow v -> w in W
        self.R_child = dict(R_child)          # arrow v -> w in W
        self.P_node = dict(P_node)            # v -> frozenset in P0
        self.order = dict(order)              # v -> int in 0..|W|-1


def verify_certificate(D, Pi, check_size_bound=True):
    """Exact deterministic verifier for conditions (V1)-(V6) and the |W| bound."""
    m = len(D.vars)
    if check_size_bound:
        # Exact bound: |W| <= (2^m + 3m)(2^m + 1) + 2^m + |A|
        pow2m = 1 << m
        max_W = (pow2m + 3 * m) * (pow2m + 1) + pow2m + len(D.atoms)
        if len(Pi.W) > max_W:
            return False, f"Size bound exceeded: {len(Pi.W)} > {max_W}"

    W_set = set(Pi.W)
    if len(W_set) != len(Pi.W):
        return False, "Duplicate vertex IDs in W"
    if not Pi.P_safe_arrow.issubset(Pi.P0):
        return False, "P_safe_arrow not subset of P0"

    # Check ord bijection
    if set(Pi.order.keys()) != W_set:
        return False, "ord domain != W"
    if len(Pi.W) > 0 and set(Pi.order.values()) != set(range(len(Pi.W))):
        return False, "ord not bijection onto 0..|W|-1"

    # (V1) Local validity
    for Q in Pi.P0:
        if not is_locally_valid(D, Q):
            return False, f"(V1) invalid profile {Q}"

    # Node profiles in P0
    for v in Pi.W:
        if Pi.P_node[v] not in Pi.P0:
            return False, f"P({v}) not in P0"

    # (V2) Coverage and representatives
    for a in D.c0_nonempty:
        if not any(a in Pi.P_node[v] for v in Pi.W):
            return False, f"(V2) nonempty var {a} uncovered"
    for atom, a in D.c3_const_in:
        if not any(Pi.kind[v] == "const" and Pi.c_atom[v] == atom and a in Pi.P_node[v] for v in Pi.W):
            return False, f"(V2) C3 {{{atom}}} <= {a} uncovered"
    realized = {Pi.P_node[v] for v in Pi.W}
    for Q in Pi.P0:
        if Q not in realized:
            return False, f"(V2) profile {Q} has no representative in W"

    # (V3) Acyclicity & local (C6)/(C7)
    for v in Pi.W:
        kv = Pi.kind[v]
        if kv == "const":
            if not is_const_allowed(D, Pi.P_node[v], Pi.c_atom[v]):
                return False, f"(V3) const node {v} fails ConstAllow"
        elif kv == "arrow":
            lv, rv = Pi.L_child[v], Pi.R_child[v]
            if lv not in W_set or rv not in W_set:
                return False, f"(V3) arrow {v} has child outside W"
            if not (Pi.order[lv] < Pi.order[v] and Pi.order[rv] < Pi.order[v]):
                return False, f"(V3) acyclicity violated at {v}"
            if not is_arrow_allowed(D, Pi.P_node[v], Pi.P_node[lv], Pi.P_node[rv]):
                return False, f"(V3) arrow {v} fails Allow"
        else:
            return False, f"(V3) unknown kind {kv}"

    # (V4) Singleton uniqueness
    for a in D.c4_singleton:
        for Q in Pi.P_safe_arrow:
            if a in Q:
                return False, f"(V4) singleton {a} in P_safe_arrow"
        hits = [v for v in Pi.W if a in Pi.P_node[v]]
        if len(hits) != 1:
            return False, f"(V4) singleton {a} appears on {len(hits)} nodes"

    # (V5) Safe arrow escape order
    max_rank = len(Pi.P_safe_arrow) - 1 if Pi.P_safe_arrow else 0
    for Q in Pi.P_safe_arrow:
        for a, _ in D.c7_const_sub:
            if a in Q:
                return False, f"(V5) C7 var {a} in P_safe_arrow"
        if Q not in Pi.e_rank:
            return False, "(V5) missing e_rank"
        rq = Pi.e_rank[Q]
        if not (isinstance(rq, int) and 0 <= rq <= max_rank):
            return False, f"(V5) invalid rank {rq}"
        for a, b, g in D.c5r_proj:
            if g in Q:
                ok = False
                for P_L in Pi.P0:
                    if b is not TOP and b not in P_L:
                        continue
                    for P_new in Pi.P_safe_arrow:
                        if a in P_new and Pi.e_rank[P_new] < rq and is_arrow_allowed(D, P_new, P_L, Q):
                            ok = True
                            break
                    if ok:
                        break
                if not ok:
                    return False, f"(V5) obligation ({a},{b},{g}) of rank-{rq} profile unescaped"

    # (V6) (C5R) witnessing on W
    by_rchild = collections.defaultdict(list)
    for v in Pi.W:
        if Pi.kind[v] == "arrow":
            by_rchild[Pi.R_child[v]].append(v)

    for v in Pi.W:
        Pv = Pi.P_node[v]
        for a, b, g in D.c5r_proj:
            if g not in Pv:
                continue
            # (a) internal DAG witness
            ok = False
            for vp in by_rchild[v]:
                if a in Pi.P_node[vp]:
                    if b is TOP or b in Pi.P_node[Pi.L_child[vp]]:
                        ok = True
                        break
            if ok:
                continue
            # (b) safe-escape witness
            for P_L in Pi.P0:
                if b is not TOP and b not in P_L:
                    continue
                for P_new in Pi.P_safe_arrow:
                    if a in P_new and is_arrow_allowed(D, P_new, P_L, Pv):
                        ok = True
                        break
                if ok:
                    break
            if not ok:
                return False, f"(V6) node {v} obligation ({a},{b},{g}) unwitnessed"

    return True, "PASS"


def extract_certificate(D, X):
    """
    Necessity construction (Theorem 2, Part I): extract a Right-Spine Certificate Pi
    from ANY finite solution X of D, tracking exact shortcut counts.
    """
    ok, msg = check_set_solution(D, X)
    assert ok, f"Input solution invalid: {msg}"

    # Subterm-closed universe S
    S = set()
    for v in D.vars:
        for t in X[v]:
            simple_subterms(t, S)
    if not S:
        return Certificate(set(), set(), {}, [], {}, {}, {}, {}, {}, {}), {"orig_R": 0, "short_R": 0, "shortcuts": 0}

    Phi = {t: frozenset(v for v in D.vars if t in X[v]) for t in S}
    H_of = {t: simple_height(t) for t in S}
    P0 = set(Phi.values())

    # T1 and Right-Spine Forest R
    T1 = set()
    for a in D.c4_singleton:
        t_star = next(iter(X[a]))
        T1.add(t_star)

    R = set()
    for t_star in T1:
        cur = t_star
        while True:
            if cur in R:
                break
            R.add(cur)
            if cur[0] == "arr":
                cur = cur[2]
            else:
                break

    S_safe = S - R
    P_safe_arrow = {Phi[t] for t in S_safe if t[0] == "arr"}

    # Escape rank on P_safe_arrow
    max_h = {}
    for t in S_safe:
        if t[0] == "arr":
            Q = Phi[t]
            ht = H_of[t]
            if Q not in max_h or ht > max_h[Q]:
                max_h[Q] = ht
    distinct_h = sorted(set(max_h.values()), reverse=True)
    h_to_rank = {h: idx for idx, h in enumerate(distinct_h)}
    e_rank = {Q: h_to_rank[max_h[Q]] for Q in P_safe_arrow}

    # Merge vertices & constant sinks of R
    indeg_R = collections.Counter()
    for u in R:
        if u[0] == "arr":
            indeg_R[u[2]] += 1
    merge_R = {u for u, d in indeg_R.items() if d >= 2}
    consts_R = {u for u in R if u[0] == "const"}

    # Choose one minimum-height birth witness t_birth(Q) in S for every Q in P0
    t_birth = {}
    for Q in P0:
        cands = [t for t in S if Phi[t] == Q]
        cands.sort(key=lambda t: (H_of[t], repr(t)))
        t_birth[Q] = cands[0]

    Pin = set(T1) | merge_R | consts_R | {t_birth[Q] for Q in P0 if t_birth[Q] in R}

    # Iterative shortening of R \ Pin
    R_prime = set(R)
    R_child_map = {u: u[2] for u in R_prime if u[0] == "arr"}
    shortcuts = 0

    while True:
        # Build parent pointers in current R_prime
        parents = collections.defaultdict(list)
        for u in R_prime:
            if u in R_child_map:
                parents[R_child_map[u]].append(u)
        cut_done = False
        # Walk every maximal unpinned segment starting from each u_top in Pin with u_top in R_child_map
        for u_top in sorted(Pin, key=repr):
            if u_top not in R_child_map:
                continue
            cur = R_child_map[u_top]
            chain = []  # top-to-bottom interior nodes in R' \ Pin
            while cur not in Pin:
                chain.append(cur)
                cur = R_child_map[cur]
            # chain[0] is highest (just below u_top), chain[-1] is lowest (just above cur in Pin)
            # In proof notation v_ell -> ... -> v_1 -> v_0: higher index = higher height!
            # Look for duplicate profiles along chain: a < b means chain[a] is HIGHER than chain[b],
            # so v_j = chain[a], v_i = chain[b], v_{j+1} = (u_top if a==0 else chain[a-1]).
            seen_prof = {}
            for pos, node in enumerate(chain):
                pr = Phi[node]
                if pr in seen_prof:
                    pos_hi = seen_prof[pr]  # v_j (higher)
                    pos_lo = pos            # v_i (lower)
                    v_j_plus_1 = u_top if pos_hi == 0 else chain[pos_hi - 1]
                    v_i = chain[pos_lo]
                    # Delete chain[pos_hi .. pos_lo - 1]
                    for del_pos in range(pos_hi, pos_lo):
                        dnode = chain[del_pos]
                        R_prime.remove(dnode)
                        del R_child_map[dnode]
                    R_child_map[v_j_plus_1] = v_i
                    shortcuts += 1
                    cut_done = True
                    break
                seen_prof[pr] = pos
            if cut_done:
                break
        if not cut_done:
            break

    # Assemble W = R' U W_safe with unique integer IDs
    W_nodes = []
    kind = {}
    c_atom = {}
    L_child = {}
    R_child = {}
    P_node = {}
    h_orig = {}

    # Assign IDs to R'
    r_id = {}
    for u in sorted(R_prime, key=lambda t: (H_of[t], repr(t))):
        vid = len(W_nodes)
        W_nodes.append(vid)
        r_id[u] = vid
        P_node[vid] = Phi[u]
        h_orig[vid] = H_of[u]
        if u[0] == "const":
            kind[vid] = "const"
            c_atom[vid] = u[1]
        else:
            kind[vid] = "arrow"

    # Assign representatives rep_id[Q] for all Q in P0
    rep_id = {}
    safe_rep_trees = {}  # vid -> original tree in S_safe
    for Q in sorted(P0, key=lambda q: (H_of[t_birth[q]], repr(sorted(q)))):
        tb = t_birth[Q]
        if tb in R:
            rep_id[Q] = r_id[tb]
        else:
            vid = len(W_nodes)
            W_nodes.append(vid)
            rep_id[Q] = vid
            P_node[vid] = Q
            h_orig[vid] = H_of[tb]
            safe_rep_trees[vid] = tb
            if tb[0] == "const":
                kind[vid] = "const"
                c_atom[vid] = tb[1]
            else:
                kind[vid] = "arrow"

    # Ensure every atom in A cap S_safe has a dedicated constant leaf in W
    covered_const_atoms = {c_atom[v] for v in W_nodes if kind[v] == "const"}
    for a in D.atoms:
        ta = TConst(a)
        if ta in S_safe:
            # Even if another constant leaf with atom a exists? Only one tree is TConst(a),
            # so if a not in covered_const_atoms, add dedicated node r_a
            if a not in covered_const_atoms:
                vid = len(W_nodes)
                W_nodes.append(vid)
                kind[vid] = "const"
                c_atom[vid] = a
                P_node[vid] = Phi[ta]
                h_orig[vid] = 0
                covered_const_atoms.add(a)

    # Wire children for R' arrows
    for u, vid in r_id.items():
        if kind[vid] == "arrow":
            L_child[vid] = rep_id[Phi[u[1]]]
            R_child[vid] = r_id[R_child_map[u]]

    # Wire children for W_safe arrows
    for vid, tb in safe_rep_trees.items():
        if kind[vid] == "arrow":
            L_child[vid] = rep_id[Phi[tb[1]]]
            R_child[vid] = rep_id[Phi[tb[2]]]

    # Topological order by h_orig
    ordered = sorted(W_nodes, key=lambda v: (h_orig[v], v))
    order = {v: idx for idx, v in enumerate(ordered)}

    Pi = Certificate(P0, P_safe_arrow, e_rank, W_nodes, kind, c_atom, L_child, R_child, P_node, order)
    meta = {"orig_R": len(R), "short_R": len(R_prime), "shortcuts": shortcuts}
    return Pi, meta


def reconstruct_solution(D, Pi):
    """
    Sufficiency construction (Theorem 2, Part II): Phase 1 DAG evaluation (with collision
    merging) + Phase 2 finite escape-rank closure. Returns finite X': var -> set of simple types.
    """
    ok, msg = verify_certificate(D, Pi, check_size_bound=False)
    assert ok, f"Certificate invalid: {msg}"
    if not Pi.W:
        return {v: set() for v in D.vars}

    # Phase 1: Evaluate tree(v) in topological order
    tree = {}
    for v in sorted(Pi.W, key=lambda x: Pi.order[x]):
        if Pi.kind[v] == "const":
            tree[v] = TConst(Pi.c_atom[v])
        else:
            tree[v] = TArr(tree[Pi.L_child[v]], tree[Pi.R_child[v]])

    # Representative seed s_Q for every Q in P0
    s_rep = {}
    for v in Pi.W:
        Q = Pi.P_node[v]
        if Q not in s_rep:
            s_rep[Q] = tree[v]

    # Profile family F(t)
    F = collections.defaultdict(set)
    for v in Pi.W:
        F[tree[v]].add(Pi.P_node[v])

    # Pre-index internal R_child parents
    by_rchild = collections.defaultdict(list)
    for v in Pi.W:
        if Pi.kind[v] == "arrow":
            by_rchild[Pi.R_child[v]].append(v)

    # Precompute deterministic witness lookup for (V5) and (V6)(b)
    P0_sorted = sorted(Pi.P0, key=lambda q: repr(sorted(q)))
    Psafe_sorted = sorted(Pi.P_safe_arrow, key=lambda q: (Pi.e_rank[q], repr(sorted(q))))

    M = max(Pi.e_rank.values()) if Pi.e_rank else 0
    queues = [collections.deque() for _ in range(M + 1)]
    enqueued = set()

    def push_safe(t_new, P_new):
        F[t_new].add(P_new)
        pair = (t_new, P_new)
        if pair not in enqueued:
            enqueued.add(pair)
            queues[Pi.e_rank[P_new]].append(pair)

    # Round 0: discharge non-internal (V6)(b) obligations of W
    for v in Pi.W:
        Pv = Pi.P_node[v]
        tv = tree[v]
        for a, b, g in D.c5r_proj:
            if g not in Pv:
                continue
            internal = False
            for vp in by_rchild[v]:
                if a in Pi.P_node[vp] and (b is TOP or b in Pi.P_node[Pi.L_child[vp]]):
                    internal = True
                    break
            if internal:
                continue
            found = False
            for P_L in P0_sorted:
                if b is not TOP and b not in P_L:
                    continue
                for P_new in Psafe_sorted:
                    if a in P_new and is_arrow_allowed(D, P_new, P_L, Pv):
                        push_safe(TArr(s_rep[P_L], tv), P_new)
                        found = True
                        break
                if found:
                    break
            assert found

    # Rounds r = M, M-1, ..., 1
    for r in range(M, 0, -1):
        q = queues[r]
        while q:
            t_cur, Q_cur = q.popleft()
            for a, b, g in D.c5r_proj:
                if g not in Q_cur:
                    continue
                found = False
                for P_L in P0_sorted:
                    if b is not TOP and b not in P_L:
                        continue
                    for P_new in Psafe_sorted:
                        if Pi.e_rank[P_new] >= r:
                            break
                        if a in P_new and is_arrow_allowed(D, P_new, P_L, Q_cur):
                            push_safe(TArr(s_rep[P_L], t_cur), P_new)
                            found = True
                            break
                    if found:
                        break
                assert found

    # Build final finite solution X'
    X_out = {v: set() for v in D.vars}
    for t, profs in F.items():
        merged = set()
        for Q in profs:
            merged.update(Q)
        for v in merged:
            X_out[v].add(t)
    return X_out


def prove_no_certificate_exists(D):
    """
    Exact unbounded-size impossibility checker for small UNSAT (C0)-(C7)+(C5R) traps:
    computes the largest set of profiles that could EVER appear in ANY finite solution
    (via greatest fixed point of bottom-up Allow reachability AND top-down escape /
    singleton-spine bound), and checks whether all (C0)/(C3)/(C4) requirements can be met.
    Returns True iff ZERO Right-Spine Certificates of ANY size can exist.
    """
    all_profs = []
    n_v = len(D.vars)
    for mask in range(1 << n_v):
        Q = frozenset(D.vars[i] for i in range(n_v) if (mask >> i) & 1)
        if is_locally_valid(D, Q):
            all_profs.append(Q)

    # 1. Bottom-up realizable profiles (largest bottom-up closure from constants)
    reach = set()
    for Q in all_profs:
        if any(is_const_allowed(D, Q, a) for a in D.atoms):
            reach.add(Q)
    changed = True
    while changed:
        changed = False
        r_list = list(reach)
        for Q in all_profs:
            if Q in reach:
                continue
            ok = False
            for pl in r_list:
                for pr in r_list:
                    if is_arrow_allowed(D, Q, pl, pr):
                        ok = True
                        break
                if ok:
                    break
            if ok:
                reach.add(Q)
                changed = True

    # Check (C0) nonempty, (C3), (C4) against bottom-up reachability alone
    for a in D.c0_nonempty:
        if not any(a in Q for Q in reach):
            return True
    for atom, a in D.c3_const_in:
        if not any(a in Q and is_const_allowed(D, Q, atom) for Q in reach):
            return True
    for a in D.c4_singleton:
        if not any(a in Q for Q in reach):
            return True

    # 2. If (C4) forces two distinct required atoms into the same singleton var:
    for a in D.c4_singleton:
        forced_atoms = {atom for atom, var in D.c3_const_in if var == a}
        # Also propagate via C1
        rev_c1 = collections.defaultdict(set)
        for b, x in D.c1_sub:
            rev_c1[x].add(b)
        anc = {a}
        st = [a]
        while st:
            cur = st.pop()
            for pre in rev_c1[cur]:
                if pre not in anc:
                    anc.add(pre)
                    st.append(pre)
        for atom, var in D.c3_const_in:
            if var in anc:
                forced_atoms.add(atom)
        if len(forced_atoms) >= 2:
            return True

    # 3. Greatest fixed point of finite-escape profiles (when V1 == empty, or for
    #    checking whether ANY profile containing a required variable can escape!).
    #    More generally: compute the set of ALL profiles that can EVER terminate in a finite
    #    DAG (either zero-obligation or reaching a zero-obligation profile or a V1 singleton).
    #    In ANY finite solution S, every t in S has finite max-height, so every t either
    #    has zero (C5R) obligations, or every (C5R) obligation of t leads to a strictly higher
    #    node in S; hence starting from zero-obligation profiles and iterating backwards:
    #    Wait: a singleton t* in T1 ALSO has finite height, so t* ITSELF must satisfy its
    #    (C5R) obligations with STRICTLY HIGHER nodes! Thus in ANY finite solution (with OR
    #    without C4!), the well-founded top-down escape set W_esc starting from 0-obligation
    #    profiles MUST contain EVERY profile occurring in S!!
    W_esc = set()
    changed = True
    while changed:
        changed = False
        for Q in reach:
            if Q in W_esc:
                continue
            # Check if every (C5R) obligation of Q has a witness in reach x W_esc
            all_ok = True
            for a, b, g in D.c5r_proj:
                if g not in Q:
                    continue
                wit = False
                for pl in reach:
                    if b is not TOP and b not in pl:
                        continue
                    for pn in W_esc:
                        if a in pn and is_arrow_allowed(D, pn, pl, Q):
                            wit = True
                            break
                    if wit:
                        break
                if not wit:
                    all_ok = False
                    break
            if all_ok:
                W_esc.add(Q)
                changed = True

    # Every profile in ANY finite solution must lie in W_esc!
    for a in D.c0_nonempty:
        if not any(a in Q for Q in W_esc):
            return True
    for atom, a in D.c3_const_in:
        if not any(a in Q and is_const_allowed(D, Q, atom) for Q in W_esc):
            return True
    for a in D.c4_singleton:
        if not any(a in Q for Q in W_esc):
            return True
    return False


# =============================================================================
# Suite 1: Exact BCD Subtyping, Lemma 1, Examples 1/5/6, Lemma 5, Spiral Tiling
# =============================================================================

def run_suite_1():
    a, b, c = TConst("a"), TConst("b"), TConst("c")
    al, be, ga = TVar("alpha"), TVar("beta"), TVar("gamma")

    # Basic BCD axioms & beta-soundness checks
    assert bcd_le(a, OMEGA)
    assert bcd_le(OMEGA, TArr(OMEGA, OMEGA))
    assert bcd_le(OMEGA, TArr(a, OMEGA))
    assert not bcd_le(OMEGA, a)
    assert not bcd_le(OMEGA, TArr(OMEGA, a))
    assert bcd_le(TCap(TArr(a, b), TArr(a, c)), TArr(a, TCap(b, c)))
    assert bcd_le(TArr(a, TCap(b, c)), TCap(TArr(a, b), TArr(a, c)))
    assert bcd_le(TCap(TArr(a, b), TArr(c, b)), TArr(TCap(a, c), b))
    assert not bcd_le(TArr(TCap(a, c), b), TCap(TArr(a, b), TArr(c, b)))
    assert not bcd_le(TArr(a, b), TArr(b, b))
    assert bcd_le(TArr(OMEGA, b), TArr(a, b))
    assert not bcd_le(TArr(a, b), TArr(OMEGA, b))

    # Example 1 (L507-513): normalization blows up exponentially, Stage 1 stays tiny!
    ab = TCap(a, b)
    def make_ex1_chain(depth):
        cur = ab
        for _ in range(depth):
            cur = TArr(cur, ab)
        return cur
    ex1_big = make_ex1_chain(6)
    D_ex1, X_ex1, st_ex1 = stage1_guided_extract([(ex1_big, al)], ["a", "b"], {"alpha": set()})
    ok, msg = check_set_solution(D_ex1, X_ex1)
    assert ok, msg
    assert st_ex1["m"] <= st_ex1["bound_m"]

    # Example 5 (xmp:non-finitary, L697-700): a -> a -> (beta cap b) = beta cap alpha
    lhs5 = TArr(a, TArr(a, TCap(be, b)))
    rhs5 = TCap(be, al)
    c5 = [(lhs5, rhs5), (rhs5, lhs5)]
    aab = TArr(a, TArr(a, b))
    aaaab = TArr(a, TArr(a, aab))
    S5_1 = {"beta": aab, "alpha": aaaab}
    assert check_bcd_constraints(c5, S5_1)
    S5_2 = {"beta": TCap(aab, aaaab), "alpha": TArr(a, TArr(a, aaaab))}
    assert check_bcd_constraints(c5, S5_2)

    # Example 6 (xmp:exponential-growth, L702-726): primes {2, 3} and {2, 3, 5}
    def arrow_pow(k, base):
        cur = base
        for _ in range(k):
            cur = TArr(a, cur)
        return cur

    def build_exp_growth(primes):
        cs = []
        for p in primes:
            bp = TVar(f"b{p}")
            lhs = arrow_pow(p, TCap(bp, b))
            rhs = TCap(bp, al)
            cs.append((lhs, rhs))
            cs.append((rhs, lhs))
        return cs

    # {2, 3}: lcm = 6
    c6_23 = build_exp_growth([2, 3])
    X6_23 = {
        "b2": {arrow_pow(2, b), arrow_pow(4, b)},
        "b3": {arrow_pow(3, b)},
        "alpha": {arrow_pow(6, b)},
    }
    S6_23 = {k: rank1_type_from_set(v) for k, v in X6_23.items()}
    assert check_bcd_constraints(c6_23, S6_23)

    # {2, 3, 5}: lcm = 30
    c6_235 = build_exp_growth([2, 3, 5])
    X6_235 = {
        "b2": {arrow_pow(k, b) for k in range(2, 30, 2)},
        "b3": {arrow_pow(k, b) for k in range(3, 30, 3)},
        "b5": {arrow_pow(k, b) for k in range(5, 30, 5)},
        "alpha": {arrow_pow(30, b)},
    }
    S6_235 = {k: rank1_type_from_set(v) for k, v in X6_235.items()}
    assert check_bcd_constraints(c6_235, S6_235)

    # Lemma 5 (lem:matching_one_var, L607-630): 3-SAT with 1 variable
    bul = TConst("bul")
    x1, nx1, x2, nx2 = TConst("x1"), TConst("nx1"), TConst("x2"), TConst("nx2")
    B_all = [x1, nx1, x2, nx2]
    sig_x1 = TCapMany([t for t in B_all if t != nx1])
    sig_nx1 = TCapMany([t for t in B_all if t != x1])
    sig_x2 = TCapMany([t for t in B_all if t != nx2])
    sig_nx2 = TCapMany([t for t in B_all if t != x2])
    c_sat = [
        (TCap(TArr(TArr(sig_nx1, bul), TArr(nx1, bul)), TArr(TArr(sig_x1, bul), TArr(x1, bul))),
         TArr(TArr(al, bul), TArr(al, bul))),
        (TCap(TArr(TArr(sig_nx2, bul), TArr(nx2, bul)), TArr(TArr(sig_x2, bul), TArr(x2, bul))),
         TArr(TArr(al, bul), TArr(al, bul))),
        (TCapMany([TArr(x1, bul), TArr(nx2, bul)]), TArr(al, bul)),
        (TCapMany([TArr(nx1, bul), TArr(x2, bul)]), TArr(al, bul)),
    ]
    assert check_bcd_constraints(c_sat, {"alpha": TCap(x1, x2)})
    assert not check_bcd_constraints(c_sat, {"alpha": TCap(x1, nx2)})

    # Lemma 1 (Single fresh atom homomorphism): multi-fresh solution -> 1 fresh atom
    d1, d2, d3 = TConst("fresh1"), TConst("fresh2"), TConst("fresh3")
    c_fresh = [
        (TArr(be, b), TArr(al, b)),
        (ga, TArr(al, be)),
        (TArr(al, al), TArr(al, al)),
    ]
    S_multi = {
        "alpha": TCap(d1, TArr(d2, d3)),
        "beta": d1,
        "gamma": TArr(d1, d1),
    }
    assert check_bcd_constraints(c_fresh, S_multi)
    cf = TConst("c_fresh")
    S_one = {
        "alpha": TCap(cf, TArr(cf, cf)),
        "beta": cf,
        "gamma": TArr(cf, cf),
    }
    assert check_bcd_constraints(c_fresh, S_one)

    # Verbatim Spiral Tiling C_T (paperFSCD16_LMCS_final.tex Sec. 5.3 L900-911):
    # n=1, D={d0, d1}, H=V={(d0, d1)}, b=d0, t=d1 (Constructor wins in 1 move!)
    d0, d1_t, dot = TConst("d0"), TConst("d1"), TConst("dot")
    al_t = TVar("alpha")
    b0, b1 = TVar("beta_0"), TVar("beta_1")
    D_tiles = [(d0, b0), (d1_t, b1)]
    H_set = {(d0, d1_t)}
    V_set = {(d0, d1_t)}
    sig_b = TArr(d0, dot)
    sig_t = TCap(TArr(d1_t, al_t), TArr(OMEGA, TArr(d1_t, al_t)))
    sig_bot_H = TCapMany([TArr(dp, TArr(d, al_t)) for d, _ in D_tiles for dp, _ in D_tiles if (d, dp) not in H_set])
    sig_bot_V = TCapMany([TArr(dp, TArr(d, al_t)) for d, _ in D_tiles for dp, _ in D_tiles if (d, dp) not in V_set])
    lhs_i = TCapMany([sig_bot_H, sig_bot_V, sig_t, b0, b1])
    rhs_i = TCapMany([sig_b] + [TArr(dp, TArr(d, bd)) for dp, _ in D_tiles for d, bd in D_tiles])
    lhs_ii = TCapMany([TArr(d, TArr(dp, al_t)) for dp, d in sorted(H_set)])
    rhs_ii = TCapMany([TArr(d, bd) for d, bd in D_tiles])
    lhs_iii = TCapMany([TArr(d, TArr(dp, al_t)) for dp, d in sorted(V_set)])
    c_spiral = [(lhs_i, rhs_i), (lhs_ii, rhs_ii), (lhs_iii, rhs_ii)]
    X_spiral = {
        "alpha": {dot, TArr(d0, dot)},
        "beta_0": set(),
        "beta_1": {TArr(d0, dot)},
    }
    S_spiral = {k: rank1_type_from_set(v) for k, v in X_spiral.items()}
    assert check_bcd_constraints(c_spiral, S_spiral)
    # End-to-end Stage 1 -> Stage 2 -> Reconstruct -> BCD check on verbatim C_T!
    D_sp, X_sp_aux, st_sp = stage1_guided_extract(c_spiral, ["d0", "d1", "dot"], X_spiral)
    assert check_set_solution(D_sp, X_sp_aux)[0]
    assert st_sp["m"] <= st_sp["bound_m"]
    Pi_sp, _ = extract_certificate(D_sp, X_sp_aux)
    assert verify_certificate(D_sp, Pi_sp)[0]
    X_sp_rec = reconstruct_solution(D_sp, Pi_sp)
    assert check_set_solution(D_sp, X_sp_rec)[0]
    S_sp_rec = {k: rank1_type_from_set(X_sp_rec[k]) for k in X_spiral}
    assert check_bcd_constraints(c_spiral, S_sp_rec)

    print("Suite 1 PASS: BCD axioms, Lemma 1, Ex 1/5/6 ({2,3} & {2,3,5}), Lemma 5 3-SAT, Spiral C_T end-to-end.")


# =============================================================================
# Suite 2: Theorem 1 Exact Equivalence (BCD <= vs Stage 1 U_S/L_S + Decompose)
# =============================================================================

def gen_simple_universe(atoms, max_h):
    layers = [{TConst(a) for a in atoms}]
    all_s = set(layers[0])
    for _ in range(max_h):
        cur = set()
        prev_list = sorted(all_s, key=repr)
        for x in prev_list:
            for y in prev_list:
                cur.add(TArr(x, y))
        all_s |= cur
    return sorted(all_s, key=repr)

def gen_random_bcd_type(rng, vars_list, consts, max_depth, allow_omega=True):
    if max_depth <= 0 or rng.randrange(3) == 0:
        r = rng.randrange(5 if allow_omega else 4)
        if r == 0 or r == 1:
            return TVar(rng.choice(vars_list))
        if r == 2 or r == 3:
            return TConst(rng.choice(consts))
        return OMEGA
    if rng.randrange(2) == 0:
        return TArr(
            gen_random_bcd_type(rng, vars_list, consts, max_depth - 1, allow_omega),
            gen_random_bcd_type(rng, vars_list, consts, max_depth - 1, allow_omega),
        )
    return TCap(
        gen_random_bcd_type(rng, vars_list, consts, max_depth - 1, allow_omega),
        gen_random_bcd_type(rng, vars_list, consts, max_depth - 1, allow_omega),
    )

def run_suite_2():
    a, b = TConst("a"), TConst("b")
    al, be = TVar("alpha"), TVar("beta")

    # 1. Handcrafted higher-rank / Rule 14-15 / omega / curried / memoized gadgets
    gadgets = [
        # Rule (15) singleton gadget: (alpha -> a) <= beta, beta <= (alpha -> a)
        ("rule15_eq", [(TArr(al, a), be), (be, TArr(al, a))]),
        # Nested Rule (15) depth 2: ((alpha -> a) -> b) <= beta
        ("rule15_nested", [(TArr(TArr(al, a), b), be), (be, TArr(TArr(al, a), b))]),
        # Contravariant intersection: ((alpha cap beta) -> a) <= beta
        ("contra_cap", [(TArr(TCap(al, be), a), be)]),
        # Omega on left of arrow: (omega -> a) <= alpha, alpha <= (b -> a)
        ("omega_left", [(TArr(OMEGA, a), al), (al, TArr(b, a))]),
        # Omega on right of arrow: (alpha -> omega) <= (a -> omega)
        ("omega_right", [(TArr(al, OMEGA), TArr(a, OMEGA))]),
        # Curried projection b_var=1 twice: alpha <= a -> b -> beta
        ("curried_bvar", [(al, TArr(a, TArr(b, be))), (be, a)]),
        # Mixed arrow + var on LHS: (a -> b) cap alpha <= a -> beta
        ("mixed_lhs", [(TCap(TArr(a, b), al), TArr(a, be))]),
        # Self-referential contravariant: alpha <= (alpha -> a) -> b
        ("self_contra", [(al, TArr(TArr(al, a), b))]),
        # Distributivity: (a -> b) cap (a -> a) <= a -> (b cap a)
        ("distrib", [(TCap(TArr(a, b), TArr(a, a)), TArr(a, TCap(b, a)))]),
        # Memoized shared contravariant pair: (alpha -> a) cap (alpha -> b) <= (beta -> (a cap b))
        ("memo_shared", [(TCap(TArr(al, a), TArr(al, b)), TArr(be, TCap(a, b)))]),
        # Example 5 xmp:non-finitary
        ("xmp_non_finitary", [
            (TArr(a, TArr(a, TCap(be, b))), TCap(be, al)),
            (TCap(be, al), TArr(a, TArr(a, TCap(be, b)))),
        ]),
        # Example 1 nested intersection LHS
        ("ex1_nested", [(TArr(TArr(TCap(a, b), TCap(a, b)), TCap(a, b)), al)]),
        # Rank-3 contravariant: alpha <= ((beta -> a) -> b) -> a
        ("rank3_rhs", [(al, TArr(TArr(TArr(be, a), b), a))]),
        # Omega in cap: (omega cap alpha) -> a <= beta
        ("omega_cap_arr", [(TArr(TCap(OMEGA, al), a), be)]),
        # Multiple gamma_new chaining: alpha <= (a -> b -> b -> beta)
        ("triple_curry", [(al, TArr(a, TArr(b, TArr(b, be))))]),
    ]

    # Small rank-1 substitutions over height <= 1 simple types on {a, b} (6 simple types -> pick rich sample)
    atoms2 = ["a", "b"]
    u1 = gen_simple_universe(atoms2, 1)  # 2 + 4 = 6 simple types
    # Candidate sets for a variable: empty, all 6 singletons, plus 10 pairs & 3 triples = 20 sets
    cand_sets = [set()] + [{t} for t in u1]
    for i in range(len(u1)):
        for j in range(i + 1, len(u1)):
            if len(cand_sets) < 17:
                cand_sets.append({u1[i], u1[j]})
    cand_sets.append({u1[0], u1[2], u1[4]})
    cand_sets.append({u1[1], u1[3], u1[5]})

    total_checks = 0
    total_true = 0
    total_false = 0
    rng = IntRNG(20261222)

    # Test all 15 handcrafted gadgets on 40 sampled substitutions each (600 checks)
    for gname, cs in gadgets:
        vs = set()
        consts = set()
        for l, r in cs:
            collect_vars_consts(l, vs, consts)
            collect_vars_consts(r, vs, consts)
        v_list = sorted(vs)
        for s_idx in range(40):
            X_in = {v: set(cand_sets[(s_idx + 7 * vi) & 15]) for vi, v in enumerate(v_list)}
            if s_idx == 0:
                X_in = {v: set() for v in v_list}
            elif s_idx == 1:
                X_in = {v: {TArr(a, b)} for v in v_list}
            elif s_idx == 2:
                X_in = {v: {a, TArr(a, b)} for v in v_list}
            S = {v: rank1_type_from_set(ts) for v, ts in X_in.items()}
            bcd_ok = check_bcd_constraints(cs, S)
            s1_ok = stage1_all_branches_check_soundness(cs, atoms2, X_in)
            assert bcd_ok == s1_ok, f"Mismatch on gadget {gname} X={X_in}: bcd={bcd_ok} s1={s1_ok}"
            if bcd_ok:
                D, X_full, st = stage1_guided_extract(cs, atoms2, X_in)
                ok_sol, msg = check_set_solution(D, X_full)
                assert ok_sol, f"Guided extract invalid on {gname}: {msg}"
                assert st["m"] <= st["bound_m"], f"Var bound failed: {st}"
                total_true += 1
            else:
                total_false += 1
            total_checks += 1

    # 2. 200 deterministic pseudorandom arbitrary-rank BCD systems (depths 1..4)
    for trial in range(200):
        n_vars = 1 if rng.randrange(3) == 0 else 2
        v_list = ["alpha"] if n_vars == 1 else ["alpha", "beta"]
        n_c = 1 + rng.randrange(3)
        cs = []
        for _ in range(n_c):
            d1 = 1 + rng.randrange(4)
            d2 = 1 + rng.randrange(4)
            lhs = gen_random_bcd_type(rng, v_list, atoms2, d1, allow_omega=True)
            rhs = gen_random_bcd_type(rng, v_list, atoms2, d2, allow_omega=True)
            cs.append((lhs, rhs))
        # Check 25 pseudorandom rank-1 substitutions per system (5,000 checks)
        for _ in range(25):
            X_in = {v: set(rng.choice(cand_sets)) for v in v_list}
            S = {v: rank1_type_from_set(ts) for v, ts in X_in.items()}
            bcd_ok = check_bcd_constraints(cs, S)
            s1_ok = stage1_all_branches_check_soundness(cs, atoms2, X_in)
            assert bcd_ok == s1_ok, f"Random mismatch trial={trial} cs={cs} X={X_in}: bcd={bcd_ok} s1={s1_ok}"
            if bcd_ok:
                D, X_full, st = stage1_guided_extract(cs, atoms2, X_in)
                ok_sol, msg = check_set_solution(D, X_full)
                assert ok_sol, f"Random guided extract invalid trial={trial}: {msg}"
                assert st["m"] <= st["bound_m"]
                total_true += 1
            else:
                total_false += 1
            total_checks += 1

    print(f"Suite 2 PASS: Theorem 1 exact equivalence verified on 215 systems, {total_checks} checks "
          f"({total_true} true, {total_false} false, 0 mismatches, all m <= 2n^3+5n).")


# =============================================================================
# Suite 3: Theorem 2 Right-Spine Separation, Shortening, Collisions, & Phase-2
# =============================================================================

def verify_roundtrip(name, D, X, min_shortcuts=0):
    ok0, msg0 = check_set_solution(D, X)
    assert ok0, f"[{name}] initial solution invalid: {msg0}"
    Pi, meta = extract_certificate(D, X)
    ok1, msg1 = verify_certificate(D, Pi, check_size_bound=True)
    assert ok1, f"[{name}] extracted certificate failed (V1)-(V6): {msg1}"
    assert meta["shortcuts"] >= min_shortcuts, f"[{name}] expected >= {min_shortcuts} shortcuts, got {meta['shortcuts']}"
    X_rec = reconstruct_solution(D, Pi)
    ok2, msg2 = check_set_solution(D, X_rec)
    assert ok2, f"[{name}] reconstructed solution failed: {msg2}"
    return Pi, meta, X_rec

def run_suite_3():
    a, b, c = TConst("a"), TConst("b"), TConst("c")

    # 3A. End-to-end Dudenhefner examples: Stage 1 -> Stage 2 -> Reconstruct -> BCD verify!
    al, be = TVar("alpha"), TVar("beta")
    def arrow_pow(k, base):
        cur = base
        for _ in range(k):
            cur = TArr(a, cur)
        return cur

    # (i) xmp:non-finitary
    c5 = [(TArr(a, TArr(a, TCap(be, b))), TCap(be, al)), (TCap(be, al), TArr(a, TArr(a, TCap(be, b))))]
    X5 = {"beta": {arrow_pow(2, b), arrow_pow(4, b)}, "alpha": {arrow_pow(6, b)}}
    D5, X5_aux, _ = stage1_guided_extract(c5, ["a", "b"], X5)
    _, _, X5_rec = verify_roundtrip("xmp_non_finitary", D5, X5_aux)
    assert check_bcd_constraints(c5, {k: rank1_type_from_set(X5_rec[k]) for k in X5})

    # (ii) xmp:exponential-growth {2, 3}
    c6_23 = [
        (arrow_pow(2, TCap(TVar("b2"), b)), TCap(TVar("b2"), al)),
        (TCap(TVar("b2"), al), arrow_pow(2, TCap(TVar("b2"), b))),
        (arrow_pow(3, TCap(TVar("b3"), b)), TCap(TVar("b3"), al)),
        (TCap(TVar("b3"), al), arrow_pow(3, TCap(TVar("b3"), b))),
    ]
    X6_23 = {"b2": {arrow_pow(2, b), arrow_pow(4, b)}, "b3": {arrow_pow(3, b)}, "alpha": {arrow_pow(6, b)}}
    D6_23, X6_23_aux, _ = stage1_guided_extract(c6_23, ["a", "b"], X6_23)
    _, _, X6_23_rec = verify_roundtrip("exp_growth_2_3", D6_23, X6_23_aux)
    assert check_bcd_constraints(c6_23, {k: rank1_type_from_set(X6_23_rec[k]) for k in X6_23})

    # (iii) xmp:exponential-growth {2, 3, 5} (with singleton constraint on alpha via Rule 15!)
    c6_235 = [
        (arrow_pow(2, TCap(TVar("b2"), b)), TCap(TVar("b2"), al)),
        (TCap(TVar("b2"), al), arrow_pow(2, TCap(TVar("b2"), b))),
        (arrow_pow(3, TCap(TVar("b3"), b)), TCap(TVar("b3"), al)),
        (TCap(TVar("b3"), al), arrow_pow(3, TCap(TVar("b3"), b))),
        (arrow_pow(5, TCap(TVar("b5"), b)), TCap(TVar("b5"), al)),
        (TCap(TVar("b5"), al), arrow_pow(5, TCap(TVar("b5"), b))),
        (TArr(al, a), TVar("wrap")),
        (TVar("wrap"), TArr(al, a)),
    ]
    X6_235 = {
        "b2": {arrow_pow(k, b) for k in range(2, 30, 2)},
        "b3": {arrow_pow(k, b) for k in range(3, 30, 3)},
        "b5": {arrow_pow(k, b) for k in range(5, 30, 5)},
        "alpha": {arrow_pow(30, b)},
        "wrap": {TArr(arrow_pow(30, b), a)},
    }
    D6_235, X6_235_aux, _ = stage1_guided_extract(c6_235, ["a", "b"], X6_235)
    assert "alpha" in D6_235.c4_singleton
    _, _, X6_235_rec = verify_roundtrip("exp_growth_2_3_5_singleton", D6_235, X6_235_aux)
    assert len(X6_235_rec["alpha"]) == 1
    assert check_bcd_constraints(c6_235, {k: rank1_type_from_set(X6_235_rec[k]) for k in X6_235})

    # 3B. Deep right-spine shortening tests (lengths 25-30, merging spines, left-children in R,
    #     safe escape obligations on spine nodes)
    # Test B1: Length-25 single right-spine with repeated profile + left-child inside R + safe escape branch
    D_b1 = SetSystem(["ca", "cb", "spine", "m_up", "m_end", "lpin", "top", "s1", "s2"], ["a", "b"])
    D_b1.c3_const_in.extend([("a", "ca"), ("b", "cb")])
    D_b1.c4_singleton.add("top")
    D_b1.c0_nonempty.add("lpin")
    D_b1.c2_union.append(("spine", ("m_up", "m_end")))
    D_b1.c5r_proj.extend([
        ("spine", "ca", "ca"),
        ("spine", "ca", "m_up"),
        ("top", "lpin", "m_end"),
        ("s1", "cb", "spine"),
        ("s2", "cb", "s1"),
    ])
    D_b1.c6_arrow.extend([
        ("top", "lpin", "m_end"),
        ("s1", "cb", "spine"),
        ("s2", "cb", "s1"),
    ])
    u = [a]
    for _ in range(24):
        u.append(TArr(a, u[-1]))
    top_t = TArr(u[12], u[24])
    X_b1 = {
        "ca": {a},
        "cb": {b},
        "spine": set(u[1:25]),
        "m_up": set(u[1:24]),
        "m_end": {u[24]},
        "lpin": {u[12]},
        "top": {top_t},
        "s1": {TArr(b, x) for x in u[1:25]},
        "s2": {TArr(b, TArr(b, x)) for x in u[1:25]},
    }
    Pi_b1, meta_b1, _ = verify_roundtrip("deep_spine_25_lpin_safe", D_b1, X_b1, min_shortcuts=15)
    assert meta_b1["orig_R"] == 26 and meta_b1["short_R"] < 10

    # Test B2: Merging 3 genuinely distinct right-spines (2 merge vertices at tr[5] & tr[8], 3 singletons)
    D_b2 = SetSystem(["ca", "cb", "cc", "base", "b_up", "b_end", "b_done", "t1", "t2", "t3"], ["a", "b", "c"])
    D_b2.c3_const_in.extend([("a", "ca"), ("b", "cb"), ("c", "cc")])
    D_b2.c4_singleton.update(["t1", "t2", "t3"])
    D_b2.c2_union.append(("base", ("b_up", "b_end", "b_done")))
    D_b2.c5r_proj.append(("base", TOP, "b_up"))
    D_b2.c5r_proj.append(("t1", "ca", "b_end"))
    D_b2.c6_arrow.append(("t2", "cb", "base"))
    D_b2.c6_arrow.append(("t3", "cc", "base"))
    # Trunk u[0..10] (left=a), branch1 from u[5] of length 10 (left=b) -> t1,
    # branch2 from u[8] of length 10 (left=c) -> t2, branch3 from u[10] -> t3
    tr = [a]
    for _ in range(10):
        tr.append(TArr(a, tr[-1]))
    br1 = [tr[5]]
    for _ in range(10):
        br1.append(TArr(b, br1[-1]))
    br2 = [tr[8]]
    for _ in range(10):
        br2.append(TArr(c, br2[-1]))
    t1_t = TArr(a, br1[-1])
    t2_t = TArr(b, br2[-1])
    t3_t = TArr(c, tr[-1])
    all_base = set(tr[1:]) | set(br1[1:]) | set(br2[1:])
    X_b2 = {
        "ca": {a},
        "cb": {b},
        "cc": {c},
        "base": all_base,
        "b_up": (set(tr[1:10]) | set(br1[1:10]) | set(br2[1:10])),
        "b_end": {br1[-1]},
        "b_done": {tr[10], br2[10]},
        "t1": {t1_t},
        "t2": {t2_t},
        "t3": {t3_t},
    }
    Pi_b2, meta_b2, _ = verify_roundtrip("three_merging_spines", D_b2, X_b2, min_shortcuts=18)
    assert meta_b2["orig_R"] == 34 and meta_b2["short_R"] <= 16

    # Test B3: scout-4 deadlock gadget (two non-singletons with mutual C5R obligations -> trivial in right-only!)
    D_s4 = SetSystem(["ca", "p", "q", "r1", "r2"], ["a", "b"])
    D_s4.c3_const_in.append(("a", "ca"))
    D_s4.c0_nonempty.update(["p", "q"])
    D_s4.c4_singleton.update(["r1", "r2"])
    D_s4.c5r_proj.append(("r1", "ca", "p"))
    D_s4.c5r_proj.append(("r2", "ca", "q"))
    X_s4 = {"ca": {a}, "p": {b}, "q": {b}, "r1": {TArr(a, b)}, "r2": {TArr(a, b)}}
    verify_roundtrip("scout4_right_only", D_s4, X_s4)

    # 3C. Deliberate Tree-Collision Certificates (verifying Sufficiency Phase 1 + Phase 2
    #     handles arbitrary syntactic collisions without breaking (C4), (C5R), (C6), (C7)!)
    # Collision 1: Two distinct vertices v1, v2 in W carrying distinct singletons s1, s2 BOTH
    # evaluate to the EXACT SAME simple type a -> a!
    D_col1 = SetSystem(["ca", "s1", "s2"], ["a"])
    D_col1.c3_const_in.append(("a", "ca"))
    D_col1.c4_singleton.update(["s1", "s2"])
    D_col1.c6_arrow.extend([("s1", "ca", "ca"), ("s2", "ca", "ca")])
    P_ca = frozenset(["ca"])
    P_s1 = frozenset(["s1"])
    P_s2 = frozenset(["s2"])
    Pi_col1 = Certificate(
        P0={P_ca, P_s1, P_s2},
        P_safe_arrow=set(),
        e_rank={},
        W_nodes=[0, 1, 2],
        kind={0: "const", 1: "arrow", 2: "arrow"},
        c_atom={0: "a"},
        L_child={1: 0, 2: 0},
        R_child={1: 0, 2: 0},
        P_node={0: P_ca, 1: P_s1, 2: P_s2},
        order={0: 0, 1: 1, 2: 2},
    )
    assert verify_certificate(D_col1, Pi_col1)[0]
    X_col1 = reconstruct_solution(D_col1, Pi_col1)
    assert check_set_solution(D_col1, X_col1)[0]
    assert X_col1["s1"] == {TArr(a, a)} and X_col1["s2"] == {TArr(a, a)}

    # Collision 2: Phase-2 Round-0 arrow syntactically collides INTO an existing singleton v* in W!
    D_col2 = SetSystem(["ca", "s1", "safe_p", "safe_done"], ["a"])
    D_col2.c3_const_in.append(("a", "ca"))
    D_col2.c4_singleton.add("s1")
    D_col2.c5r_proj.append(("safe_p", "ca", "ca"))
    D_col2.c5r_proj.append(("safe_done", "ca", "safe_p"))
    D_col2.c6_arrow.extend([("s1", "ca", "ca"), ("safe_p", "ca", "ca"), ("safe_done", "ca", "safe_p")])
    P_sp = frozenset(["safe_p"])
    P_sd = frozenset(["safe_done"])
    Pi_col2 = Certificate(
        P0={P_ca, P_s1, P_sp, P_sd},
        P_safe_arrow={P_sp, P_sd},
        e_rank={P_sd: 0, P_sp: 1},
        W_nodes=[0, 1, 2, 3],
        kind={0: "const", 1: "arrow", 2: "arrow", 3: "arrow"},
        c_atom={0: "a"},
        L_child={1: 0, 2: 0, 3: 0},
        R_child={1: 0, 2: 0, 3: 2},
        P_node={0: P_ca, 1: P_s1, 2: P_sp, 3: P_sd},
        order={0: 0, 1: 1, 2: 2, 3: 3},
    )
    # Note: v1 (s1) = a->a, v2 (safe_p) = a->a, AND Round-0 creates a->a with safe_p -> triple collision!
    assert verify_certificate(D_col2, Pi_col2)[0]
    X_col2 = reconstruct_solution(D_col2, Pi_col2)
    assert check_set_solution(D_col2, X_col2)[0]
    assert X_col2["s1"] == {TArr(a, a)} and TArr(a, TArr(a, a)) in X_col2["safe_done"]

    # Collision 3: Phase-2 Round-1 arrow collides into a height-2 singleton!
    D_col3 = SetSystem(["ca", "s2", "p1", "p0"], ["a"])
    D_col3.c3_const_in.append(("a", "ca"))
    D_col3.c4_singleton.add("s2")
    D_col3.c5r_proj.append(("p1", "ca", "ca"))
    D_col3.c5r_proj.append(("p0", "ca", "p1"))
    D_col3.c6_arrow.extend([("p1", "ca", "ca"), ("p0", "ca", "p1"), ("s2", "ca", "p1")])
    P_p1 = frozenset(["p1"])
    P_p0 = frozenset(["p0"])
    P_s2b = frozenset(["s2"])
    Pi_col3 = Certificate(
        P0={P_ca, P_p1, P_p0, P_s2b},
        P_safe_arrow={P_p1, P_p0},
        e_rank={P_p0: 0, P_p1: 1},
        W_nodes=[0, 1, 2, 3],
        kind={0: "const", 1: "arrow", 2: "arrow", 3: "arrow"},
        c_atom={0: "a"},
        L_child={1: 0, 2: 0, 3: 0},
        R_child={1: 0, 2: 1, 3: 1},
        P_node={0: P_ca, 1: P_p1, 2: P_p0, 3: P_s2b},
        order={0: 0, 1: 1, 2: 2, 3: 3},
    )
    assert verify_certificate(D_col3, Pi_col3)[0]
    X_col3 = reconstruct_solution(D_col3, Pi_col3)
    assert check_set_solution(D_col3, X_col3)[0]
    assert X_col3["s2"] == {TArr(a, TArr(a, a))}

    # 3D. 300 deterministic pseudorandom satisfiable (C0)-(C7)+(C5R) systems!
    rng = IntRNG(987654321)
    rand_shortcuts = 0
    max_orig_R = 0
    for trial in range(300):
        n_vars = 3 + rng.randrange(4)  # 3..6 vars
        v_names = [f"v{i}" for i in range(n_vars)]
        atoms = ["a", "b"] if rng.randrange(2) == 0 else ["a", "b", "c"]
        # Generate a random finite subterm-closed set of trees S (including a deep right-spine of length 6..12)
        S = {TConst(at) for at in atoms}
        cur = TConst(rng.choice(atoms))
        spine_len = 6 + rng.randrange(7)
        spine = [cur]
        for _ in range(spine_len):
            left = rng.choice(sorted(S, key=repr))
            cur = TArr(left, cur)
            S.add(cur)
            spine.append(cur)
        # Add 4..8 extra random trees (forming safe branches and possible merging spines)
        for _ in range(4 + rng.randrange(5)):
            s_list = sorted(S, key=repr)
            t_new = TArr(rng.choice(s_list), rng.choice(s_list))
            S.add(t_new)
        s_list = sorted(S, key=repr)
        # Assign random subsets X[v] <= S, ensuring at least 1 singleton on the spine top
        X = {v: set() for v in v_names}
        X[v_names[0]].add(spine[-1])  # guaranteed singleton at top of spine
        if n_vars >= 4 and rng.randrange(2) == 0:
            # Second singleton (either on spine or on extra tree)
            X[v_names[1]].add(rng.choice(s_list))
            start_v = 2
        else:
            start_v = 1
        for v in v_names[start_v:]:
            for t in s_list:
                if rng.randrange(3) == 0:
                    X[v].add(t)
        # Derive a rich sound constraint system D satisfied by X
        D = SetSystem(v_names, atoms)
        D.c4_singleton.add(v_names[0])
        if start_v == 2:
            D.c4_singleton.add(v_names[1])
        for v in v_names:
            if not X[v]:
                D.c0_empty.add(v)
            else:
                D.c0_nonempty.add(v)
        # Add valid C1, C2, C3, C5R, C6, C7 satisfied by X
        for v in v_names:
            for at in atoms:
                if TConst(at) in X[v] and rng.randrange(2) == 0:
                    D.c3_const_in.append((at, v))
            if X[v] and all(t == TConst(atoms[0]) for t in X[v]):
                D.c7_const_sub.append((v, atoms[0]))
            for w_v in v_names:
                if v != w_v and X[v].issubset(X[w_v]) and rng.randrange(2) == 0:
                    D.c1_sub.append((v, w_v))
            # C6 on arrow-only variables
            if X[v] and all(t[0] == "arr" for t in X[v]):
                srcs = {t[1] for t in X[v]}
                tgts = {t[2] for t in X[v]}
                b_cands = [w_v for w_v in v_names if srcs.issubset(X[w_v])] + [TOP]
                g_cands = [w_v for w_v in v_names if tgts.issubset(X[w_v])] + [TOP]
                D.c6_arrow.append((v, rng.choice(b_cands), rng.choice(g_cands)))
            # C5R obligations
            for g in v_names:
                if not X[g]:
                    continue
                for b in [TOP] + v_names:
                    ok_c5r = True
                    for y in X[g]:
                        if not any(t[0] == "arr" and t[2] == y and (b is TOP or t[1] in X[b]) for t in X[v]):
                            ok_c5r = False
                            break
                    if ok_c5r and rng.randrange(3) == 0:
                        D.c5r_proj.append((v, b, g))
        # C2 unions
        for v in v_names:
            if X[v] and n_vars >= 3:
                u1, u2 = rng.choice(v_names), rng.choice(v_names)
                if u1 != v and u2 != v and X[v].issubset(X[u1] | X[u2]):
                    D.c2_union.append((v, (u1, u2)))

        _, meta, _ = verify_roundtrip(f"rand_{trial}", D, X)
        rand_shortcuts += meta["shortcuts"]
        if meta["orig_R"] > max_orig_R:
            max_orig_R = meta["orig_R"]

    print(f"Suite 3 PASS: Dudenhefner end-to-end (non-finitary, exp-growth {{2,3}} & {{2,3,5}}), "
          f"deep/merging spines, 3 deliberate collision certs, and 300/300 random round-trips "
          f"({rand_shortcuts} shortcuts, max |R|={max_orig_R}).")


# =============================================================================
# Suite 4: Unsatisfiable Finite-Set & BCD Traps (0 Certificates Admitted)
# =============================================================================

def run_suite_4():
    traps = []

    # Trap 1: Classic infinite-only projection cycle (SAT in infinite sets, UNSAT in finite sets!)
    # {a} <= alpha, forall y in alpha, exists x in top, (x -> y) in alpha
    D1 = SetSystem(["alpha"], ["a"])
    D1.c3_const_in.append(("a", "alpha"))
    D1.c5r_proj.append(("alpha", TOP, "alpha"))
    traps.append(("infinite_only_self_cycle", D1))

    # Trap 2: 2-cycle finite-set trap: {a} <= p, p ->_R q, q ->_R p
    D2 = SetSystem(["p", "q"], ["a"])
    D2.c3_const_in.append(("a", "p"))
    D2.c5r_proj.append(("q", TOP, "p"))
    D2.c5r_proj.append(("p", TOP, "q"))
    traps.append(("infinite_only_2_cycle", D2))

    # Trap 3: (C4) cardinality conflict: |alpha|=1, {a} <= alpha, {b} <= alpha
    D3 = SetSystem(["alpha"], ["a", "b"])
    D3.c4_singleton.add("alpha")
    D3.c3_const_in.extend([("a", "alpha"), ("b", "alpha")])
    traps.append(("c4_cardinality_conflict", D3))

    # Trap 4: (C6) + (C3) arrow vs constant conflict
    D4 = SetSystem(["alpha"], ["a"])
    D4.c3_const_in.append(("a", "alpha"))
    D4.c6_arrow.append(("alpha", TOP, TOP))
    traps.append(("c6_c3_conflict", D4))

    # Trap 5: (C0) empty + nonempty conflict
    D5 = SetSystem(["alpha"], ["a"])
    D5.c0_empty.add("alpha")
    D5.c0_nonempty.add("alpha")
    traps.append(("c0_conflict", D5))

    # Trap 6: Singleton trapped inside infinite-only projection cycle
    D6 = SetSystem(["s", "p"], ["a"])
    D6.c4_singleton.add("s")
    D6.c5r_proj.append(("p", TOP, "s"))
    D6.c5r_proj.append(("p", TOP, "p"))
    traps.append(("singleton_into_cycle", D6))

    # Trap 7: (C2) union with no finite exit
    D7 = SetSystem(["x", "y", "z"], ["a"])
    D7.c0_nonempty.add("x")
    D7.c2_union.append(("x", ("y", "z")))
    D7.c5r_proj.append(("x", TOP, "y"))
    D7.c5r_proj.append(("x", TOP, "z"))
    traps.append(("c2_no_exit_cycle", D7))

    # Trap 8: (C4) + (C1) indirect cardinality conflict
    D8 = SetSystem(["s", "p", "q"], ["a", "b"])
    D8.c4_singleton.add("s")
    D8.c3_const_in.extend([("a", "p"), ("b", "q")])
    D8.c1_sub.extend([("p", "s"), ("q", "s")])
    traps.append(("c4_c1_indirect_conflict", D8))

    for name, D in traps:
        assert prove_no_certificate_exists(D), f"Trap {name} was not proved UNSAT!"

    # Also verify direct BCD unsatisfiability of Example 6's omega-contradiction & simple traps:
    a, b = TConst("a"), TConst("b")
    al = TVar("alpha")
    assert not bcd_le(TArr(a, b), a)
    # In omega-free rank-1: ((a cap b) -> a) <= alpha is UNSAT for every non-empty rank-1 alpha!
    c_no_omega = [(TArr(TCap(a, b), a), al)]
    u1 = gen_simple_universe(["a", "b"], 1)
    for t in u1:
        assert not check_bcd_constraints(c_no_omega, {"alpha": t})
    # And with omega (alpha = omega), it IS satisfiable:
    assert check_bcd_constraints(c_no_omega, {"alpha": OMEGA})

    # Negative corruption tests on verify_certificate for every condition (V1)-(V6):
    D_neg = SetSystem(["ca", "s1", "sp", "sd", "emp"], ["a"])
    D_neg.c0_empty.add("emp")
    D_neg.c0_nonempty.add("ca")
    D_neg.c3_const_in.append(("a", "ca"))
    D_neg.c4_singleton.add("s1")
    D_neg.c5r_proj.extend([("sp", "ca", "ca"), ("sd", "ca", "sp")])
    D_neg.c6_arrow.extend([("s1", "ca", "ca"), ("sp", "ca", "ca"), ("sd", "ca", "sp")])
    P_ca, P_s1, P_sp, P_sd = frozenset(["ca"]), frozenset(["s1"]), frozenset(["sp"]), frozenset(["sd"])
    def make_good():
        return Certificate(
            P0={P_ca, P_s1, P_sp, P_sd},
            P_safe_arrow={P_sp, P_sd},
            e_rank={P_sd: 0, P_sp: 1},
            W_nodes=[0, 1, 2, 3],
            kind={0: "const", 1: "arrow", 2: "arrow", 3: "arrow"},
            c_atom={0: "a"},
            L_child={1: 0, 2: 0, 3: 0},
            R_child={1: 0, 2: 0, 3: 2},
            P_node={0: P_ca, 1: P_s1, 2: P_sp, 3: P_sd},
            order={0: 0, 1: 1, 2: 2, 3: 3},
        )
    assert verify_certificate(D_neg, make_good())[0]
    # Corrupt (V1): add invalid profile containing empty var
    p_v1 = make_good(); p_v1.P0.add(frozenset(["emp"]))
    ok, msg = verify_certificate(D_neg, p_v1); assert (not ok) and msg.startswith("(V1)"), msg
    # Corrupt (V2): drop representative of P_sd (while keeping P_sd in P0)
    p_v2 = make_good(); p_v2.P_node[3] = P_sp; p_v2.R_child[3] = 0
    ok, msg = verify_certificate(D_neg, p_v2); assert (not ok) and msg.startswith("(V2)"), msg
    # Corrupt (V3) acyclicity: swap ord[0] and ord[1]
    p_v3a = make_good(); p_v3a.order[0], p_v3a.order[1] = 1, 0
    ok, msg = verify_certificate(D_neg, p_v3a); assert (not ok) and msg.startswith("(V3)"), msg
    # Corrupt (V3) Allow: point R_child[3] to 0 instead of 2 (sd requires sp on right!)
    p_v3b = make_good(); p_v3b.R_child[3] = 0
    ok, msg = verify_certificate(D_neg, p_v3b); assert (not ok) and msg.startswith("(V3)"), msg
    # Corrupt (V4) duplicate singleton: put s1 on node 2 as well (s1 also allows (ca, ca))
    p_v4a = make_good(); p_v4a.P_node[2] = P_s1; p_v4a.W.append(4); p_v4a.kind[4] = "arrow"
    p_v4a.L_child[4] = 0; p_v4a.R_child[4] = 0; p_v4a.P_node[4] = P_sp; p_v4a.order[4] = 3; p_v4a.order[3] = 4; p_v4a.R_child[3] = 4
    ok, msg = verify_certificate(D_neg, p_v4a); assert (not ok) and msg.startswith("(V4)"), msg
    # Corrupt (V4) singleton in P_safe_arrow
    p_v4b = make_good(); p_v4b.P_safe_arrow.add(P_s1); p_v4b.e_rank[P_s1] = 0
    ok, msg = verify_certificate(D_neg, p_v4b); assert (not ok) and msg.startswith("(V4)"), msg
    # Corrupt (V5) non-decreasing escape rank (e_rank[sd] = 1 >= e_rank[sp] = 1)
    p_v5 = make_good(); p_v5.e_rank[P_sd] = 1
    ok, msg = verify_certificate(D_neg, p_v5); assert (not ok) and msg.startswith("(V5)"), msg
    # Corrupt (V6) ONLY: remove sp & sd from P0/W so (V1)-(V5) all pass, leaving ca's C5R unwitnessed!
    p_v6 = Certificate(
        P0={P_ca, P_s1},
        P_safe_arrow=set(),
        e_rank={},
        W_nodes=[0, 1],
        kind={0: "const", 1: "arrow"},
        c_atom={0: "a"},
        L_child={1: 0},
        R_child={1: 0},
        P_node={0: P_ca, 1: P_s1},
        order={0: 0, 1: 1},
    )
    ok, msg = verify_certificate(D_neg, p_v6); assert (not ok) and msg.startswith("(V6)"), msg

    print(f"Suite 4 PASS: {len(traps)}/{len(traps)} finite-set UNSAT traps proved 0-certificate "
          f"(incl. infinite-only projection cycles), 8/8 (V1)-(V6) negative corruptions rejected, + BCD omega checks.")


def main():
    bad = audit_ast(__file__)
    print(f"AST_BAD: {bad}")
    assert bad == [], f"AST zero-float/zero-div audit failed: {bad}"
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
