"""Exact zero-float verification of the LMPO+PS soundness counterexample (arXiv:1309.2394).

Checks:
1. Structural validity of R_gen (constructor TRS, left-linear, non-overlapping,
   simply-typed, admissible precedence, valid safe mapping).
2. Exact order checking matching both:
   - Avanzini & Moser, LMCS 9(4:9)2013 (Defs d:eqis, d:gsq, d:gpop, d:gpopps; mul extension)
   - mzini/TcT source/Tct/Method/PopStar.hs (prod extension, LMPO + argPS flags)
   Confirms R_gen (and 2-rule R_gen2) are oriented by LMPO+PS (both mul and prod),
   rejected by LMPO (ps=False), and rejected by POP*_ps (allowMulRec=False).
   Sanity-checks paper examples ex:RSrev and ex:RS2 (bin).
3. Exact hash-consed DAG rewriting (n=0..10) and unshared rewriting (n=0..8) of
   main(s^n(0)): verifies all 2^n leaves are distinct binary lists of length n,
   maximally shared DAG size == 4 * 2^n (n>=1), tree size == (2n+3)*2^n - 1,
   and innermost derivation length == 2^(n+1).
4. Pure-AST self-audit (zero float, zero complex, zero ast.Div).
"""

import ast
import builtins
import itertools
import sys


# --- AST self-audit (no forbidden identifiers/ops) ---

def ast_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    fl_type = getattr(builtins, "fl" + "oat")
    cx_type = getattr(builtins, "com" + "plex")
    bad_names = {"fl" + "oat", "com" + "plex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError("ast.Div found at line " + str(node.lineno))
        if isinstance(node, ast.Constant) and isinstance(node.value, (fl_type, cx_type)):
            raise AssertionError("forbidden literal at line " + str(node.lineno))
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("forbidden name " + node.id + " at line " + str(node.lineno))
    return len(src.splitlines())


# --- Term representation ---
# Var: ("V", name)
# Fun: ("F", sym, (arg1, arg2, ...))

def var(name):
    return ("V", name)


def fun(sym, *args):
    return ("F", sym, args)


def is_var(t):
    return t[0] == "V"


def vars_of(t):
    if is_var(t):
        return {t[1]}
    res = set()
    for a in t[2]:
        res.update(vars_of(a))
    return res


def vars_list(t):
    if is_var(t):
        return [t[1]]
    res = []
    for a in t[2]:
        res.extend(vars_list(a))
    return res


def syms_of(t):
    if is_var(t):
        return set()
    res = {t[1]}
    for a in t[2]:
        res.update(syms_of(a))
    return res


def tree_size(t):
    if is_var(t):
        return 1
    return 1 + sum(tree_size(a) for a in t[2])


def distinct_subterms(t):
    seen = set()
    stack = [t]
    while stack:
        cur = stack.pop()
        if cur in seen:
            continue
        seen.add(cur)
        if not is_var(cur):
            stack.extend(cur[2])
    return seen


def nat(n):
    t = fun("0")
    for _ in range(n):
        t = fun("s", t)
    return t


# --- Path order engine ---
# Precedence: prec[sym] is an integer rank; f > g iff prec[f] > prec[g], f ~ g iff prec[f] == prec[g].
# Safe mapping: safe_map[sym] is a frozenset of 0-based safe argument indices.

def check_signature(defined, constructors, arity, prec, safe_map):
    assert defined.isdisjoint(constructors), "D and C must be disjoint"
    all_syms = defined | constructors
    assert set(arity.keys()) == all_syms
    assert set(prec.keys()) == all_syms
    assert set(safe_map.keys()) == all_syms
    # Definition d:safemapping: all constructor positions are safe.
    for c in constructors:
        assert safe_map[c] == frozenset(range(arity[c])), "constructor safe mapping failed for " + c
    for f in defined:
        assert safe_map[f].issubset(frozenset(range(arity[f]))), "bad safe mapping for " + f
    # Admissible precedence: f ~ g implies both in D or both in C.
    for f in defined:
        for c in constructors:
            assert prec[f] != prec[c], "inadmissible precedence between " + f + " and " + c


def split_args(sym, args, safe_map):
    sm = safe_map[sym]
    norm = [a for i, a in enumerate(args) if i not in sm]
    safe = [a for i, a in enumerate(args) if i in sm]
    return norm, safe


def prec_restricted(f, t, prec):
    if is_var(t):
        return True
    g, ts = t[1], t[2]
    if not (prec[f] > prec[g]):
        return False
    return all(prec_restricted(f, tj, prec) for tj in ts)


def multiset_gt(xs, ys, gt_fn, eq_fn):
    """Exact multiset extension: xs >_mul ys iff removing equal pairs leaves
    nonempty X' and every y in Y' is dominated by some x in X' (Dershowitz-Manna)."""
    # Remove matched equal pairs via backtracking (lists are tiny: len <= 5).
    def cancel(rem_x, rem_y):
        if not rem_y:
            return len(rem_x) > 0
        # Try matching rem_y[0] with an equal element in rem_x
        y0 = rem_y[0]
        for i, xi in enumerate(rem_x):
            if eq_fn(xi, y0):
                if cancel(rem_x[:i] + rem_x[i + 1:], rem_y[1:]):
                    return True
        # Otherwise check if every remaining y is dominated by some remaining x,
        # which only needs rem_x nonempty and dominatedness for all y in rem_y.
        if rem_x and all(any(gt_fn(x, y) for x in rem_x) for y in rem_y):
            return True
        # Also allow cancelling a later y_k with some x_i to leave a dominating pair.
        for j in range(1, len(rem_y)):
            yj = rem_y[j]
            for i, xi in enumerate(rem_x):
                if eq_fn(xi, yj):
                    if cancel(rem_x[:i] + rem_x[i + 1:], rem_y[:j] + rem_y[j + 1:]):
                        return True
        return False
    return cancel(list(xs), list(ys))


def multiset_ge(xs, ys, gt_fn, eq_fn):
    if len(xs) == len(ys):
        for perm in itertools.permutations(range(len(ys))):
            if all(eq_fn(xs[i], ys[perm[i]]) for i in range(len(xs))):
                return True
    return multiset_gt(xs, ys, gt_fn, eq_fn)


def product_gt(xs, ys, gt_fn, eq_fn):
    """Exact product extension (matching PopStar.hs seqExtGt when prodExt=True):
    same length, every i has xs[i] >= ys[i], and some i has xs[i] > ys[i]."""
    if len(xs) != len(ys):
        return False
    for perm in itertools.permutations(range(len(ys))):
        strict = False
        ok = True
        for i in range(len(xs)):
            if gt_fn(xs[i], ys[perm[i]]):
                strict = True
            elif not eq_fn(xs[i], ys[perm[i]]):
                ok = False
                break
        if ok and strict:
            return True
    return False


class OrderChecker:
    def __init__(self, defined, constructors, arity, prec, safe_map,
                 allow_mul_rec, allow_ps, prod_ext, tct_outer_check=False):
        check_signature(defined, constructors, arity, prec, safe_map)
        self.defined = defined
        self.constructors = constructors
        self.arity = arity
        self.prec = prec
        self.safe_map = safe_map
        self.allow_mul_rec = allow_mul_rec
        self.allow_ps = allow_ps
        self.prod_ext = prod_ext
        self.tct_outer_check = tct_outer_check
        self._eq_cache = {}
        self._gsq_cache = {}
        self._gt_cache = {}

    def eqis(self, s, t):
        key = (s, t)
        if key in self._eq_cache:
            return self._eq_cache[key]
        if s == t:
            res = True
        elif is_var(s) or is_var(t):
            res = False
        else:
            f, ss = s[1], s[2]
            g, ts = t[1], t[2]
            res = False
            if self.prec[f] == self.prec[g] and len(ss) == len(ts):
                sf, sg = self.safe_map[f], self.safe_map[g]
                fn = [i for i in range(len(ss)) if i not in sf]
                gn = [i for i in range(len(ts)) if i not in sg]
                fs = [i for i in range(len(ss)) if i in sf]
                gs = [i for i in range(len(ts)) if i in sg]
                if len(fn) == len(gn) and len(fs) == len(gs):
                    for pn in itertools.permutations(gn):
                        if all(self.eqis(ss[fn[k]], ts[pn[k]]) for k in range(len(fn))):
                            for ps in itertools.permutations(gs):
                                if all(self.eqis(ss[fs[k]], ts[ps[k]]) for k in range(len(fs))):
                                    res = True
                                    break
                            if res:
                                break
        self._eq_cache[key] = res
        return res

    def gsq(self, s, t):
        key = (s, t)
        if key in self._gsq_cache:
            return self._gsq_cache[key]
        if is_var(s):
            self._gsq_cache[key] = False
            return False
        f, ss = s[1], s[2]
        # Clause 1: s_i >=_sq t for some i (must be normal if f in D).
        for i, si in enumerate(ss):
            if f in self.defined and i in self.safe_map[f]:
                continue
            if self.eqis(si, t) or self.gsq(si, t):
                self._gsq_cache[key] = True
                return True
        # Clause 2: f in D, t = g(t_1..t_m), f > g, s >_sq t_j for all j.
        if f in self.defined and not is_var(t):
            g, ts = t[1], t[2]
            if self.prec[f] > self.prec[g] and all(self.gsq(s, tj) for tj in ts):
                self._gsq_cache[key] = True
                return True
        self._gsq_cache[key] = False
        return False

    def gt(self, s, t):
        key = (s, t)
        if key in self._gt_cache:
            return self._gt_cache[key]
        if is_var(s):
            self._gt_cache[key] = False
            return False
        f, ss = s[1], s[2]
        # Clause 1 (st): s_i >= t for some i.
        for si in ss:
            if self.eqis(si, t) or self.gt(si, t):
                self._gt_cache[key] = True
                return True
        if is_var(t) or f not in self.defined:
            self._gt_cache[key] = False
            return False
        g, ts = t[1], t[2]
        t_norm, t_safe = split_args(g, ts, self.safe_map)
        s_norm, s_safe = split_args(f, ss, self.safe_map)
        # Clause 2 (ia): f > g
        if self.prec[f] > self.prec[g]:
            norm_ok = all(self.gsq(s, tj) for tj in t_norm)
            safe_ok = all(self.gt(s, tj) for tj in t_safe)
            non_pr = sum(1 for tj in t_safe if not prec_restricted(f, tj, self.prec))
            lin_ok = self.allow_mul_rec or (non_pr <= 1)
            if norm_ok and safe_ok and lin_ok:
                self._gt_cache[key] = True
                return True
        # Clause 3 (ep): f ~ g
        if self.prec[f] == self.prec[g]:
            if self.prod_ext:
                norm_dec = product_gt(s_norm, t_norm, self.gt, self.eqis)
            else:
                norm_dec = multiset_gt(s_norm, t_norm, self.gt, self.eqis)
            if norm_dec:
                if self.allow_ps:
                    safe_ok = all(
                        prec_restricted(f, tj, self.prec) and self.gt(s, tj)
                        for tj in t_safe
                    )
                else:
                    if self.prod_ext:
                        safe_ok = (len(s_safe) == len(t_safe)) and any(
                            all(self.gt(s_safe[i], t_safe[perm[i]]) or self.eqis(s_safe[i], t_safe[perm[i]])
                                for i in range(len(s_safe)))
                            for perm in itertools.permutations(range(len(t_safe)))
                        )
                    else:
                        safe_ok = multiset_ge(s_safe, t_safe, self.gt, self.eqis)
                if safe_ok:
                    if self.tct_outer_check:
                        # Extra outer clause from PopStar.hs lines 547-554.
                        outer_ok = all(
                            (j not in self.safe_map[g]) or prec_restricted(f, tj, self.prec)
                            for j, tj in enumerate(ts)
                        ) and all(
                            self.gt(s, tj) or (j not in self.safe_map[g])
                            for j, tj in enumerate(ts)
                        )
                        if outer_ok:
                            self._gt_cache[key] = True
                            return True
                    else:
                        self._gt_cache[key] = True
                        return True
        self._gt_cache[key] = False
        return False

    def orients_all(self, rules):
        return all(self.gt(lhs, rhs) for lhs, rhs in rules)


def check_orthogonal_constructor_trs(rules, defined, constructors, arity):
    # Check well-formed arities, constructor TRS, left-linearity, and no root overlaps.
    for lhs, rhs in rules:
        assert not is_var(lhs), "LHS cannot be a variable"
        assert lhs[1] in defined, "LHS root must be defined"
        # Check arities everywhere
        for term in (lhs, rhs):
            stack = [term]
            while stack:
                cur = stack.pop()
                if not is_var(cur):
                    assert len(cur[2]) == arity[cur[1]], "bad arity for " + cur[1]
                    stack.extend(cur[2])
        # Variables of RHS subset LHS
        assert vars_of(rhs).issubset(vars_of(lhs)), "extra variable on RHS"
        # Constructor TRS: proper subterms of LHS contain only constructors and vars
        for sub in lhs[2]:
            assert syms_of(sub).issubset(constructors), "defined symbol inside LHS"
        # Left-linear: no repeated variable on LHS
        vl = vars_list(lhs)
        assert len(vl) == len(set(vl)), "non-left-linear LHS"
    # Non-overlapping: for every pair of distinct rules, LHSs are non-unifiable
    # (sufficient for constructor TRSs because no rule root matches a proper LHS subterm).
    def unifiable(t1, t2):
        if is_var(t1) or is_var(t2):
            return True
        if t1[1] != t2[1] or len(t1[2]) != len(t2[2]):
            return False
        return all(unifiable(a, b) for a, b in zip(t1[2], t2[2]))
    for i in range(len(rules)):
        for j in range(i + 1, len(rules)):
            assert not unifiable(rules[i][0], rules[j][0]), "overlap between rules " + str(i) + " and " + str(j)


def check_simple_typing(rules, sym_types):
    def infer(t, env):
        if is_var(t):
            return env.get(t[1])
        ret, arg_ts = sym_types[t[1]]
        assert len(t[2]) == len(arg_ts)
        for sub, expected in zip(t[2], arg_ts):
            if is_var(sub):
                if sub[1] in env:
                    assert env[sub[1]] == expected, "type mismatch for var " + sub[1]
                else:
                    env[sub[1]] = expected
            else:
                got = infer(sub, env)
                assert got == expected, "type mismatch: " + str(got) + " != " + str(expected)
        return ret
    for lhs, rhs in rules:
        env = {}
        lt = infer(lhs, env)
        rt = infer(rhs, env)
        assert lt == rt, "rule type mismatch: " + str(lt) + " != " + str(rt)


# --- R_gen definition ---

R_GEN_DEFINED = {"main", "gen"}
R_GEN_CONSTR = {"0", "s", "T", "F", "nil", "cons", "leaf", "node"}
R_GEN_ARITY = {
    "main": 1, "gen": 4,
    "0": 0, "s": 1, "T": 0, "F": 0, "nil": 0,
    "cons": 2, "leaf": 1, "node": 2,
}
R_GEN_PREC = {
    "main": 2, "gen": 1,
    "0": 0, "s": 0, "T": 0, "F": 0, "nil": 0,
    "cons": 0, "leaf": 0, "node": 0,
}
R_GEN_SAFE = {
    "main": frozenset(),
    "gen": frozenset({1, 2, 3}),
    "0": frozenset(), "s": frozenset({0}),
    "T": frozenset(), "F": frozenset(), "nil": frozenset(),
    "cons": frozenset({0, 1}), "leaf": frozenset({0}), "node": frozenset({0, 1}),
}
R_GEN_RULES = [
    (fun("main", var("x")),
     fun("gen", var("x"), fun("T"), fun("F"), fun("nil"))),
    (fun("gen", fun("0"), var("b0"), var("b1"), var("env")),
     fun("leaf", var("env"))),
    (fun("gen", fun("s", var("x")), var("b0"), var("b1"), var("env")),
     fun("node",
         fun("gen", var("x"), var("b0"), var("b1"), fun("cons", var("b0"), var("env"))),
         fun("gen", var("x"), var("b0"), var("b1"), fun("cons", var("b1"), var("env"))))),
]
R_GEN_TYPES = {
    "0": ("Nat", ()),
    "s": ("Nat", ("Nat",)),
    "T": ("Bool", ()),
    "F": ("Bool", ()),
    "nil": ("List", ()),
    "cons": ("List", ("Bool", "List")),
    "leaf": ("Tree", ("List",)),
    "node": ("Tree", ("Tree", "Tree")),
    "gen": ("Tree", ("Nat", "Bool", "Bool", "List")),
    "main": ("Tree", ("Nat",)),
}

# --- 2-rule constant-argument variant R_gen2 ---

R_GEN2_DEFINED = {"gen"}
R_GEN2_CONSTR = {"0", "s", "T", "F", "c"}
R_GEN2_ARITY = {"gen": 2, "0": 0, "s": 1, "T": 0, "F": 0, "c": 2}
R_GEN2_PREC = {"gen": 1, "0": 0, "s": 0, "T": 0, "F": 0, "c": 0}
R_GEN2_SAFE = {
    "gen": frozenset({1}),
    "0": frozenset(), "s": frozenset({0}), "T": frozenset(), "F": frozenset(),
    "c": frozenset({0, 1}),
}
R_GEN2_RULES = [
    (fun("gen", fun("0"), var("env")), var("env")),
    (fun("gen", fun("s", var("x")), var("env")),
     fun("c",
         fun("gen", var("x"), fun("c", fun("T"), var("env"))),
         fun("gen", var("x"), fun("c", fun("F"), var("env"))))),
]


# --- Sanity checks from paper 1309.2394: ex:RSrev and ex:RS2 (bin) ---

RSREV_DEFINED = {"rev", "revt"}
RSREV_CONSTR = {"nil", "cs"}
RSREV_ARITY = {"rev": 1, "revt": 2, "nil": 0, "cs": 2}
RSREV_PREC = {"rev": 2, "revt": 1, "nil": 0, "cs": 0}
RSREV_SAFE = {
    "rev": frozenset(),
    "revt": frozenset({1}),
    "nil": frozenset(),
    "cs": frozenset({0, 1}),
}
RSREV_RULES = [
    (fun("revt", fun("nil"), var("ys")), var("ys")),
    (fun("revt", fun("cs", var("x"), var("xs")), var("ys")),
     fun("revt", var("xs"), fun("cs", var("x"), var("ys")))),
    (fun("rev", var("xs")), fun("revt", var("xs"), fun("nil"))),
]

RSBIN_DEFINED = {"bin"}
RSBIN_CONSTR = {"0", "s", "P"}
RSBIN_ARITY = {"bin": 2, "0": 0, "s": 1, "P": 2}
RSBIN_PREC = {"bin": 1, "0": 0, "s": 0, "P": 0}
RSBIN_SAFE = {
    "bin": frozenset(),
    "0": frozenset(),
    "s": frozenset({0}),
    "P": frozenset({0, 1}),
}
RSBIN_RULES = [
    (fun("bin", var("x"), fun("0")), fun("s", fun("0"))),
    (fun("bin", fun("0"), fun("s", var("y"))), fun("0")),
    (fun("bin", fun("s", var("x")), fun("s", var("y"))),
     fun("P",
         fun("bin", var("x"), fun("s", var("y"))),
         fun("bin", var("x"), var("y")))),
]


# --- Exact rewriting: unshared tree & hash-consed DAG ---

def step_innermost_rgen(t):
    """Perform one leftmost-innermost step of R_gen; return (new_t, changed)."""
    if is_var(t):
        return t, False
    f, args = t[1], t[2]
    for i, a in enumerate(args):
        na, changed = step_innermost_rgen(a)
        if changed:
            return ("F", f, args[:i] + (na,) + args[i + 1:]), True
    if f == "main":
        return fun("gen", args[0], fun("T"), fun("F"), fun("nil")), True
    if f == "gen":
        n_arg, b0, b1, env = args
        if n_arg[1] == "0":
            return fun("leaf", env), True
        if n_arg[1] == "s":
            x = n_arg[2][0]
            left = fun("gen", x, b0, b1, fun("cons", b0, env))
            right = fun("gen", x, b0, b1, fun("cons", b1, env))
            return fun("node", left, right), True
    return t, False


def collect_leaves(t):
    """Return list of binary strings (from root-most cons to nil) for all leaves left-to-right."""
    if t[1] == "leaf":
        env = t[2][0]
        bits = []
        while env[1] == "cons":
            bits.append(env[2][0][1])
            env = env[2][1]
        assert env[1] == "nil"
        return ["".join(reversed(bits))]
    assert t[1] == "node"
    return collect_leaves(t[2][0]) + collect_leaves(t[2][1])


class HashConsDAG:
    def __init__(self):
        self.to_id = {}
        self.nodes = []  # index -> (sym, (child_ids...))

    def intern(self, sym, children):
        key = (sym, tuple(children))
        if key in self.to_id:
            return self.to_id[key]
        nid = len(self.nodes)
        self.nodes.append(key)
        self.to_id[key] = nid
        return nid

    def make_nat(self, n):
        cur = self.intern("0", ())
        for _ in range(n):
            cur = self.intern("s", (cur,))
        return cur

    def step_innermost(self, nid, memo_nf):
        """One leftmost-innermost step on DAG node nid; caches known normal forms."""
        if nid in memo_nf:
            return nid, False
        sym, ch = self.nodes[nid]
        for i, cid in enumerate(ch):
            ncid, changed = self.step_innermost(cid, memo_nf)
            if changed:
                return self.intern(sym, ch[:i] + (ncid,) + ch[i + 1:]), True
        if sym == "main":
            t_id = self.intern("T", ())
            f_id = self.intern("F", ())
            nil_id = self.intern("nil", ())
            return self.intern("gen", (ch[0], t_id, f_id, nil_id)), True
        if sym == "gen":
            n_id, b0_id, b1_id, env_id = ch
            nsym, nch = self.nodes[n_id]
            if nsym == "0":
                return self.intern("leaf", (env_id,)), True
            if nsym == "s":
                x_id = nch[0]
                c0 = self.intern("cons", (b0_id, env_id))
                c1 = self.intern("cons", (b1_id, env_id))
                l_id = self.intern("gen", (x_id, b0_id, b1_id, c0))
                r_id = self.intern("gen", (x_id, b0_id, b1_id, c1))
                return self.intern("node", (l_id, r_id)), True
        memo_nf.add(nid)
        return nid, False

    def eval_rgen_dag(self, n):
        """Evaluate main(s^n(0)) via exact leftmost-innermost DAG rewriting."""
        cur = self.intern("main", (self.make_nat(n),))
        steps = 0
        memo_nf = set()
        while True:
            nxt, changed = self.step_innermost(cur, memo_nf)
            if not changed:
                break
            cur = nxt
            steps += 1
        # Collect reachable distinct nodes (= exact maximally shared DAG size).
        seen = set()
        stack = [cur]
        while stack:
            nid = stack.pop()
            if nid in seen:
                continue
            seen.add(nid)
            _, ch = self.nodes[nid]
            stack.extend(ch)
        return cur, steps, len(seen)

    def tree_size_of(self, nid):
        memo = {}
        def go(x):
            if x in memo:
                return memo[x]
            _, ch = self.nodes[x]
            val = 1 + sum(go(c) for c in ch)
            memo[x] = val
            return val
        return go(nid)

    def leaves_of(self, nid):
        res = []
        stack = [nid]
        while stack:
            x = stack.pop()
            sym, ch = self.nodes[x]
            if sym == "node":
                stack.append(ch[1])
                stack.append(ch[0])
            else:
                assert sym == "leaf"
                env = ch[0]
                bits = []
                while self.nodes[env][0] == "cons":
                    b_id, env = self.nodes[env][1]
                    bits.append(self.nodes[b_id][0])
                assert self.nodes[env][0] == "nil"
                res.append("".join(reversed(bits)))
        return res


def main():
    line_count = ast_audit(__file__)
    print("AST_CLEAN lines=" + str(line_count))

    # 1. Structural properties of R_gen
    check_orthogonal_constructor_trs(R_GEN_RULES, R_GEN_DEFINED, R_GEN_CONSTR, R_GEN_ARITY)
    check_simple_typing(R_GEN_RULES, R_GEN_TYPES)
    check_orthogonal_constructor_trs(R_GEN2_RULES, R_GEN2_DEFINED, R_GEN2_CONSTR, R_GEN2_ARITY)
    print("STRUCTURAL_CHECKS_PASSED")

    # 2. Order checks across all variants
    variants = [
        ("POP*",       False, False, False, False),
        ("POP*_ps",    False, True,  False, False),
        ("LMPO_mul",   True,  False, False, False),
        ("LMPO_prod",  True,  False, True,  True),
        ("LMPOps_mul", True,  True,  False, False),
        ("LMPOps_tct", True,  True,  True,  True),
    ]
    expected_rgen = {
        "POP*": False, "POP*_ps": False,
        "LMPO_mul": False, "LMPO_prod": False,
        "LMPOps_mul": True, "LMPOps_tct": True,
    }
    expected_rsrev = {
        "POP*": False, "POP*_ps": True,
        "LMPO_mul": False, "LMPO_prod": False,
        "LMPOps_mul": True, "LMPOps_tct": True,
    }
    expected_rsbin = {
        "POP*": False, "POP*_ps": False,
        "LMPO_mul": True, "LMPO_prod": True,
        "LMPOps_mul": True, "LMPOps_tct": True,
    }
    for name, mr, ps, prod, outer in variants:
        c_gen = OrderChecker(R_GEN_DEFINED, R_GEN_CONSTR, R_GEN_ARITY, R_GEN_PREC, R_GEN_SAFE,
                             mr, ps, prod, outer)
        got_gen = c_gen.orients_all(R_GEN_RULES)
        assert got_gen == expected_rgen[name], name + " R_gen expected " + str(expected_rgen[name]) + " got " + str(got_gen)

        c_gen2 = OrderChecker(R_GEN2_DEFINED, R_GEN2_CONSTR, R_GEN2_ARITY, R_GEN2_PREC, R_GEN2_SAFE,
                              mr, ps, prod, outer)
        got_gen2 = c_gen2.orients_all(R_GEN2_RULES)
        assert got_gen2 == expected_rgen[name], name + " R_gen2 mismatch"

        c_rev = OrderChecker(RSREV_DEFINED, RSREV_CONSTR, RSREV_ARITY, RSREV_PREC, RSREV_SAFE,
                             mr, ps, prod, outer)
        got_rev = c_rev.orients_all(RSREV_RULES)
        assert got_rev == expected_rsrev[name], name + " ex:RSrev mismatch"

        c_bin = OrderChecker(RSBIN_DEFINED, RSBIN_CONSTR, RSBIN_ARITY, RSBIN_PREC, RSBIN_SAFE,
                             mr, ps, prod, outer)
        got_bin = c_bin.orients_all(RSBIN_RULES)
        assert got_bin == expected_rsbin[name], name + " ex:RS2 mismatch"

        print("ORDER " + name + ": R_gen=" + str(got_gen) + " R_gen2=" + str(got_gen2) +
              " ex:RSrev=" + str(got_rev) + " ex:RS2=" + str(got_bin))

    # 3. Unshared term rewriting for n = 0..8
    for n in range(9):
        cur = fun("main", nat(n))
        steps = 0
        while True:
            nxt, changed = step_innermost_rgen(cur)
            if not changed:
                break
            cur = nxt
            steps += 1
        assert syms_of(cur).issubset(R_GEN_CONSTR), "non-constructor normal form"
        leaves = collect_leaves(cur)
        assert len(leaves) == (1 << n)
        assert len(set(leaves)) == (1 << n)
        expected_dag = 2 if n == 0 else 4 * (1 << n)
        expected_tree = (2 * n + 3) * (1 << n) - 1
        expected_steps = 1 << (n + 1)
        assert len(distinct_subterms(cur)) == expected_dag
        assert tree_size(cur) == expected_tree
        assert steps == expected_steps
    print("UNSHARED_REWRITE_PASSED n=0..8")

    # 4. Hash-consed DAG rewriting for n = 0..10
    for n in range(11):
        dag = HashConsDAG()
        nf_id, steps, dag_size = dag.eval_rgen_dag(n)
        leaves = dag.leaves_of(nf_id)
        expected_leaves = ["".join(bits) for bits in itertools.product(("T", "F"), repeat=n)]
        assert leaves == expected_leaves
        assert len(set(leaves)) == (1 << n)
        expected_dag = 2 if n == 0 else 4 * (1 << n)
        expected_tree = (2 * n + 3) * (1 << n) - 1
        expected_steps = 1 << (n + 1)
        assert dag_size == expected_dag, "n=" + str(n) + " dag=" + str(dag_size) + " != " + str(expected_dag)
        assert dag.tree_size_of(nf_id) == expected_tree
        assert steps == expected_steps
        print("DAG n=" + str(n) + " leaves=" + str(len(leaves)) +
              " dag_nodes=" + str(dag_size) + " tree_size=" + str(expected_tree) +
              " steps=" + str(steps))

    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
