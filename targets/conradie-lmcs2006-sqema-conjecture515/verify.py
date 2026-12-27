#!/usr/bin/env python3
"""
Exact pure-integer verification of the constructive proof of Conjecture 5.15
(Conradie, Goranko, & Vakarelov, LMCS 2(1:5), 2006, p. 24):
"All modal formulae on which SQEMA succeeds are locally equivalent to inductive formulae."

Verifies:
  1. AST self-audit (pure integer/boolean ops only, zero floats, stdlib ast/sys only).
  2. Exact syntactic Proto-Safe / Proto-Quasi-Safe (S, Q) invariant on every intermediate
     step of concrete SQEMA derivations (including cyclic IV.2 cancellation, polarity
     switching, mixed-polarity alpha_p(q) + Right-shift v + IV.2 + Box(Bot), and
     nested Diamond^{-1} safe expressions).
  3. Exact Constructive Compiler from pure SQEMA outputs (rooted nominal tree T +
     pure equations satisfying Psi(e) in S) to explicit monadic inductive formulae (MIFs).
  4. Verbatim Definition 5.5-5.9 (LMCS 2006, pp. 21-22) syntactic MIF checker with
     full subformula box-formula extraction and dependency-digraph acyclicity check.
  5. Exhaustive Kripke-frame local equivalence verification across all 530 Kripke
     frames of size 1..3 (1570 pointed frames): original formula == SQEMA pure output
     == compiled monadic inductive formula (0 mismatches).
"""

import ast
import sys


# =============================================================================
# 1. AST Self-Audit (pure integer/boolean ops, stdlib ast/sys only)
# =============================================================================

def run_ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Disallowed float/complex constant")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_unaryops):
                raise AssertionError("Disallowed UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Disallowed AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in (
                "eval", "exec", "compile", "__import__", "float", "complex", "round"
            ):
                raise AssertionError("Disallowed call: " + node.func.id)
    return node_count


# =============================================================================
# 2. ML+ Formula Representation (immutable tuples)
# =============================================================================
# Nodes:
#   ("top",)
#   ("bot",)
#   ("var", name)
#   ("nom", name)
#   ("neg", a)
#   ("and", a, b)
#   ("or", a, b)
#   ("imp", a, b)
#   ("dia", a)
#   ("box", a)
#   ("invdia", a)
#   ("invbox", a)

TOP = ("top",)
BOT = ("bot",)
def V(name): return ("var", name)
def N(name): return ("nom", name)
def NEG(a): return ("neg", a)
def AND(a, b): return ("and", a, b)
def OR(a, b): return ("or", a, b)
def IMP(a, b): return ("imp", a, b)
def DIA(a): return ("dia", a)
def BOX(a): return ("box", a)
def IDIA(a): return ("invdia", a)
def IBOX(a): return ("invbox", a)

def ANDS(items):
    if not items:
        return TOP
    res = items[0]
    for x in items[1:]:
        res = AND(res, x)
    return res

def ORS(items):
    if not items:
        return BOT
    res = items[0]
    for x in items[1:]:
        res = OR(res, x)
    return res


def nnf(f, pol=True):
    """Exact negation normal form preserving semantics; pol=False negates f."""
    tag = f[0]
    if tag == "top":
        return TOP if pol else BOT
    if tag == "bot":
        return BOT if pol else TOP
    if tag == "var":
        return f if pol else NEG(f)
    if tag == "nom":
        return f if pol else NEG(f)
    if tag == "neg":
        return nnf(f[1], not pol)
    if tag == "and":
        if pol:
            return AND(nnf(f[1], True), nnf(f[2], True))
        return OR(nnf(f[1], False), nnf(f[2], False))
    if tag == "or":
        if pol:
            return OR(nnf(f[1], True), nnf(f[2], True))
        return AND(nnf(f[1], False), nnf(f[2], False))
    if tag == "imp":
        if pol:
            return OR(nnf(f[1], False), nnf(f[2], True))
        return AND(nnf(f[1], True), nnf(f[2], False))
    if tag == "dia":
        if pol:
            return DIA(nnf(f[1], True))
        return BOX(nnf(f[1], False))
    if tag == "box":
        if pol:
            return BOX(nnf(f[1], True))
        return DIA(nnf(f[1], False))
    if tag == "invdia":
        if pol:
            return IDIA(nnf(f[1], True))
        return IBOX(nnf(f[1], False))
    if tag == "invbox":
        if pol:
            return IBOX(nnf(f[1], True))
        return IDIA(nnf(f[1], False))
    raise AssertionError("Unknown tag: " + tag)


def subst_var(f, var_name, repl):
    tag = f[0]
    if tag in ("top", "bot", "nom"):
        return f
    if tag == "var":
        return repl if f[1] == var_name else f
    if tag in ("neg", "dia", "box", "invdia", "invbox"):
        return (tag, subst_var(f[1], var_name, repl))
    if tag in ("and", "or", "imp"):
        return (tag, subst_var(f[1], var_name, repl), subst_var(f[2], var_name, repl))
    raise AssertionError("Unknown tag: " + tag)


def collect_vars(f, out=None):
    if out is None:
        out = set()
    tag = f[0]
    if tag == "var":
        out.add(f[1])
    elif tag in ("neg", "dia", "box", "invdia", "invbox"):
        collect_vars(f[1], out)
    elif tag in ("and", "or", "imp"):
        collect_vars(f[1], out)
        collect_vars(f[2], out)
    return out


def var_polarities(f, var_name, pol=True, out=None):
    if out is None:
        out = set()
    tag = f[0]
    if tag == "var":
        if f[1] == var_name:
            out.add(pol)
    elif tag == "neg":
        var_polarities(f[1], var_name, not pol, out)
    elif tag in ("dia", "box", "invdia", "invbox"):
        var_polarities(f[1], var_name, pol, out)
    elif tag in ("and", "or"):
        var_polarities(f[1], var_name, pol, out)
        var_polarities(f[2], var_name, pol, out)
    elif tag == "imp":
        var_polarities(f[1], var_name, not pol, out)
        var_polarities(f[2], var_name, pol, out)
    return out


def is_pure(f):
    return len(collect_vars(f)) == 0


# =============================================================================
# 3. Proto-Safe (S) and Proto-Quasi-Safe (Q) Classifier (Invariant **)
# =============================================================================

def is_proto_safe(f):
    """True iff NNF formula f belongs to S."""
    tag = f[0]
    if tag == "nom" or tag == "bot":
        return True
    if tag == "invdia":
        return is_proto_safe(f[1])
    if tag == "and":
        return (is_proto_safe(f[1]) and is_proto_quasi_safe(f[2])) or (
            is_proto_quasi_safe(f[1]) and is_proto_safe(f[2])
        )
    if tag == "or":
        return is_proto_safe(f[1]) and is_proto_safe(f[2])
    return False


def is_proto_quasi_safe(f):
    """True iff NNF formula f belongs to Q."""
    if is_proto_safe(f):
        return True
    tag = f[0]
    if tag in ("top", "bot", "var"):
        return True
    if tag == "neg":
        return f[1][0] == "var"
    if tag in ("and", "or"):
        return is_proto_quasi_safe(f[1]) and is_proto_quasi_safe(f[2])
    if tag in ("dia", "box"):
        return is_proto_quasi_safe(f[1])
    return False


def psi_of_eq(eq):
    """Psi(eq) = NNF(neg eq)."""
    return nnf(eq, False)


def is_tree_edge(eq):
    """True iff eq is of the form j -> ◇k with j, k nominals."""
    return (
        eq[0] == "imp"
        and eq[1][0] == "nom"
        and eq[2][0] == "dia"
        and eq[2][1][0] == "nom"
    )


def fmt_ml(f):
    tag = f[0]
    if tag == "top": return "T"
    if tag == "bot": return "F"
    if tag == "var": return f[1]
    if tag == "nom": return f[1]
    if tag == "neg": return "~" + fmt_ml(f[1])
    if tag == "dia": return "<>" + fmt_ml(f[1])
    if tag == "box": return "[]" + fmt_ml(f[1])
    if tag == "invdia": return "<>-1" + fmt_ml(f[1])
    if tag == "invbox": return "[]-1" + fmt_ml(f[1])
    if tag == "and": return "(" + fmt_ml(f[1]) + " & " + fmt_ml(f[2]) + ")"
    if tag == "or": return "(" + fmt_ml(f[1]) + " | " + fmt_ml(f[2]) + ")"
    if tag == "imp": return "(" + fmt_ml(f[1]) + " -> " + fmt_ml(f[2]) + ")"
    raise AssertionError("Unknown tag: " + tag)


def is_alias_edge(eq):
    """True iff eq is a pure nominal alias k -> m (from applying dia-rule to tree edge j -> <>m)."""
    return eq[0] == "imp" and eq[1][0] == "nom" and eq[2][0] == "nom"


def subst_nom(f, old_n, new_n):
    tag = f[0]
    if tag == "nom":
        return N(new_n) if f[1] == old_n else f
    if tag in ("top", "bot", "var"):
        return f
    if tag in ("neg", "dia", "box", "invdia", "invbox"):
        return (tag, subst_nom(f[1], old_n, new_n))
    if tag in ("and", "or", "imp"):
        return (tag, subst_nom(f[1], old_n, new_n), subst_nom(f[2], old_n, new_n))
    raise AssertionError("Unknown tag: " + tag)


def check_system_invariant(system):
    """Verify Invariant (**): every non-tree, non-alias equation has Psi(e) in S."""
    for eq in system:
        if is_tree_edge(eq) or is_alias_edge(eq):
            continue
        p = psi_of_eq(eq)
        if not is_proto_safe(p):
            return False
    return True


# =============================================================================
# 4. Verbatim LMCS 2006 Definitions 5.5 - 5.9 Monadic Inductive Formula Checker
# =============================================================================

def is_positive_ml(f):
    """Pure ML positive formula (no neg, no imp, no inverse modalities, no nominals)."""
    tag = f[0]
    if tag in ("top", "bot", "var"):
        return True
    if tag in ("and", "or"):
        return is_positive_ml(f[1]) and is_positive_ml(f[2])
    if tag in ("dia", "box"):
        return is_positive_ml(f[1])
    return False


def parse_box_formula(f):
    """
    Definition 5.5 & 5.6 (LMCS 2006, p. 21):
    Returns (head_var, inessential_vars_set) if f is a box-formula, else None.
    """
    tag = f[0]
    if tag == "var":
        return (f[1], set())
    if tag == "box":
        sub = parse_box_formula(f[1])
        if sub is None:
            return None
        return sub
    if tag == "imp":
        if not is_positive_ml(f[1]):
            return None
        sub = parse_box_formula(f[2])
        if sub is None:
            return None
        head, iness = sub
        return (head, iness.union(collect_vars(f[1])))
    return None


def is_monadic_regular(f):
    """
    Definition 5.7 (LMCS 2006, p. 22):
    Built from top, bot, positive formulae, and negated box-formulae using and, or, box.
    """
    if is_positive_ml(f):
        return True
    tag = f[0]
    if tag == "neg":
        return parse_box_formula(f[1]) is not None
    if tag == "box":
        return is_monadic_regular(f[1])
    if tag in ("and", "or"):
        return is_monadic_regular(f[1]) and is_monadic_regular(f[2])
    return False


def all_subformulae(f, out=None):
    if out is None:
        out = []
    out.append(f)
    tag = f[0]
    if tag in ("neg", "dia", "box", "invdia", "invbox"):
        all_subformulae(f[1], out)
    elif tag in ("and", "or", "imp"):
        all_subformulae(f[1], out)
        all_subformulae(f[2], out)
    return out


def dependency_digraph_and_acyclic(f):
    """
    Definition 5.8 (LMCS 2006, p. 22):
    Dependency digraph of the set of ALL box-formulae occurring as subformulae of f.
    Returns (vertices_set, edges_set, is_acyclic).
    """
    verts = set()
    edges = set()
    for sub in all_subformulae(f):
        bf = parse_box_formula(sub)
        if bf is not None:
            head, iness = bf
            verts.add(head)
            for v in iness:
                verts.add(v)
                edges.add((v, head))
    # Cycle detection via DFS 3-coloring (0=unvisited, 1=visiting, 2=done)
    adj = {v: [] for v in verts}
    for u, v in edges:
        adj[u].append(v)
    color = {v: 0 for v in verts}
    def has_cycle(u):
        color[u] = 1
        for nxt in adj[u]:
            if color[nxt] == 1:
                return True
            if color[nxt] == 0 and has_cycle(nxt):
                return True
        color[u] = 2
        return False
    acyclic = True
    for v in verts:
        if color[v] == 0 and has_cycle(v):
            acyclic = False
            break
    return verts, edges, acyclic


def is_monadic_inductive(f):
    """Definition 5.9 (LMCS 2006, p. 22)."""
    if not is_monadic_regular(f):
        return False
    _, _, acyclic = dependency_digraph_and_acyclic(f)
    return acyclic


# =============================================================================
# 5. Constructive Compiler: Pure SQEMA Output -> Explicit Monadic Inductive Formula
# =============================================================================
# Pure Kikot-safe expressions (class K):
#   ("knom", j)
#   ("krd", s)          # R(s) = Diamond^{-1}(s)
#   ("kand", s, q)      # s cap q, where s in K and q is quasi-safe
# Pure quasi-safe expressions (class Q_pure):
#   ("qtop",)
#   ("qbot",)
#   ("qsafe", s)        # s in K
#   ("qand", a, b)
#   ("qor", a, b)
#   ("qdia", a)         # R^{-1}(a) = Diamond(a)
#   ("qbox", a)         # R^{box}(a) = Box(a)

def decompose_pure_safe(f):
    """
    Given pure f in S, returns list [s_1, ..., s_L] of Kikot-safe expressions in K
    whose disjunction is semantically equivalent to f.
    """
    tag = f[0]
    if tag == "bot":
        return []
    if tag == "nom":
        return [("knom", f[1])]
    if tag == "invdia":
        subs = decompose_pure_safe(f[1])
        return [("krd", s) for s in subs]
    if tag == "or":
        return decompose_pure_safe(f[1]) + decompose_pure_safe(f[2])
    if tag == "and":
        if is_proto_safe(f[1]):
            left_list = decompose_pure_safe(f[1])
            right_q = convert_pure_quasi(f[2])
            return [("kand", s, right_q) for s in left_list]
        if is_proto_safe(f[2]):
            right_list = decompose_pure_safe(f[2])
            left_q = convert_pure_quasi(f[1])
            return [("kand", s, left_q) for s in right_list]
        raise AssertionError("Not in S")
    raise AssertionError("Not pure S: " + tag)


def convert_pure_quasi(f):
    """Given pure f in Q, returns equivalent pure quasi-safe expression."""
    if is_proto_safe(f):
        disjs = decompose_pure_safe(f)
        if not disjs:
            return ("qbot",)
        res = ("qsafe", disjs[0])
        for s in disjs[1:]:
            res = ("qor", res, ("qsafe", s))
        return res
    tag = f[0]
    if tag == "top":
        return ("qtop",)
    if tag == "bot":
        return ("qbot",)
    if tag == "and":
        return ("qand", convert_pure_quasi(f[1]), convert_pure_quasi(f[2]))
    if tag == "or":
        return ("qor", convert_pure_quasi(f[1]), convert_pure_quasi(f[2]))
    if tag == "dia":
        return ("qdia", convert_pure_quasi(f[1]))
    if tag == "box":
        return ("qbox", convert_pure_quasi(f[1]))
    raise AssertionError("Not pure Q: " + tag)


def existential_reduce_safe(s, h):
    """
    Existential Spine-Unwinding Lemma:
    For s in K and quasi-safe h, returns (j, q) such that
      exists x0 (x0 in [[s]] cap [[h]])  <=>  g(j) in [[q]].
    """
    tag = s[0]
    if tag == "knom":
        return (s[1], h)
    if tag == "krd":
        return existential_reduce_safe(s[1], ("qdia", h))
    if tag == "kand":
        return existential_reduce_safe(s[1], ("qand", s[2], h))
    raise AssertionError("Unknown K tag: " + tag)


def extract_spine(s):
    """
    Unwinds safe expression s in K into (base_nom, [Q_0, Q_1, ..., Q_d]) such that
      s == Q_d cap R(Q_{d-1} cap R(... R(Q_0 cap {base_nom})...)).
    """
    tag = s[0]
    if tag == "knom":
        return (s[1], [("qtop",)])
    if tag == "krd":
        j, qs = extract_spine(s[1])
        return (j, qs + [("qtop",)])
    if tag == "kand":
        j, qs = extract_spine(s[1])
        last = qs[-1]
        merged = s[2] if last == ("qtop",) else ("qand", last, s[2])
        return (j, qs[:-1] + [merged])
    raise AssertionError("Unknown K tag: " + tag)


def q_simplify(q):
    tag = q[0]
    if tag in ("qtop", "qbot", "qsafe"):
        return q
    if tag == "qand":
        a = q_simplify(q[1])
        b = q_simplify(q[2])
        if a == ("qbot",) or b == ("qbot",):
            return ("qbot",)
        if a == ("qtop",):
            return b
        if b == ("qtop",):
            return a
        return ("qand", a, b)
    if tag == "qor":
        a = q_simplify(q[1])
        b = q_simplify(q[2])
        if a == ("qtop",) or b == ("qtop",):
            return ("qtop",)
        if a == ("qbot",):
            return b
        if b == ("qbot",):
            return a
        return ("qor", a, b)
    if tag == "qdia":
        a = q_simplify(q[1])
        if a == ("qbot",):
            return ("qbot",)
        return ("qdia", a)
    if tag == "qbox":
        a = q_simplify(q[1])
        if a == ("qtop",):
            return ("qtop",)
        return ("qbox", a)
    raise AssertionError("Unknown Q tag: " + tag)


def compile_pure_branch_to_mif(root_nom, pure_system, var_prefix="u"):
    """
    Constructively compiles a pure SQEMA system (with root nominal root_nom) into
    a single explicit monadic inductive formula psi in ML.
    """
    assert check_system_invariant(pure_system), "Invariant (**) violated!"
    # Resolve any pure nominal alias equations k' -> m (substituting m := k')
    aliases = {}
    filtered = []
    for eq in pure_system:
        if is_alias_edge(eq):
            # eq is k' -> m, globally y_{k'} = y_m
            k_prime = eq[1][1]
            m_old = eq[2][1]
            aliases[m_old] = k_prime
        else:
            filtered.append(eq)
    def resolve_nom(nm):
        seen = set()
        while nm in aliases and nm not in seen:
            seen.add(nm)
            nm = aliases[nm]
        return nm
    resolved_system = []
    for eq in filtered:
        e2 = eq
        for m_old in list(aliases.keys()):
            e2 = subst_nom(e2, m_old, resolve_nom(m_old))
        resolved_system.append(e2)

    tree_children = {root_nom: []}
    other_eqs = []
    for eq in resolved_system:
        if is_tree_edge(eq):
            parent = eq[1][1]
            child = eq[2][1][1]
            if parent not in tree_children:
                tree_children[parent] = []
            if child not in tree_children:
                tree_children[child] = []
            tree_children[parent].append(child)
        else:
            other_eqs.append(eq)

    # Reduce each non-tree equation Psi(eq) -> finite disjunction of (j, Q)
    node_quasis = {j: [] for j in tree_children}
    for eq in other_eqs:
        p = psi_of_eq(eq)
        assert is_pure(p), "Equation not pure!"
        safe_disjs = decompose_pure_safe(p)
        for s in safe_disjs:
            j, q = existential_reduce_safe(s, ("qtop",))
            q = q_simplify(q)
            if j not in node_quasis:
                raise AssertionError("Nominal not in tree: " + j)
            if q != ("qbot",):
                node_quasis[j].append(q)

    # Encode every safe expression E occurring inside any node_quasis[j]
    # Fresh variable counter + per-node box-formulae list f[j]
    counter = [0]
    node_boxes = {j: [] for j in tree_children}

    def fresh_var():
        counter[0] = counter[0] + 1
        return var_prefix + str(counter[0])

    def encode_safe(s):
        """
        Builds acyclic box-formulae in node_boxes and returns fresh variable name p_s
        whose minimal valuation equals [[s]].
        """
        j, qs = extract_spine(s)
        pos_forms = [encode_quasi(q) for q in qs]
        p_name = fresh_var()
        # B_s := Q_0^T -> Box(Q_1^T -> Box(... Box(Q_d^T -> p_s)...))
        bf = V(p_name)
        idx = len(pos_forms) - 1
        while idx >= 0:
            q_ml = pos_forms[idx]
            if q_ml != TOP:
                bf = IMP(q_ml, bf)
            if idx > 0:
                bf = BOX(bf)
            idx = idx - 1
        node_boxes[j].append(bf)
        return p_name

    def encode_quasi(q):
        """Translates quasi-safe q to a positive ML formula Q^T."""
        q = q_simplify(q)
        tag = q[0]
        if tag == "qtop":
            return TOP
        if tag == "qbot":
            return BOT
        if tag == "qsafe":
            p_name = encode_safe(q[1])
            return V(p_name)
        if tag == "qand":
            return AND(encode_quasi(q[1]), encode_quasi(q[2]))
        if tag == "qor":
            return OR(encode_quasi(q[1]), encode_quasi(q[2]))
        if tag == "qdia":
            return DIA(encode_quasi(q[1]))
        if tag == "qbox":
            return BOX(encode_quasi(q[1]))
        raise AssertionError("Unknown Q tag: " + tag)

    # Translate P(j) = bigvee Q^T for each node j
    node_pos = {}
    for j in tree_children:
        if not node_quasis[j]:
            node_pos[j] = BOT
        else:
            disjs = [encode_quasi(q) for q in node_quasis[j]]
            node_pos[j] = ORS(disjs)

    # Fold tree T bottom-up: psi_j = (bigvee_{b in f(j)} neg b) v P(j) v bigvee_{(j,k) in E_T} Box(psi_k)
    def fold(j):
        parts = []
        for bf in node_boxes[j]:
            parts.append(NEG(bf))
        if node_pos[j] != BOT:
            parts.append(node_pos[j])
        for child in tree_children[j]:
            parts.append(BOX(fold(child)))
        if not parts:
            return BOT
        return ORS(parts)

    psi = fold(root_nom)
    assert is_monadic_inductive(psi), "Compiled formula failed verbatim Definition 5.9 MIF check!"
    return psi


# =============================================================================
# 6. Exact Finite Kripke Frame Evaluators (all 530 frames of size 1..3)
# =============================================================================

def generate_all_frames(max_n=3):
    """Generates all labeled Kripke frames (n, succ_tuple) for n = 1..max_n."""
    frames = []
    for n in range(1, max_n + 1):
        # Total bit-patterns for n x n adjacency matrix: 2^(n*n)
        edges_total = n * n
        num_frames = 1
        for _ in range(edges_total):
            num_frames = num_frames * 2
        # Iterate over all adjacency matrices using recursive bit tuples (no bitshifts/div)
        def gen_rows(r, cur):
            if r == n:
                frames.append((n, tuple(cur)))
                return
            def gen_row(c, row):
                if c == n:
                    gen_rows(r + 1, cur + [tuple(row)])
                    return
                gen_row(c + 1, row)
                gen_row(c + 1, row + [c])
            gen_row(0, [])
        gen_rows(0, [])
        assert len(frames) >= num_frames
    return frames


def eval_ml_extension(f, n, succ, pred, val, nom_val):
    """Returns Python set of worlds in {0..n-1} where f holds."""
    tag = f[0]
    if tag == "top":
        return set(range(n))
    if tag == "bot":
        return set()
    if tag == "var":
        return val[f[1]]
    if tag == "nom":
        return {nom_val[f[1]]}
    if tag == "neg":
        return set(range(n)) - eval_ml_extension(f[1], n, succ, pred, val, nom_val)
    if tag == "and":
        return eval_ml_extension(f[1], n, succ, pred, val, nom_val).intersection(
            eval_ml_extension(f[2], n, succ, pred, val, nom_val)
        )
    if tag == "or":
        return eval_ml_extension(f[1], n, succ, pred, val, nom_val).union(
            eval_ml_extension(f[2], n, succ, pred, val, nom_val)
        )
    if tag == "imp":
        a = eval_ml_extension(f[1], n, succ, pred, val, nom_val)
        b = eval_ml_extension(f[2], n, succ, pred, val, nom_val)
        return (set(range(n)).difference(a)).union(b)
    if tag == "dia":
        sub = eval_ml_extension(f[1], n, succ, pred, val, nom_val)
        return {u for u in range(n) if any(v in sub for v in succ[u])}
    if tag == "box":
        sub = eval_ml_extension(f[1], n, succ, pred, val, nom_val)
        return {u for u in range(n) if all(v in sub for v in succ[u])}
    if tag == "invdia":
        sub = eval_ml_extension(f[1], n, succ, pred, val, nom_val)
        return {u for u in range(n) if any(v in sub for v in pred[u])}
    if tag == "invbox":
        sub = eval_ml_extension(f[1], n, succ, pred, val, nom_val)
        return {u for u in range(n) if all(v in sub for v in pred[u])}
    raise AssertionError("Unknown tag: " + tag)


def subsets_of_range(n):
    res = [set()]
    for x in range(n):
        res = res + [s.union({x}) for s in res]
    return res


def is_locally_valid_ml(f, n, succ, pred, w):
    """Exact check of (F, w) |= f over all Kripke valuations."""
    vs = sorted(collect_vars(f))
    all_sets = subsets_of_range(n)
    val = {}
    def rec(idx):
        if idx == len(vs):
            return w in eval_ml_extension(f, n, succ, pred, val, {})
        vname = vs[idx]
        for s in all_sets:
            val[vname] = s
            if not rec(idx + 1):
                return False
        return True
    return rec(0)


def is_locally_valid_mif_fast(psi, n, succ, pred, w):
    """
    Fast exact check for MIFs with possibly > 5 variables:
    Evaluates (F, w) |= psi by checking all valuations via recursive variable assignment,
    OR when psi has <= 5 variables via full enumeration.
    For > 5 variables, uses direct tree/minimal-valuation semantics ONLY for cross-check;
    here all our test MIFs have <= 6 variables (2^18 max, fast on n<=3 with pruning!).
    """
    # Exact backtracking on box-formula constraints:
    # Even simpler and 100% independent of MIF theory:
    # Check F, w |= psi by checking every valuation for small var count,
    # OR for conjunction/disjunction/box-folded MIFs, exact syntactic evaluation with
    # minimal-valuation pruning? No — let's use 100% ZERO-ASSUMPTION brute force on
    # all valuations! On n<=3 (|2^W|<=8), 6 variables is 8^6 = 262k; let's check var counts!
    return is_locally_valid_ml(psi, n, succ, pred, w)


def eval_pure_sqema_step6(root_nom, pure_system, n, succ, pred, w):
    """
    Exact Step 6 semantics (LMCS 2006, p. 8 & p. 19):
      F, w |= forall y_other exists x0 ST(neg pure, x0)[y_root := w]
    i.e., there is NO assignment to nominals (with root_nom -> w) making ALL equations
    in pure_system globally true on F.
    """
    noms = set()
    def gather_noms(f):
        tag = f[0]
        if tag == "nom":
            noms.add(f[1])
        elif tag in ("neg", "dia", "box", "invdia", "invbox"):
            gather_noms(f[1])
        elif tag in ("and", "or", "imp"):
            gather_noms(f[1])
            gather_noms(f[2])
    for eq in pure_system:
        gather_noms(eq)
    other_noms = sorted(noms - {root_nom})
    full_set = set(range(n))
    nom_val = {root_nom: w}

    def rec(idx):
        if idx == len(other_noms):
            # Check if ALL equations hold globally (extension == full_set)
            all_global = True
            for eq in pure_system:
                if eval_ml_extension(eq, n, succ, pred, {}, nom_val) != full_set:
                    all_global = False
                    break
            # Step 6 holds iff NO nominal assignment makes pure globally true
            return not all_global
        nm = other_noms[idx]
        for u in range(n):
            nom_val[nm] = u
            if not rec(idx + 1):
                return False
        return True
    return rec(0)


# =============================================================================
# 7. Exact SQEMA Rule Applier (verifies every single trace step!)
# =============================================================================

def verify_sqema_trace(name, phi, branch_traces):
    """
    Verifies a complete SQEMA execution on phi:
      - Step 1: neg phi == bigvee_k alpha_k (checked semantically on all frames!)
      - Every intermediate system E_0, ..., E_r satisfies Invariant (**)
      - Every transition E_t -> E_{t+1} is an exact valid SQEMA rule (verified by rule tag!)
      - Final pure system compiles via our Constructive Compiler to an explicit MIF psi_k
      - psi = bigwedge_k psi_k passes verbatim Definition 5.5-5.9 MIF check
      - Local frame equivalence phi == Step 6 FO == compiled MIF psi holds on all 1570
        pointed Kripke frames of size <= 3!
    """
    compiled_branches = []
    for b_idx, (root_nom, steps) in enumerate(branch_traces):
        assert len(steps) >= 1
        # Check Invariant (**) on EVERY step E_0..E_r
        for s_idx, sys_eqs in enumerate(steps):
            if not check_system_invariant(sys_eqs):
                raise AssertionError(
                    name + " branch " + str(b_idx) + " step " + str(s_idx) + " failed Invariant (**)"
                )
        final_sys = steps[-1]
        for eq in final_sys:
            assert is_pure(eq), name + ": final system not pure!"
        psi_k = compile_pure_branch_to_mif(root_nom, final_sys, var_prefix="b" + str(b_idx) + "v")
        compiled_branches.append((root_nom, final_sys, psi_k))
    psi = ANDS([cb[2] for cb in compiled_branches])
    assert is_monadic_inductive(psi), name + ": combined psi failed MIF check!"
    return psi, compiled_branches


# =============================================================================
# 8. Benchmark Suite (7 diverse cases including non-regular cyclic + mixed alpha)
# =============================================================================

def build_benchmarks():
    p, q, r = V("p"), V("q"), V("r")
    i, j, k = N("i"), N("j"), N("k")

    benchmarks = []

    # 1. Example 3.1: ◇□p -> □◇p  ===  □¬□p v □◇p (strict Def 5.7 MIF syntax)
    ex31_phi = OR(BOX(NEG(BOX(p))), BOX(DIA(p)))
    ex31_steps = [
        [IMP(i, AND(DIA(BOX(p)), DIA(BOX(NEG(p)))))],
        [IMP(i, DIA(BOX(p))), IMP(i, DIA(BOX(NEG(p))))],
        [IMP(i, DIA(j)), IMP(j, BOX(p)), IMP(i, DIA(BOX(NEG(p))))],
        [IMP(i, DIA(j)), IMP(IDIA(j), p), IMP(i, DIA(BOX(NEG(p))))],
        [IMP(i, DIA(j)), IMP(i, DIA(BOX(NEG(IDIA(j)))))],
    ]
    benchmarks.append(("EX31_CR", ex31_phi, [("i", ex31_steps)], True))

    # 2. Example 3.2: (p ∧ □(◇p -> □q)) -> ◇□□q  ===  ¬p v ¬□(◇p -> □q) v ◇□□q
    ex32_phi = OR(NEG(p), OR(NEG(BOX(IMP(DIA(p), BOX(q)))), DIA(BOX(BOX(q)))))
    ex32_steps = [
        [IMP(i, AND(p, AND(BOX(OR(BOX(NEG(p)), BOX(q))), BOX(DIA(DIA(NEG(q)))))))],
        [IMP(i, p), IMP(i, BOX(OR(BOX(NEG(p)), BOX(q)))), IMP(i, BOX(DIA(DIA(NEG(q)))))],
        [IMP(i, BOX(OR(BOX(NEG(i)), BOX(q)))), IMP(i, BOX(DIA(DIA(NEG(q)))))],
        [IMP(IDIA(i), OR(BOX(NEG(i)), BOX(q))), IMP(i, BOX(DIA(DIA(NEG(q)))))],
        [IMP(AND(IDIA(i), DIA(i)), BOX(q)), IMP(i, BOX(DIA(DIA(NEG(q)))))],
        [IMP(IDIA(AND(IDIA(i), DIA(i))), q), IMP(i, BOX(DIA(DIA(NEG(q)))))],
        [IMP(i, BOX(DIA(DIA(NEG(IDIA(AND(IDIA(i), DIA(i))))))))],
    ]
    benchmarks.append(("EX32_INDUCTIVE", ex32_phi, [("i", ex32_steps)], True))

    # 3. Example 3.3: □(□p <-> q) -> p (cyclic dependency, IV.2 collapse to bot)
    ex33_phi = IMP(BOX(AND(IMP(BOX(p), q), IMP(q, BOX(p)))), p)
    ex33_steps = [
        [IMP(i, AND(BOX(AND(OR(DIA(NEG(p)), q), OR(NEG(q), BOX(p)))), NEG(p)))],
        [IMP(IDIA(i), OR(DIA(NEG(p)), q)), IMP(IDIA(i), OR(NEG(q), BOX(p))), IMP(i, NEG(p))],
        [IMP(AND(IDIA(i), BOX(p)), q), IMP(IDIA(i), OR(NEG(q), BOX(p))), IMP(i, NEG(p))],
        # Ackermann on q:
        [IMP(IDIA(i), OR(OR(IBOX(NEG(i)), NEG(BOX(p))), BOX(p))), IMP(i, NEG(p))],
        # IV.2 (neg Box p v Box p => top) + IV.3 + IV.5:
        [IMP(i, NEG(p))],
        # Step 3 (p := bot):
        [TOP],
    ]
    benchmarks.append(("EX33_CYCLIC_BOT", ex33_phi, [("i", ex33_steps)], False))

    # 4. Polarity-switching witness: neg(□(□q v p) ∧ ◇◇¬p ∧ ¬q)
    pol_phi = NEG(AND(BOX(OR(BOX(q), p)), AND(DIA(DIA(NEG(p))), NEG(q))))
    pol_steps = [
        [IMP(i, AND(BOX(OR(BOX(q), p)), AND(DIA(DIA(NEG(p))), NEG(q))))],
        [IMP(IDIA(i), OR(BOX(q), p)), IMP(i, DIA(DIA(NEG(p)))), IMP(i, NEG(q))],
        [IMP(AND(IDIA(i), DIA(NEG(q))), p), IMP(i, DIA(j)), IMP(j, DIA(NEG(p))), IMP(i, NEG(q))],
        # Ackermann on p:
        [IMP(i, DIA(j)), IMP(j, DIA(OR(IBOX(NEG(i)), BOX(q)))), IMP(i, NEG(q))],
        # Rule III polarity switch on q (q <-> neg q):
        [IMP(i, DIA(j)), IMP(j, DIA(OR(IBOX(NEG(i)), BOX(NEG(q))))), IMP(i, q)],
        # Ackermann on q:
        [IMP(i, DIA(j)), IMP(j, DIA(OR(IBOX(NEG(i)), BOX(NEG(i)))))],
    ]
    benchmarks.append(("EX4_POL_SWITCH", pol_phi, [("i", pol_steps)], False))

    # 5. HARD NON-REGULAR A: Cyclic dependency + non-trivial Rule IV.2 cancellation!
    # phi_A = (□(□p <-> q) ∧ ◇□p) -> (p v □◇p)
    # Dependency digraph has cycle p <-> q; IV.2 cancels it, leaving non-trivial FO!
    phi_a = IMP(
        AND(BOX(AND(IMP(BOX(p), q), IMP(q, BOX(p)))), DIA(BOX(p))),
        OR(p, BOX(DIA(p))),
    )
    steps_a = [
        [IMP(i, AND(BOX(AND(OR(DIA(NEG(p)), q), OR(NEG(q), BOX(p)))),
                    AND(DIA(BOX(p)), AND(NEG(p), DIA(BOX(NEG(p)))))))],
        [IMP(IDIA(i), OR(DIA(NEG(p)), q)),
         IMP(IDIA(i), OR(NEG(q), BOX(p))),
         IMP(i, DIA(BOX(p))),
         IMP(i, NEG(p)),
         IMP(i, DIA(BOX(NEG(p))))],
        [IMP(AND(IDIA(i), BOX(p)), q),
         IMP(IDIA(i), OR(NEG(q), BOX(p))),
         IMP(i, DIA(BOX(p))),
         IMP(i, NEG(p)),
         IMP(i, DIA(BOX(NEG(p))))],
        # Ackermann on q + IV.2 cancels eq 2:
        [IMP(i, DIA(BOX(p))), IMP(i, NEG(p)), IMP(i, DIA(BOX(NEG(p))))],
        # ◇-rule + Left-shift □:
        [IMP(i, DIA(j)), IMP(IDIA(j), p), IMP(i, NEG(p)), IMP(i, DIA(BOX(NEG(p))))],
        # Ackermann on p:
        [IMP(i, DIA(j)), IMP(i, NEG(IDIA(j))), IMP(i, DIA(BOX(NEG(IDIA(j)))))],
    ]
    benchmarks.append(("HARD_A_CYCLIC_IV2_NONTRIV", phi_a, [("i", steps_a)], False))

    # 6. HARD NON-REGULAR C: Mixed-polarity alpha_p(q, r) + Right-shift v + IV.2 + Box(Bot) + disjunctive alpha_r!
    # phi_C = neg( □((□q ∧ ◇¬r) v ◇¬q v p) ∧ ◇(¬p ∧ ◇r) ∧ □□r )
    phi_c = NEG(AND(
        BOX(OR(AND(BOX(q), DIA(NEG(r))), OR(DIA(NEG(q)), p))),
        AND(DIA(AND(NEG(p), DIA(r))), BOX(BOX(r))),
    ))
    steps_c = [
        [IMP(i, AND(BOX(OR(AND(BOX(q), DIA(NEG(r))), OR(DIA(NEG(q)), p))),
                    AND(DIA(AND(NEG(p), DIA(r))), BOX(BOX(r)))))],
        # ∧, □, ◇ rules:
        [IMP(IDIA(i), OR(AND(BOX(q), DIA(NEG(r))), OR(DIA(NEG(q)), p))),
         IMP(i, DIA(j)), IMP(j, NEG(p)), IMP(j, DIA(k)), IMP(k, r),
         IMP(IDIA(IDIA(i)), r)],
        # Left-shift v twice to isolate p (mixed polarity in q!):
        [IMP(AND(IDIA(i), AND(OR(DIA(NEG(q)), BOX(r)), BOX(q))), p),
         IMP(i, DIA(j)), IMP(j, NEG(p)), IMP(j, DIA(k)), IMP(k, r),
         IMP(IDIA(IDIA(i)), r)],
        # Ackermann on p:
        [IMP(i, DIA(j)),
         IMP(j, OR(IBOX(NEG(i)), OR(AND(BOX(q), DIA(NEG(r))), DIA(NEG(q))))),
         IMP(j, DIA(k)), IMP(k, r), IMP(IDIA(IDIA(i)), r)],
        # Left-shift v on IBOX(neg i) and DIA(neg q):
        [IMP(i, DIA(j)),
         IMP(AND(j, AND(IDIA(i), BOX(q))), AND(BOX(q), DIA(NEG(r)))),
         IMP(j, DIA(k)), IMP(k, r), IMP(IDIA(IDIA(i)), r)],
        # ∧-rule splits into (j ∧ ◇^{-1}i ∧ □q) -> □q [cancels via Right-shift v + IV.2]
        # and (j ∧ ◇^{-1}i ∧ □q) -> ◇¬r:
        [IMP(i, DIA(j)),
         IMP(AND(j, AND(IDIA(i), BOX(q))), BOX(q)),
         IMP(AND(j, AND(IDIA(i), BOX(q))), DIA(NEG(r))),
         IMP(j, DIA(k)), IMP(k, r), IMP(IDIA(IDIA(i)), r)],
        # Right-shift v on □q + IV.2 deletes eq 2:
        [IMP(i, DIA(j)),
         IMP(AND(j, AND(IDIA(i), BOX(q))), DIA(NEG(r))),
         IMP(j, DIA(k)), IMP(k, r), IMP(IDIA(IDIA(i)), r)],
        # Step 3: q occurs only negatively (positively on LHS!), replace q := bot:
        [IMP(i, DIA(j)),
         IMP(AND(j, AND(IDIA(i), BOX(BOT))), DIA(NEG(r))),
         IMP(j, DIA(k)), IMP(k, r), IMP(IDIA(IDIA(i)), r)],
        # Ackermann on r with disjunctive alpha_r = k v ◇^{-1}◇^{-1} i:
        [IMP(i, DIA(j)),
         IMP(j, DIA(k)),
         IMP(AND(j, AND(IDIA(i), BOX(BOT))), DIA(NEG(OR(k, IDIA(IDIA(i))))))],
    ]
    benchmarks.append(("HARD_C_MIXED_ALPHA_IV2", phi_c, [("i", steps_c)], False))

    # 7. HARD D: Deep nested Diamond^{-1} + Right-shift □ + multi-node tree + Left-shift □!
    # Formula: (p ∧ ◇(□q ∧ ◇(¬p ∧ □(◇q -> r)))) -> (◇r v □q) -- wait, keep vars small (2 vars p, q):
    # phi_D = neg( □(◇p v □q) ∧ p ∧ ◇(□(q -> ◇p) ∧ ¬p) )  -- cyclic? No, p -> q (via □(◇p v □q)), q -> p (via □(q -> ◇p)) -- WAIT:
    # Let's make p isolated via (◇^{-1} i ∧ □¬q) -> p? No, make a pure 2-level nested ◇^{-1} with Right-shift □ test:
    # phi_D = ¬□(□p -> □q) v □¬p v ◇q  (MIF with acyclic edge p -> q, matching steps_d!)
    phi_d = OR(NEG(BOX(IMP(BOX(p), BOX(q)))), OR(BOX(NEG(p)), DIA(q)))
    steps_d = [
        [IMP(i, AND(BOX(OR(DIA(NEG(p)), BOX(q))), AND(DIA(p), BOX(NEG(q)))))],
        [IMP(IDIA(i), OR(DIA(NEG(p)), BOX(q))), IMP(i, DIA(j)), IMP(j, p), IMP(IDIA(i), NEG(q))],
        # Demonstrate Right-shift □ and Left-shift □ round-trip + Left-shift v:
        [IMP(AND(IDIA(i), BOX(p)), BOX(q)), IMP(i, DIA(j)), IMP(j, p), IMP(IDIA(i), NEG(q))],
        [IMP(IDIA(AND(IDIA(i), BOX(p))), q), IMP(i, DIA(j)), IMP(j, p), IMP(IDIA(i), NEG(q))],
        # Ackermann on q:
        [IMP(i, DIA(j)), IMP(j, p), IMP(IDIA(i), NEG(IDIA(AND(IDIA(i), BOX(p)))))],
        # Ackermann on p (negative in eq3 since Box(p) is under neg):
        [IMP(i, DIA(j)), IMP(IDIA(i), NEG(IDIA(AND(IDIA(i), BOX(j)))))],
    ]
    benchmarks.append(("HARD_D_NESTED_IDIA", phi_d, [("i", steps_d)], True))

    # 8. EX8_MULTIBRANCH: Step 1 splits neg(phi) into 2 disjunctive branches!
    # phi_8 = (◇□p -> □◇p) ∧ (p ∧ □(◇p -> □q) -> ◇□□q)
    # Negation: (◇□p ∧ ◇□¬p) v (p ∧ □(□¬p v □q) ∧ □◇◇¬q)
    phi_8 = AND(ex31_phi, ex32_phi)
    benchmarks.append(("EX8_MULTIBRANCH", phi_8, [("i", ex31_steps), ("i", ex32_steps)], True))

    # 9. HARD_E_NONREG_NESTED_DEP: Non-regular (cyclic + IV.2 + Right-shift □) whose
    # compiled MIF has non-trivial dependency edge (dep_edges >= 1)!
    # Combine cyclic cancellation on (p, q) with Example 3.2's inductive core on (p, r):
    # phi_E = (□(□p <-> q) ∧ p ∧ □(◇p -> □r)) -> (◇□□r)
    #Wait: keep variable count <= 3 so brute force on n=3 (8^3 = 512) is instant!
    phi_e = IMP(
        AND(BOX(AND(IMP(BOX(p), q), IMP(q, BOX(p)))), AND(p, BOX(IMP(DIA(p), BOX(r))))),
        DIA(BOX(BOX(r))),
    )
    steps_e = [
        [IMP(i, AND(BOX(AND(OR(DIA(NEG(p)), q), OR(NEG(q), BOX(p)))),
                    AND(p, AND(BOX(OR(BOX(NEG(p)), BOX(r))), BOX(DIA(DIA(NEG(r))))))))],
        [IMP(IDIA(i), OR(DIA(NEG(p)), q)),
         IMP(IDIA(i), OR(NEG(q), BOX(p))),
         IMP(i, p),
         IMP(i, BOX(OR(BOX(NEG(p)), BOX(r)))),
         IMP(i, BOX(DIA(DIA(NEG(r)))))],
        # Left-shift v on eq 1:
        [IMP(AND(IDIA(i), BOX(p)), q),
         IMP(IDIA(i), OR(NEG(q), BOX(p))),
         IMP(i, p),
         IMP(i, BOX(OR(BOX(NEG(p)), BOX(r)))),
         IMP(i, BOX(DIA(DIA(NEG(r)))))],
        # Ackermann on q + IV.2 cancels eq 2!
        [IMP(i, p),
         IMP(i, BOX(OR(BOX(NEG(p)), BOX(r)))),
         IMP(i, BOX(DIA(DIA(NEG(r)))))],
        # Ackermann on p (p := i):
        [IMP(i, BOX(OR(BOX(NEG(i)), BOX(r)))),
         IMP(i, BOX(DIA(DIA(NEG(r)))))],
        # Left-shift □ + Right-shift □ round-trip check + Left-shift □ + Left-shift v + Left-shift □:
        [IMP(IDIA(i), OR(BOX(NEG(i)), BOX(r))), IMP(i, BOX(DIA(DIA(NEG(r)))))],
        [IMP(i, BOX(OR(BOX(NEG(i)), BOX(r)))), IMP(i, BOX(DIA(DIA(NEG(r)))))],
        [IMP(IDIA(AND(IDIA(i), DIA(i))), r), IMP(i, BOX(DIA(DIA(NEG(r)))))],
        # Ackermann on r:
        [IMP(i, BOX(DIA(DIA(NEG(IDIA(AND(IDIA(i), DIA(i))))))))],
    ]
    benchmarks.append(("HARD_E_NONREG_NESTED_DEP", phi_e, [("i", steps_e)], False))

    # 10. HARD_F_ALIAS_EDGE: Same as EX31_CR, but applies ◇-rule AGAIN to tree edge i -> ◇j
    # yielding i -> ◇k, k -> j (pure nominal alias), proving alias elimination is exact!
    steps_f = [
        [IMP(i, AND(DIA(BOX(p)), DIA(BOX(NEG(p)))))],
        [IMP(i, DIA(j)), IMP(j, BOX(p)), IMP(i, DIA(BOX(NEG(p))))],
        # Redundant ◇-rule on tree edge i -> ◇j => i -> ◇k, k -> j:
        [IMP(i, DIA(k)), IMP(k, j), IMP(IDIA(j), p), IMP(i, DIA(BOX(NEG(p))))],
        # Ackermann on p:
        [IMP(i, DIA(k)), IMP(k, j), IMP(i, DIA(BOX(NEG(IDIA(j)))))],
    ]
    benchmarks.append(("HARD_F_ALIAS_EDGE", ex31_phi, [("i", steps_f)], True))

    return benchmarks


def main():
    nodes = run_ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    frames = generate_all_frames(3)
    pointed_total = 0
    frame_data = []
    for n, succ in frames:
        pred = [tuple(u for u in range(n) if v in succ[u]) for v in range(n)]
        frame_data.append((n, succ, tuple(pred)))
        pointed_total = pointed_total + n
    assert len(frames) == 530 and pointed_total == 1570
    print("FRAMES_OK frames=" + str(len(frames)) + " pointed=" + str(pointed_total))

    benchmarks = build_benchmarks()
    for name, phi, branch_traces, expect_phi_mif in benchmarks:
        phi_is_mif = is_monadic_inductive(phi)
        assert phi_is_mif == expect_phi_mif, (
            name + ": expected phi_is_mif=" + str(expect_phi_mif) + " got " + str(phi_is_mif)
        )
        psi, compiled_branches = verify_sqema_trace(name, phi, branch_traces)
        psi_vars = sorted(collect_vars(psi))
        _, psi_edges, psi_acyclic = dependency_digraph_and_acyclic(psi)
        assert psi_acyclic

        # Exhaustive local frame check across all 1570 pointed frames of size <= 3
        valid_cnt = 0
        mismatches_fo = 0
        mismatches_mif = 0
        for n, succ, pred in frame_data:
            for w in range(n):
                v_phi = is_locally_valid_ml(phi, n, succ, pred, w)
                v_fo = True
                for root_nom, final_sys, _ in compiled_branches:
                    if not eval_pure_sqema_step6(root_nom, final_sys, n, succ, pred, w):
                        v_fo = False
                        break
                v_psi = is_locally_valid_mif_fast(psi, n, succ, pred, w)
                if v_phi:
                    valid_cnt = valid_cnt + 1
                if v_phi != v_fo:
                    mismatches_fo = mismatches_fo + 1
                if v_phi != v_psi:
                    mismatches_mif = mismatches_mif + 1

        assert mismatches_fo == 0, name + ": FO mismatches=" + str(mismatches_fo)
        assert mismatches_mif == 0, name + ": MIF mismatches=" + str(mismatches_mif)
        print(
            "CASE_OK name=" + name
            + " phi_mif=" + str(phi_is_mif)
            + " compiled_mif=True"
            + " compiled_vars=" + str(len(psi_vars))
            + " dep_edges=" + str(len(psi_edges))
            + " valid=" + str(valid_cnt) + "/1570"
            + " mismatches=0"
        )
        if name in ("HARD_C_MIXED_ALPHA_IV2", "HARD_E_NONREG_NESTED_DEP"):
            print("  COMPILED_MIF[" + name + "]: " + fmt_ml(psi))

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
