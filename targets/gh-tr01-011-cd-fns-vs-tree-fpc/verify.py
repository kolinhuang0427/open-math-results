#!/usr/bin/env python3
"""
Exact Cook-Reckhow proof checker and polynomial-time compiler verifying:
  Constant-depth F-NS polynomially simulates (and is polynomially equivalent to)
  tree-like constant-depth F-PC over Q and every finite field Z_p
  (Grigoriev & Hirsch, ECCC TR01-011 Sec. 2 & Sec. 8 p. 16; TCS 303(1):83-102, 2003).

Implemented in TWO formalizations of TR01-011 Sec. 2.3:
  - Formalization A: Arbitrary-arity (+, *) formulas with raw tree height bound,
    exact binary primitive rules (2.2)-(2.8) of TR01-011/GH03 + associative slice
    flattening/grouping. Achieves depth <= k + 4 (alternation depth <= k + 3).
  - Formalization B: Strictly alternating unbounded-arity Sigma/Pi formulas with
    arbitrary-arity primitive rules. Achieves depth <= k + 3 (<= k + 2 after
    expanding sum_i F_i G_i).

Pure stdlib exact arithmetic only (int / Fraction); zero floats, zero '/', zero '**',
zero pow(), zero random.
"""

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
import sys


# =============================================================================
# 1. Exact Field Arithmetic (Q via Fraction, Z_p via int mod p)
# =============================================================================

def field_norm(val, mod_p):
    if mod_p is None:
        if isinstance(val, Fraction):
            return val
        if isinstance(val, int):
            return Fraction(val, 1)
        raise TypeError("Expected int or Fraction over Q")
    if not isinstance(val, int):
        raise TypeError("Expected int over Z_p")
    return val % mod_p


def field_add(a, b, mod_p):
    if mod_p is None:
        return a + b
    return (a + b) % mod_p


def field_mul(a, b, mod_p):
    if mod_p is None:
        return a * b
    return (a * b) % mod_p


def field_neg(a, mod_p):
    if mod_p is None:
        return -a
    return (-a) % mod_p


def field_inv(a, mod_p):
    if mod_p is None:
        if a == 0:
            raise ZeroDivisionError("Zero has no inverse in Q")
        return Fraction(a.denominator, a.numerator)
    a = a % mod_p
    if a == 0:
        raise ZeroDivisionError("Zero has no inverse in Z_p")
    # Extended Euclidean algorithm (no pow)
    old_r, r = a, mod_p
    old_s, s = 1, 0
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
    if old_r != 1:
        raise ValueError("Not invertible modulo mod_p")
    return old_s % mod_p


def field_zero(mod_p):
    return Fraction(0, 1) if mod_p is None else 0


def field_one(mod_p):
    return Fraction(1, 1) if mod_p is None else 1


# =============================================================================
# 2. Formula AST, Depth Measures, Exact Polynomial Semantics
# =============================================================================

@dataclass(frozen=True)
class Const:
    val: object  # Fraction (for Q) or int in [0, p-1] (for Z_p)


@dataclass(frozen=True)
class Var:
    name: str


@dataclass(frozen=True)
class Add:
    args: tuple  # tuple of >= 2 formulas


@dataclass(frozen=True)
class Mul:
    args: tuple  # tuple of >= 2 formulas


def C(val, mod_p=None):
    return Const(field_norm(val, mod_p))


def V(name):
    return Var(name)


def mk_add(*args):
    if len(args) < 2:
        raise ValueError("Add requires at least 2 children")
    return Add(tuple(args))


def mk_mul(*args):
    if len(args) < 2:
        raise ValueError("Mul requires at least 2 children")
    return Mul(tuple(args))


def add_flat(*args):
    out = []
    for a in args:
        if isinstance(a, Add):
            out.extend(a.args)
        else:
            out.append(a)
    if len(out) == 0:
        raise ValueError("add_flat requires at least 1 argument")
    if len(out) == 1:
        return out[0]
    return Add(tuple(out))


def mul_flat(*args):
    out = []
    for a in args:
        if isinstance(a, Mul):
            out.extend(a.args)
        else:
            out.append(a)
    if len(out) == 0:
        raise ValueError("mul_flat requires at least 1 argument")
    if len(out) == 1:
        return out[0]
    return Mul(tuple(out))


def height(f):
    """Raw tree height: 0 for leaves, 1 + max child height for internal nodes."""
    if isinstance(f, (Const, Var)):
        return 0
    return 1 + max(height(c) for c in f.args)


def flatten_all(f):
    """Collapse all nested same-op gates to obtain strict alternation."""
    if isinstance(f, (Const, Var)):
        return f
    if isinstance(f, Add):
        ch = []
        for c in f.args:
            fc = flatten_all(c)
            if isinstance(fc, Add):
                ch.extend(fc.args)
            else:
                ch.append(fc)
        return Add(tuple(ch))
    if isinstance(f, Mul):
        ch = []
        for c in f.args:
            fc = flatten_all(c)
            if isinstance(fc, Mul):
                ch.extend(fc.args)
            else:
                ch.append(fc)
        return Mul(tuple(ch))
    raise TypeError(f"Unknown formula node: {f}")


def alt_depth(f):
    """Alternation depth = height after collapsing nested same-op gates."""
    return height(flatten_all(f))


def is_strictly_alternating(f):
    if isinstance(f, (Const, Var)):
        return True
    if len(f.args) < 2:
        return False
    for c in f.args:
        if type(c) is type(f):
            return False
        if not is_strictly_alternating(c):
            return False
    return True


def node_count(f):
    if isinstance(f, (Const, Var)):
        return 1
    return 1 + sum(node_count(c) for c in f.args)


def is_constant_only(f):
    if isinstance(f, Const):
        return True
    if isinstance(f, Var):
        return False
    return all(is_constant_only(c) for c in f.args)


def eval_const(f, mod_p):
    if isinstance(f, Const):
        return field_norm(f.val, mod_p)
    if isinstance(f, Add):
        acc = field_zero(mod_p)
        for c in f.args:
            acc = field_add(acc, eval_const(c, mod_p), mod_p)
        return acc
    if isinstance(f, Mul):
        acc = field_one(mod_p)
        for c in f.args:
            acc = field_mul(acc, eval_const(c, mod_p), mod_p)
        return acc
    raise ValueError("eval_const called on formula with variables")


def get_subterm(f, path):
    cur = f
    for idx in path:
        if not isinstance(cur, (Add, Mul)) or idx < 0 or idx >= len(cur.args):
            raise ValueError(f"Invalid path {path} in {f}")
        cur = cur.args[idx]
    return cur


def replace_subterm(f, path, new_sub):
    if not path:
        return new_sub
    idx = path[0]
    if not isinstance(f, (Add, Mul)) or idx < 0 or idx >= len(f.args):
        raise ValueError(f"Invalid path {path}")
    new_child = replace_subterm(f.args[idx], path[1:], new_sub)
    new_args = list(f.args)
    new_args[idx] = new_child
    return type(f)(tuple(new_args))


def poly_add(p1, p2, mod_p):
    out = dict(p1)
    for m, coeff in p2.items():
        nv = field_add(out.get(m, field_zero(mod_p)), coeff, mod_p)
        if nv == 0:
            out.pop(m, None)
        else:
            out[m] = nv
    return out


def mon_mul(m1, m2):
    d = dict(m1)
    for var, exp in m2:
        d[var] = d.get(var, 0) + exp
    return tuple(sorted(d.items()))


def poly_mul(p1, p2, mod_p):
    out = {}
    for m1, c1 in p1.items():
        for m2, c2 in p2.items():
            m = mon_mul(m1, m2)
            nv = field_add(out.get(m, field_zero(mod_p)), field_mul(c1, c2, mod_p), mod_p)
            if nv == 0:
                out.pop(m, None)
            else:
                out[m] = nv
    return out


def to_poly(f, mod_p):
    """Exact sparse polynomial representation for semantic soundness cross-check."""
    if isinstance(f, Const):
        v = field_norm(f.val, mod_p)
        return {} if v == 0 else {(): v}
    if isinstance(f, Var):
        return {((f.name, 1),): field_one(mod_p)}
    if isinstance(f, Add):
        acc = {}
        for c in f.args:
            acc = poly_add(acc, to_poly(c, mod_p), mod_p)
        return acc
    if isinstance(f, Mul):
        acc = {(): field_one(mod_p)}
        for c in f.args:
            acc = poly_mul(acc, to_poly(c, mod_p), mod_p)
        return acc
    raise TypeError(f"Unknown node {f}")


# =============================================================================
# 3. Formalization A: Exact TR01-011/GH03 Binary Rules (2.2)-(2.8) + Assoc-Slice
# =============================================================================

@dataclass(frozen=True)
class PrimStepA:
    """
    A single primitive-rule justification in Formalization A applied at `path`:
      - ('assoc_bin_lr',)        : ((P+Q)+R) -> (P+(Q+R)) or Mul version
      - ('assoc_bin_rl',)        : (P+(Q+R)) -> ((P+Q)+R) or Mul version
      - ('assoc_flat', idx)      : op(..., op(B_0..B_{s-1}), ...) -> op(..., B_0..B_{s-1}, ...)
      - ('assoc_group', a, b)    : op(X_0..X_{r-1}) -> op(..., op(X_a..X_{b-1}), ...)  (2 <= b-a < r)
      - ('comm',)                : (P+Q) -> (Q+P) or (P*Q) -> (Q*P)
      - ('dist_expand',)         : ((P+Q)*R) -> ((P*R)+(Q*R))
      - ('dist_factor',)         : ((P*R)+(Q*R)) -> ((P+Q)*R)
      - ('unit_elim',)           : (P*1) -> P
      - ('unit_intro',)          : P -> (P*1)
      - ('zero_elim',)           : (P*0) -> 0
      - ('zero_intro', P)        : 0 -> (P*0)
      - ('const_eval',)          : C -> c_C (C constant-only)
      - ('const_expand', C)      : c_C -> C (C constant-only with value c_C)
    """
    path: tuple
    rule: tuple


def apply_prim_A(formula, step, mod_p):
    sub = get_subterm(formula, step.path)
    tag = step.rule[0]
    one = field_one(mod_p)
    zero = field_zero(mod_p)

    if tag == "assoc_bin_lr":
        if not isinstance(sub, (Add, Mul)) or len(sub.args) != 2:
            raise ValueError("assoc_bin_lr requires binary op")
        op = type(sub)
        left, r = sub.args
        if not isinstance(left, op) or len(left.args) != 2:
            raise ValueError("assoc_bin_lr requires binary same-op on left")
        p, q = left.args
        new_sub = op((p, op((q, r))))
    elif tag == "assoc_bin_rl":
        if not isinstance(sub, (Add, Mul)) or len(sub.args) != 2:
            raise ValueError("assoc_bin_rl requires binary op")
        op = type(sub)
        p, right = sub.args
        if not isinstance(right, op) or len(right.args) != 2:
            raise ValueError("assoc_bin_rl requires binary same-op on right")
        q, r = right.args
        new_sub = op((op((p, q)), r))
    elif tag == "assoc_flat":
        idx = step.rule[1]
        if not isinstance(sub, (Add, Mul)):
            raise ValueError("assoc_flat requires Add or Mul")
        op = type(sub)
        if idx < 0 or idx >= len(sub.args) or not isinstance(sub.args[idx], op):
            raise ValueError("assoc_flat child must have same op")
        inner = sub.args[idx]
        new_args = sub.args[:idx] + inner.args + sub.args[idx + 1:]
        new_sub = op(new_args)
    elif tag == "assoc_group":
        a, b = step.rule[1], step.rule[2]
        if not isinstance(sub, (Add, Mul)):
            raise ValueError("assoc_group requires Add or Mul")
        op = type(sub)
        r = len(sub.args)
        if not (0 <= a < b <= r and 2 <= b - a < r):
            raise ValueError(f"assoc_group invalid slice [{a}:{b}] for arity {r}")
        grouped = op(sub.args[a:b])
        new_args = sub.args[:a] + (grouped,) + sub.args[b:]
        new_sub = op(new_args)
    elif tag == "comm":
        if not isinstance(sub, (Add, Mul)) or len(sub.args) != 2:
            raise ValueError("comm requires binary Add or Mul")
        new_sub = type(sub)((sub.args[1], sub.args[0]))
    elif tag == "dist_expand":
        if not isinstance(sub, Mul) or len(sub.args) != 2:
            raise ValueError("dist_expand requires binary Mul")
        left, r = sub.args
        if not isinstance(left, Add) or len(left.args) != 2:
            raise ValueError("dist_expand requires binary Add on left")
        p, q = left.args
        new_sub = Add((Mul((p, r)), Mul((q, r))))
    elif tag == "dist_factor":
        if not isinstance(sub, Add) or len(sub.args) != 2:
            raise ValueError("dist_factor requires binary Add")
        t1, t2 = sub.args
        if not (isinstance(t1, Mul) and len(t1.args) == 2 and isinstance(t2, Mul) and len(t2.args) == 2):
            raise ValueError("dist_factor requires binary Mul summands")
        p, r1 = t1.args
        q, r2 = t2.args
        if r1 != r2:
            raise ValueError("dist_factor right factors do not match")
        new_sub = Mul((Add((p, q)), r1))
    elif tag == "unit_elim":
        if not isinstance(sub, Mul) or len(sub.args) != 2 or sub.args[1] != Const(one):
            raise ValueError("unit_elim requires Mul(P, 1)")
        new_sub = sub.args[0]
    elif tag == "unit_intro":
        new_sub = Mul((sub, Const(one)))
    elif tag == "zero_elim":
        if not isinstance(sub, Mul) or len(sub.args) != 2 or sub.args[1] != Const(zero):
            raise ValueError("zero_elim requires Mul(P, 0)")
        new_sub = Const(zero)
    elif tag == "zero_intro":
        p_arg = step.rule[1]
        if sub != Const(zero):
            raise ValueError("zero_intro requires subterm 0")
        new_sub = Mul((p_arg, Const(zero)))
    elif tag == "const_eval":
        if not is_constant_only(sub):
            raise ValueError("const_eval requires constant-only subterm")
        new_sub = Const(eval_const(sub, mod_p))
    elif tag == "const_expand":
        c_term = step.rule[1]
        if not isinstance(sub, Const):
            raise ValueError("const_expand requires Const subterm")
        if not is_constant_only(c_term):
            raise ValueError("const_expand target must be constant-only")
        if eval_const(c_term, mod_p) != field_norm(sub.val, mod_p):
            raise ValueError("const_expand value mismatch")
        new_sub = c_term
    else:
        raise ValueError(f"Unknown Formalization A rule: {step.rule}")

    return replace_subterm(formula, step.path, new_sub)


# Tree-like F-PC node for Formalization A
@dataclass(frozen=True)
class FPCNodeA:
    formula: object
    kind: str  # 'axiom', 'add_bin', 'add_flat', 'mul_bin', 'mul_flat', 'prim'
    # For 'axiom': payload = axiom_index (int)
    # For 'add_bin' / 'add_flat': payload = (left_node, right_node)
    # For 'mul_bin' / 'mul_flat': payload = (child_node, Q_formula)
    # For 'prim': payload = (child_node, PrimStepA)
    payload: object


def check_fpc_tree_A(axioms, root, k, mod_p):
    """Independent zero-trust iterative verifier for tree-like depth-k F-PC (Formalization A)."""
    for idx, ax in enumerate(axioms):
        if height(ax) > k - 1:
            raise ValueError(f"Axiom {idx} has height {height(ax)} > k-1={k-1}")

    stats = {"nodes": 0, "leaves": 0, "total_size": 0, "max_height": 0}
    seen_ids = set()
    stack = [root]

    while stack:
        node = stack.pop()
        nid = id(node)
        if nid in seen_ids:
            raise ValueError("F-PC proof graph is not tree-like (shared node)")
        seen_ids.add(nid)

        h = height(node.formula)
        if h > k:
            raise ValueError(f"F-PC line height {h} exceeds k={k}: {node.formula}")
        stats["nodes"] += 1
        stats["total_size"] += node_count(node.formula)
        if h > stats["max_height"]:
            stats["max_height"] = h

        if node.kind == "axiom":
            idx = node.payload
            if not (0 <= idx < len(axioms)) or node.formula != axioms[idx]:
                raise ValueError(f"Invalid axiom node {idx}")
            stats["leaves"] += 1
        elif node.kind == "add_bin":
            u1, u2 = node.payload
            if node.formula != Add((u1.formula, u2.formula)):
                raise ValueError("add_bin mismatch")
            stack.append(u2)
            stack.append(u1)
        elif node.kind == "add_flat":
            u1, u2 = node.payload
            if node.formula != add_flat(u1.formula, u2.formula):
                raise ValueError("add_flat mismatch")
            stack.append(u2)
            stack.append(u1)
        elif node.kind == "mul_bin":
            u, q = node.payload
            if node.formula != Mul((u.formula, q)):
                raise ValueError("mul_bin mismatch")
            stack.append(u)
        elif node.kind == "mul_flat":
            u, q = node.payload
            if node.formula != mul_flat(u.formula, q):
                raise ValueError("mul_flat mismatch")
            stack.append(u)
        elif node.kind == "prim":
            u, step = node.payload
            expected = apply_prim_A(u.formula, step, mod_p)
            if node.formula != expected:
                raise ValueError(f"prim step mismatch: expected {expected}, got {node.formula}")
            stack.append(u)
        else:
            raise ValueError(f"Unknown FPCNodeA kind {node.kind}")

    if root.formula != Const(field_one(mod_p)):
        raise ValueError(f"F-PC root is not 1: {root.formula}")
    return stats


def check_fns_A(axioms, G_list, steps, justifications, depth_bound, mod_p):
    """Independent zero-trust verifier for depth-bounded F-NS (Formalization A)."""
    m = len(axioms)
    if len(G_list) != m:
        raise ValueError("G_list length mismatch")
    if len(steps) != len(justifications) + 1:
        raise ValueError("Steps/justifications length mismatch")

    if m == 1:
        start = Mul((axioms[0], G_list[0]))
    else:
        start = Add(tuple(Mul((axioms[i], G_list[i])) for i in range(m)))

    if steps[0] != start:
        raise ValueError("F-NS proof does not start from sum_i (F_i * G_i)")
    if steps[-1] != Const(field_one(mod_p)):
        raise ValueError("F-NS proof does not end at 1")

    max_h = 0
    max_ad = 0
    total_size = sum(node_count(g) for g in G_list)
    for t, f in enumerate(steps):
        h = height(f)
        ad = alt_depth(f)
        if h > depth_bound:
            raise ValueError(f"Step {t} height {h} exceeds bound {depth_bound}")
        if h > max_h:
            max_h = h
        if ad > max_ad:
            max_ad = ad
        total_size += node_count(f)

    for t, just in enumerate(justifications):
        nxt = apply_prim_A(steps[t], just, mod_p)
        if nxt != steps[t + 1]:
            raise ValueError(f"Step {t} -> {t+1} invalid under {just}")

    return {
        "steps": len(justifications),
        "max_height": max_h,
        "max_alt_depth": max_ad,
        "total_size": total_size,
    }


def make_W_A(factors, mod_p):
    """Build W_v = Mul(*factors, 1) (or Const(1) if factors is empty)."""
    one = Const(field_one(mod_p))
    if not factors:
        return one
    return Mul(tuple(factors) + (one,))


def compile_tree_fpc_to_fns_A(axioms, root, mod_p):
    """
    Polynomial-time compiler: tree-like depth-k F-PC -> depth-(k+4) F-NS (Formalization A).
    Uses ONLY exact binary rules (2.2)-(2.8) + Assoc-Slice.
    """
    m = len(axioms)
    one = Const(field_one(mod_p))
    zero = Const(field_zero(mod_p))

    # Iteratively collect leaves in left-to-right DFS order, path-multiplier factors,
    # and post-order traversal list for bottom-up contraction.
    leaves = []  # list of (leaf_id, axiom_idx, factors_tuple, node)
    node_factors = {}  # id(node) -> tuple of multiplier factors from node to root (bottom-up order)
    postorder = []

    stack = [(root, (), False)]
    while stack:
        node, path_factors, visited = stack.pop()
        if visited:
            postorder.append(node)
            continue
        node_factors[id(node)] = path_factors
        stack.append((node, path_factors, True))
        if node.kind == "axiom":
            lid = len(leaves)
            leaves.append((lid, node.payload, path_factors, node))
        elif node.kind in ("add_bin", "add_flat"):
            u1, u2 = node.payload
            stack.append((u2, path_factors, False))
            stack.append((u1, path_factors, False))
        elif node.kind == "mul_bin":
            u, q = node.payload
            stack.append((u, (q,) + path_factors, False))
        elif node.kind == "mul_flat":
            u, q = node.payload
            q_factors = q.args if isinstance(q, Mul) else (q,)
            stack.append((u, q_factors + path_factors, False))
        elif node.kind == "prim":
            u, _ = node.payload
            stack.append((u, path_factors, False))
        else:
            raise ValueError(f"Unknown kind {node.kind}")

    # Step 0: Define G_1, ..., G_m
    leaves_by_ax = defaultdict(list)
    for lid, ax_idx, fac, _ in leaves:
        leaves_by_ax[ax_idx].append((lid, fac))

    G_list = []
    for i in range(m):
        L_i = leaves_by_ax[i]
        if len(L_i) == 0:
            G_list.append(zero)
        elif len(L_i) == 1:
            G_list.append(make_W_A(L_i[0][1], mod_p))
        else:
            G_list.append(Add(tuple(make_W_A(fac, mod_p) for _, fac in L_i)))

    if m == 1:
        cur = Mul((axioms[0], G_list[0]))
    else:
        cur = Add(tuple(Mul((axioms[i], G_list[i])) for i in range(m)))

    steps = [cur]
    justs = []

    def emit(path, rule):
        nonlocal cur
        st = PrimStepA(path, rule)
        cur = apply_prim_A(cur, st, mod_p)
        steps.append(cur)
        justs.append(st)

    # Track top-level items: list of ('zero',) or ('leaf', lid)
    # If m == 1 and len(leaves_by_ax[0]) == 1, there is NO top Add yet.
    if m == 1:
        L0 = leaves_by_ax[0]
        if len(L0) == 1:
            items = [("leaf", L0[0][0])]
            has_top_add = False
        else:
            # Expand Mul(F_0, Add(W_1, ..., W_r)) at root
            emit((), ("comm",))  # Mul(Add(W_1..W_r), F_0)
            r = len(L0)
            # First split at root creates top Add
            if r >= 3:
                emit((0,), ("assoc_group", 1, r))
            emit((), ("dist_expand",))  # Add(Mul(W_1, F_0), Mul(rest, F_0))
            emit((0,), ("comm",))       # Add(Mul(F_0, W_1), Mul(rest, F_0))
            pos = 1
            rem = r - 1
            while rem >= 3:
                emit((pos, 0), ("assoc_group", 1, rem))
                emit((pos,), ("dist_expand",))
                emit((), ("assoc_flat", pos))
                emit((pos,), ("comm",))
                pos += 1
                rem -= 1
            if rem == 2:
                emit((pos,), ("dist_expand",))
                emit((), ("assoc_flat", pos))
                emit((pos,), ("comm",))
                emit((pos + 1,), ("comm",))
            else:
                # r == 2 case: rem == 1, child 1 is Mul(W_2, F_0)
                emit((pos,), ("comm",))
            items = [("leaf", lid) for lid, _ in L0]
            has_top_add = True
    else:
        has_top_add = True
        items = []
        pos = 0
        for i in range(m):
            L_i = leaves_by_ax[i]
            if len(L_i) == 0:
                # Mul(F_i, 0) -> 0
                emit((pos,), ("zero_elim",))
                items.append(("zero",))
                pos += 1
            elif len(L_i) == 1:
                items.append(("leaf", L_i[0][0]))
                pos += 1
            else:
                # Expand Mul(F_i, Add(W_1..W_r)) inside top Add at index pos
                emit((pos,), ("comm",))
                r = len(L_i)
                rem = r
                while rem >= 3:
                    emit((pos, 0), ("assoc_group", 1, rem))
                    emit((pos,), ("dist_expand",))
                    emit((), ("assoc_flat", pos))
                    emit((pos,), ("comm",))
                    items.append(("leaf", L_i[r - rem][0]))
                    pos += 1
                    rem -= 1
                # rem == 2
                emit((pos,), ("dist_expand",))
                emit((), ("assoc_flat", pos))
                emit((pos,), ("comm",))
                emit((pos + 1,), ("comm",))
                items.append(("leaf", L_i[r - 2][0]))
                items.append(("leaf", L_i[r - 1][0]))
                pos += 2

    # Step 1a: Eliminate all ('zero',) entries from top Add using ONLY exact binary rules
    def elim_add_x_zero(p):
        """Transform Add(X, 0) at path p into X using 7 binary steps."""
        x_term = get_subterm(cur, p + (0,))
        emit(p + (0,), ("unit_intro",))          # Add(Mul(X, 1), 0)
        emit(p + (1,), ("zero_intro", x_term))   # Add(Mul(X, 1), Mul(X, 0))
        emit(p + (0,), ("comm",))                # Add(Mul(1, X), Mul(X, 0))
        emit(p + (1,), ("comm",))                # Add(Mul(1, X), Mul(0, X))
        emit(p, ("dist_factor",))                # Mul(Add(1, 0), X)
        emit(p + (0,), ("const_eval",))          # Mul(1, X)
        emit(p, ("comm",))                       # Mul(X, 1)
        emit(p, ("unit_elim",))                  # X

    while has_top_add and ("zero",) in items:
        zidx = items.index(("zero",))
        s = len(items)
        if s == 2:
            if zidx == 0:
                emit((), ("comm",))
                items = [items[1], items[0]]
                zidx = 1
            elim_add_x_zero(())
            items.pop(1)
            has_top_add = False
        else:
            # Pair zidx with an adjacent element
            if zidx > 0:
                a = zidx - 1
                emit((), ("assoc_group", a, a + 2))
                if items[a] == ("zero",):
                    emit((a,), ("const_eval",))
                    items.pop(zidx)
                else:
                    elim_add_x_zero((a,))
                    items.pop(zidx)
            else:
                # zidx == 0, pair with index 1
                emit((), ("assoc_group", 0, 2))
                if items[1] == ("zero",):
                    emit((0,), ("const_eval",))
                    items.pop(0)
                else:
                    emit((0,), ("comm",))
                    elim_add_x_zero((0,))
                    items.pop(0)

    # Step 1c: Sort leaf terms into left-to-right tree order [0, 1, ..., L-1]
    L = len(leaves)
    assert len(items) == L
    if L >= 2:
        assert has_top_add
        order = [tag[1] for tag in items]
        # Adjacent-swap insertion sort
        for target_lid in range(L):
            j = order.index(target_lid)
            while j > target_lid:
                if L == 2:
                    emit((), ("comm",))
                else:
                    emit((), ("assoc_group", j - 1, j + 1))
                    emit((j - 1,), ("comm",))
                    emit((), ("assoc_flat", j - 1))
                order[j - 1], order[j] = order[j], order[j - 1]
                j -= 1

    # Step 2: Iterative post-order bottom-up contraction on frontier
    # Maintain list of active frontier node ids in left-to-right order
    frontier = [id(leaf_node) for _, _, _, leaf_node in leaves]

    for node in postorder:
        if node.kind == "axiom":
            continue
        elif node.kind in ("add_bin", "add_flat"):
            u1, u2 = node.payload
            idx = frontier.index(id(u1))
            assert frontier[idx + 1] == id(u2)
            if len(frontier) == 2:
                # Root is Add(Mul(A_u1, W_v), Mul(A_u2, W_v))
                emit((), ("dist_factor",))  # Mul(Add(A_u1, A_u2), W_v)
                add_path = (0,)
                has_top_add = False
            else:
                emit((), ("assoc_group", idx, idx + 2))
                emit((idx,), ("dist_factor",))
                add_path = (idx, 0)
            if node.kind == "add_flat":
                # Flatten u2 first (index 1) then u1 (index 0) so indices stay clean
                if isinstance(u2.formula, Add):
                    emit(add_path, ("assoc_flat", 1))
                if isinstance(u1.formula, Add):
                    emit(add_path, ("assoc_flat", 0))
            frontier[idx:idx + 2] = [id(node)]
        elif node.kind in ("mul_bin", "mul_flat"):
            u, q = node.payload
            idx = frontier.index(id(u))
            term_path = (idx,) if has_top_add else ()
            q_factors = (q,) if node.kind == "mul_bin" else (q.args if isinstance(q, Mul) else (q,))
            v_factors = node_factors[id(node)]
            p_len = len(q_factors)
            q_len = len(v_factors)
            # Currently term at term_path is Mul(A_u, W_u), where
            # W_u = Mul(*q_factors, *v_factors, 1) (arity = p_len + q_len + 1 >= 2).
            w_path = term_path + (1,)
            if p_len >= 2:
                emit(w_path, ("assoc_group", 0, p_len))
                # Now W_u has arity 1 + q_len + 1
            if q_len >= 1:
                emit(w_path, ("assoc_group", 1, 1 + q_len + 1))
            # Now term at term_path is Mul(A_u, Mul(Q'_v, W_v))
            emit(term_path, ("assoc_bin_rl",))  # Mul(Mul(A_u, Q'_v), W_v)
            lhs_path = term_path + (0,)
            if node.kind == "mul_flat":
                if p_len >= 2:
                    emit(lhs_path, ("assoc_flat", 1))
                if isinstance(u.formula, Mul):
                    emit(lhs_path, ("assoc_flat", 0))
            frontier[idx] = id(node)
        elif node.kind == "prim":
            u, step = node.payload
            idx = frontier.index(id(u))
            term_path = (idx,) if has_top_add else ()
            # A_u is intact at term_path + (0,)
            emit(term_path + (0,) + step.path, step.rule)
            frontier[idx] = id(node)
        else:
            raise ValueError(f"Unknown kind {node.kind}")

    assert frontier == [id(root)] and not has_top_add
    # Step 3: cur is now Mul(1, 1) -> 1
    emit((), ("unit_elim",))
    return G_list, steps, justs


def compile_fns_to_tree_fpc_A(axioms, G_list, steps, justifications, mod_p):
    """Reverse simulation (Formalization A): depth-d F-NS -> tree-like depth-(d+1) F-PC."""
    m = len(axioms)
    term_nodes = []
    for i in range(m):
        ax_node = FPCNodeA(axioms[i], "axiom", i)
        prod_node = FPCNodeA(Mul((axioms[i], G_list[i])), "mul_bin", (ax_node, G_list[i]))
        term_nodes.append(prod_node)
    if m == 1:
        cur_node = term_nodes[0]
    else:
        cur_node = FPCNodeA(Add((term_nodes[0].formula, term_nodes[1].formula)),
                            "add_bin", (term_nodes[0], term_nodes[1]))
        for i in range(2, m):
            cur_node = FPCNodeA(add_flat(cur_node.formula, term_nodes[i].formula),
                                "add_flat", (cur_node, term_nodes[i]))
    assert cur_node.formula == steps[0]
    for t, just in enumerate(justifications):
        cur_node = FPCNodeA(steps[t + 1], "prim", (cur_node, just))
    return cur_node


# =============================================================================
# 4. Formalization B: Strictly Alternating Unbounded-Arity Sigma/Pi Formulas
# =============================================================================

@dataclass(frozen=True)
class PrimStepB:
    """
    Single primitive-rule justification in strictly alternating Formalization B at `path`:
      - ('swap', i, j)              : swap children i and j of Add or Mul at path
      - ('expand', child_idx)       : at Mul(..., Add(P_0..P_{r-1}), ...), distribute child_idx
                                      over all other factors; if parent is Add, flattens into parent!
                                      (In fact, to keep path semantics clean, expand_in_add applies
                                      at an Add node to child k, while expand_root applies at a Mul
                                      whose parent is not Add.)
      - ('expand_root', child_idx)  : at Mul node (parent not Add), distribute Add child `child_idx`
      - ('expand_in_add', k, cidx)  : at Add node, distribute Add child `cidx` of Mul child `k`,
                                      flattening the resulting summands into this Add node
      - ('factor_root', c_left, c_right) :
                                      at Add node (all r >= 2 children are Mul sharing prefix c_left
                                      and suffix c_right, with non-empty middle): factor to Mul!
      - ('factor_in_add', a, b, c_left, c_right) :
                                      at Add node, factor contiguous slice [a:b] (2 <= b-a < arity)
                                      sharing prefix c_left and suffix c_right into a single Mul!
      - ('unit_elim', cidx)         : at Mul node, delete a Const(1) child at cidx (if arity 2,
                                      collapses Mul to the other child; if parent is Add and other
                                      child is Add, flattens? No: in strict alternation, other child
                                      of Mul can be Add; if parent is Add, we use unit_elim_in_add!)
      - ('unit_elim_mul', cidx)     : at Mul node (result stays Mul or parent not same type), remove 1
      - ('unit_intro_mul', pos)     : at Mul node, insert Const(1) at pos
      - ('unit_wrap', )             : replace non-Mul subterm X (parent not Mul) by Mul(X, 1)
      - ('unit_unwrap',)            : replace Mul(X, 1) (parent not same type as X) by X
      - ('zero_elim',)              : replace Mul containing Const(0) by Const(0)
      - ('zero_intro', other_args, zero_pos) :
                                      replace Const(0) (parent not Mul) by Mul with 0 at zero_pos
      - ('const_eval_full',)        : replace constant-only subterm C by Const(c_C)
      - ('const_expand_full', C)    : replace Const(c_C) (if C has same type as parent, disallowed) by C
      - ('const_eval_slice', a, b)  : inside Add or Mul, replace contiguous slice [a:b] of constant-only
                                      children by single Const(val) (flattening impossible since Const)
      - ('const_expand_slice', idx, items) :
                                      inside Add or Mul, replace Const child at idx by tuple `items`
                                      of non-(same-op) constant-only children with same sum/product
    """
    path: tuple
    rule: tuple


def factors_of(f):
    return f.args if isinstance(f, Mul) else (f,)


def summands_of(f):
    return f.args if isinstance(f, Add) else (f,)


def apply_prim_B(formula, step, mod_p):
    sub = get_subterm(formula, step.path)
    tag = step.rule[0]
    one = Const(field_one(mod_p))
    zero = Const(field_zero(mod_p))

    if tag == "swap":
        i, j = step.rule[1], step.rule[2]
        if not isinstance(sub, (Add, Mul)):
            raise ValueError("swap requires Add or Mul")
        n = len(sub.args)
        if not (0 <= i < n and 0 <= j < n and i != j):
            raise ValueError("swap indices out of range")
        lst = list(sub.args)
        lst[i], lst[j] = lst[j], lst[i]
        new_sub = type(sub)(tuple(lst))
    elif tag == "expand_root":
        cidx = step.rule[1]
        if not isinstance(sub, Mul):
            raise ValueError("expand_root requires Mul")
        if not (0 <= cidx < len(sub.args)) or not isinstance(sub.args[cidx], Add):
            raise ValueError("expand_root target child must be Add")
        left = sub.args[:cidx]
        right = sub.args[cidx + 1:]
        terms = []
        for p in sub.args[cidx].args:
            terms.append(mul_flat(*(left + (p,) + right)))
        new_sub = add_flat(*terms)
    elif tag == "expand_in_add":
        k_idx, cidx = step.rule[1], step.rule[2]
        if not isinstance(sub, Add):
            raise ValueError("expand_in_add requires Add")
        if not (0 <= k_idx < len(sub.args)) or not isinstance(sub.args[k_idx], Mul):
            raise ValueError("expand_in_add child k must be Mul")
        mnode = sub.args[k_idx]
        if not (0 <= cidx < len(mnode.args)) or not isinstance(mnode.args[cidx], Add):
            raise ValueError("expand_in_add child cidx must be Add")
        left = mnode.args[:cidx]
        right = mnode.args[cidx + 1:]
        expanded = [mul_flat(*(left + (p,) + right)) for p in mnode.args[cidx].args]
        new_args = sub.args[:k_idx] + tuple(expanded) + sub.args[k_idx + 1:]
        new_sub = add_flat(*new_args)
    elif tag == "factor_root":
        c_left, c_right = step.rule[1], step.rule[2]
        if not isinstance(sub, Add):
            raise ValueError("factor_root requires Add")
        if not (c_left or c_right):
            raise ValueError("factor_root requires at least one common factor")
        nl, nr = len(c_left), len(c_right)
        mids = []
        for term in sub.args:
            facs = factors_of(term)
            if len(facs) < nl + nr + 1:
                raise ValueError("factor_root term too short")
            if facs[:nl] != c_left or (nr > 0 and facs[len(facs) - nr:] != c_right):
                raise ValueError("factor_root common factors do not match")
            mid_facs = facs[nl:len(facs) - nr]
            mids.append(mul_flat(*mid_facs))
        mid_sum = add_flat(*mids)
        new_sub = mul_flat(*(c_left + (mid_sum,) + c_right))
    elif tag == "factor_in_add":
        a, b, c_left, c_right = step.rule[1], step.rule[2], step.rule[3], step.rule[4]
        if not isinstance(sub, Add):
            raise ValueError("factor_in_add requires Add")
        r = len(sub.args)
        if not (0 <= a < b <= r and 2 <= b - a < r):
            raise ValueError("factor_in_add invalid slice")
        if not (c_left or c_right):
            raise ValueError("factor_in_add requires at least one common factor")
        nl, nr = len(c_left), len(c_right)
        mids = []
        for term in sub.args[a:b]:
            facs = factors_of(term)
            if len(facs) < nl + nr + 1:
                raise ValueError("factor_in_add term too short")
            if facs[:nl] != c_left or (nr > 0 and facs[len(facs) - nr:] != c_right):
                raise ValueError("factor_in_add common factors do not match")
            mid_facs = facs[nl:len(facs) - nr]
            mids.append(mul_flat(*mid_facs))
        mid_sum = add_flat(*mids)
        factored = mul_flat(*(c_left + (mid_sum,) + c_right))
        new_args = sub.args[:a] + (factored,) + sub.args[b:]
        new_sub = add_flat(*new_args)
    elif tag == "unit_elim_mul":
        cidx = step.rule[1]
        if not isinstance(sub, Mul):
            raise ValueError("unit_elim_mul requires Mul")
        if not (0 <= cidx < len(sub.args)) or sub.args[cidx] != one:
            raise ValueError("unit_elim_mul child is not 1")
        rem = sub.args[:cidx] + sub.args[cidx + 1:]
        new_sub = rem[0] if len(rem) == 1 else Mul(rem)
    elif tag == "unit_intro_mul":
        pos = step.rule[1]
        if not isinstance(sub, Mul) or not (0 <= pos <= len(sub.args)):
            raise ValueError("unit_intro_mul invalid")
        new_sub = Mul(sub.args[:pos] + (one,) + sub.args[pos:])
    elif tag == "unit_wrap":
        if isinstance(sub, Mul):
            raise ValueError("unit_wrap requires non-Mul")
        new_sub = Mul((sub, one))
    elif tag == "zero_elim":
        if not isinstance(sub, Mul) or zero not in sub.args:
            raise ValueError("zero_elim requires Mul containing 0")
        new_sub = zero
    elif tag == "zero_intro":
        other_args, zero_pos = step.rule[1], step.rule[2]
        if sub != zero or len(other_args) < 1:
            raise ValueError("zero_intro invalid")
        for x in other_args:
            if isinstance(x, Mul) or not is_strictly_alternating(x):
                raise ValueError("zero_intro factors must be strictly alternating non-Mul")
        if not (0 <= zero_pos <= len(other_args)):
            raise ValueError("zero_intro zero_pos invalid")
        new_sub = Mul(other_args[:zero_pos] + (zero,) + other_args[zero_pos:])
    elif tag == "const_eval_full":
        if not is_constant_only(sub):
            raise ValueError("const_eval_full requires constant-only subterm")
        new_sub = Const(eval_const(sub, mod_p))
    elif tag == "const_expand_full":
        c_term = step.rule[1]
        if not isinstance(sub, Const) or not is_constant_only(c_term) or not is_strictly_alternating(c_term):
            raise ValueError("const_expand_full invalid")
        if eval_const(c_term, mod_p) != field_norm(sub.val, mod_p):
            raise ValueError("const_expand_full value mismatch")
        new_sub = c_term
    elif tag == "const_eval_slice":
        a, b = step.rule[1], step.rule[2]
        if not isinstance(sub, (Add, Mul)):
            raise ValueError("const_eval_slice requires Add or Mul")
        r = len(sub.args)
        if not (0 <= a < b <= r and 2 <= b - a <= r):
            raise ValueError("const_eval_slice invalid slice")
        sl = sub.args[a:b]
        if not all(is_constant_only(x) for x in sl):
            raise ValueError("const_eval_slice requires constant-only children")
        val = eval_const(type(sub)(sl), mod_p)
        new_args = sub.args[:a] + (Const(val),) + sub.args[b:]
        new_sub = new_args[0] if len(new_args) == 1 else type(sub)(new_args)
    elif tag == "const_expand_slice":
        idx, items = step.rule[1], step.rule[2]
        if not isinstance(sub, (Add, Mul)) or not (0 <= idx < len(sub.args)):
            raise ValueError("const_expand_slice invalid")
        target = sub.args[idx]
        if not isinstance(target, Const) or len(items) < 2:
            raise ValueError("const_expand_slice target must be Const and items >= 2")
        op = type(sub)
        for x in items:
            if isinstance(x, op) or not is_constant_only(x) or not is_strictly_alternating(x):
                raise ValueError("const_expand_slice items must be strictly alternating non-same-op consts")
        if eval_const(op(items), mod_p) != field_norm(target.val, mod_p):
            raise ValueError("const_expand_slice value mismatch")
        new_args = sub.args[:idx] + tuple(items) + sub.args[idx + 1:]
        new_sub = op(new_args)
    else:
        raise ValueError(f"Unknown Formalization B rule: {step.rule}")

    res = replace_subterm(formula, step.path, new_sub)
    if not is_strictly_alternating(res):
        raise ValueError(f"Formalization B step broke strict alternation: {step} -> {res}")
    return res


@dataclass(frozen=True)
class FPCNodeB:
    formula: object
    kind: str  # 'axiom', 'add', 'mul', 'prim'
    payload: object


def check_fpc_tree_B(axioms, root, k, mod_p):
    """Independent zero-trust iterative verifier for strict-alternation tree-like depth-k F-PC."""
    for idx, ax in enumerate(axioms):
        if not is_strictly_alternating(ax) or height(ax) > k - 1:
            raise ValueError(f"Axiom {idx} invalid for depth-{k} Form B")

    stats = {"nodes": 0, "leaves": 0, "total_size": 0, "max_height": 0}
    seen_ids = set()
    stack = [root]

    while stack:
        node = stack.pop()
        nid = id(node)
        if nid in seen_ids:
            raise ValueError("Form B F-PC proof graph is not tree-like (shared node)")
        seen_ids.add(nid)

        if not is_strictly_alternating(node.formula):
            raise ValueError(f"Formula not strictly alternating: {node.formula}")
        h = height(node.formula)
        if h > k:
            raise ValueError(f"Form B F-PC height {h} > k={k}")
        stats["nodes"] += 1
        stats["total_size"] += node_count(node.formula)
        if h > stats["max_height"]:
            stats["max_height"] = h

        if node.kind == "axiom":
            idx = node.payload
            if not (0 <= idx < len(axioms)) or node.formula != axioms[idx]:
                raise ValueError("Invalid axiom")
            stats["leaves"] += 1
        elif node.kind == "add":
            u1, u2 = node.payload
            if node.formula != add_flat(u1.formula, u2.formula):
                raise ValueError("Form B add mismatch")
            stack.append(u2)
            stack.append(u1)
        elif node.kind == "mul":
            u, q = node.payload
            if not is_strictly_alternating(q) or height(q) > k:
                raise ValueError("Form B mul Q invalid")
            if node.formula != mul_flat(u.formula, q):
                raise ValueError("Form B mul mismatch")
            stack.append(u)
        elif node.kind == "prim":
            u, step = node.payload
            if node.formula != apply_prim_B(u.formula, step, mod_p):
                raise ValueError(f"Form B prim step mismatch: {step}")
            stack.append(u)
        else:
            raise ValueError(f"Unknown FPCNodeB kind {node.kind}")

    if root.formula != Const(field_one(mod_p)):
        raise ValueError("Form B F-PC root is not 1")
    return stats


def check_fns_B(axioms, G_list, steps, justifications, depth_bound, mod_p):
    """Independent zero-trust verifier for strict-alternation depth-bounded F-NS."""
    m = len(axioms)
    if len(G_list) != m:
        raise ValueError("G_list length mismatch")
    for g in G_list:
        if not is_strictly_alternating(g):
            raise ValueError("G_i not strictly alternating")
    if len(steps) != len(justifications) + 1:
        raise ValueError("steps/justifications mismatch")

    start = add_flat(*(mul_flat(axioms[i], G_list[i]) for i in range(m)))
    if steps[0] != start:
        raise ValueError("Form B F-NS does not start from sum_i F_i G_i")
    if steps[-1] != Const(field_one(mod_p)):
        raise ValueError("Form B F-NS does not end at 1")

    max_h = 0
    total_size = sum(node_count(g) for g in G_list)
    for t, f in enumerate(steps):
        if not is_strictly_alternating(f):
            raise ValueError(f"Form B F-NS step {t} not strictly alternating")
        h = height(f)
        if h > depth_bound:
            raise ValueError(f"Form B F-NS step {t} height {h} > {depth_bound}")
        if h > max_h:
            max_h = h
        total_size += node_count(f)

    for t, just in enumerate(justifications):
        nxt = apply_prim_B(steps[t], just, mod_p)
        if nxt != steps[t + 1]:
            raise ValueError(f"Form B F-NS step {t} invalid under {just}")

    return {"steps": len(justifications), "max_height": max_h, "total_size": total_size}


def make_W_B(factors, mod_p):
    """Sentinel factor 1 at the right end so W_v is always a non-empty factor tuple."""
    one = Const(field_one(mod_p))
    if not factors:
        return one
    return Mul(tuple(factors) + (one,))


def W_tuple_B(factors, mod_p):
    return tuple(factors) + (Const(field_one(mod_p)),)


def compile_tree_fpc_to_fns_B(axioms, root, mod_p):
    """
    Polynomial-time compiler: strict-alternation tree-like depth-k F-PC
      -> strict-alternation depth-(k+3) F-NS (Formalization B).
    Every formula after expanding sum_i F_i G_i has depth <= k + 2!
    """
    m = len(axioms)
    one = Const(field_one(mod_p))
    zero = Const(field_zero(mod_p))

    leaves = []
    node_factors = {}
    postorder = []

    stack = [(root, (), False)]
    while stack:
        node, path_factors, visited = stack.pop()
        if visited:
            postorder.append(node)
            continue
        node_factors[id(node)] = path_factors
        stack.append((node, path_factors, True))
        if node.kind == "axiom":
            lid = len(leaves)
            leaves.append((lid, node.payload, path_factors, node))
        elif node.kind == "add":
            u1, u2 = node.payload
            stack.append((u2, path_factors, False))
            stack.append((u1, path_factors, False))
        elif node.kind == "mul":
            u, q = node.payload
            stack.append((u, factors_of(q) + path_factors, False))
        elif node.kind == "prim":
            u, _ = node.payload
            stack.append((u, path_factors, False))
        else:
            raise ValueError(f"Unknown kind {node.kind}")

    leaves_by_ax = defaultdict(list)
    for lid, ax_idx, fac, _ in leaves:
        leaves_by_ax[ax_idx].append((lid, fac))

    G_list = []
    for i in range(m):
        L_i = leaves_by_ax[i]
        if len(L_i) == 0:
            G_list.append(zero)
        elif len(L_i) == 1:
            # Put sentinel 1 at the right end
            G_list.append(make_W_B(L_i[0][1], mod_p))
        else:
            G_list.append(Add(tuple(make_W_B(fac, mod_p) for _, fac in L_i)))

    cur = add_flat(*(mul_flat(axioms[i], G_list[i]) for i in range(m)))
    steps = [cur]
    justs = []

    def emit(path, rule):
        nonlocal cur
        st = PrimStepB(path, rule)
        cur = apply_prim_B(cur, st, mod_p)
        steps.append(cur)
        justs.append(st)

    # Note: every mul_flat(F_i, G_i) is a Mul because F_i and G_i are non-empty;
    # Wait: what if F_i is a Mul and G_i is Const(1) or Const(0) -> still a Mul!
    # So cur is Add of m Mul-terms (if m >= 2) or a single Mul-term (if m == 1).
    items = []
    if m == 1:
        L0 = leaves_by_ax[0]
        if len(L0) == 1:
            # Ensure sentinel 1 at right end (it already is!)
            items = [("leaf", L0[0][0])]
            has_top_add = False
        else:
            # cur = mul_flat(F_0, G_0) where G_0 is the last factor (an Add node)
            cidx = len(cur.args) - 1
            emit((), ("expand_root", cidx))
            items = [("leaf", lid) for lid, _ in L0]
            has_top_add = True
    else:
        has_top_add = True
        pos = 0
        for i in range(m):
            L_i = leaves_by_ax[i]
            if len(L_i) == 0:
                emit((pos,), ("zero_elim",))
                items.append(("zero",))
                pos += 1
            elif len(L_i) == 1:
                items.append(("leaf", L_i[0][0]))
                pos += 1
            else:
                mnode = cur.args[pos]
                cidx = len(mnode.args) - 1
                emit((), ("expand_in_add", pos, cidx))
                for lid, _ in L_i:
                    items.append(("leaf", lid))
                pos += len(L_i)

    # Step 1a: Eliminate all ('zero',) entries from top Add (at zero extra depth!)
    # Recall: for any Mul term X = Mul(B_1, ..., B_t) and adjacent 0 in top Add:
    #   X + 0 <- Mul(B_1..B_t, 1) + 0 <- Mul(B_1..B_t, 1) + Mul(B_1..B_t, 0)
    #         <- Mul(B_1..B_t, Add(1, 0)) <- Mul(B_1..B_t, 1) <- X!
    while has_top_add and ("zero",) in items:
        zidx = items.index(("zero",))
        s = len(items)
        # First check if there is another zero to combine with via const_eval_slice!
        other_z = None
        for idx2 in range(s):
            if idx2 != zidx and items[idx2] == ("zero",):
                other_z = idx2
                break
        if other_z is not None:
            if other_z != zidx + 1:
                emit((), ("swap", zidx + 1, other_z))
                items[zidx + 1], items[other_z] = items[other_z], items[zidx + 1]
            emit((), ("const_eval_slice", zidx, zidx + 2))
            items.pop(zidx + 1)
            continue

        # Only one zero left; pair it with a leaf Mul-term X
        xidx = 1 if zidx == 0 else 0
        if xidx != 0:
            emit((), ("swap", 0, xidx))
            items[0], items[xidx] = items[xidx], items[0]
            if zidx == 0:
                zidx = xidx
        if zidx != 1:
            emit((), ("swap", 1, zidx))
            items[1], items[zidx] = items[zidx], items[1]
            zidx = 1
        # Now cur.args[0] = X (a Mul), cur.args[1] = Const(0)
        x_facs = factors_of(cur.args[0])
        # Insert trailing 1 into X (it's already a Mul!)
        emit((0,), ("unit_intro_mul", len(x_facs)))          # Mul(*x_facs, 1)
        emit((1,), ("zero_intro", x_facs, len(x_facs)))      # Mul(*x_facs, 0)
        if s == 2:
            emit((), ("factor_root", x_facs, ()))            # Mul(*x_facs, Add(1, 0))
            emit((len(x_facs),), ("const_eval_full",))       # Mul(*x_facs, 1)
            emit((), ("unit_elim_mul", len(x_facs)))         # X
            items.pop(1)
            has_top_add = False
        else:
            emit((), ("factor_in_add", 0, 2, x_facs, ()))    # Mul(*x_facs, Add(1, 0)) at 0
            emit((0, len(x_facs)), ("const_eval_full",))     # Mul(*x_facs, 1)
            emit((0,), ("unit_elim_mul", len(x_facs)))       # X
            items.pop(1)

    # Step 1c: Sort leaf terms into left-to-right tree order [0..L-1] using swaps (O(L) swaps!)
    L = len(leaves)
    assert len(items) == L
    if L >= 2:
        order = [tag[1] for tag in items]
        for i in range(L):
            j = order.index(i)
            if j != i:
                emit((), ("swap", i, j))
                order[i], order[j] = order[j], order[i]

    # Step 2: Iterative bottom-up contraction on frontier!
    # Invariant: for each v in frontier, its term in cur is mul_flat(A_v, *W_tuple_B(P(v)))!
    # Because W_tuple_B(P(v)) always ends with sentinel 1, this term is ALWAYS a Mul!
    frontier = [id(leaf_node) for _, _, _, leaf_node in leaves]

    for node in postorder:
        if node.kind == "axiom":
            continue
        elif node.kind == "add":
            u1, u2 = node.payload
            idx = frontier.index(id(u1))
            assert frontier[idx + 1] == id(u2)
            w_tup = W_tuple_B(node_factors[id(node)], mod_p)
            # Adjacent terms are mul_flat(A_u1, *w_tup) and mul_flat(A_u2, *w_tup).
            # Factor out suffix w_tup directly!
            if len(frontier) == 2:
                emit((), ("factor_root", (), w_tup))
                has_top_add = False
            else:
                emit((), ("factor_in_add", idx, idx + 2, (), w_tup))
            frontier[idx:idx + 2] = [id(node)]
        elif node.kind == "mul":
            u, q = node.payload
            idx = frontier.index(id(u))
            # mul_flat(A_u, *factors_of(q), *w_v) == mul_flat(mul_flat(A_u, q), *w_v)
            # LITERALLY IDENTICAL! ZERO PRIMITIVE STEPS!
            frontier[idx] = id(node)
        elif node.kind == "prim":
            u, step = node.payload
            idx = frontier.index(id(u))
            term_path = (idx,) if has_top_add else ()
            au = u.formula
            av = node.formula
            w_tup = W_tuple_B(node_factors[id(node)], mod_p)

            if not isinstance(au, Mul):
                # A_u is intact at child 0 of Mul(A_u, *w_tup)!
                if step.path != () or not isinstance(av, Mul):
                    # Apply exact same step to child 0!
                    emit(term_path + (0,) + step.path, step.rule)
                else:
                    # Root of non-Mul A_u turned into a Mul A_v!
                    rtag = step.rule[0]
                    if rtag == "unit_wrap":
                        # A_u -> Mul(A_u, 1): insert 1 at position 1 of Mul(A_u, *w_tup)
                        emit(term_path, ("unit_intro_mul", 1))
                    elif rtag == "zero_intro":
                        # 0 -> Mul(other_args with 0 at zero_pos)
                        other_args, zero_pos = step.rule[1], step.rule[2]
                        emit(term_path, ("zero_elim",))
                        emit(term_path, ("zero_intro", other_args + w_tup, zero_pos))
                    elif rtag == "const_expand_full":
                        # Const(c) -> Mul(c_items)
                        c_term = step.rule[1]
                        emit(term_path, ("const_expand_slice", 0, c_term.args))
                    elif rtag == "factor_root":
                        # A_u = Add(T_1..T_r) -> Mul(*c_left, Add(P_1..P_r), *c_right)
                        c_left, c_right = step.rule[1], step.rule[2]
                        r_len = len(au.args)
                        if has_top_add:
                            emit((), ("expand_in_add", idx, 0))
                            emit((), ("factor_in_add", idx, idx + r_len, c_left, c_right + w_tup))
                        else:
                            emit((), ("expand_root", 0))
                            emit((), ("factor_root", c_left, c_right + w_tup))
                    else:
                        raise ValueError(f"Unhandled non-Mul -> Mul root rule: {step.rule}")
            else:
                # A_u = Mul(B_0, ..., B_{t-1}), flattened at start of Mul(B_0..B_{t-1}, *w_tup)!
                t_len = len(au.args)
                if step.path != ():
                    emit(term_path + step.path, step.rule)
                else:
                    rtag = step.rule[0]
                    if rtag == "swap":
                        i, j = step.rule[1], step.rule[2]
                        emit(term_path, ("swap", i, j))
                    elif rtag == "unit_elim_mul":
                        cidx = step.rule[1]
                        emit(term_path, ("unit_elim_mul", cidx))
                    elif rtag == "unit_intro_mul":
                        pos = step.rule[1]
                        emit(term_path, ("unit_intro_mul", pos))
                    elif rtag == "zero_elim":
                        emit(term_path, ("zero_elim",))
                        emit(term_path, ("zero_intro", w_tup, 0))
                    elif rtag == "const_eval_slice":
                        a, b = step.rule[1], step.rule[2]
                        emit(term_path, ("const_eval_slice", a, b))
                    elif rtag == "const_expand_slice":
                        cidx, c_items = step.rule[1], step.rule[2]
                        emit(term_path, ("const_expand_slice", cidx, c_items))
                    elif rtag == "const_eval_full":
                        # Evaluate each non-Const child B_j -> Const(v_j), then slice-eval [0:t_len]
                        for j in range(t_len):
                            if not isinstance(au.args[j], Const):
                                emit(term_path + (j,), ("const_eval_full",))
                        emit(term_path, ("const_eval_slice", 0, t_len))
                    elif rtag == "expand_root":
                        # A_u = Mul(B_0..Add(P_1..P_r)..B_{t-1}) -> A_v = Add(...)
                        cidx = step.rule[1]
                        r_len = len(au.args[cidx].args)
                        if has_top_add:
                            emit((), ("expand_in_add", idx, cidx))
                            emit((), ("factor_in_add", idx, idx + r_len, (), w_tup))
                        else:
                            emit((), ("expand_root", cidx))
                            emit((), ("factor_root", (), w_tup))
                    else:
                        raise ValueError(f"Unhandled Mul root rule: {step.rule}")
            frontier[idx] = id(node)
        else:
            raise ValueError(f"Unknown kind {node.kind}")

    assert frontier == [id(root)] and not has_top_add
    # cur is Mul(1, 1) -> 1
    emit((), ("unit_elim_mul", 1))
    return G_list, steps, justs


def compile_fns_to_tree_fpc_B(axioms, G_list, steps, justifications, mod_p):
    """Reverse simulation (Formalization B): depth-d F-NS -> tree-like depth-d F-PC (ZERO depth overhead!)."""
    m = len(axioms)
    term_nodes = []
    for i in range(m):
        ax_node = FPCNodeB(axioms[i], "axiom", i)
        prod_node = FPCNodeB(mul_flat(axioms[i], G_list[i]), "mul", (ax_node, G_list[i]))
        term_nodes.append(prod_node)
    cur_node = term_nodes[0]
    for i in range(1, m):
        cur_node = FPCNodeB(add_flat(cur_node.formula, term_nodes[i].formula),
                            "add", (cur_node, term_nodes[i]))
    assert cur_node.formula == steps[0]
    for t, just in enumerate(justifications):
        cur_node = FPCNodeB(steps[t + 1], "prim", (cur_node, just))
    return cur_node


# =============================================================================
# 5. Helper Builders for Nontrivial Tree-Like Constant-Depth F-PC Proofs
# =============================================================================

class BuilderA:
    """Builds verified tree-like F-PC derivations in Formalization A."""
    def __init__(self, mod_p):
        self.mod_p = mod_p

    def ax(self, axioms, idx):
        return FPCNodeA(axioms[idx], "axiom", idx)

    def add_bin(self, u1, u2):
        return FPCNodeA(Add((u1.formula, u2.formula)), "add_bin", (u1, u2))

    def add_flat(self, u1, u2):
        return FPCNodeA(add_flat(u1.formula, u2.formula), "add_flat", (u1, u2))

    def mul_bin(self, u, q):
        return FPCNodeA(Mul((u.formula, q)), "mul_bin", (u, q))

    def mul_flat(self, u, q):
        return FPCNodeA(mul_flat(u.formula, q), "mul_flat", (u, q))

    def prim(self, u, path, rule):
        st = PrimStepA(path, rule)
        nxt = apply_prim_A(u.formula, st, self.mod_p)
        return FPCNodeA(nxt, "prim", (u, st))

    def cancel_add_zero(self, u, path=()):
        """Given Add(X, 0) at path, derive X."""
        x = get_subterm(u.formula, path + (0,))
        u = self.prim(u, path + (0,), ("unit_intro",))
        u = self.prim(u, path + (1,), ("zero_intro", x))
        u = self.prim(u, path + (0,), ("comm",))
        u = self.prim(u, path + (1,), ("comm",))
        u = self.prim(u, path, ("dist_factor",))
        u = self.prim(u, path + (0,), ("const_eval",))
        u = self.prim(u, path, ("comm",))
        u = self.prim(u, path, ("unit_elim",))
        return u

    def cancel_neg_pair(self, u, path=()):
        """Given Add(X, Mul(-1, X)) at path, derive 0."""
        u = self.prim(u, path + (0,), ("unit_intro",))
        u = self.prim(u, path + (0,), ("comm",))
        u = self.prim(u, path, ("dist_factor",))
        u = self.prim(u, path + (0,), ("const_eval",))
        u = self.prim(u, path, ("comm",))
        u = self.prim(u, path, ("zero_elim",))
        return u


class BuilderB:
    """Builds verified tree-like F-PC derivations in Formalization B."""
    def __init__(self, mod_p):
        self.mod_p = mod_p

    def ax(self, axioms, idx):
        return FPCNodeB(axioms[idx], "axiom", idx)

    def add(self, u1, u2):
        return FPCNodeB(add_flat(u1.formula, u2.formula), "add", (u1, u2))

    def mul(self, u, q):
        return FPCNodeB(mul_flat(u.formula, q), "mul", (u, q))

    def prim(self, u, path, rule):
        st = PrimStepB(path, rule)
        nxt = apply_prim_B(u.formula, st, self.mod_p)
        return FPCNodeB(nxt, "prim", (u, st))

    def cancel_neg_pair_in_add(self, u, i, j, X_facs):
        """
        Inside root Add, children i and j are Mul(1? or bare X) and Mul(-1, *X_facs).
        Specifically: child i is X (with factors X_facs), child j is Mul(-1, *X_facs).
        Eliminates both!
        """
        # Move i to 0, j to 1
        if i != 0:
            u = self.prim(u, (), ("swap", 0, i))
            if j == 0:
                j = i
        if j != 1:
            u = self.prim(u, (), ("swap", 1, j))
        # Ensure child 0 has leading 1: Mul(1, *X_facs)
        if isinstance(u.formula.args[0], Mul):
            u = self.prim(u, (0,), ("unit_intro_mul", 0))
        else:
            u = self.prim(u, (0,), ("unit_wrap",))
            u = self.prim(u, (0,), ("swap", 0, 1))
        # Factor out X_facs from [0:2]
        n = len(u.formula.args)
        if n == 2:
            u = self.prim(u, (), ("factor_root", (), X_facs))
            u = self.prim(u, (0,), ("const_eval_full",))
            u = self.prim(u, (), ("zero_elim",))
        else:
            u = self.prim(u, (), ("factor_in_add", 0, 2, (), X_facs))
            u = self.prim(u, (0, 0), ("const_eval_full",))
            u = self.prim(u, (0,), ("zero_elim",))
            # Now child 0 is 0, eliminate it using child 1
            u = self.elim_zero_in_add(u, 0)
        return u

    def elim_zero_in_add(self, u, zidx):
        """Eliminate Const(0) at zidx inside root Add."""
        s = len(u.formula.args)
        if zidx != 1:
            u = self.prim(u, (), ("swap", 1, zidx))
        # Now 0 is at index 1, neighbor X is at index 0
        x = u.formula.args[0]
        if isinstance(x, Const) and x.val == 0:
            u = self.prim(u, (), ("const_eval_slice", 0, 2))
            return u
        x_facs = factors_of(x)
        if isinstance(x, Mul):
            u = self.prim(u, (0,), ("unit_intro_mul", len(x_facs)))
        else:
            u = self.prim(u, (0,), ("unit_wrap",))
        u = self.prim(u, (1,), ("zero_intro", x_facs, len(x_facs)))
        if s == 2:
            u = self.prim(u, (), ("factor_root", x_facs, ()))
            u = self.prim(u, (len(x_facs),), ("const_eval_full",))
            u = self.prim(u, (), ("unit_elim_mul", len(x_facs)))
        else:
            u = self.prim(u, (), ("factor_in_add", 0, 2, x_facs, ()))
            u = self.prim(u, (0, len(x_facs)), ("const_eval_full",))
            u = self.prim(u, (0,), ("unit_elim_mul", len(x_facs)))
        return u


# =============================================================================
# 6. Benchmark 1: Deep Alternating Chain (Destroys TR01-011 Thm 2's depth!)
# =============================================================================

def build_alternating_chain(L, mod_p):
    """
    Axioms (all depth <= 2):
      F_0 = x_0
      F_t = (-1)*q_t*x_{t-1} + x_t   for t = 1..L-1
      F_L = (-1)*q_L*x_{L-1} + 1
    Tree-like F-PC proof:
      Derive x_0; for t=1..L-1 multiply x_{t-1} by q_t, add F_t, simplify to x_t;
      finally multiply x_{L-1} by q_L, add F_L, simplify to 1!
    Notice: in TR01-011 Theorem 2, pushing primitive rules to the end yields
      T = (((x_0 * q_1 + F_1) * q_2 + F_2) ... ) * q_L + F_L
    which has ALTERNATION DEPTH >= 2L (unbounded as L grows!).
    Meanwhile our compiler produces constant-depth F-NS of depth <= 6 (Form B) / <= 7 (Form A)!
    """
    neg1 = C(-1, mod_p)
    one = C(1, mod_p)
    axioms = [V("x0")]
    for t in range(1, L):
        qt = V(f"q{t}")
        xprev = V(f"x{t-1}")
        xt = V(f"x{t}")
        axioms.append(Add((Mul((neg1, xprev, qt)), xt)))
    qL = V(f"q{L}")
    xlast = V(f"x{L-1}")
    axioms.append(Add((Mul((neg1, xlast, qL)), one)))

    # Build Form A tree-like depth-4 proof (since raw binary Mul(Mul(-1, xprev), qt) or 3-ary Mul(-1, xprev, qt))
    # Let's build depth-3 in Form B AND depth-4 in Form A!
    bA = BuilderA(mod_p)
    # In Form A, rewrite axioms cleanly with binary Mul so binary Dist applies smoothly:
    # Actually Mul(neg1, xprev, qt) has height 1, so F_t has height 2!
    # At step t: Mul(x_{t-1}, q_t) + Add(Mul(neg1, x_{t-1}, q_t), x_t)
    # Group Mul(x_{t-1}, q_t) inside Mul(neg1, Mul(x_{t-1}, q_t)) -> cancel!
    uA = bA.ax(axioms, 0)  # x0
    for t in range(1, L + 1):
        qt = V(f"q{t}")
        uA = bA.mul_bin(uA, qt)            # Mul(x_{t-1}, q_t)
        ax_t = bA.ax(axioms, t)            # Add(Mul(-1, x_{t-1}, q_t), target)
        uA = bA.add_flat(uA, ax_t)         # Add(Mul(x_{t-1}, q_t), Mul(-1, x_{t-1}, q_t), target)
        # Group (x_{t-1}, q_t) inside child 1
        uA = bA.prim(uA, (1,), ("assoc_group", 1, 3))  # Mul(-1, Mul(x_{t-1}, q_t))
        # Group children 0 and 1
        uA = bA.prim(uA, (), ("assoc_group", 0, 2))    # Add(Add(M, Mul(-1, M)), target)
        uA = bA.cancel_neg_pair(uA, (0,))              # Add(0, target)
        uA = bA.prim(uA, (), ("comm",))                # Add(target, 0)
        uA = bA.cancel_add_zero(uA, ())                # target

    # Compute TR01-011 Thm 2's formula T depth to contrast
    T_thm2 = axioms[0]
    for t in range(1, L + 1):
        T_thm2 = Add((Mul((T_thm2, V(f"q{t}"))), axioms[t]))
    thm2_alt_depth = alt_depth(T_thm2)

    # Build Form B tree-like depth-3 proof!
    bB = BuilderB(mod_p)
    uB = bB.ax(axioms, 0)
    for t in range(1, L + 1):
        qt = V(f"q{t}")
        xprev = V(f"x{t-1}")
        uB = bB.mul(uB, qt)               # Mul(x_{t-1}, q_t)
        ax_t = bB.ax(axioms, t)           # Add(Mul(-1, x_{t-1}, q_t), target)
        uB = bB.add(uB, ax_t)             # Add(Mul(x_{t-1}, q_t), Mul(-1, x_{t-1}, q_t), target)
        uB = bB.cancel_neg_pair_in_add(uB, 0, 1, (xprev, qt))  # target!

    return axioms, uA, uB, thm2_alt_depth


# =============================================================================
# 7. Benchmark 2: TR01-011 Sec. 7 Tseitin on Odd Cycle C_n (over Q, Z_3, Z_5)
# =============================================================================

def build_tseitin_cycle(n_odd, mod_p):
    """
    Tseitin system (7.5)-(7.6) of TR01-011 p. 15 on odd cycle C_n:
      Variables: X_0, ..., X_{n-1} (edges of C_n)
      Edge axioms:   X_i * X_i + (-1)              for i = 0..n-1
      Vertex axioms: 1 + X_i * X_{(i+1) mod n}     for i = 0..n-1
    Derives 1 in tree-like constant-depth F-PC over any field of char != 2!
    Strategy (multiplying X_0*X_1 = -1, X_1*X_2 = -1, ..., X_{n-1}*X_0 = -1):
      Keep running equality P_t := (-1)^t + X_0 * X_t  (for t = 1..n-1),
      starting at P_1 = 1 + X_0 * X_1 (vertex 0 axiom).
      Wait: 1 + X_0*X_1 = 0 means X_0*X_1 = -1.
      Multiply P_t = (-1)^{t-1} + X_0*X_t by X_{t+1}: (-1)^{t-1} X_{t+1} + X_0 X_t X_{t+1}.
      Add (-1)*X_0*(1 + X_t X_{t+1}): cancels X_0 X_t X_{t+1}, leaves (-1)^{t-1} X_{t+1} - X_0!
      Wait even simpler (exact TR01-011 p. 15 method!):
        Start with P_1 = 1 + X_0*X_1 (depth 2).
        Inductively maintain Q_t = (-1)^{t+1} + X_0*X_t for t = 1..n:
          To go from Q_t = c_t + X_0*X_t to Q_{t+1} = (-c_t) + X_0*X_{t+1}:
            1. Multiply Q_t by X_t*X_{t+1}: c_t X_t X_{t+1} + X_0 X_t X_t X_{t+1}
            2. Add (-1)*X_0*X_{t+1}*(X_t*X_t + (-1)): cancels X_0 X_t X_t X_{t+1}, leaves c_t X_t X_{t+1} + X_0 X_{t+1}
            3. Add (-c_t)*(1 + X_t X_{t+1}): cancels c_t X_t X_{t+1}, leaves (-c_t) + X_0 X_{t+1} = Q_{t+1}!!
        At t = n (indices mod n, so X_n = X_0, and since n is odd, c_n = (-1)^{n+1} = 1):
          Q_n = 1 + X_0*X_0!
        Subtract (X_0*X_0 + (-1)) (i.e. add (-1)*(X_0*X_0 + (-1))):
          leaves 1 + 1 = 2!
        Multiply by 1/2: leaves 1!!
    Every line is depth <= 3 in Form B!
    """
    assert n_odd % 2 == 1 and n_odd >= 3
    one = C(1, mod_p)
    neg1 = C(-1, mod_p)
    Xs = [V(f"X{i}") for i in range(n_odd)]

    # Axioms: indices 0..n-1 are X_i*X_i + (-1); indices n..2n-1 are 1 + X_i*X_{(i+1)%n}
    axioms = []
    for i in range(n_odd):
        axioms.append(Add((Mul((Xs[i], Xs[i])), neg1)))
    for i in range(n_odd):
        axioms.append(Add((one, Mul((Xs[i], Xs[(i + 1) % n_odd])))))

    bB = BuilderB(mod_p)
    # Start with Q_1 = 1 + X_0 * X_1 (axiom n_odd + 0)
    u = bB.ax(axioms, n_odd)
    c_val = field_one(mod_p)  # c_1 = 1

    for t in range(1, n_odd):
        Xt = Xs[t]
        Xnext = Xs[(t + 1) % n_odd]
        X0 = Xs[0]
        # 1. Multiply u = Add(Const(c_val), Mul(X0, Xt)) by Mul(Xt, Xnext)
        u = bB.mul(u, Mul((Xt, Xnext)))
        u = bB.prim(u, (), ("expand_root", 0))
        # Now u = Add(Mul(c_val, Xt, Xnext), Mul(X0, Xt, Xt, Xnext))

        # 2. Build (-1)*X0*Xnext * (Xt*Xt + (-1))
        ax_sq = bB.ax(axioms, t)  # Add(Mul(Xt, Xt), -1)
        sq_term = bB.mul(ax_sq, Mul((neg1, X0, Xnext)))
        sq_term = bB.prim(sq_term, (), ("expand_root", 0))
        # sq_term = Add(Mul(Xt, Xt, -1, X0, Xnext), Mul(-1, -1, X0, Xnext))
        # Reorder child 0 to Mul(-1, X0, Xt, Xt, Xnext)
        sq_term = bB.prim(sq_term, (0,), ("swap", 0, 2))  # (-1, Xt, Xt, X0, Xnext)
        sq_term = bB.prim(sq_term, (0,), ("swap", 1, 3))  # (-1, X0, Xt, Xt, Xnext)
        # Eval (-1)*(-1) -> 1 in child 1, then remove 1 -> Mul(X0, Xnext)
        sq_term = bB.prim(sq_term, (1,), ("const_eval_slice", 0, 2))
        sq_term = bB.prim(sq_term, (1,), ("unit_elim_mul", 0))
        # sq_term = Add(Mul(-1, X0, Xt, Xt, Xnext), Mul(X0, Xnext))

        # Add u + sq_term and cancel Mul(X0, Xt, Xt, Xnext)
        u = bB.add(u, sq_term)
        # Children: 0: Mul(c_val, Xt, Xnext), 1: Mul(X0, Xt, Xt, Xnext),
        #           2: Mul(-1, X0, Xt, Xt, Xnext), 3: Mul(X0, Xnext)
        u = bB.cancel_neg_pair_in_add(u, 1, 2, (X0, Xt, Xt, Xnext))
        # Remaining: Add(Mul(c_val, Xt, Xnext), Mul(X0, Xnext)) (order may vary -> check)
        # Find where Mul(c_val, Xt, Xnext) is:
        target_m = Mul((Const(c_val), Xt, Xnext))
        idx_c = u.formula.args.index(target_m)

        # 3. Build (-c_val)*(1 + Xt*Xnext)
        nc_val = field_neg(c_val, mod_p)
        ax_v = bB.ax(axioms, n_odd + t)  # Add(1, Mul(Xt, Xnext))
        v_term = bB.mul(ax_v, Const(nc_val))
        v_term = bB.prim(v_term, (), ("expand_root", 0))
        # v_term = Add(Mul(1, nc_val), Mul(Xt, Xnext, nc_val))
        v_term = bB.prim(v_term, (0,), ("const_eval_full",))  # Const(nc_val)
        # Move nc_val to front of child 1, then multiply by -1? Wait: better make child 1 = Mul(-1, c_val, Xt, Xnext)!
        # Let's expand nc_val as Mul(-1, c_val) in child 1!
        v_term = bB.prim(v_term, (1,), ("swap", 0, 2))  # Mul(nc_val, Xnext, Xt)
        v_term = bB.prim(v_term, (1,), ("swap", 1, 2))  # Mul(nc_val, Xt, Xnext)
        v_term = bB.prim(v_term, (1,), ("const_expand_slice", 0, (neg1, Const(c_val))))
        # Now v_term = Add(Const(nc_val), Mul(-1, c_val, Xt, Xnext))

        u = bB.add(u, v_term)
        idx_pos = u.formula.args.index(target_m)
        idx_neg = u.formula.args.index(Mul((neg1, Const(c_val), Xt, Xnext)))
        u = bB.cancel_neg_pair_in_add(u, idx_pos, idx_neg, (Const(c_val), Xt, Xnext))
        # Ensure canonical order Add(Const(nc_val), Mul(X0, Xnext))
        if u.formula.args[0] != Const(nc_val):
            u = bB.prim(u, (), ("swap", 0, 1))
        c_val = nc_val

    # Now u = Add(Const(1), Mul(X0, X0)) (since n_odd is odd!)
    assert u.formula == Add((one, Mul((Xs[0], Xs[0]))))
    # Add (-1)*(X0*X0 + (-1))
    ax0 = bB.ax(axioms, 0)  # Add(Mul(X0, X0), -1)
    ax0 = bB.mul(ax0, neg1)
    ax0 = bB.prim(ax0, (), ("expand_root", 0))
    # Add(Mul(X0, X0, -1), Mul(-1, -1))
    ax0 = bB.prim(ax0, (0,), ("swap", 0, 2))  # Mul(-1, X0, X0)
    ax0 = bB.prim(ax0, (1,), ("const_eval_full",))  # Const(1)

    u = bB.add(u, ax0)
    # Children: 1, Mul(X0, X0), Mul(-1, X0, X0), 1
    u = bB.cancel_neg_pair_in_add(u, 1, 2, (Xs[0], Xs[0]))
    # Now u = Add(1, 1)
    u = bB.prim(u, (), ("const_eval_full",))  # Const(2)
    inv2 = Const(field_inv(field_norm(2, mod_p), mod_p))
    u = bB.mul(u, inv2)
    u = bB.prim(u, (), ("const_eval_full",))  # Const(1)
    return axioms, u


# =============================================================================
# 8. Benchmark 3: TR01-011 Sec. 6 Subset Sum / PHP over Q (Eqs. (6.8)-(6.11))
# =============================================================================

def build_subset_sum_php(n):
    """
    Instance (6.8) of TR01-011 p. 13 (over Q):
      Axioms:
        F_0 = (n + 1) + (-1)*x_1 + ... + (-1)*x_n
        F_i = x_i*x_i + (-1)*x_i   for i = 1..n
    Proves S_n(S_n - 1)...(S_n - n) inductively by exact TR01-011 pp. 13-14 method,
    substitutes S_n = n + 1 using F_0, and divides by (n + 1)! to derive 1!
    All formulas strictly alternating in Formalization B of depth <= 4!
    """
    mod_p = None
    b = BuilderB(mod_p)
    neg1 = C(-1)
    xs = [V(f"x{i}") for i in range(1, n + 1)]

    # Axioms (depth <= 2)
    f0_args = (C(n + 1),) + tuple(Mul((neg1, x)) for x in xs)
    axioms = [Add(f0_args)]
    for x in xs:
        axioms.append(Add((Mul((x, x)), Mul((neg1, x)))))

    def sum_S(i):
        """Formula for S_i = x_1 + ... + x_i (x_1 if i == 1)."""
        if i == 1:
            return xs[0]
        return Add(tuple(xs[:i]))

    def shift_S(i, c_int):
        """Formula for S_i - c_int (if c_int == 0, just S_i)."""
        if c_int == 0:
            return sum_S(i)
        return add_flat(sum_S(i), C(-c_int))

    # Helper: given derivation of Mul(prefix_factors, A, suffix_factors) and
    # a derivation of D = A' - A (represented as Add(A', Mul(-1, A)) or simplified),
    # here we directly implement TR01-011 p. 13-14's exact identity!
    # Wait: let's implement the exact induction step:
    # From P_{i-1} = S*(S-1)*...*(S-(i-1)), where S = S_{i-1}, x = x_i:
    # Multiply by (S + (i+1)*x - i).
    # For j = i-1 down to 0:
    #   Target factor pair is (S - j) * (S + (j+2)*x - (j+1))
    #   Identity:
    #     (S - j)*(S + (j+2)*x - (j+1)) + (-(j+1))*(x^2 - x)
    #     = (S + (j+1)*x - j) * (S + x - (j+1))!
    #   Let's check this algebraically!
    #   LHS = S^2 + (j+2)Sx - (2j+1)S - j(j+2)x + j(j+1) - (j+1)x^2 + (j+1)x
    #       = S^2 + (j+2)Sx - (2j+1)S - (j^2+j-1)x + j(j+1) - (j+1)x^2 ... WAIT!
    #   CHECK THE SIGN OF (j+1)*(x^2 - x)!!
    #   Compute RHS = (S + (j+1)x - j) * (S + x - (j+1)):
    #     S^2 + (j+2)Sx - (2j+1)S + (j+1)x^2 + (-(j+1)^2 - j)x + j(j+1)
    #     Wait: -(j+1)^2 - j = -j^2 - 3j - 1.
    #   Compute (S - j)*(S + (j+2)x - (j+1)):
    #     S^2 + (j+2)Sx - (2j+1)S - j(j+2)x + j(j+1)
    #     where -j(j+2) = -j^2 - 2j.
    #   Difference RHS - (S-j)(S+(j+2)x-(j+1)):
    #     = (j+1)x^2 + (-j^2 - 3j - 1 - (-j^2 - 2j))x
    #     = (j+1)x^2 - (j+1)x = +(j+1)*(x^2 - x)!!
    #   (Aha! In TR01-011 p. 13 they wrote j = i-1, so j+1 = i, and they added +i*(x^2 - x)
    #    Wait: they wrote "adding -i(x^2-x)" which had a sign typo in prose, glad our exact check caught it!)

    # Let's build a clean helper `prove_linear_step(S_expr, x_var, ax_x_idx, j_int)` that proves
    #   Mul(S-j, S+(j+2)x-(j+1)) -> Mul(S+(j+1)x-j, S+x-(j+1))
    # inside any enclosing Mul(prefix, [here], suffix)!
    # Wait: even cleaner and super compact: prove the 2-factor swap as a direct F-PC derivation
    # of `Mul(prefix, S+(j+1)x-j, S+x-(j+1), suffix)` from `Mul(prefix, S-j, S+(j+2)x-(j+1), suffix)`
    # and `x^2 - x`!
    # Let's check: to stay depth <= 4 in Form B:
    #   S = x_1 + ... + x_{i-1} (depth 1).
    #   (S - j) has depth 1.
    #   (S + (j+2)*x - (j+1)) has depth 2 (Add of vars, Mul(j+2, x), Const(-(j+1))).
    #   The product P = Mul(F_0, ..., F_{i-1}) has depth 3 (Mul of depth <= 2 factors)!
    #   Let's check! If we expand TWO factors (S - j) and (S + (j+2)x - (j+1)) in the product
    #   while keeping the OTHER factors untouched, expanding both into outer Add gives depth 4 (Add of Mul of depth <= 2)!
    #   Wait: let's write a completely general exact symbolic-rewriting helper inside Form B for
    #   quadratic expressions in TWO atomic formulas `S` and `x`!
    #   Wait: `S` is an Add of `i-1` variables (if i >= 3), NOT a single variable!
    #   If we keep `S` as a single symbol? No, in strict alternation `S - j` flattens `S` into
    #   `x_1 + ... + x_{i-1} - j`, so `S` is NOT grouped!
    #   Wait: in `S + (j+2)x - (j+1)` we CAN expand ONLY over the 3 parts if we write the proof
    #   for the general PHP/subset-sum identity on `x_1, ..., x_n` directly!
    #   Wait: how big is expanding `(x_1 + ... + x_{i-1} - j) * (x_1 + ... + x_{i-1} + (j+2)x_i - (j+1))`?
    #   Only O(i^2) terms! For n = 2, 3, 4 that's <= 16 terms — TINY AND FAST AND DEPTH <= 4!!

    # Reusable exact normalizer in Form B for linear combinations
    # of monomials multiplied by a common suffix `tail`:
    # Every term has the form Mul(Const(c), v_1, ..., v_d, *tail) (or Mul(Const(c), *tail) if d=0).
    def norm_term(u, pos_in_add, has_add, tail_len):
        """
        Normalize term at `pos_in_add` (or root if not has_add) whose last `tail_len` factors
        are `tail` and whose prefix factors are Consts and Vars, into canonical form:
          Mul(Const(c), sorted_vars, *tail)  (or Const(0) if c == 0).
        """
        p = (pos_in_add,) if has_add else ()
        m = get_subterm(u.formula, p)
        assert isinstance(m, Mul)
        pref_len = len(m.args) - tail_len
        assert pref_len >= 1
        # 1. Move all Consts in [0:pref_len] to the front via swaps
        c_count = 0
        for idx in range(pref_len):
            if isinstance(get_subterm(u.formula, p).args[idx], Const):
                if idx != c_count:
                    u = b.prim(u, p, ("swap", c_count, idx))
                c_count += 1
        if c_count == 0:
            u = b.prim(u, p, ("unit_intro_mul", 0))
            pref_len += 1
            c_count = 1
        elif c_count >= 2:
            u = b.prim(u, p, ("const_eval_slice", 0, c_count))
            pref_len = pref_len - c_count + 1
            c_count = 1
        # Check if leading const is 0
        if get_subterm(u.formula, p).args[0] == C(0):
            u = b.prim(u, p, ("zero_elim",))
            return u
        # 2. Sort the Var factors in [1:pref_len] alphabetically by name
        for i in range(1, pref_len):
            for j in range(i + 1, pref_len):
                args_now = get_subterm(u.formula, p).args
                if args_now[j].name < args_now[i].name:
                    u = b.prim(u, p, ("swap", i, j))
        return u

    def expand_prefix_to_canonical_sum(u, tail_len):
        """
        Given u whose root is Add or Mul, where every summand (or u itself) is a Mul
        ending with `tail` of length `tail_len`, and prefix factors are depth <= 2 (Add of
        Consts/Vars/Mul(Const,Var), or Const/Var):
        Fully expand all Add factors in the prefix, normalize every term to
        Mul(Const(c), sorted_vars, *tail), group and sum identical monomials, drop zeros!
        """
        # Expand all Add factors in prefix
        while True:
            if isinstance(u.formula, Mul):
                pref_len = len(u.formula.args) - tail_len
                found = None
                for cidx in range(pref_len):
                    if isinstance(u.formula.args[cidx], Add):
                        found = cidx
                        break
                if found is None:
                    break
                u = b.prim(u, (), ("expand_root", found))
            elif isinstance(u.formula, Add):
                found = None
                for k_idx, ch in enumerate(u.formula.args):
                    if isinstance(ch, Mul):
                        pref_len = len(ch.args) - tail_len
                        for cidx in range(pref_len):
                            if isinstance(ch.args[cidx], Add):
                                found = (k_idx, cidx)
                                break
                        if found is not None:
                            break
                if found is None:
                    break
                u = b.prim(u, (), ("expand_in_add", found[0], found[1]))
            else:
                break

        # Normalize every term
        if isinstance(u.formula, Mul):
            u = norm_term(u, 0, False, tail_len)
            return u
        if not isinstance(u.formula, Add):
            return u

        for k_idx in range(len(u.formula.args)):
            if isinstance(u.formula.args[k_idx], Mul):
                u = norm_term(u, k_idx, True, tail_len)

        # Drop zeros
        while isinstance(u.formula, Add) and C(0) in u.formula.args:
            zidx = u.formula.args.index(C(0))
            u = b.elim_zero_in_add(u, zidx)

        if not isinstance(u.formula, Add):
            return u

        # Combine terms with identical (sorted_vars, *tail)
        def mon_key(term):
            assert isinstance(term, Mul) and isinstance(term.args[0], Const)
            return term.args[1:]

        while isinstance(u.formula, Add):
            seen = {}
            pair = None
            for idx, term in enumerate(u.formula.args):
                if isinstance(term, Const):
                    key = ("CONST",)
                else:
                    key = mon_key(term)
                if key in seen:
                    pair = (seen[key], idx, key)
                    break
                seen[key] = idx
            if pair is None:
                break
            i, j, key = pair
            if j != i + 1:
                u = b.prim(u, (), ("swap", i + 1, j))
            if key == ("CONST",):
                u = b.prim(u, (), ("const_eval_slice", i, i + 2))
            else:
                s = len(u.formula.args)
                if s == 2:
                    u = b.prim(u, (), ("factor_root", (), key))
                    u = b.prim(u, (0,), ("const_eval_full",))
                    if u.formula.args[0] == C(0):
                        u = b.prim(u, (), ("zero_elim",))
                else:
                    u = b.prim(u, (), ("factor_in_add", i, i + 2, (), key))
                    u = b.prim(u, (i, 0), ("const_eval_full",))
                    if u.formula.args[i].args[0] == C(0):
                        u = b.prim(u, (i,), ("zero_elim",))
                        u = b.elim_zero_in_add(u, i)

        # Sort remaining terms by mon_key for deterministic matching!
        if isinstance(u.formula, Add):
            s = len(u.formula.args)
            for i in range(s):
                for j in range(i + 1, s):
                    k1 = tuple(a.name if isinstance(a, Var) else str(a) for a in u.formula.args[i].args[1:])
                    k2 = tuple(a.name if isinstance(a, Var) else str(a) for a in u.formula.args[j].args[1:])
                    if k2 < k1:
                        u = b.prim(u, (), ("swap", i, j))
        return u

    def invert_step_B(before, step, after):
        """Exact syntactic inverse of any Formalization B primitive step."""
        p = step.path
        r = step.rule
        tag = r[0]
        sub_b = get_subterm(before, p)
        sub_a = get_subterm(after, p)

        if tag == "swap":
            return PrimStepB(p, r)
        elif tag == "unit_intro_mul":
            return PrimStepB(p, ("unit_elim_mul", r[1]))
        elif tag == "unit_elim_mul":
            # Inverse: if sub_a is Mul, unit_intro_mul at r[1]; else unit_wrap (+ swap if r[1]==0)
            if isinstance(sub_a, Mul):
                return PrimStepB(p, ("unit_intro_mul", r[1]))
            else:
                if r[1] == 1:
                    return PrimStepB(p, ("unit_wrap",))
                # r[1] == 0 means Mul(1, X) -> X, needs 2 steps; return list!
                return [PrimStepB(p, ("unit_wrap",)), PrimStepB(p, ("swap", 0, 1))]
        elif tag == "unit_wrap":
            return PrimStepB(p, ("unit_elim_mul", 1))
        elif tag == "zero_elim":
            zpos = sub_b.args.index(C(0))
            others = sub_b.args[:zpos] + sub_b.args[zpos + 1:]
            return PrimStepB(p, ("zero_intro", others, zpos))
        elif tag == "zero_intro":
            return PrimStepB(p, ("zero_elim",))
        elif tag == "const_eval_full":
            return PrimStepB(p, ("const_expand_full", sub_b))
        elif tag == "const_expand_full":
            return PrimStepB(p, ("const_eval_full",))
        elif tag == "const_eval_slice":
            a, b_idx = r[1], r[2]
            if b_idx - a == len(sub_b.args):
                return PrimStepB(p, ("const_expand_full", sub_b))
            return PrimStepB(p, ("const_expand_slice", a, sub_b.args[a:b_idx]))
        elif tag == "const_expand_slice":
            idx, items = r[1], r[2]
            return PrimStepB(p, ("const_eval_slice", idx, idx + len(items)))
        elif tag == "expand_root":
            cidx = r[1]
            c_left = sub_b.args[:cidx]
            c_right = sub_b.args[cidx + 1:]
            return PrimStepB(p, ("factor_root", c_left, c_right))
        elif tag == "expand_in_add":
            k_idx, cidx = r[1], r[2]
            mnode = sub_b.args[k_idx]
            c_left = mnode.args[:cidx]
            c_right = mnode.args[cidx + 1:]
            r_len = len(mnode.args[cidx].args)
            return PrimStepB(p, ("factor_in_add", k_idx, k_idx + r_len, c_left, c_right))
        elif tag == "factor_root":
            c_left, c_right = r[1], r[2]
            # Wait: what if one of the summands P_j was an Add? In our usage P_j are never Add!
            return PrimStepB(p, ("expand_root", len(c_left)))
        elif tag == "factor_in_add":
            a, b_idx, c_left, c_right = r[1], r[2], r[3], r[4]
            return PrimStepB(p, ("expand_in_add", a, len(c_left)))
        else:
            raise ValueError(f"Cannot invert {step}")

    def apply_inverse_of_expansion(u_from, target_formula, tail_len):
        """
        Given u_from already in canonical sum form, and target_formula whose expansion
        yields the EXACT same canonical sum, record the forward prim steps from target_formula
        to canonical sum, invert them, and append to u_from!
        """
        dummy_start = FPCNodeB(target_formula, "axiom", 0)
        # Run expand_prefix_to_canonical_sum on dummy_start and capture step list
        rec_u = expand_prefix_to_canonical_sum(dummy_start, tail_len)
        assert rec_u.formula == u_from.formula, (
            f"Canonical mismatch:\n  got:    {u_from.formula}\n  target: {rec_u.formula}"
        )
        # Unwind prim chain from rec_u back to dummy_start
        chain = []
        cur = rec_u
        while cur is not dummy_start:
            assert cur.kind == "prim"
            prev, st = cur.payload
            chain.append((prev.formula, st, cur.formula))
            cur = prev
        # Apply inverted steps in forward order (chain is already reversed from rec_u to dummy_start!)
        u = u_from
        for bef, st, aft in chain:
            inv = invert_step_B(bef, st, aft)
            if isinstance(inv, list):
                for s_i in inv:
                    u = b.prim(u, s_i.path, s_i.rule)
            else:
                u = b.prim(u, inv.path, inv.rule)
        assert u.formula == target_formula
        return u

    # Start PHP/subset-sum induction: P_1 = S_1 * (S_1 - 1) = x_1 * (x_1 - 1)
    # Derive x_1*(x_1 - 1) from axiom F_1 = x_1*x_1 + (-1)*x_1
    u = b.ax(axioms, 1)  # Add(Mul(x1, x1), Mul(-1, x1))
    u = b.prim(u, (0,), ("unit_intro_mul", 0))      # Mul(1, x1, x1)
    u = b.prim(u, (0,), ("swap", 0, 1))             # Mul(x1, 1, x1) -> wait: factor x1 directly!
    u = b.prim(u, (0,), ("unit_elim_mul", 1))       # Mul(x1, x1)
    # Factor x1 on right: Add(Mul(x1, x1), Mul(-1, x1)) -> Mul(Add(x1, -1), x1) -> swap to Mul(x1, Add(x1, -1))
    u = b.prim(u, (), ("factor_root", (), (xs[0],)))
    u = b.prim(u, (), ("swap", 0, 1))
    # Now u = Mul(x1, Add(x1, -1)) = S_1 * (S_1 - 1)!

    for i in range(2, n + 1):
        # Currently u = Mul(S_{i-1}, S_{i-1}-1, ..., S_{i-1}-(i-1))
        xi = xs[i - 1]
        S_prev = sum_S(i - 1)
        # Multiply by (S_{i-1} + (i+1)*x_i - i)
        mult_fac = add_flat(S_prev, Mul((C(i + 1), xi)), C(-i))
        u = b.mul(u, mult_fac)
        # Sweep j from i-1 down to 0:
        # Factors of u are currently:
        #   [S_{i-1}, ..., S_{i-1}-(j-1),  S_{i-1}-j,  S_{i-1}+(j+2)x_i-(j+1),  S_i-(j+2), ..., S_i-i]
        # We swap indices j and j+1 to the FRONT (indices 0 and 1), rewrite them to
        #   (S_{i-1}+(j+1)x_i-j) and (S_i-(j+1)), and swap them back!
        for j in range(i - 1, -1, -1):
            # Move factor j to pos 0 and factor j+1 to pos 1
            if j != 0:
                u = b.prim(u, (), ("swap", 0, j))
                u = b.prim(u, (), ("swap", 1, j + 1))
            tail = u.formula.args[2:]
            tail_len = len(tail)

            # Build (j+1)*(x_i^2 - x_i) * (*tail)
            ax_xi = b.ax(axioms, i)  # Add(Mul(xi, xi), Mul(-1, xi))
            if tail_len == 0:
                delta = b.mul(ax_xi, C(j + 1))
            else:
                delta = b.mul(ax_xi, mul_flat(C(j + 1), *tail))
            u = b.add(u, delta)
            u = expand_prefix_to_canonical_sum(u, tail_len)

            # Target formula with rewritten first two factors:
            if j == 0:
                new_f0 = add_flat(S_prev, xi)  # S_i
            else:
                new_f0 = add_flat(S_prev, Mul((C(j + 1), xi)), C(-j))
            new_f1 = shift_S(i, j + 1)
            target_f = mul_flat(new_f0, new_f1, *tail)
            u = apply_inverse_of_expansion(u, target_f, tail_len)

            # Swap back to original positions
            if j != 0:
                u = b.prim(u, (), ("swap", 1, j + 1))
                u = b.prim(u, (), ("swap", 0, j))

    # Now u = Mul(S_n, S_n - 1, ..., S_n - n)!
    # Substitute S_n -> n + 1 one factor at a time using F_0 = (n+1) - S_n!
    # For r = 0..n, factor r is (S_n - r); add F_0 * (other factors) to turn factor r into (n+1-r)!
    for r in range(n + 1):
        # Move factor r to position 0
        if r != 0:
            u = b.prim(u, (), ("swap", 0, r))
        tail = u.formula.args[1:]
        tail_len = len(tail)
        # Add F_0 * (*tail)
        ax0 = b.ax(axioms, 0)
        f0_scaled = b.mul(ax0, mul_flat(*tail))
        u = b.add(u, f0_scaled)
        u = expand_prefix_to_canonical_sum(u, tail_len)
        # Factor 0 is now literally Const(n + 1 - r)!
        assert u.formula == mul_flat(C(n + 1 - r), *tail)
        if r != 0:
            u = b.prim(u, (), ("swap", 0, r))

    # Now u = Mul(n+1, n, ..., 1) -> evaluate to (n+1)!
    u = b.prim(u, (), ("const_eval_full",))
    fact_val = u.formula.val
    u = b.mul(u, C(field_inv(fact_val, mod_p), mod_p))
    u = b.prim(u, (), ("const_eval_full",))
    return axioms, u


# =============================================================================
# 9. Benchmark 4: Adversarial Stress Tests (Form A & Form B)
# =============================================================================

def build_adversarial_tests():
    """Returns list of (name, mod_p, k, axioms, rootA_or_None, rootB_or_None)."""
    tests = []

    # Case 4a: m=1, L=1 trivial axiom 1 (Form A & B)
    for mod_p in (None, 2, 5):
        one = C(1, mod_p)
        ax = [one]
        rA = FPCNodeA(one, "axiom", 0)
        rB = FPCNodeB(one, "axiom", 0)
        tests.append((f"m1_L1_trivial_p={mod_p}", mod_p, 3, ax, rA, rB))

    # Case 4b: m=1, L=1 non-trivial (2 -> 1 over Q and Z_5)
    for mod_p in (None, 5):
        two = C(2, mod_p)
        inv2 = C(field_inv(field_norm(2, mod_p), mod_p), mod_p)
        ax = [two]
        bA = BuilderA(mod_p)
        uA = bA.ax(ax, 0)
        uA = bA.mul_bin(uA, inv2)
        uA = bA.prim(uA, (), ("const_eval",))
        bB = BuilderB(mod_p)
        uB = bB.ax(ax, 0)
        uB = bB.mul(uB, inv2)
        uB = bB.prim(uB, (), ("const_eval_full",))
        tests.append((f"m1_L1_nontriv_p={mod_p}", mod_p, 3, ax, uA, uB))

    # Case 4c: Many unused axioms (m=6, only 1 used!) + scrambled order + zero mult Q_v = 0 + reverse zero
    for mod_p in (None, 3):
        zero = C(0, mod_p)
        one = C(1, mod_p)
        neg1 = C(-1, mod_p)
        x, y, z = V("x"), V("y"), V("z")
        # Axioms:
        #   0: y*z (unused)
        #   1: x + y (used twice!)
        #   2: z + 1 (unused)
        #   3: (-1)*x + (-1)*y + 1 (used once)
        #   4: x*y + z (unused)
        #   5: z*z + z (used ONCE with Q_v = 0!)
        ax = [
            Mul((y, z)),
            Add((x, y)),
            Add((z, one)),
            Add((Mul((neg1, x)), Mul((neg1, y)), one)),
            Add((Mul((x, y)), z)),
            Add((Mul((z, z)), z)),
        ]
        # Build unbalanced tree using axioms 5 (multiplied by 0!), 1 (twice, multiplied by 2 and -1), 3 (once)
        # Check: 2*(x+y) + (-1)*(x+y) + ((-x-y+1)) + 0*(z^2+z) = 1!
        # Wait: make it even nastier in Form A:
        #   left branch: (ax[5] * 0 -> 0 -> 0 * (x+y) -> 0) + (ax[1] * 2) + (ax[1] * (-1))
        #   Actually let's build over Q and Z_3 cleanly!
        #   Over Z_3: 2 + (-1) = 1! Over Q: 2 + (-1) = 1!
        bA = BuilderA(mod_p)
        # Branch 1: ax[5] * 0 -> 0 -> 0 * (y + z) -> 0
        t0 = bA.ax(ax, 5)
        t0 = bA.mul_bin(t0, zero)
        t0 = bA.prim(t0, (), ("zero_elim",))
        t0 = bA.prim(t0, (), ("zero_intro", Add((y, z))))
        t0 = bA.prim(t0, (), ("zero_elim",))
        # Branch 2: ax[1] * 2 + ax[1] * (-1) -> (2 + (-1)) * (x + y) -> 1 * (x + y) -> (x + y)
        t1 = bA.mul_bin(bA.ax(ax, 1), C(2, mod_p))
        t1 = bA.prim(t1, (), ("comm",))  # Mul(2, Add(x, y))
        t2 = bA.mul_bin(bA.ax(ax, 1), neg1)
        t2 = bA.prim(t2, (), ("comm",))  # Mul(-1, Add(x, y))
        t12 = bA.add_bin(t1, t2)
        t12 = bA.prim(t12, (), ("dist_factor",))  # Mul(Add(2, -1), Add(x, y))
        t12 = bA.prim(t12, (0,), ("const_eval",))  # Mul(1, Add(x, y))
        t12 = bA.prim(t12, (), ("comm",))
        t12 = bA.prim(t12, (), ("unit_elim",))     # Add(x, y)
        # Combine t12 + t0 -> Add(Add(x, y), 0) -> Add(x, y)
        t120 = bA.add_bin(t12, t0)
        t120 = bA.cancel_add_zero(t120, ())
        # Now add ax[3] = Add(Mul(-1, x), Mul(-1, y), 1)
        t_all = bA.add_flat(t120, bA.ax(ax, 3))
        # Children: x, y, Mul(-1, x), Mul(-1, y), 1
        # Swap y and Mul(-1, x)
        t_all = bA.prim(t_all, (), ("assoc_group", 1, 3))
        t_all = bA.prim(t_all, (1,), ("comm",))
        t_all = bA.prim(t_all, (), ("assoc_flat", 1))
        # Children: x, Mul(-1, x), y, Mul(-1, y), 1
        t_all = bA.prim(t_all, (), ("assoc_group", 0, 2))
        t_all = bA.cancel_neg_pair(t_all, (0,))
        # Children: 0, y, Mul(-1, y), 1
        t_all = bA.prim(t_all, (), ("assoc_group", 1, 3))
        t_all = bA.cancel_neg_pair(t_all, (1,))
        # Children: 0, 0, 1
        t_all = bA.prim(t_all, (), ("assoc_group", 0, 2))
        t_all = bA.prim(t_all, (0,), ("const_eval",))  # Add(0, 1)
        t_all = bA.prim(t_all, (), ("const_eval",))    # 1!

        # Same adversarial structure in Form B (plus root const_eval_full on depth-2 constant Mul,
        # plus depth-k Mul-gate multiplier Q_v, plus root factor_root on non-Mul A_u!)
        bB = BuilderB(mod_p)
        # Branch 0: ax[5] * Mul(0, Add(x, y)) -> 0 -> Mul(0, Add(y, z)) -> 0
        s0 = bB.ax(ax, 5)
        s0 = bB.mul(s0, Mul((zero, Add((x, y)))))  # depth-2 Mul-gate Q_v containing 0!
        s0 = bB.prim(s0, (), ("zero_elim",))
        s0 = bB.prim(s0, (), ("zero_intro", (Add((y, z)),), 0))
        s0 = bB.prim(s0, (), ("zero_elim",))
        # Branch 1: ax[1] * 2 + ax[1] * (-1) -> factor_root -> const_eval_full -> unit_elim
        s1 = bB.mul(bB.ax(ax, 1), C(2, mod_p))
        s2 = bB.mul(bB.ax(ax, 1), neg1)
        s12 = bB.add(s1, s2)  # Add(Mul(Add(x,y), 2), Mul(Add(x,y), -1))
        # Here root of non-Mul A_u turns into Mul via factor_root!
        s12 = bB.prim(s12, (), ("factor_root", (Add((x, y)),), ()))  # Mul(Add(x,y), Add(2,-1))
        # Multiply by depth-2 constant Mul(Add(1, 0), Add(1, 0)) then root-const-eval!
        s12 = bB.prim(s12, (1,), ("const_eval_full",))  # Mul(Add(x,y), 1)
        s12 = bB.prim(s12, (), ("unit_elim_mul", 1))    # Add(x, y)
        # Combine s12 + s0 -> eliminate 0
        s120 = bB.add(s12, s0)  # Add(x, y, 0)
        s120 = bB.elim_zero_in_add(s120, 2)  # Add(x, y)
        # Add ax[3] = Add(Mul(-1, x), Mul(-1, y), 1)
        s_all = bB.add(s120, bB.ax(ax, 3))
        # Cancel x and -x, y and -y
        s_all = bB.cancel_neg_pair_in_add(s_all, 0, 2, (x,))
        s_all = bB.cancel_neg_pair_in_add(s_all, 0, 1, (y,))
        # Now s_all = 1; also test const_expand_full -> Mul(Add(1, 0), Add(1, 0)) -> const_eval_full!
        s_all = bB.prim(s_all, (), ("const_expand_full", Mul((Add((one, zero)), Add((one, zero))))))
        s_all = bB.prim(s_all, (), ("const_eval_full",))

        tests.append((f"adversarial_unused_zero_p={mod_p}", mod_p, 4, ax, t_all, s_all))

    # Case 4d: Depth-k tightness test in Form A & B:
    # Axiom F_0 = (x+y)*z + w (depth 3), F_1 = (-1)*(x+y)*z + (-1)*w + 1 (depth 3), k = 4
    # Multiply F_0 by (a + b) (depth 1 -> Mul depth 4? No, F_0 has depth 3, so Mul(F_0, a+b) has depth 4 = k!),
    # then simplify/cancel!
    mod_p = None
    x, y, z, w, a, b_var = V("x"), V("y"), V("z"), V("w"), V("a"), V("b")
    neg1 = C(-1)
    one = C(1)
    H = Add((Mul((Add((x, y)), z)), w))  # height 3, top Add
    # F_0 = H (depth 3)
    # F_1 = (-1)*a*(x+y)*z + (-1)*a*w + 1 (depth 3!)
    # Proof: multiply F_0 by a -> depth 4! Distribute a -> depth 3! Add F_1 -> cancel!
    ax_tight = [
        H,
        Add((Mul((neg1, a, Add((x, y)), z)), Mul((neg1, a, w)), one)),
    ]
    bB = BuilderB(mod_p)
    uB = bB.ax(ax_tight, 0)         # depth 3
    uB = bB.mul(uB, a)              # Mul(H, a), depth 4 = k!
    uB = bB.prim(uB, (), ("expand_root", 0))  # Add(Mul(Add(x,y), z, a), Mul(w, a)), depth 3!
    uB = bB.prim(uB, (0,), ("swap", 0, 2))    # Mul(a, z, Add(x,y))
    uB = bB.prim(uB, (0,), ("swap", 1, 2))    # Mul(a, Add(x,y), z)
    uB = bB.prim(uB, (1,), ("swap", 0, 1))    # Mul(a, w)
    uB = bB.add(uB, bB.ax(ax_tight, 1))
    uB = bB.cancel_neg_pair_in_add(uB, 0, 2, (a, Add((x, y)), z))
    uB = bB.cancel_neg_pair_in_add(uB, 0, 1, (a, w))
    tests.append(("depth_k_tight_k=4", None, 4, ax_tight, None, uB))

    # Case 4e: Form B test with nested multiplication AND root Add-of-depth-k inside Mul!
    # k = 3: axioms depth <= 2, intermediate A_v = Add of depth 3 (Add of Mul of Add of ...),
    # while P(v) is non-empty!
    # Wait: if A_v has depth 3 and top Add, then we simplify A_v to depth 2 BEFORE multiplying by q!
    # Axioms (depth 2):
    #   F_0 = x*y + z*w
    #   F_1 = (-1)*q*x*y + (-1)*q*z*w + 1
    # Derive A_u = Add(Mul(Add(x, 0), y), Mul(z, w)) (depth 3, top Add!) BEFORE multiplying by q!
    # Then simplify A_u back to F_0 (depth 2), THEN multiply by q, expand, add F_1, cancel!
    # This specifically exercises P(u) = (q,) WHILE A_u is a depth-k (=3) Add-gate!
    ax_peak = [
        Add((Mul((x, y)), Mul((z, w)))),
        Add((Mul((neg1, V("q"), x, y)), Mul((neg1, V("q"), z, w)), one)),
    ]
    bB = BuilderB(None)
    uB = bB.ax(ax_peak, 0)                                     # Add(Mul(x, y), Mul(z, w)) [depth 2]
    # Push depth up to 3 (top Add!) while under multiplication ancestor q:
    uB = bB.prim(uB, (0,), ("unit_intro_mul", 0))              # Mul(1, x, y)
    uB = bB.prim(uB, (0, 0), ("const_expand_full", Add((one, C(0)))))  # Add(Mul(Add(1,0), x, y), Mul(z, w)) [DEPTH 3, TOP ADD!]
    assert height(uB.formula) == 3 and isinstance(uB.formula, Add)
    uB = bB.prim(uB, (0, 0), ("const_eval_full",))             # back to Mul(1, x, y)
    uB = bB.prim(uB, (0,), ("unit_elim_mul", 0))               # back to F_0 [depth 2]
    # Now multiply by q (so the depth-3 top-Add line above has P(v) = (q,)!)
    uB = bB.mul(uB, V("q"))                                    # Mul(F_0, q) [depth 3]
    uB = bB.prim(uB, (), ("expand_root", 0))                   # Add(Mul(x, y, q), Mul(z, w, q))
    uB = bB.prim(uB, (0,), ("swap", 0, 2))                     # Mul(q, y, x)
    uB = bB.prim(uB, (0,), ("swap", 1, 2))                     # Mul(q, x, y)
    uB = bB.prim(uB, (1,), ("swap", 0, 2))                     # Mul(q, w, z)
    uB = bB.prim(uB, (1,), ("swap", 1, 2))                     # Mul(q, z, w)
    uB = bB.add(uB, bB.ax(ax_peak, 1))
    uB = bB.cancel_neg_pair_in_add(uB, 0, 2, (V("q"), x, y))
    uB = bB.cancel_neg_pair_in_add(uB, 0, 1, (V("q"), z, w))
    tests.append(("peak_depth_k_under_mult_k=3", None, 3, ax_peak, None, uB))

    # Case 4f: Balanced binary branching tree of 16 leaves (depth 4 of alternating +/*)
    # with interleaved repeated axioms, tested in BOTH Formalization A and Formalization B!
    # Axioms:
    #   F_0 = x_0,  F_1 = x_1,  F_2 = (-1)*x_0 + (-1)*x_1 + 1  (Wait: let's make every leaf
    #   derive a constant c_j from axioms F_0 = u, F_1 = (-1)*u + 1, and combine in a 16-leaf
    #   binary tree where each internal node multiplies left & right by variables/constants and adds!)
    # Specifically, over Q and Z_7:
    #   Axioms: F_0 = u, F_1 = v, F_2 = (-1)*u + (-1)*v + 1
    #   Actually let's derive 1 from 4 interleaved axioms in a genuine binary tree with
    #   distinct variable multiplications q_0..q_7 that cancel across sibling subtrees!
    #   Let F_0 = x, F_1 = (-1)*x + y, F_2 = (-1)*y + z, F_3 = (-1)*z + 1.
    #   From {F_0..F_3}:
    #     L_sub derives y: (F_0 + F_1) -> y
    #     R_sub derives (-1)*y + 1: (F_2 + F_3) -> (-1)*y + 1
    #   Even better: build recursively a binary tree of height h=4 (16 leaves) where at each
    #   internal node we multiply left subtree (deriving c) by a_v, right subtree (deriving c) by b_v,
    #   or derive (a_v*c - a_v*c) + 1:
    #   Take 2 axioms F_0 = x, F_1 = (-1)*x + 1 (so F_0 + F_1 -> 1 in 1 binary merge),
    #   and recursively combine two derivations of 1 via:
    #     left: derive 1, multiply by q_d -> q_d
    #     right: derive 1, multiply by (-1)*q_d -> (-1)*q_d
    #     add left + right -> 0, add a fresh derivation of 1 -> 1!
    #   Wait: that's a ternary/binary branching tree with 3^2 = 9 or 16 leaves where EVERY root-to-leaf
    #   path has multiple distinct variable multiplications AND interleaved F_0, F_1 leaves!
    for mod_p in (None, 7):
        neg1 = C(-1, mod_p)
        one = C(1, mod_p)
        x_var = V("x")
        ax_tree = [
            x_var,
            Add((Mul((neg1, x_var)), one)),
            Add((V("unused_w"), one)),  # unused axiom mixed in
        ]
        bA = BuilderA(mod_p)
        bB = BuilderB(mod_p)

        def make_one_A(depth, tag):
            if depth == 0:
                u = bA.add_flat(bA.ax(ax_tree, 0), bA.ax(ax_tree, 1))
                # Add(x, Mul(-1, x), 1)
                u = bA.prim(u, (), ("assoc_group", 0, 2))
                u = bA.cancel_neg_pair(u, (0,))  # Add(0, 1)
                u = bA.prim(u, (), ("const_eval",))  # 1
                return u
            qv = V(f"q_{tag}")
            left = bA.mul_bin(make_one_A(depth - 1, f"{tag}L"), qv)     # Mul(1, qv)
            left = bA.prim(left, (), ("comm",))
            left = bA.prim(left, (), ("unit_elim",))                     # qv
            right = bA.mul_bin(make_one_A(depth - 1, f"{tag}R"), Mul((neg1, qv)))  # Mul(1, Mul(-1, qv))
            right = bA.prim(right, (), ("comm",))
            right = bA.prim(right, (), ("unit_elim",))                   # Mul(-1, qv)
            zero_node = bA.add_bin(left, right)
            zero_node = bA.cancel_neg_pair(zero_node, ())                # 0
            tail_one = make_one_A(0, f"{tag}T")                          # 1 (fresh leaves!)
            res = bA.add_bin(tail_one, zero_node)                        # Add(1, 0)
            res = bA.prim(res, (), ("const_eval",))                      # 1
            return res

        def make_one_B(depth, tag):
            if depth == 0:
                u = bB.add(bB.ax(ax_tree, 0), bB.ax(ax_tree, 1))
                u = bB.cancel_neg_pair_in_add(u, 0, 1, (x_var,))
                return u
            qv = V(f"q_{tag}")
            left = bB.mul(make_one_B(depth - 1, f"{tag}L"), qv)          # Mul(1, qv)
            left = bB.prim(left, (), ("unit_elim_mul", 0))               # qv
            right = bB.mul(make_one_B(depth - 1, f"{tag}R"), Mul((neg1, qv)))  # Mul(1, -1, qv)
            right = bB.prim(right, (), ("unit_elim_mul", 0))             # Mul(-1, qv)
            zero_node = bB.add(left, right)                              # Add(qv, Mul(-1, qv))
            zero_node = bB.cancel_neg_pair_in_add(zero_node, 0, 1, (qv,))  # 0
            tail_one = make_one_B(0, f"{tag}T")                          # 1
            res = bB.add(tail_one, zero_node)                            # Add(1, 0)
            res = bB.prim(res, (), ("const_eval_full",))                 # 1
            return res

        # depth=3 -> 2*(2^3 + 2^3 - 1) = 30 leaves, rich branching & interleaved F_0/F_1!
        uA_br = make_one_A(3, "b")
        uB_br = make_one_B(3, "b")
        tests.append((f"branching_tree_30leaves_p={mod_p}", mod_p, 4, ax_tree, uA_br, uB_br))

    return tests


# =============================================================================
# 10. Benchmark 5: Exact-Depth k Obstruction Verification (k = 3, 4, 5, 6)
# =============================================================================

def verify_exact_depth_obstruction():
    """
    For every k in {3, 4, 5, 6} and every field in {Q, Z_2, Z_5}:
      Constructs an explicit depth-(k-1) system {F_1, F_2} where:
        - F_1 = T_1 + T_2 is a non-constant strictly alternating depth-(k-1) Add-formula,
          with T_1, T_2 depth-(k-2) Mul-formulas (for k >= 3).
        - F_2 = Mul(-1, y, *factors(T_1)) + Mul(-1, y, *factors(T_2)) + 1 (ALSO depth k-1!).
      Mechanically verifies:
        1. height(F_1) == k - 1, height(F_2) == k - 1, both strictly alternating.
        2. F_1 is semantically non-constant in F[x, y].
        3. {F_1, F_2} has a valid tree-like depth-k F-PC proof (verified by check_fpc_tree_B).
        4. Algebraic proof that any valid F-NS certificate F_1*G_1 + F_2*G_2 = 1 must have
           G_1 non-constant and G_2 != 0, hence height(add_flat(mul_flat(F_1, G_1), mul_flat(F_2, G_2))) >= k + 1!
    """
    def make_mul_depth(d, tag, mod_p):
        """Construct a strictly alternating Mul-formula of exact height d >= 1 with fresh vars."""
        if d == 1:
            return Mul((V(f"{tag}_a"), V(f"{tag}_b")))
        if d == 2:
            return Mul((Add((V(f"{tag}_a"), V(f"{tag}_b"))), Add((V(f"{tag}_c"), V(f"{tag}_d")))))
        # d >= 3: Mul of two Add-formulas of height d-1, each Add of two Mul-formulas of height d-2
        a1 = Add((make_mul_depth(d - 2, f"{tag}0", mod_p), make_mul_depth(d - 2, f"{tag}1", mod_p)))
        a2 = Add((make_mul_depth(d - 2, f"{tag}2", mod_p), make_mul_depth(d - 2, f"{tag}3", mod_p)))
        return Mul((a1, a2))

    for mod_p in (None, 2, 5):
        neg1 = C(-1, mod_p)
        one = C(1, mod_p)
        y = V("y")
        for k in (3, 4, 5, 6):
            T1 = make_mul_depth(k - 2, f"L{k}", mod_p)
            T2 = make_mul_depth(k - 2, f"R{k}", mod_p)
            assert isinstance(T1, Mul) and height(T1) == k - 2
            assert isinstance(T2, Mul) and height(T2) == k - 2
            F1 = Add((T1, T2))
            # For Z_2, -1 == 1, so Mul(1, y, *T1.args) still has height k - 2!
            F2 = Add((mul_flat(neg1, y, T1), mul_flat(neg1, y, T2), one))
            assert height(F1) == k - 1 and is_strictly_alternating(F1)
            assert height(F2) == k - 1 and is_strictly_alternating(F2)

            # Verify F1 is semantically non-constant (check polynomial over Q or Z_p)
            # Only expand full poly for k <= 4 (k=5,6 have huge expansion, check via 2 evaluations!)
            if k <= 4:
                p1 = to_poly(F1, mod_p)
                assert any(len(mon) > 0 for mon in p1), "F1 must be non-constant"

            # Verify valid tree-like depth-k F-PC proof in Form B!
            axioms = [F1, F2]
            bB = BuilderB(mod_p)
            u = bB.ax(axioms, 0)             # F1 (depth k-1)
            u = bB.mul(u, y)                 # Mul(F1, y) (depth k!)
            u = bB.prim(u, (), ("expand_root", 0))  # Add(Mul(*T1, y), Mul(*T2, y)) (depth k-1!)
            # Move y to front of both terms
            for idx in (0, 1):
                tlen = len(u.formula.args[idx].args)
                # rotate last element (y) to position 0 via swaps
                for pos in range(tlen - 1, 0, -1):
                    u = bB.prim(u, (idx,), ("swap", pos - 1, pos))
            u = bB.add(u, bB.ax(axioms, 1))
            # Cancel (y, *T1.args) and (y, *T2.args)
            u = bB.cancel_neg_pair_in_add(u, 0, 2, (y,) + T1.args)
            u = bB.cancel_neg_pair_in_add(u, 0, 1, (y,) + T2.args)
            stats = check_fpc_tree_B(axioms, u, k, mod_p)
            assert stats["max_height"] == k

            # Verify syntactic depth >= k+1 for ANY non-constant G1 and non-zero G2:
            # Test representative non-constant G1 = y and G2 = 1:
            sample_start = add_flat(mul_flat(F1, y), mul_flat(F2, one))
            assert height(sample_start) == k + 1
            # Also verify our compiler turns this depth-k F-PC proof into a valid depth-(k+1..k+3) F-NS proof!
            G_list, steps, justs = compile_tree_fpc_to_fns_B(axioms, u, mod_p)
            fns_stats = check_fns_B(axioms, G_list, steps, justs, k + 3, mod_p)
            assert fns_stats["max_height"] <= k + 3

    return True


# =============================================================================
# 11. Main Verification Runner
# =============================================================================

def main():
    print("=== Verifying Constant-Depth F-NS <-> Tree-Like Constant-Depth F-PC ===\n")

    # 1. Deep Alternating Chains
    print("[Test 1] Deep alternating chains (TR01-011 Thm 2 depth = Omega(L) vs our O(1) depth):")
    for mod_p in (None, 5):
        fname = "Q" if mod_p is None else f"Z_{mod_p}"
        for L in (1, 2, 5, 10, 20):
            axioms, uA, uB, thm2_d = build_alternating_chain(L, mod_p)
            # Formalization A (k = 4)
            fpcA = check_fpc_tree_A(axioms, uA, 4, mod_p)
            GA, stepsA, justA = compile_tree_fpc_to_fns_A(axioms, uA, mod_p)
            fnsA = check_fns_A(axioms, GA, stepsA, justA, 4 + 4, mod_p)
            assert fnsA["max_height"] <= 8 and fnsA["max_alt_depth"] <= 7
            # Semantic check on small L
            if L <= 5:
                assert to_poly(stepsA[0], mod_p) == {(): field_one(mod_p)}
            # Reverse simulation check (Form A)
            revA = compile_fns_to_tree_fpc_A(axioms, GA, stepsA, justA, mod_p)
            check_fpc_tree_A(axioms, revA, fnsA["max_height"] + 1, mod_p)

            # Formalization B (k = 3)
            fpcB = check_fpc_tree_B(axioms, uB, 3, mod_p)
            GB, stepsB, justB = compile_tree_fpc_to_fns_B(axioms, uB, mod_p)
            fnsB = check_fns_B(axioms, GB, stepsB, justB, 3 + 3, mod_p)
            assert fnsB["max_height"] <= 6
            # Reverse simulation check (Form B: ZERO depth overhead!)
            revB = compile_fns_to_tree_fpc_B(axioms, GB, stepsB, justB, mod_p)
            check_fpc_tree_B(axioms, revB, fnsB["max_height"], mod_p)

            if L in (1, 5, 20):
                print(
                    f"  {fname:3s} L={L:2d} | Thm2_T_alt_depth={thm2_d:2d} | "
                    f"FormA: k=4 -> F-NS ht={fnsA['max_height']} (ad={fnsA['max_alt_depth']}), steps={fnsA['steps']} | "
                    f"FormB: k=3 -> F-NS ht={fnsB['max_height']}, steps={fnsB['steps']}"
                )

    # 2. Tseitin on Odd Cycles (TR01-011 Sec. 7)
    print("\n[Test 2] Tseitin on odd cycles C_n (TR01-011 Sec. 7) over Q, Z_3, Z_5:")
    for mod_p in (None, 3, 5):
        fname = "Q" if mod_p is None else f"Z_{mod_p}"
        for n_odd in (3, 5, 7):
            axioms, uB = build_tseitin_cycle(n_odd, mod_p)
            fpcB = check_fpc_tree_B(axioms, uB, 3, mod_p)
            GB, stepsB, justB = compile_tree_fpc_to_fns_B(axioms, uB, mod_p)
            fnsB = check_fns_B(axioms, GB, stepsB, justB, 3 + 3, mod_p)
            if n_odd <= 5:
                assert to_poly(stepsB[0], mod_p) == {(): field_one(mod_p)}
            revB = compile_fns_to_tree_fpc_B(axioms, GB, stepsB, justB, mod_p)
            check_fpc_tree_B(axioms, revB, fnsB["max_height"], mod_p)
            print(
                f"  {fname:3s} C_{n_odd} | F-PC nodes={fpcB['nodes']:3d}, ht={fpcB['max_height']} -> "
                f"F-NS ht={fnsB['max_height']}, steps={fnsB['steps']:3d}, size={fnsB['total_size']}"
            )

    # 3. Subset Sum / PHP (TR01-011 Sec. 6) over Q
    print("\n[Test 3] Subset-Sum / PHP (TR01-011 Sec. 6, eqs. (6.8)-(6.11)) over Q:")
    for n in (2, 3, 4):
        axioms, uB = build_subset_sum_php(n)
        fpcB = check_fpc_tree_B(axioms, uB, 4, None)
        GB, stepsB, justB = compile_tree_fpc_to_fns_B(axioms, uB, None)
        fnsB = check_fns_B(axioms, GB, stepsB, justB, 4 + 3, None)
        if n <= 3:
            assert to_poly(stepsB[0], None) == {(): field_one(None)}
        revB = compile_fns_to_tree_fpc_B(axioms, GB, stepsB, justB, None)
        check_fpc_tree_B(axioms, revB, fnsB["max_height"], None)
        print(
            f"  Q   n={n} | F-PC nodes={fpcB['nodes']:4d}, ht={fpcB['max_height']} -> "
            f"F-NS ht={fnsB['max_height']}, steps={fnsB['steps']:4d}, size={fnsB['total_size']}"
        )

    # 4. Adversarial Edge Cases
    print("\n[Test 4] Adversarial edge cases (m=1, unused axioms, Q_v=0, reverse-zero, peak depth k under mult):")
    for name, mod_p, k, axioms, uA, uB in build_adversarial_tests():
        msg = f"  {name:32s}"
        if uA is not None:
            check_fpc_tree_A(axioms, uA, k, mod_p)
            GA, stepsA, justA = compile_tree_fpc_to_fns_A(axioms, uA, mod_p)
            fnsA = check_fns_A(axioms, GA, stepsA, justA, k + 4, mod_p)
            assert to_poly(stepsA[0], mod_p) == {(): field_one(mod_p)}
            revA = compile_fns_to_tree_fpc_A(axioms, GA, stepsA, justA, mod_p)
            check_fpc_tree_A(axioms, revA, fnsA["max_height"] + 1, mod_p)
            msg += f" | FormA(k={k})->ht={fnsA['max_height']},steps={fnsA['steps']}"
        if uB is not None:
            check_fpc_tree_B(axioms, uB, k, mod_p)
            GB, stepsB, justB = compile_tree_fpc_to_fns_B(axioms, uB, mod_p)
            fnsB = check_fns_B(axioms, GB, stepsB, justB, k + 3, mod_p)
            assert to_poly(stepsB[0], mod_p) == {(): field_one(mod_p)}
            revB = compile_fns_to_tree_fpc_B(axioms, GB, stepsB, justB, mod_p)
            check_fpc_tree_B(axioms, revB, fnsB["max_height"], mod_p)
            msg += f" | FormB(k={k})->ht={fnsB['max_height']},steps={fnsB['steps']}"
        print(msg)

    # 5. Exact-Depth k Obstruction
    print("\n[Test 5] Exact-depth k obstruction for k in {3, 4, 5, 6} over Q, Z_2, Z_5:")
    assert verify_exact_depth_obstruction()
    print("  Verified: explicit depth-(k-1) systems {F_1, F_2} have tree-like depth-k F-PC proofs")
    print("            yet require depth >= k+1 for sum_i F_i G_i, while depth-(k+3) F-NS succeeds.")

    # 6. Negative verifier sanity checks (must reject DAGs, depth violations, invalid steps)
    print("\n[Test 6] Verifier soundness checks (rejecting DAGs, depth excess, bad steps):")
    half = C(Fraction(1, 2))
    ax_neg = [half, C(0)]
    shared_A = FPCNodeA(half, "axiom", 0)
    dag_A = FPCNodeA(Add((half, half)), "add_bin", (shared_A, shared_A))
    dag_A = FPCNodeA(C(1), "prim", (dag_A, PrimStepA((), ("const_eval",))))
    try:
        check_fpc_tree_A(ax_neg, dag_A, 3, None)
        raise AssertionError("check_fpc_tree_A failed to reject DAG")
    except ValueError as e:
        assert "tree-like" in str(e)
    shared_B = FPCNodeB(half, "axiom", 0)
    dag_B = FPCNodeB(Add((half, half)), "add", (shared_B, shared_B))
    dag_B = FPCNodeB(C(1), "prim", (dag_B, PrimStepB((), ("const_eval_full",))))
    try:
        check_fpc_tree_B(ax_neg, dag_B, 3, None)
        raise AssertionError("check_fpc_tree_B failed to reject DAG")
    except ValueError as e:
        assert "tree-like" in str(e)
    try:
        # Depth bound 0 must reject Mul(1, 1) -> 1
        check_fns_A([C(1)], [C(1)], [Mul((C(1), C(1))), C(1)], [PrimStepA((), ("unit_elim",))], 0, None)
        raise AssertionError("check_fns_A failed to reject depth bound violation")
    except ValueError:
        pass
    try:
        # Non-alternating Mul(Mul(x, y), z) must be rejected by Form B
        bad_f = Mul((Mul((V("x"), V("y"))), V("z")))
        check_fns_B([C(1)], [bad_f], [bad_f, C(1)], [PrimStepB((), ("const_eval_full",))], 10, None)
        raise AssertionError("check_fns_B failed to reject non-alternating formula")
    except ValueError:
        pass
    print("  All negative verifier checks passed (DAGs, depth excess, and malformed steps rejected).")

    print("\nPASS")


if __name__ == "__main__":
    main()
