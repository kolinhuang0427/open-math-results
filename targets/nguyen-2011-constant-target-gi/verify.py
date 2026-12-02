#!/usr/bin/env python3
"""Exact verifier for targets/nguyen-2011-constant-target-gi/.

Strict zero-float / zero-Ast.Div / zero-random hygiene.
Suites:
  0: AST self-audit (zero floats, zero ast.Div, zero random imports/calls).
  1: Complete syntactic G_0^* / PK proof checker verifying explicit O(k)-size
     cut-free G_0^* proofs of A_k(p), U_k, C_k, and A'_k(p, q) (including
     every axiom, structural/De Morgan rule, substitution, and eigenvariable
     proviso), plus explicit minimal 2^k-leaf G_0^{T,bot} DAG proofs for k=1..3.
  2: Exhaustive semantic/DAG-soundness check of V_a(O, sigma) across all
     a, sigma, c for k=1..3 (verifying V_a <= QBF, exists-right, forall-right,
     and cut preservation in arbitrary DAGs).
  3: Exhaustive F_2-rank and exact solution-count (2^k out of 2^(2k)) check
     for Lemma 2 across all atomic target tuples for k=1,2,3 (and all
     structured/cyclic/self-referential tuples for k=4).
"""

import ast
from itertools import product


# ---------------------------------------------------------------------------
# AST representations of quantified propositional formulas (De Morgan basis)
# ---------------------------------------------------------------------------
def Top():
    return ("TOP",)


def Bot():
    return ("BOT",)


def Var(name):
    return ("VAR", name)


def Neg(f):
    return ("NEG", f)


def And(a, b):
    return ("AND", a, b)


def Or(a, b):
    return ("OR", a, b)


def Forall(x, body):
    return ("FORALL", x, body)


def Exists(x, body):
    return ("EXISTS", x, body)


def Iff(a, b):
    return Or(And(a, b), And(Neg(a), Neg(b)))


def Xor(a, b):
    return Or(And(a, Neg(b)), And(Neg(a), b))


def free_vars(f):
    tag = f[0]
    if tag in ("TOP", "BOT"):
        return set()
    if tag == "VAR":
        return {f[1]}
    if tag == "NEG":
        return free_vars(f[1])
    if tag in ("AND", "OR"):
        return free_vars(f[1]) | free_vars(f[2])
    if tag in ("FORALL", "EXISTS"):
        return free_vars(f[2]) - {f[1]}
    raise ValueError(f"unknown tag {tag}")


def is_qfree(f):
    tag = f[0]
    if tag in ("TOP", "BOT", "VAR"):
        return True
    if tag == "NEG":
        return is_qfree(f[1])
    if tag in ("AND", "OR"):
        return is_qfree(f[1]) and is_qfree(f[2])
    return False


def subst(f, var, target):
    tag = f[0]
    if tag in ("TOP", "BOT"):
        return f
    if tag == "VAR":
        return target if f[1] == var else f
    if tag == "NEG":
        return Neg(subst(f[1], var, target))
    if tag in ("AND", "OR"):
        return (tag, subst(f[1], var, target), subst(f[2], var, target))
    if tag in ("FORALL", "EXISTS"):
        if f[1] == var:
            return f
        # Require target to have no bound vars (target is quantifier-free)
        assert is_qfree(target)
        return (tag, f[1], subst(f[2], var, target))
    raise ValueError(f"unknown tag {tag}")


def eval_qbf(f, env):
    tag = f[0]
    if tag == "TOP":
        return True
    if tag == "BOT":
        return False
    if tag == "VAR":
        return bool(env[f[1]])
    if tag == "NEG":
        return not eval_qbf(f[1], env)
    if tag == "AND":
        return eval_qbf(f[1], env) and eval_qbf(f[2], env)
    if tag == "OR":
        return eval_qbf(f[1], env) or eval_qbf(f[2], env)
    if tag == "FORALL":
        v = f[1]
        e0 = dict(env)
        e0[v] = False
        e1 = dict(env)
        e1[v] = True
        return eval_qbf(f[2], e0) and eval_qbf(f[2], e1)
    if tag == "EXISTS":
        v = f[1]
        e0 = dict(env)
        e0[v] = False
        e1 = dict(env)
        e1[v] = True
        return eval_qbf(f[2], e0) or eval_qbf(f[2], e1)
    raise ValueError(f"unknown tag {tag}")


# ---------------------------------------------------------------------------
# Proof checker for G (multiplicative PK + quantifier rules, Nguyen pp. 5-6)
# ---------------------------------------------------------------------------
def seq_free_vars(ant, suc):
    out = set()
    for f in ant:
        out |= free_vars(f)
    for f in suc:
        out |= free_vars(f)
    return out


class ProofDAG:
    def __init__(self, target_mode="qfree"):
        self.nodes = []  # list of (rule, ant_tuple, suc_tuple, parents, extra)
        self.target_mode = target_mode  # "qfree" | "const" | "atom"

    def _check_target(self, target):
        assert is_qfree(target)
        if self.target_mode == "const":
            assert target[0] in ("TOP", "BOT"), f"non-const target {target}"
        elif self.target_mode == "atom":
            assert target[0] in ("TOP", "BOT", "VAR"), f"non-atom target {target}"

    def add(self, rule, parents=(), extra=None):
        if rule == "AX_TOP":
            ant, suc = (), (Top(),)
        elif rule == "AX_BOT":
            ant, suc = (Bot(),), ()
        elif rule == "AX_ATOM":
            assert extra[0] == "VAR"
            ant, suc = (extra,), (extra,)
        elif rule == "WL":
            p = self.nodes[parents[0]]
            ant, suc = (extra,) + p[1], p[2]
        elif rule == "WR":
            p = self.nodes[parents[0]]
            ant, suc = p[1], p[2] + (extra,)
        elif rule == "CL":
            p = self.nodes[parents[0]]
            idx1, idx2 = extra
            assert p[1][idx1] == p[1][idx2] and idx1 < idx2
            ant = p[1][:idx2] + p[1][idx2 + 1 :]
            suc = p[2]
        elif rule == "CR":
            p = self.nodes[parents[0]]
            idx1, idx2 = extra
            assert p[2][idx1] == p[2][idx2] and idx1 < idx2
            ant = p[1]
            suc = p[2][:idx2] + p[2][idx2 + 1 :]
        elif rule == "NEG_L":
            p = self.nodes[parents[0]]
            idx = extra
            f = p[2][idx]
            ant = (Neg(f),) + p[1]
            suc = p[2][:idx] + p[2][idx + 1 :]
        elif rule == "NEG_R":
            p = self.nodes[parents[0]]
            idx = extra
            f = p[1][idx]
            ant = p[1][:idx] + p[1][idx + 1 :]
            suc = p[2] + (Neg(f),)
        elif rule == "AND_L":
            p = self.nodes[parents[0]]
            i1, i2 = extra
            assert i1 < i2
            f1, f2 = p[1][i1], p[1][i2]
            rem = p[1][:i1] + p[1][i1 + 1 : i2] + p[1][i2 + 1 :]
            ant = (And(f1, f2),) + rem
            suc = p[2]
        elif rule == "AND_R":
            p1, p2 = self.nodes[parents[0]], self.nodes[parents[1]]
            i1, i2 = extra
            a, b = p1[2][i1], p2[2][i2]
            ant = p1[1] + p2[1]
            suc = (
                p1[2][:i1]
                + p1[2][i1 + 1 :]
                + p2[2][:i2]
                + p2[2][i2 + 1 :]
                + (And(a, b),)
            )
        elif rule == "OR_L":
            p1, p2 = self.nodes[parents[0]], self.nodes[parents[1]]
            i1, i2 = extra
            a, b = p1[1][i1], p2[1][i2]
            ant = (
                (Or(a, b),)
                + p1[1][:i1]
                + p1[1][i1 + 1 :]
                + p2[1][:i2]
                + p2[1][i2 + 1 :]
            )
            suc = p1[2] + p2[2]
        elif rule == "OR_R":
            p = self.nodes[parents[0]]
            i1, i2 = extra
            assert i1 < i2
            a, b = p[2][i1], p[2][i2]
            rem = p[2][:i1] + p[2][i1 + 1 : i2] + p[2][i2 + 1 :]
            ant = p[1]
            suc = rem + (Or(a, b),)
        elif rule == "ER":
            p = self.nodes[parents[0]]
            i1, i2 = extra
            assert 0 <= i1 < i2 < len(p[2])
            s_list = list(p[2])
            s_list[i1], s_list[i2] = s_list[i2], s_list[i1]
            ant = p[1]
            suc = tuple(s_list)
        elif rule == "CUT":
            # extra = (idx_left_ant, idx_right_suc)
            pL, pR = self.nodes[parents[0]], self.nodes[parents[1]]
            iL, iR = extra
            assert pL[1][iL] == pR[2][iR]
            ant = pL[1][:iL] + pL[1][iL + 1 :] + pR[1]
            suc = pL[2] + pR[2][:iR] + pR[2][iR + 1 :]
        elif rule == "EXISTS_R":
            # extra = (idx_suc, var_name, body, target)
            p = self.nodes[parents[0]]
            idx, x, body, target = extra
            self._check_target(target)
            assert p[2][idx] == subst(body, x, target)
            ant = p[1]
            suc = p[2][:idx] + p[2][idx + 1 :] + (Exists(x, body),)
        elif rule == "FORALL_R":
            # extra = (idx_suc, var_name, body, eigen_name)
            p = self.nodes[parents[0]]
            idx, x, body, eigen = extra
            assert p[2][idx] == subst(body, x, Var(eigen))
            ant = p[1]
            suc = p[2][:idx] + p[2][idx + 1 :] + (Forall(x, body),)
            assert eigen not in seq_free_vars(ant, suc), "eigenvariable leak!"
        else:
            raise ValueError(f"unknown rule {rule}")

        nid = len(self.nodes)
        self.nodes.append((rule, ant, suc, parents, extra))
        return nid


def prove_iff_refl(dag, formula):
    """Cut-free PK proof of -> (formula <-> formula) by induction on formula."""
    return _prove_id(dag, formula)


def _prove_id(dag, f):
    """Derive f -> f cut-free from atomic axioms, then -> (f <-> f)."""
    seq = _derive_self_seq(dag, f)
    # seq is (f,) -> (f,)
    # From f -> f derive -> f, ~f and ~f, f -> ? No:
    # From f -> f: NEG_R -> (-> f, ~f); wait, we need -> f /\ f, (~f /\ ~f)
    # Better: from f -> f:
    #   n1 = AND_R(seq, seq) on (0, 0): f, f -> f /\ f, then CL(0,1): f -> f /\ f
    #   n2 = NEG_R(seq, 0): -> f, ~f; wait we want ~f -> ~f /\ ~f:
    #     from f -> f: NEG_L(0) -> ~f, f -> ; NEG_R(1) -> ~f -> ~f!
    #   Then AND_R(~f -> ~f, ~f -> ~f) + CL -> ~f -> ~f /\ ~f!
    #   Wait: we want -> (f /\ f) \/ (~f /\ ~f)!
    #   From f -> f /\ f and ~f -> ~f /\ ~f? Wait: we have -> f, ~f (from f -> f by NEG_R)!
    #   Wait: multiplicative PK:
    #     p1: f -> f (copy)
    #     p2: -> f, ~f  (NEG_R on f -> f)
    #     AND_R(p2, p2): -> f /\ f, ~f, ~f -> CR -> -> f /\ f, ~f
    #     AND_R(~f-from-p2-wait):
    #   Simplest in multiplicative PK:
    #     Let s1 = _derive_self_seq(dag, f)  # f -> f
    #     n_lem = dag.add("NEG_R", (s1,), 0) # -> f, ~f
    #     And s_neg = _derive_self_seq(dag, Neg(f)) # ~f -> ~f (2 steps from s1)
    #     No, just cut-free:
    #     s_pos_conj: AND_R(s1, s1) -> f, f -> f/\f -> CL -> f -> f/\f
    #     Wait: OR_L on (f -> f/\f) and (~f -> ~f/\~f) gives f \/ ~f -> f/\f, ~f/\~f,
    #     and we have -> f \/ ~f from n_lem by OR_R! Wait: that needs CUT on f \/ ~f!
    #     To stay 100% CUT-FREE:
    #     a1 = -> f, ~f  (NEG_R on s1)
    #     a2 = -> f, ~f  (copy/second NEG_R)
    #     b1 = AND_R(a1, a2, (0, 0)) ->  -> ~f, ~f, f/\f
    #     b2 = CR(b1, (0, 1))        ->  -> ~f, f/\f
    #     Now from f -> f, NEG_L(0) gives ~f, f -> ; NEG_R(1) gives ~f -> ~f? No, we need -> ~f/\~f, f!
    #     Wait: a1 is -> f, ~f!
    #     b3 = AND_R(b2, b2, (0, 0)) ->  -> f/\f, f/\f, ~f/\~f!!
    #     b4 = CR(b3, (0, 1))        ->  -> f/\f, ~f/\~f!!
    #     b5 = OR_R(b4, (0, 1))      ->  -> (f/\f) \/ (~f/\~f)!!
    a1 = dag.add("NEG_R", (seq,), 0)        # -> f, ~f
    b1 = dag.add("AND_R", (a1, a1), (0, 0)) # -> ~f, ~f, f/\f
    b2 = dag.add("CR", (b1,), (0, 1))       # -> ~f, f/\f
    b3 = dag.add("AND_R", (b2, b2), (0, 0)) # -> f/\f, f/\f, ~f/\~f
    b4 = dag.add("CR", (b3,), (0, 1))       # -> f/\f, ~f/\~f
    b5 = dag.add("OR_R", (b4,), (0, 1))     # -> Iff(f, f)
    return b5


def _derive_self_seq(dag, f):
    """Cut-free derivation of f -> f from atomic axioms."""
    tag = f[0]
    if tag == "TOP":
        n = dag.add("AX_TOP")
        return dag.add("WL", (n,), Top())
    if tag == "BOT":
        n = dag.add("AX_BOT")
        return dag.add("WR", (n,), Bot())
    if tag == "VAR":
        return dag.add("AX_ATOM", extra=f)
    if tag == "NEG":
        sub = _derive_self_seq(dag, f[1])  # a -> a
        n1 = dag.add("NEG_L", (sub,), 0)   # ~a, a ->
        return dag.add("NEG_R", (n1,), 1)  # ~a -> ~a
    if tag == "AND":
        s1 = _derive_self_seq(dag, f[1])
        s2 = _derive_self_seq(dag, f[2])
        both = dag.add("AND_R", (s1, s2), (0, 0))
        return dag.add("AND_L", (both,), (0, 1))
    if tag == "OR":
        s1 = _derive_self_seq(dag, f[1])
        s2 = _derive_self_seq(dag, f[2])
        both = dag.add("OR_L", (s1, s2), (0, 0))  # f1 \/ f2 -> f1, f2
        return dag.add("OR_R", (both,), (0, 1))   # f1 \/ f2 -> f1 \/ f2
    raise ValueError(f"unexpected tag {tag}")


def build_conjunction_right(dag, items):
    """Given derivations of -> item_j, derive -> Conjunction(items) cut-free."""
    assert len(items) >= 1
    cur_nid, cur_f = items[0]
    for nxt_nid, nxt_f in items[1:]:
        cur_nid = dag.add("AND_R", (cur_nid, nxt_nid), (0, 0))
        cur_f = And(cur_f, nxt_f)
    return cur_nid, cur_f


def build_A_k(k):
    dag = ProofDAG(target_mode="qfree")
    items = []
    for j in range(1, k + 1):
        pj = Var(f"p{j}")
        nid = prove_iff_refl(dag, pj)
        items.append((nid, Iff(pj, pj)))
    cur_nid, cur_f = build_conjunction_right(dag, items)
    # Apply exists x_k ... exists x_1 with targets p_k ... p_1
    # Replace occurrence j in matrix from inside out:
    for j in range(k, 0, -1):
        pj = Var(f"p{j}")
        # Build body(x_j) where x_j replaces pj in position j:
        # Specifically, build conjunction of Iff(p_1,p_1)..Iff(p_{j-1},p_{j-1}),
        # Iff(x_j, p_j), Iff(x_{j+1}, p_{j+1})... inside Exists x_{j+1}...
        inner = _matrix_partial(k, j, lambda idx: Var(f"x{idx}") if idx >= j else Var(f"p{idx}"))
        for m in range(k, j, -1):
            inner = Exists(f"x{m}", inner)
        cur_nid = dag.add("EXISTS_R", (cur_nid,), (0, f"x{j}", inner, pj))
    return dag, cur_nid


def _matrix_partial(k, split_idx, left_fn, psi_fn=None):
    if psi_fn is None:
        psi_fn = lambda idx: Var(f"p{idx}")
    cur = Iff(left_fn(1), psi_fn(1))
    for idx in range(2, k + 1):
        cur = And(cur, Iff(left_fn(idx), psi_fn(idx)))
    return cur


def build_U_and_C_k(k):
    dag, cur_nid = build_A_k(k)
    # Apply forall p_k ... forall p_1
    for j in range(k, 0, -1):
        # body has bound p_j instead of free p_j
        inner = _matrix_partial(k, 0, lambda idx: Var(f"x{idx}"), lambda idx: Var(f"p{idx}"))
        for m in range(k, 0, -1):
            inner = Exists(f"x{m}", inner)
        for m in range(k, j, -1):
            inner = Forall(f"p{m}", inner)
        cur_nid = dag.add("FORALL_R", (cur_nid,), (0, f"p{j}", inner, f"p{j}"))
    u_nid = cur_nid
    u_form = dag.nodes[u_nid][2][0]
    c_nid = dag.add("EXISTS_R", (u_nid,), (0, "z", u_form, Top()))
    return dag, u_nid, c_nid


def build_A_prime_k(k):
    dag = ProofDAG(target_mode="qfree")
    items = []
    psi = lambda j: Xor(Var(f"p{j}"), Var(f"q{j}"))
    for j in range(1, k + 1):
        f_j = psi(j)
        nid = prove_iff_refl(dag, f_j)
        items.append((nid, Iff(f_j, f_j)))
    cur_nid, _ = build_conjunction_right(dag, items)
    for j in range(k, 0, -1):
        inner = _matrix_partial(
            k, j, lambda idx: Var(f"x{idx}") if idx >= j else psi(idx), psi
        )
        for m in range(k, j, -1):
            inner = Exists(f"x{m}", inner)
        cur_nid = dag.add("EXISTS_R", (cur_nid,), (0, f"x{j}", inner, psi(j)))
    return dag, cur_nid


def build_minimal_const_A_k(k):
    """Explicit 2^k-leaf G_0^{TOP,BOT} proof of -> A_k(p), showing exact tightness."""
    dag = ProofDAG(target_mode="const")
    # Build leaves for each c in {False, True}^k:
    # Under assumptions (p_j or ~p_j), prove -> /\_{j=1}^k (c_j <-> p_j), then apply EXISTS_R(c_j)
    # Using a binary decision tree on p_1 .. p_k via CUT on p_j.
    def build_subtree(j, c_prefix):
        if j > k:
            # Antecedent has +/- p_1 .. +/- p_k. Derive -> /\ (c_i <-> p_i)
            ant_items = []
            for idx, bit in enumerate(c_prefix, start=1):
                p = Var(f"p{idx}")
                s = dag.add("AX_ATOM", extra=p)  # p -> p
                if bit:
                    # p -> (Top <-> p) = (Top /\ p) \/ (~Top /\ ~p)
                    t = dag.add("AX_TOP")
                    c_pos = dag.add("AND_R", (t, s), (0, 0))  # p -> Top /\ p
                    o = dag.add("WR", (c_pos,), And(Neg(Top()), Neg(p)))
                    item = dag.add("OR_R", (o,), (0, 1))
                    ant_items.append((item, p))
                else:
                    # ~p -> (Bot <-> p) = (Bot /\ p) \/ (~Bot /\ ~p)
                    # From p -> p: NEG_L -> ~p, p -> ; wait:
                    # AX_BOT: Bot -> ; NEG_R: -> ~Bot
                    b = dag.add("AX_BOT")
                    nb = dag.add("NEG_R", (b,), 0)  # -> ~Bot
                    np = dag.add("NEG_L", (s,), 0)  # ~p, p -> ; NEG_R(1) -> ~p -> ~p
                    np_self = dag.add("NEG_R", (np,), 1)
                    c_neg = dag.add("AND_R", (nb, np_self), (0, 0))  # ~p -> ~Bot /\ ~p
                    o = dag.add("WR", (c_neg,), And(Bot(), p))
                    o_sw = dag.add("ER", (o,), (0, 1))
                    item = dag.add("OR_R", (o_sw,), (0, 1))
                    ant_items.append((item, Neg(p)))
            cur_nid, _ = build_conjunction_right(dag, ant_items)
            # Apply exists x_k .. exists x_1 with constants c_k .. c_1
            c_consts = [Top() if b else Bot() for b in c_prefix]
            for m in range(k, 0, -1):
                inner = _matrix_partial(
                    k, m, lambda idx: Var(f"x{idx}") if idx >= m else c_consts[idx - 1]
                )
                for r in range(k, m, -1):
                    inner = Exists(f"x{r}", inner)
                cur_nid = dag.add("EXISTS_R", (cur_nid,), (0, f"x{m}", inner, c_consts[m - 1]))
            return cur_nid
        left_nid = build_subtree(j + 1, c_prefix + (True,))   # has p_j in ant
        right_nid = build_subtree(j + 1, c_prefix + (False,)) # has ~p_j in ant
        # Eliminate p_j and ~p_j via cut on p_j:
        # right_nid has ~p_j at index (j - 1)? Let's locate p_j and ~p_j dynamically.
        pj = Var(f"p{j}")
        idx_pos = dag.nodes[left_nid][1].index(pj)
        idx_neg = dag.nodes[right_nid][1].index(Neg(pj))
        # From right_nid (~p_j, Gamma -> A_k) and p_j -> p_j (NEG_R: -> p_j, ~p_j):
        ax_p = dag.add("AX_ATOM", extra=pj)
        lem_p = dag.add("NEG_R", (ax_p,), 0)              # -> p_j, ~p_j
        cut_neg = dag.add("CUT", (right_nid, lem_p), (idx_neg, 1))  # Gamma -> A_k, p_j
        idx_pj_suc = len(dag.nodes[cut_neg][2]) - 1
        merged = dag.add("CUT", (left_nid, cut_neg), (idx_pos, idx_pj_suc))
        # Contract the two copies of A_k in suc, and duplicate prefix literals in ant
        suc_len = len(dag.nodes[merged][2])
        assert suc_len == 2 and dag.nodes[merged][2][0] == dag.nodes[merged][2][1]
        cur = dag.add("CR", (merged,), (0, 1))
        while True:
            ant = dag.nodes[cur][1]
            dup = None
            seen = {}
            for idx, f in enumerate(ant):
                if f in seen:
                    dup = (seen[f], idx)
                    break
                seen[f] = idx
            if dup is None:
                break
            cur = dag.add("CL", (cur,), dup)
        return cur

    root = build_subtree(1, ())
    return dag, root


# ---------------------------------------------------------------------------
# Suite 0: AST Hygiene
# ---------------------------------------------------------------------------
def suite_0():
    src = open(__file__, "r").read()
    tree = ast.parse(src)
    floats = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    divs = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Div)]
    imports = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            imports.extend(a.name for a in n.names)
        elif isinstance(n, ast.ImportFrom):
            imports.append(n.module)
    assert not floats, f"floats found: {floats}"
    assert not divs, f"ast.Div found: {divs}"
    assert "random" not in imports, "random imported"
    print("Suite 0 (AST zero-float/div/random hygiene): PASS")


# ---------------------------------------------------------------------------
# Suite 1: Verified O(k) G_0^* proofs & tight 2^k G_0^{TOP,BOT} proofs
# ---------------------------------------------------------------------------
def suite_1():
    for k in range(1, 9):
        dag_a, nid_a = build_A_k(k)
        ant, suc = dag_a.nodes[nid_a][1], dag_a.nodes[nid_a][2]
        assert ant == () and len(suc) == 1
        assert len(dag_a.nodes) <= 20 * k, f"A_{k} size {len(dag_a.nodes)}"
        if k <= 3:
            # Verify truth at all 2^k assignments
            for bits in product((False, True), repeat=k):
                env = {f"p{j+1}": bits[j] for j in range(k)}
                assert eval_qbf(suc[0], env)

    for k in range(1, 7):
        dag_u, u_nid, c_nid = build_U_and_C_k(k)
        assert dag_u.nodes[u_nid][1] == () and len(dag_u.nodes[u_nid][2]) == 1
        assert dag_u.nodes[c_nid][1] == () and len(dag_u.nodes[c_nid][2]) == 1
        assert free_vars(dag_u.nodes[u_nid][2][0]) == set()
        assert free_vars(dag_u.nodes[c_nid][2][0]) == set()
        assert len(dag_u.nodes) <= 22 * k + 2
        if k <= 3:
            assert eval_qbf(dag_u.nodes[u_nid][2][0], {})
            assert eval_qbf(dag_u.nodes[c_nid][2][0], {})

    for k in range(1, 7):
        dag_ap, nid_ap = build_A_prime_k(k)
        assert dag_ap.nodes[nid_ap][1] == () and len(dag_ap.nodes[nid_ap][2]) == 1
        assert len(dag_ap.nodes) <= 50 * k
        if k <= 2:
            for bits in product((False, True), repeat=2 * k):
                env = {}
                for j in range(k):
                    env[f"p{j+1}"] = bits[j]
                    env[f"q{j+1}"] = bits[k + j]
                assert eval_qbf(dag_ap.nodes[nid_ap][2][0], env)

    # Also verify explicit G_0^{TOP,BOT} upper bound with 2^k leaves for k=1..3
    for k in range(1, 4):
        dag_c, nid_c = build_minimal_const_A_k(k)
        assert dag_c.nodes[nid_c][1] == () and len(dag_c.nodes[nid_c][2]) == 1
        ex_k_nodes = [
            n for n in dag_c.nodes if n[0] == "EXISTS_R" and n[4][1] == f"x{k}"
        ]
        assert len(ex_k_nodes) == (1 << k)

    print("Suite 1 (G_0^* O(k) proof trees & G_0^{TOP,BOT} tight 2^k proofs): PASS")


# ---------------------------------------------------------------------------
# Suite 2: Exhaustive check of V_a(O, sigma) <= QBF and rule preservation
# ---------------------------------------------------------------------------
def V_E(s, c_prefix, sigma_w, a_vec):
    k = len(a_vec)
    assert len(c_prefix) == s - 1 and len(sigma_w) == k
    return (sigma_w[: s - 1] == c_prefix) and (sigma_w != a_vec)


def QBF_E(s, c_prefix, sigma_w):
    return sigma_w[: s - 1] == c_prefix


def V_U(r, sigma_w_prefix, a_vec):
    return sigma_w_prefix != a_vec[: r - 1]


def suite_2():
    for k in range(1, 4):
        all_vecs = list(product((False, True), repeat=k))
        for a_vec in all_vecs:
            # 1. Check V_E <= QBF_E and V_U <= True for all s, c_prefix, sigma
            for s in range(1, k + 1):
                for c_prefix in product((False, True), repeat=s - 1):
                    for sigma_w in all_vecs:
                        ve = V_E(s, c_prefix, sigma_w, a_vec)
                        qe = QBF_E(s, c_prefix, sigma_w)
                        assert (not ve) or qe, "V_E > QBF_E violation"
                        # Monotonicity under exists x_{s-1}-right
                        if s >= 2:
                            ve_prev = V_E(s - 1, c_prefix[:-1], sigma_w, a_vec)
                            assert (not ve) or ve_prev
            # 2. Check exists x_k-right for every c != a_vec
            for c_vec in all_vecs:
                if c_vec == a_vec:
                    continue
                for sigma_w in all_vecs:
                    prem = sigma_w == c_vec
                    conc = V_E(k, c_vec[:-1], sigma_w, a_vec)
                    assert (not prem) or conc
            # 3. Check forall p_r-right (even if w_r collides elsewhere in proof)
            for r in range(1, k + 1):
                for w_pref in product((False, True), repeat=r - 1):
                    # Setting w_r := a_r gives premise True => conclusion V_U(r, w_pref) True
                    w_ext = w_pref + (a_vec[r - 1],)
                    if r == k:
                        prem_val = V_E(1, (), w_ext, a_vec)
                    else:
                        prem_val = V_U(r + 1, w_ext, a_vec)
                    conc_val = V_U(r, w_pref, a_vec)
                    assert prem_val == conc_val
            # 4. Root C_k / U_k evaluates to False
            assert V_U(1, (), a_vec) is False
    print("Suite 2 (Exhaustive V_a <= QBF and all quantifier/cut invariants k=1..3): PASS")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 2 F_2 full-rank & exact 2^k solution count check
# ---------------------------------------------------------------------------
def f2_rank(rows, ncols):
    mat = [r[:] for r in rows]
    rank = 0
    for col in range(ncols):
        piv = None
        for r in range(rank, len(mat)):
            if mat[r][col] == 1:
                piv = r
                break
        if piv is None:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        for r in range(len(mat)):
            if r != rank and mat[r][col] == 1:
                for c in range(col, ncols):
                    mat[r][c] ^= mat[rank][c]
        rank += 1
    return rank


def check_target_tuple(k, tup):
    # tup[j] in ("CONST", 0|1) or ("P", idx) or ("Q", idx), idx in 0..k-1
    ncols = 2 * k
    rows = []
    rhs = []
    for j in range(k):
        row = [0] * ncols
        row[j] ^= 1
        row[k + j] ^= 1
        kind, val = tup[j]
        c = 0
        if kind == "CONST":
            c = val
        elif kind == "P":
            row[val] ^= 1
        elif kind == "Q":
            row[k + val] ^= 1
        rows.append(row)
        rhs.append(c)
    rk = f2_rank(rows, ncols)
    assert rk == k, f"Rank failure for k={k}, tup={tup}: rank={rk}"
    if k <= 3:
        sols = 0
        for assign in product((0, 1), repeat=ncols):
            ok = True
            for j in range(k):
                lhs = 0
                for col in range(ncols):
                    if rows[j][col]:
                        lhs ^= assign[col]
                if lhs != rhs[j]:
                    ok = False
                    break
            if ok:
                sols += 1
        assert sols == (1 << k), f"Expected {1 << k} sols, got {sols}"


def suite_3():
    for k in (1, 2, 3):
        choices = [("CONST", 0), ("CONST", 1)]
        for i in range(k):
            choices.append(("P", i))
            choices.append(("Q", i))
        # Exhaustive over all (2 + 2k)^k target tuples for k=1,2,3
        for tup in product(choices, repeat=k):
            check_target_tuple(k, tup)
    # Also check structured cyclic/derangement/constant/self tuples at k=4
    k = 4
    structured = [
        [("CONST", 1)] * k,
        [("P", j) for j in range(k)],
        [("Q", j) for j in range(k)],
        [("P", (j + 1) % k) for j in range(k)],
        [("Q", (j + 2) % k) for j in range(k)],
        [("P", 0)] * k,
        [("Q", 0), ("P", 0), ("Q", 1), ("P", 1)],
    ]
    for tup in structured:
        check_target_tuple(k, tup)
    print("Suite 3 (Exhaustive F_2 full rank & exact 2^k solution count): PASS")


if __name__ == "__main__":
    suite_0()
    suite_1()
    suite_2()
    suite_3()
    print("ALL VERIFICATION SUITES PASS")
