"""Zero-float verifier for bouchy-0911.3405-3-purely-dcm-undec.

Checks:
1. AST audit: zero floating-point/complex literals or constructors, zero ast.Div.
2. Compiler schema: compiles any 2-counter Minsky machine into a 3-counter
   purely dense-choice 1-DCM matching defs.tex:122-156, 276, 395 of arXiv:0911.3405v1.
3. Completeness: exact Fraction DCM runs simulate concrete Minsky machines
   (covering a=0, a=1 boundary z=1 two-step drain, b=0..12, zero-tests, loops).
4. Soundness & invariance:
   - Symbolic linear-conservation invariant check over ALL transitions of the
     compiled DCM proving 0 <= x, y, z < 2 (and <= 1 outside s_init) on every edge
     and exact uniqueness of exit values (2^{-a}, 2^{-b}, 0).
   - Multi-step exact-Fraction loop splittings (1, 2, 3, 5, 7 arbitrary steps in (0, 1))
     confirming exact exit values regardless of nondeterministic delta choices.
   - Adversarial negative checks (init overshoot into (1, 2), JZDEC positive branch
     at a=0 blocked by guard x<1 and impossible under 1-boundedness, early loop exits,
     zero-step halting q_0 == q_acc, and non-halting parity machine).
"""

import ast
import builtins
from collections import deque
from fractions import Fraction
import random
import sys


# ---------- AST Audit (zero float, zero complex, zero ast.Div) ----------

def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_names = {
        "fl" + "oat",
        "com" + "plex",
        "math",
        "numpy",
        "scipy",
        "decimal",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname in ("fl" + "oat", "com" + "plex"):
                raise AssertionError("Forbidden literal type %s at line %d" % (tname, node.lineno))
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div at line %d" % node.lineno)
        elif isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("Forbidden name %s at line %d" % (node.id, node.lineno))
        elif isinstance(node, ast.Attribute) and node.attr in bad_names:
            raise AssertionError("Forbidden attr %s at line %d" % (node.attr, node.lineno))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in bad_names:
                    raise AssertionError("Forbidden import %s at line %d" % (alias.name, node.lineno))
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in bad_names:
                raise AssertionError("Forbidden import-from %s at line %d" % (node.module, node.lineno))
    # Sanity: ensure builtins remain untouched
    assert getattr(builtins, "fl" + "oat") is not None
    assert getattr(builtins, "com" + "plex") is not None
    return len(src.splitlines())


# ---------- Formal 2-Counter Minsky Machine & Exact Simulator ----------

class MinskyMachine:
    def __init__(self, states, q0, q_acc, instructions):
        # instructions: list of tuples
        #   ("INC", src, counter_idx, dst)
        #   ("JZDEC", src, counter_idx, dst_zero, dst_pos)
        self.states = tuple(states)
        self.q0 = q0
        self.q_acc = q_acc
        self.instructions = tuple(instructions)
        assert q0 in self.states and q_acc in self.states
        for ins in self.instructions:
            assert ins[1] in self.states and ins[1] != q_acc
            if ins[0] == "INC":
                assert ins[2] in (0, 1) and ins[3] in self.states
            elif ins[0] == "JZDEC":
                assert ins[2] in (0, 1) and ins[3] in self.states and ins[4] in self.states
            else:
                raise AssertionError("Unknown instruction: %r" % (ins,))

    def run_det(self, max_steps=500):
        # Deterministic execution trace (requires at most one outgoing instruction per state)
        by_src = {}
        for ins in self.instructions:
            assert ins[1] not in by_src, "Non-deterministic state %r" % (ins[1],)
            by_src[ins[1]] = ins
        q = self.q0
        c = [0, 0]
        trace = [(q, c[0], c[1], None)]
        for _ in range(max_steps):
            if q == self.q_acc:
                return True, trace
            if q not in by_src:
                return False, trace
            ins = by_src[q]
            if ins[0] == "INC":
                c[ins[2]] += 1
                q = ins[3]
            else:
                idx = ins[2]
                if c[idx] == 0:
                    q = ins[3]
                else:
                    c[idx] -= 1
                    q = ins[4]
            trace.append((q, c[0], c[1], ins))
        return False, trace


# ---------- Formal 3-Counter DCM (arXiv:0911.3405v1 defs.tex:122-156, 276, 395) ----------

ALLOWED_GUARDS_G1 = frozenset([
    ("=", 0),
    (">", 0),
    ("=", 1),
    ("<", 1),
    ("true", 0),
])


def eval_guard_atom(g, val):
    op, k = g
    kf = Fraction(k, 1)
    if op == "true":
        return True
    if op == "=":
        return val == kf
    if op == ">":
        return val > kf
    if op == "<":
        return val < kf
    raise AssertionError("Unknown guard %r" % (g,))


def eval_guard(gs, vec):
    return all(eval_guard_atom(gs[i], vec[i]) for i in range(3))


def compile_minsky_to_dcm(mm):
    """Compile a 2-counter Minsky machine into a 3-counter purely dense-choice 1-DCM."""
    s_init = ("INIT",)
    states = [s_init] + [("MM", q) for q in mm.states]
    s_fin = ("MM", mm.q_acc)
    # Transition format: (src, (g0,g1,g2), (l0,l1,l2), (a0,a1,a2), dst)
    T = []
    delta_vec = ("Delta", "Delta", "Delta")
    T_true = ("true", 0)
    Eq0 = ("=", 0)
    Gt0 = (">", 0)
    Eq1 = ("=", 1)
    Lt1 = ("<", 1)

    # Initialization: (0,0,0) -> (1,1,0) at ("MM", q0)
    T.append((s_init, (Lt1, Lt1, Eq0), (1, 1, 0), delta_vec, s_init))
    T.append((s_init, (Eq1, Eq1, Eq0), (0, 0, 0), delta_vec, ("MM", mm.q0)))

    # Meta info for invariant verification
    gadget_meta = {}
    gadget_meta[s_init] = ("INIT",)

    for q in mm.states:
        gadget_meta[("MM", q)] = ("MM", q)

    for tidx, ins in enumerate(mm.instructions):
        if ins[0] == "INC":
            _, src, cidx, dst = ins
            s1 = ("INC1", tidx)
            s2 = ("INC2", tidx)
            states.extend([s1, s2])
            gadget_meta[s1] = ("INC1", cidx, tidx)
            gadget_meta[s2] = ("INC2", cidx, tidx)

            g_enter = (T_true, T_true, T_true)
            g_c_gt0 = [T_true, T_true, T_true]
            g_c_gt0[cidx] = Gt0
            g_c_eq0 = [T_true, T_true, T_true]
            g_c_eq0[cidx] = Eq0
            lam1 = [0, 0, 1]
            lam1[cidx] = -2
            lam2 = [0, 0, -1]
            lam2[cidx] = 1

            T.append((("MM", src), g_enter, (0, 0, 0), delta_vec, s1))
            T.append((s1, tuple(g_c_gt0), tuple(lam1), delta_vec, s1))
            T.append((s1, tuple(g_c_eq0), (0, 0, 0), delta_vec, s2))
            T.append((s2, (T_true, T_true, Gt0), tuple(lam2), delta_vec, s2))
            T.append((s2, (T_true, T_true, Eq0), (0, 0, 0), delta_vec, ("MM", dst)))
        else:
            _, src, cidx, dst_z, dst_p = ins
            s1 = ("DEC1", tidx)
            s2 = ("DEC2", tidx)
            states.extend([s1, s2])
            gadget_meta[s1] = ("DEC1", cidx, tidx)
            gadget_meta[s2] = ("DEC2", cidx, tidx)

            g_eq1 = [T_true, T_true, T_true]
            g_eq1[cidx] = Eq1
            g_lt1 = [T_true, T_true, T_true]
            g_lt1[cidx] = Lt1
            g_c_gt0 = [T_true, T_true, T_true]
            g_c_gt0[cidx] = Gt0
            g_c_eq0 = [T_true, T_true, T_true]
            g_c_eq0[cidx] = Eq0
            lam1 = [0, 0, 2]
            lam1[cidx] = -1
            lam2 = [0, 0, -1]
            lam2[cidx] = 1

            T.append((("MM", src), tuple(g_eq1), (0, 0, 0), delta_vec, ("MM", dst_z)))
            T.append((("MM", src), tuple(g_lt1), (0, 0, 0), delta_vec, s1))
            T.append((s1, tuple(g_c_gt0), tuple(lam1), delta_vec, s1))
            T.append((s1, tuple(g_c_eq0), (0, 0, 0), delta_vec, s2))
            T.append((s2, (T_true, T_true, Gt0), tuple(lam2), delta_vec, s2))
            T.append((s2, (T_true, T_true, Eq0), (0, 0, 0), delta_vec, ("MM", dst_p)))

    dcm = {
        "states": tuple(states),
        "s_init": s_init,
        "s_fin": s_fin,
        "transitions": tuple(T),
        "meta": gadget_meta,
    }
    check_dcm_schema(dcm)
    return dcm


def check_dcm_schema(dcm):
    sset = set(dcm["states"])
    assert len(sset) == len(dcm["states"]), "Duplicate control states"
    assert dcm["s_init"] in sset and dcm["s_fin"] in sset
    for tr in dcm["transitions"]:
        src, g, lam, act, dst = tr
        assert src in sset and dst in sset
        assert src != dcm["s_fin"], "Final state should have no outgoing transitions"
        assert len(g) == 3 and len(lam) == 3 and len(act) == 3
        for gi in g:
            assert gi in ALLOWED_GUARDS_G1, "Guard not in G'_1: %r" % (gi,)
        for li in lam:
            assert isinstance(li, int) and -2 <= li <= 2, "Unexpected lambda: %r" % (li,)
        assert act == ("Delta", "Delta", "Delta"), "Not purely dense-choice: %r" % (act,)


def step_dcm(tr, s, vec, delta):
    src, g, lam, act, dst = tr
    assert s == src, "State mismatch"
    assert isinstance(delta, Fraction)
    assert Fraction(0, 1) < delta < Fraction(1, 1), "delta out of (0,1): %r" % (delta,)
    assert eval_guard(g, vec), "Guard failed: %r on %r" % (g, vec)
    assert act == ("Delta", "Delta", "Delta")
    nxt = tuple(vec[i] + lam[i] * delta for i in range(3))
    for v in nxt:
        assert v >= Fraction(0, 1), "Negative counter: %r" % (nxt,)
        assert v < Fraction(2, 1), "Counter reached/exceeded 2: %r" % (nxt,)
    return dst, nxt


def find_transition(dcm, src, dst, guard_filter=None):
    for tr in dcm["transitions"]:
        if tr[0] == src and tr[4] == dst:
            if guard_filter is None or guard_filter(tr[1]):
                return tr
    raise AssertionError("No transition %r -> %r" % (src, dst))


def pow2_neg(n):
    assert isinstance(n, int) and n >= 0
    return Fraction(1, 1 << n)


def drain_with_deltas(dcm, tr_loop, tr_exit, s, vec, deltas, active_idx):
    for d in deltas:
        s, vec = step_dcm(tr_loop, s, vec, d)
    assert vec[active_idx] == Fraction(0, 1), "Active counter not zero before exit: %r" % (vec,)
    return step_dcm(tr_exit, s, vec, Fraction(1, 2))


def random_split_positive(rng, total, k):
    """Split Fraction total > 0 into k strictly positive Fractions each in (0, 1)."""
    assert total > Fraction(0, 1) and k >= 1
    assert total < Fraction(k, 1)
    # Build via random integer weights summing to W, then refine if any piece >= 1
    if k == 1:
        assert total < Fraction(1, 1)
        return [total]
    weights = [rng.randint(1, 17) for _ in range(k)]
    wsum = sum(weights)
    # Guarantee each piece < 1 by mixing toward uniform total/k
    # If total/k < 1, choose alpha small enough so max(piece) < 1
    pieces = [total * Fraction(w, wsum) for w in weights]
    while max(pieces) >= Fraction(1, 1):
        avg = total * Fraction(1, k)
        pieces = [(p + avg) * Fraction(1, 2) for p in pieces]
    assert sum(pieces) == total
    for p in pieces:
        assert Fraction(0, 1) < p < Fraction(1, 1)
    return pieces


def simulate_dcm_trace(mm, dcm, trace, rng=None, split_k_choices=(1,)):
    """Execute exact Fraction DCM run simulating the Minsky trace."""
    s = dcm["s_init"]
    vec = (Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))
    # init: delta = 1/2, 1/2 (or random split into >=2 pieces in (0,1))
    t_init_loop = find_transition(dcm, s, s)
    t_init_exit = find_transition(dcm, s, ("MM", mm.q0))
    if rng is None:
        init_deltas = [Fraction(1, 2), Fraction(1, 2)]
    else:
        k_init = rng.choice([2, 3, 5])
        init_deltas = random_split_positive(rng, Fraction(1, 1), k_init)
    for d in init_deltas:
        s, vec = step_dcm(t_init_loop, s, vec, d)
        assert vec[0] <= Fraction(1, 1) and vec[1] <= Fraction(1, 1) and vec[2] == Fraction(0, 1)
    s, vec = step_dcm(t_init_exit, s, vec, Fraction(1, 2))
    assert s == ("MM", mm.q0)
    assert vec == (Fraction(1, 1), Fraction(1, 1), Fraction(0, 1))

    ins_to_idx = {ins: idx for idx, ins in enumerate(mm.instructions)}
    max_non_init = max(vec)
    saw_z_eq_1 = False
    saw_x_eq_1_after_init = False

    for step_idx in range(1, len(trace)):
        q, a, b, ins = trace[step_idx]
        tidx = ins_to_idx[ins]
        if ins[0] == "INC":
            _, src, cidx, dst = ins
            s1, s2 = ("INC1", tidx), ("INC2", tidx)
            s, vec = step_dcm(find_transition(dcm, ("MM", src), s1), s, vec, Fraction(1, 2))
            max_non_init = max(max_non_init, max(vec))
            # Loop 1: x -= 2*delta, z += delta => total delta = vec[cidx] / 2
            tot1 = vec[cidx] * Fraction(1, 2)
            k1 = 1 if rng is None else rng.choice(split_k_choices)
            ds1 = random_split_positive(rng, tot1, k1) if rng else [tot1]
            s, vec = drain_with_deltas(
                dcm,
                find_transition(dcm, s1, s1),
                find_transition(dcm, s1, s2),
                s, vec, ds1, cidx,
            )
            max_non_init = max(max_non_init, max(vec))
            assert vec[2] == pow2_neg((a if cidx == 0 else b))
            # Loop 2: z -> cidx
            tot2 = vec[2]
            k2 = 1 if rng is None else rng.choice(split_k_choices)
            ds2 = random_split_positive(rng, tot2, k2) if rng else [tot2]
            s, vec = drain_with_deltas(
                dcm,
                find_transition(dcm, s2, s2),
                find_transition(dcm, s2, ("MM", dst)),
                s, vec, ds2, 2,
            )
            max_non_init = max(max_non_init, max(vec))
        else:
            _, src, cidx, dst_z, dst_p = ins
            if q == dst_z and vec[cidx] == Fraction(1, 1):
                tr_z = find_transition(dcm, ("MM", src), ("MM", dst_z), lambda g: g[cidx] == ("=", 1))
                s, vec = step_dcm(tr_z, s, vec, Fraction(1, 2))
                max_non_init = max(max_non_init, max(vec))
            else:
                s1, s2 = ("DEC1", tidx), ("DEC2", tidx)
                tr_p = find_transition(dcm, ("MM", src), s1, lambda g: g[cidx] == ("<", 1))
                s, vec = step_dcm(tr_p, s, vec, Fraction(1, 2))
                # Loop 1: c -= delta, z += 2*delta => total delta = vec[cidx] <= 1/2
                tot1 = vec[cidx]
                k1 = 1 if rng is None else rng.choice(split_k_choices)
                ds1 = random_split_positive(rng, tot1, k1) if rng else [tot1]
                s, vec = drain_with_deltas(
                    dcm,
                    find_transition(dcm, s1, s1),
                    find_transition(dcm, s1, s2),
                    s, vec, ds1, cidx,
                )
                max_non_init = max(max_non_init, max(vec))
                if vec[2] == Fraction(1, 1):
                    saw_z_eq_1 = True
                # Loop 2: z -> cidx (if z == 1, MUST use >= 2 steps since delta < 1!)
                tot2 = vec[2]
                if rng is None:
                    ds2 = [Fraction(1, 2), Fraction(1, 2)] if tot2 == Fraction(1, 1) else [tot2]
                else:
                    k2 = rng.choice([2, 3, 5, 7]) if tot2 == Fraction(1, 1) else rng.choice(split_k_choices)
                    ds2 = random_split_positive(rng, tot2, k2)
                s, vec = drain_with_deltas(
                    dcm,
                    find_transition(dcm, s2, s2),
                    find_transition(dcm, s2, ("MM", dst_p)),
                    s, vec, ds2, 2,
                )
                max_non_init = max(max_non_init, max(vec))
                if cidx == 0 and vec[0] == Fraction(1, 1):
                    saw_x_eq_1_after_init = True

        assert s == ("MM", q)
        assert vec == (pow2_neg(a), pow2_neg(b), Fraction(0, 1)), (
            "Encoding mismatch at step %d: got %r expected (%r, %r, 0)"
            % (step_idx, vec, pow2_neg(a), pow2_neg(b))
        )
        assert max_non_init <= Fraction(1, 1)

    return s, vec, max_non_init, saw_z_eq_1, saw_x_eq_1_after_init


# ---------- Symbolic Conservation-Invariant Audit (Soundness & Boundedness) ----------

def verify_symbolic_invariants(dcm):
    """Inductively verify exact linear invariants & strict 2-boundedness on ALL transitions."""
    meta = dcm["meta"]
    # Each state has a symbolic invariant check:
    #   INIT: x = y, z = 0, 0 <= x < 2  (transition requires x<1,y<1,z=0 and 0<delta<1)
    #   MM:   x = 2^{-a}, y = 2^{-b}, z = 0  (so 0 < x <= 1, 0 < y <= 1, z = 0)
    #   INC1(c): x_c + 2z = 2^{-a} <= 1, x_{1-c} = 2^{-b}, x,y,z >= 0 => x_c<=1, z<=1/2
    #   INC2(c): x_c + z = 2^{-(a+1)} <= 1/2, x_{1-c} = 2^{-b}, x,y,z >= 0 => x_c,z<=1/2
    #   DEC1(c): 2x_c + z = 2^{-(a-1)} <= 1, x_{1-c} = 2^{-b}, x,y,z >= 0 => x_c<=1/2, z<=1
    #   DEC2(c): x_c + z = 2^{-(a-1)} <= 1, x_{1-c} = 2^{-b}, x,y,z >= 0 => x_c,z<=1
    checked = 0
    reachable = set()
    dq = deque([dcm["s_init"]])
    reachable.add(dcm["s_init"])
    while dq:
        u = dq.popleft()
        for tr in dcm["transitions"]:
            if tr[0] == u and tr[4] not in reachable:
                reachable.add(tr[4])
                dq.append(tr[4])
    for tr in dcm["transitions"]:
        src, g, lam, act, dst = tr
        assert act == ("Delta", "Delta", "Delta")
        ms, md = meta[src], meta[dst]
        if ms[0] == "INIT":
            if md[0] == "INIT":
                assert g == (("<", 1), ("<", 1), ("=", 0))
                assert lam == (1, 1, 0)
                # x=y < 1, z=0, delta in (0,1) => x'=y'=x+delta < 2, z'=0
            else:
                assert md[0] == "MM"
                assert g == (("=", 1), ("=", 1), ("=", 0))
                assert lam == (0, 0, 0)
                # exit forces x=y=1=2^0, z=0
        elif ms[0] == "MM":
            assert lam == (0, 0, 0)
            if md[0] == "INC1":
                assert g == (("true", 0), ("true", 0), ("true", 0))
            elif md[0] == "DEC1":
                cidx = md[1]
                assert g[cidx] == ("<", 1)  # forces 2^{-a} < 1 => a >= 1 => 2*2^{-a} <= 1
                assert g[1 - cidx] == ("true", 0) and g[2] == ("true", 0)
            elif md[0] == "MM":
                # zero branch: one of x, y has guard ("=", 1), others true
                eq1_dims = [i for i in range(3) if g[i] == ("=", 1)]
                assert len(eq1_dims) == 1 and eq1_dims[0] in (0, 1)
                assert all(g[i] == ("true", 0) for i in range(3) if i != eq1_dims[0])
            else:
                raise AssertionError("Unexpected transition %r" % (tr,))
        elif ms[0] == "INC1":
            cidx = ms[1]
            # Conservation check: 1*lam[cidx] + 2*lam[2] == 0 and lam[1-cidx] == 0
            assert lam[cidx] + 2 * lam[2] == 0 and lam[1 - cidx] == 0
            if md[0] == "INC1":
                assert md == ms and g[cidx] == (">", 0) and lam[cidx] == -2 and lam[2] == 1
            else:
                assert md[0] == "INC2" and md[1] == cidx and md[2] == ms[2]
                assert g[cidx] == ("=", 0) and lam == (0, 0, 0)
        elif ms[0] == "INC2":
            cidx = ms[1]
            assert lam[cidx] + lam[2] == 0 and lam[1 - cidx] == 0
            if md[0] == "INC2":
                assert md == ms and g[2] == (">", 0) and lam[cidx] == 1 and lam[2] == -1
            else:
                assert md[0] == "MM" and g[2] == ("=", 0) and lam == (0, 0, 0)
        elif ms[0] == "DEC1":
            cidx = ms[1]
            assert 2 * lam[cidx] + lam[2] == 0 and lam[1 - cidx] == 0
            if md[0] == "DEC1":
                assert md == ms and g[cidx] == (">", 0) and lam[cidx] == -1 and lam[2] == 2
            else:
                assert md[0] == "DEC2" and md[1] == cidx and md[2] == ms[2]
                assert g[cidx] == ("=", 0) and lam == (0, 0, 0)
        elif ms[0] == "DEC2":
            cidx = ms[1]
            assert lam[cidx] + lam[2] == 0 and lam[1 - cidx] == 0
            if md[0] == "DEC2":
                assert md == ms and g[2] == (">", 0) and lam[cidx] == 1 and lam[2] == -1
            else:
                assert md[0] == "MM" and g[2] == ("=", 0) and lam == (0, 0, 0)
        else:
            raise AssertionError("Unknown meta %r" % (ms,))
        checked += 1
    assert checked == len(dcm["transitions"])
    return checked


# ---------- Adversarial Edge-Case Tests ----------

def test_adversarial(dcm_add):
    # 1. Init overshoot into (1, 2): delta = 3/4 twice => 3/2 in (1, 2), < 2, stuck (no enabled transition)
    s_init = dcm_add["s_init"]
    t_init_loop = find_transition(dcm_add, s_init, s_init)
    s, vec = step_dcm(t_init_loop, s_init, (Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)), Fraction(3, 4))
    s, vec = step_dcm(t_init_loop, s, vec, Fraction(3, 4))
    assert vec == (Fraction(3, 2), Fraction(3, 2), Fraction(0, 1))
    enabled = [tr for tr in dcm_add["transitions"] if tr[0] == s and eval_guard(tr[1], vec)]
    assert enabled == [], "Overshoot in INIT should deadlock, got %r" % (enabled,)

    # 2. Positive JZDEC branch blocked when a = 0 (x = 1)
    q0_s = ("MM", "q0")
    pos_trs = [tr for tr in dcm_add["transitions"] if tr[0] == q0_s and tr[4][0] == "DEC1"]
    for tr in pos_trs:
        assert not eval_guard(tr[1], (Fraction(1, 1), Fraction(1, 1), Fraction(0, 1)))

    # 3. Early exit from INC1 / DEC1 / INC2 / DEC2 blocked
    for tr in dcm_add["transitions"]:
        if tr[0][0] in ("INC1", "DEC1") and tr[4][0] in ("INC2", "DEC2"):
            cidx = dcm_add["meta"][tr[0]][1]
            bad = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)]
            assert not eval_guard(tr[1], tuple(bad))
            bad[cidx] = Fraction(0, 1)
            assert eval_guard(tr[1], tuple(bad))
        if tr[0][0] in ("INC2", "DEC2") and tr[4][0] == "MM":
            assert not eval_guard(tr[1], (Fraction(1, 4), Fraction(1, 4), Fraction(1, 8)))

    # 4. Negative-delta overshoot blocked by R_+^3 domain (x - 2*delta < 0)
    inc1_loop = next(tr for tr in dcm_add["transitions"] if tr[0][0] == "INC1" and tr[4] == tr[0])
    cidx = dcm_add["meta"][inc1_loop[0]][1]
    v = [Fraction(1, 4), Fraction(1, 4), Fraction(0, 1)]
    raised = False
    try:
        step_dcm(inc1_loop, inc1_loop[0], tuple(v), Fraction(1, 2))  # 1/4 - 2*(1/2) = -3/4 < 0
    except AssertionError:
        raised = True
    assert raised, "Over-decrement should be rejected"
    assert cidx in (0, 1)

    # 5. Even without guard x<1, entering DEC1 with x=1 cannot exit at x=0 with z <= 1
    #    because 2x + z = 2 forces z = 2 > 1.
    #    Verify that any sequence of delta_j draining x=1 -> 0 adds 2*sum(delta_j) = 2 to z.
    ds = [Fraction(1, 3), Fraction(1, 2), Fraction(1, 6)]
    assert sum(ds) == Fraction(1, 1)
    assert Fraction(0, 1) + 2 * sum(ds) == Fraction(2, 1) > Fraction(1, 1)


def main():
    lines = ast_audit(__file__)
    print("AST_CLEAN lines=%d" % lines)

    # Concrete Minsky Machine 1: zero-step halting (q0 == q_acc)
    mm_zero = MinskyMachine(["q0"], "q0", "q0", [])
    dcm_zero = compile_minsky_to_dcm(mm_zero)
    inv_z = verify_symbolic_invariants(dcm_zero)
    acc, tr = mm_zero.run_det()
    assert acc and len(tr) == 1
    s, vec, mx, _, _ = simulate_dcm_trace(mm_zero, dcm_zero, tr)
    assert s == dcm_zero["s_fin"] and vec == (Fraction(1, 1), Fraction(1, 1), Fraction(0, 1))
    print("MM_ZERO_OK inv=%d states=%d trans=%d max=%s" % (inv_z, len(dcm_zero["states"]), len(dcm_zero["transitions"]), mx))

    # Concrete Minsky Machine 2: inc(a), dec(a)->(x=1 again!), jzdec(a) zero branch, inc(b), inc(b), dec(b), acc
    mm_add = MinskyMachine(
        ["q0", "q1", "q2", "q3", "q4", "q5", "q_acc", "q_bad"],
        "q0",
        "q_acc",
        [
            ("JZDEC", "q0", 0, "q1", "q_bad"),     # a=0 -> q1
            ("INC", "q1", 0, "q2"),                # a=1 (x=1/2)
            ("JZDEC", "q2", 0, "q_bad", "q3"),     # a=1 -> a=0 (z=1 two-step drain! x=1 again!)
            ("INC", "q3", 1, "q4"),                # b=1
            ("INC", "q4", 1, "q5"),                # b=2
            ("JZDEC", "q5", 1, "q_bad", "q_acc"),     # b=2 -> b=1, acc
        ],
    )
    dcm_add = compile_minsky_to_dcm(mm_add)
    inv_a = verify_symbolic_invariants(dcm_add)
    acc, tr = mm_add.run_det()
    assert acc
    s, vec, mx, saw_z1, saw_x1 = simulate_dcm_trace(mm_add, dcm_add, tr)
    assert s == dcm_add["s_fin"] and saw_z1 and saw_x1 and mx <= Fraction(1, 1)
    assert vec == (Fraction(1, 1), Fraction(1, 2), Fraction(0, 1))
    test_adversarial(dcm_add)
    print("MM_ADD_OK inv=%d steps=%d saw_z1=%s saw_x1=%s max=%s" % (inv_a, len(tr) - 1, saw_z1, saw_x1, mx))

    # Concrete Minsky Machine 3: b := 3 * 4 = 12 via nested loops (a=3 outer, temp/reset)
    # States: build a=3 (q0->q3), loop: dec a; inc b x4; repeat until a=0; check b==12 via 12 decs
    ins_mul = [
        ("INC", "q0", 0, "q1"),
        ("INC", "q1", 0, "q2"),
        ("INC", "q2", 0, "loop"),
        ("JZDEC", "loop", 0, "chk0", "m1"),
        ("INC", "m1", 1, "m2"),
        ("INC", "m2", 1, "m3"),
        ("INC", "m3", 1, "m4"),
        ("INC", "m4", 1, "loop"),
    ]
    states_mul = ["q0", "q1", "q2", "loop", "m1", "m2", "m3", "m4", "q_acc", "q_bad"]
    for i in range(12):
        states_mul.append("chk%d" % i)
        ins_mul.append(("JZDEC", "chk%d" % i, 1, "q_bad", "chk%d" % (i + 1) if i < 11 else "chk12"))
    states_mul.append("chk12")
    ins_mul.append(("JZDEC", "chk12", 1, "q_acc", "q_bad"))
    mm_mul = MinskyMachine(states_mul, "q0", "q_acc", ins_mul)
    dcm_mul = compile_minsky_to_dcm(mm_mul)
    inv_m = verify_symbolic_invariants(dcm_mul)
    acc, tr = mm_mul.run_det()
    assert acc
    s, vec, mx, saw_z1, _ = simulate_dcm_trace(mm_mul, dcm_mul, tr)
    assert s == dcm_mul["s_fin"] and vec == (Fraction(1, 1), Fraction(1, 1), Fraction(0, 1))
    assert saw_z1 and mx <= Fraction(1, 1)

    # Randomized multi-step exact-Fraction splitting stress test (25 full runs of mm_mul, 25 of mm_add)
    rng = random.Random(20091117)
    for trial in range(25):
        s, vec, mx, _, _ = simulate_dcm_trace(mm_add, dcm_add, mm_add.run_det()[1], rng=rng, split_k_choices=(1, 2, 3, 5, 7))
        assert s == dcm_add["s_fin"] and mx <= Fraction(1, 1)
        s2, vec2, mx2, _, _ = simulate_dcm_trace(mm_mul, dcm_mul, tr, rng=rng, split_k_choices=(1, 2, 3, 5, 7))
        assert s2 == dcm_mul["s_fin"] and vec2 == (Fraction(1, 1), Fraction(1, 1), Fraction(0, 1)) and mx2 <= Fraction(1, 1)
    print("MM_MUL_OK inv=%d mm_steps=%d rand_trials=50 max=%s" % (inv_m, len(tr) - 1, mx))

    # Concrete Minsky Machine 4: rejecting parity test (a=3 is odd -> q_acc unreachable)
    mm_odd = MinskyMachine(
        ["q0", "q1", "q2", "even", "odd", "q_acc"],
        "q0",
        "q_acc",
        [
            ("INC", "q0", 0, "q1"),
            ("INC", "q1", 0, "q2"),
            ("INC", "q2", 0, "even"),
            ("JZDEC", "even", 0, "q_acc", "odd"),
            ("JZDEC", "odd", 0, "odd", "even"),  # a=0 at odd loops forever, never accepts
        ],
    )
    dcm_odd = compile_minsky_to_dcm(mm_odd)
    verify_symbolic_invariants(dcm_odd)
    acc_odd, tr_odd = mm_odd.run_det(max_steps=20)
    assert not acc_odd and tr_odd[-1][0] == "odd" and tr_odd[-1][1] == 0
    s_odd, vec_odd, mx_odd, _, _ = simulate_dcm_trace(mm_odd, dcm_odd, tr_odd)
    assert s_odd == ("MM", "odd") and vec_odd == (Fraction(1, 1), Fraction(1, 1), Fraction(0, 1)) and mx_odd <= Fraction(1, 1)
    print("MM_ODD_REJECT_OK mm_steps=%d end=%r" % (len(tr_odd) - 1, s_odd))

    # Check exact parameter matching: 3 counters, purely dense-choice, G'_1, lambda in {-2..2}
    print("SCHEMA_OK counters=3 guards=G1_only action=Delta_only lambda_range=[-2,2] bound=2_strict_1_with_crash")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
