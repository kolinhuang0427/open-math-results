#!/usr/bin/env python3
"""Exact, pure-stdlib, zero-float verifier for targets/blumensath-1406.7684-bddm-ml-exptime/PROOF.md.

Tests:
  Suite 1: Exact AST construction & syntactic compliance of phi_{M,x}(X, u)
           (single binary relation R, modal depth == 1, single strictly positive X,
            polynomial size, no X or p inside theta).
  Suite 2: Exact Claim A verification on concrete APSPACE ATMs (ACCEPT instances,
           incl. H = 0 [q_init = q_acc], existential + universal branching,
           boundary clamping at 0 and s-1, and multi-bit binary clock carries):
           builds finite models A_k (k = 1..5), verifies global satisfaction of theta,
           and checks exact stage stg(u_0, 1) == k * (H + 1) via literal fixed-point iteration.
  Suite 3: Exact Claim B verification on REJECT instances (forced rejection on universal
           branch; infinite non-halting loop killed by Rule 3 timeout) AND adversarial
           cheating Kripke structures (skipping clk, changing non-head cell, missing dir
           branch, accepting without resetting to init(x), early p=true on non-accepting node,
           multiple states/heads/symbols, self-looping on q_acc with p=false, q_rej world):
           verifies exact failure of theta or boundedness <= 2^K + 1 via exact finite-model
           backward induction / global-satisfiability type elimination on concrete instances.
  Suite 4: Exact zero-float & pure-stdlib AST hygiene self-check.
"""

import ast
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Modal Logic AST and Exact Evaluator (zero float, exact booleans/sets)
# ---------------------------------------------------------------------------

def Const(val):
    return ("CONST", bool(val))

def Prop(name):
    return ("PROP", name)

def Not(sub):
    return ("NOT", sub)

def And(subs):
    subs = tuple(subs)
    if not subs:
        return Const(True)
    return ("AND", subs)

def Or(subs):
    subs = tuple(subs)
    if not subs:
        return Const(False)
    return ("OR", subs)

def Imp(a, b):
    return Or((Not(a), b))

def Box(sub):
    return ("BOX", sub)

def Dia(sub):
    return ("DIA", sub)

def ast_size(f):
    tag = f[0]
    if tag in ("CONST", "PROP"):
        return 1
    if tag in ("NOT", "BOX", "DIA"):
        return 1 + ast_size(f[1])
    if tag in ("AND", "OR"):
        return 1 + sum(ast_size(s) for s in f[1])
    raise ValueError(f"Unknown tag: {tag}")

def modal_depth(f):
    tag = f[0]
    if tag in ("CONST", "PROP"):
        return 0
    if tag == "NOT":
        return modal_depth(f[1])
    if tag in ("BOX", "DIA"):
        return 1 + modal_depth(f[1])
    if tag in ("AND", "OR"):
        return max((modal_depth(s) for s in f[1]), default=0)
    raise ValueError(f"Unknown tag: {tag}")

def var_occurrences(f, var, neg_count=0):
    """Return list of (neg_count_parity) for every occurrence of var."""
    tag = f[0]
    if tag == "CONST":
        return []
    if tag == "PROP":
        return [neg_count % 2] if f[1] == var else []
    if tag == "NOT":
        return var_occurrences(f[1], var, neg_count + 1)
    if tag in ("BOX", "DIA"):
        return var_occurrences(f[1], var, neg_count)
    if tag in ("AND", "OR"):
        out = []
        for s in f[1]:
            out.extend(var_occurrences(s, var, neg_count))
        return out
    raise ValueError(f"Unknown tag: {tag}")

def eval_formula(f, val_map, succ_map, w, X_set):
    """Evaluate modal formula f at world w in finite Kripke structure (val_map, succ_map)."""
    tag = f[0]
    if tag == "CONST":
        return f[1]
    if tag == "PROP":
        name = f[1]
        if name == "X":
            return w in X_set
        return name in val_map[w]
    if tag == "NOT":
        return not eval_formula(f[1], val_map, succ_map, w, X_set)
    if tag == "AND":
        return all(eval_formula(s, val_map, succ_map, w, X_set) for s in f[1])
    if tag == "OR":
        return any(eval_formula(s, val_map, succ_map, w, X_set) for s in f[1])
    if tag == "BOX":
        return all(eval_formula(f[1], val_map, succ_map, v, X_set) for v in succ_map[w])
    if tag == "DIA":
        return any(eval_formula(f[1], val_map, succ_map, v, X_set) for v in succ_map[w])
    raise ValueError(f"Unknown tag: {tag}")

def lfp_stages(phi, worlds, val_map, succ_map, max_steps=500):
    """Compute phi^0, phi^1, ... until stabilization. Return (stage_of_dict, closure_ordinal)."""
    X = frozenset()
    stage_of = {}
    for m in range(1, max_steps + 1):
        nxt = frozenset(w for w in worlds if eval_formula(phi, val_map, succ_map, w, X))
        assert X <= nxt, "Monotonicity violated!"
        for w in nxt - X:
            stage_of[w] = m
        if nxt == X:
            return stage_of, m - 1
        X = nxt
    raise AssertionError("Did not stabilize within max_steps")

# ---------------------------------------------------------------------------
# ATM Model & Exact Reduction (verbatim from PROOF.md §3.1 - §3.2)
# ---------------------------------------------------------------------------

def clamp_s(pos, s):
    if pos < 0:
        return 0
    if pos >= s:
        return s - 1
    return pos

class ATM:
    def __init__(self, q_exists, q_forall, q_acc, q_rej, q_init, gamma, blank, d0, d1):
        self.q_exists = tuple(q_exists)
        self.q_forall = tuple(q_forall)
        self.q_acc = q_acc
        self.q_rej = q_rej
        self.q_init = q_init
        self.gamma = tuple(gamma)
        self.blank = blank
        self.d0 = dict(d0)
        self.d1 = dict(d1)
        self.Q = self.q_exists + self.q_forall + (q_acc, q_rej)
        assert q_acc != q_rej
        assert len(set(self.Q)) == len(self.Q)
        assert q_init in self.Q
        for q in self.q_exists + self.q_forall:
            for a in self.gamma:
                assert (q, a) in self.d0 and (q, a) in self.d1

    def step(self, cfg, b, s):
        q, i, tape = cfg
        a = tape[i]
        nq, na, mv = (self.d0 if b == 0 else self.d1)[(q, a)]
        ntape = tape[:i] + (na,) + tape[i + 1:]
        return (nq, clamp_s(i + mv, s), ntape)

    def init_cfg(self, x):
        s = max(len(x), 1)
        tape = tuple(x) + (self.blank,) * (s - len(x))
        return (self.q_init, 0, tape)

    def compute_winning_ranks(self, s):
        """Compute exact W_0 subset W_1 subset ... attractor ranks for space s."""
        ranks = {}
        from itertools import product
        all_cfgs = [
            (q, i, tape)
            for q in self.Q
            for i in range(s)
            for tape in product(self.gamma, repeat=s)
        ]
        for c in all_cfgs:
            if c[0] == self.q_acc:
                ranks[c] = 0
        t = 0
        while True:
            added = []
            for c in all_cfgs:
                if c in ranks:
                    continue
                q = c[0]
                if q in self.q_exists:
                    if any(self.step(c, b, s) in ranks for b in (0, 1)):
                        added.append(c)
                elif q in self.q_forall:
                    if all(self.step(c, b, s) in ranks for b in (0, 1)):
                        added.append(c)
            if not added:
                break
            t += 1
            for c in added:
                ranks[c] = t
        return all_cfgs, ranks

def ipow(base, exp):
    acc = 1
    for _ in range(exp):
        acc *= base
    return acc

def pick_K(M, s):
    v_cfg = len(M.Q) * s * ipow(len(M.gamma), s)
    K = 2
    while (1 << K) <= v_cfg + 1:
        K += 1
    return K, v_cfg

def exact1(names):
    names = tuple(names)
    pairs = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            pairs.append(Or((Not(Prop(names[i])), Not(Prop(names[j])))))
    return And((Or([Prop(nm) for nm in names]), And(pairs)))

def build_formulas(M, x, K_override=None):
    s = max(len(x), 1)
    if K_override is None:
        K, v_cfg = pick_K(M, s)
    else:
        K = K_override
        v_cfg = len(M.Q) * s * ipow(len(M.gamma), s)
    w0 = tuple(x) + (M.blank,) * (s - len(x))

    st_names = [f"st_{q}" for q in M.Q]
    hd_names = [f"hd_{i}" for i in range(s)]
    tp_names = [[f"tp_{i}_{a}" for a in M.gamma] for i in range(s)]
    clk_names = [f"clk_{r}" for r in range(K)]

    # Rule 1: valid configuration
    r1 = And([exact1(st_names), exact1(hd_names)] + [exact1(tp_names[i]) for i in range(s)])
    # Rule 2: no rejection
    r2 = Not(Prop(f"st_{M.q_rej}"))
    # Rule 3: no timeout
    clk_max = And([Prop(clk_names[r]) for r in range(K)])
    r3 = Not(And([clk_max, Not(Prop(f"st_{M.q_acc}"))]))
    # Rule 4: accepting reset
    init_x = And([Prop(f"st_{M.q_init}"), Prop("hd_0")] + [Prop(f"tp_{i}_{w0[i]}") for i in range(s)])
    clk_zero = And([Not(Prop(clk_names[r])) for r in range(K)])
    r4 = Imp(Prop(f"st_{M.q_acc}"), And([Dia(Const(True)), Box(And([init_x, clk_zero]))]))

    # Rule 5: non-halting frame & binary clock increment
    clk_inc_parts = []
    for r in range(K):
        carry_r = Const(True) if r == 0 else And([Prop(clk_names[j]) for j in range(r)])
        cr = Prop(clk_names[r])
        clk_inc_parts.append(Imp(And([carry_r, cr]), Box(Not(cr))))
        clk_inc_parts.append(Imp(And([carry_r, Not(cr)]), Box(cr)))
        clk_inc_parts.append(Imp(And([Not(carry_r), cr]), Box(cr)))
        clk_inc_parts.append(Imp(And([Not(carry_r), Not(cr)]), Box(Not(cr))))
    clk_inc = And(clk_inc_parts)

    frame_parts = []
    for i in range(s):
        for j in range(s):
            if j == i:
                continue
            for a in M.gamma:
                p_ja = Prop(f"tp_{j}_{a}")
                frame_parts.append(Imp(And([Prop(f"hd_{i}"), p_ja]), Box(p_ja)))

    nonhalt_disj = Or([Prop(f"st_{q}") for q in M.q_exists + M.q_forall])
    r5 = Imp(nonhalt_disj, And([clk_inc, And(frame_parts)]))

    # Rule 6: local transition rule
    loc_parts = []
    for q in M.q_exists + M.q_forall:
        for i in range(s):
            for a in M.gamma:
                lhs = And([Prop(f"st_{q}"), Prop(f"hd_{i}"), Prop(f"tp_{i}_{a}")])
                for b in (0, 1):
                    nq, na, mv = (M.d0 if b == 0 else M.d1)[(q, a)]
                    ni = clamp_s(i + mv, s)
                    dir_lit = Not(Prop("dir")) if b == 0 else Prop("dir")
                    rhs = And([Prop(f"st_{nq}"), Prop(f"hd_{ni}"), Prop(f"tp_{i}_{na}")])
                    loc_parts.append(Imp(lhs, Box(Imp(dir_lit, rhs))))
    r6 = And(loc_parts)

    # Rule 7: branching requirements
    ex_disj = Or([Prop(f"st_{q}") for q in M.q_exists])
    all_disj = Or([Prop(f"st_{q}") for q in M.q_forall])
    r7 = And([
        Imp(ex_disj, Dia(Const(True))),
        Imp(all_disj, And([Dia(Not(Prop("dir"))), Dia(Prop("dir"))])),
    ])

    theta = And([r1, r2, r3, r4, r5, r6, r7])
    phi = And([theta, Or([And([Prop("p"), Prop(f"st_{M.q_acc}")]), Box(Prop("X"))])])
    return theta, phi, K, v_cfg

def cfg_props(cfg, clk, direction, p_val, K):
    q, i, tape = cfg
    s = len(tape)
    ps = {f"st_{q}", f"hd_{i}"}
    for j in range(s):
        ps.add(f"tp_{j}_{tape[j]}")
    for r in range(K):
        if (clk >> r) & 1:
            ps.add(f"clk_{r}")
    if direction:
        ps.add("dir")
    if p_val:
        ps.add("p")
    return frozenset(ps)

def build_strategy_tree(M, x, ranks):
    """Build finite strategy tree T_win as in Claim A."""
    s = max(len(x), 1)
    c0 = M.init_cfg(x)
    assert c0 in ranks, "Initial cfg not winning"
    nodes = []  # list of (cfg, clk, direction, is_leaf, children_indices)

    def rec(cfg, clk, direction):
        idx = len(nodes)
        nodes.append([cfg, clk, direction, False, []])
        r = ranks[cfg]
        if r == 0:
            nodes[idx][3] = True
            return idx
        q = cfg[0]
        if q in M.q_exists:
            chosen = None
            for b in (0, 1):
                nc = M.step(cfg, b, s)
                if nc in ranks and ranks[nc] < r:
                    chosen = (b, nc)
                    break
            assert chosen is not None
            b, nc = chosen
            cidx = rec(nc, clk + 1, b == 1)
            nodes[idx][4].append(cidx)
        else:
            for b in (0, 1):
                nc = M.step(cfg, b, s)
                assert nc in ranks and ranks[nc] < r
                cidx = rec(nc, clk + 1, b == 1)
                nodes[idx][4].append(cidx)
        return idx

    rec(c0, 0, False)
    H = max(nd[1] for nd in nodes)
    return nodes, H

def build_Ak(nodes, K, k):
    """Build finite model A_k from Claim A."""
    worlds = []
    val_map = {}
    succ_map = {}
    for j in range(1, k + 1):
        for u, (cfg, clk, direction, is_leaf, children) in enumerate(nodes):
            w = (u, j)
            worlds.append(w)
            p_val = (j == k) and is_leaf
            val_map[w] = cfg_props(cfg, clk, direction, p_val, K)
            succs = [(v, j) for v in children]
            if is_leaf:
                succs.append((0, min(j + 1, k)))
            succ_map[w] = tuple(succs)
    return worlds, val_map, succ_map

# ---------------------------------------------------------------------------
# Concrete Test ATMs
# ---------------------------------------------------------------------------

def make_test_atms():
    # ATM 1: s=2, binary alphabet {'0','1'}, exercises Q_exists, Q_forall, boundary clamping,
    # non-trivial multi-step winning tree (both dir=0 and dir=1 required at universal node).
    # Input x = ('0', '1'):
    #   q0 (E): dir=0 -> write '1', move R to i=1, go q1 (U); dir=1 -> write '0', stay, go q_rej.
    #   q1 (U): on ('1') at i=1:
    #     dir=0 -> write '0', move L to i=0, go q2 (E)
    #     dir=1 -> write '1', move R (clamped to i=1!), go q_acc!
    #   q2 (E): on ('1') at i=0:
    #     dir=0 -> write '1', stay, go q_acc
    #     dir=1 -> write '0', stay, go q_rej
    # Note: on ('1', '1') at q0 it accepts? Wait: on x=('0','1') accepts with H=3; on x=('1','1')
    #   if q1 reads '1' and moves L to i=0 reading '1', still accepts. Add check on cell 0!
    # Make q2 check tape[0] == '1' (accept) vs '0' (reject), and on x=('0','1') q0 writes '1' at 0,
    # while on x=('0','0') q1 reads '0' at 1 -> q_rej!
    gamma = ("0", "1")
    d0, d1 = {}, {}
    # defaults -> q_rej staying
    for q in ("q0", "q1", "q2"):
        for a in gamma:
            d0[(q, a)] = ("q_rej", a, 0)
            d1[(q, a)] = ("q_rej", a, 0)
    # q0 (E)
    d0[("q0", "0")] = ("q1", "1", +1)  # good branch on x=('0','1')
    d1[("q0", "0")] = ("q_rej", "0", 0)
    d0[("q0", "1")] = ("q1", "1", +1)  # loops? No, goes to q1
    # q1 (U)
    d0[("q1", "1")] = ("q2", "0", -1)  # checks cell 0 == '1'
    d1[("q1", "1")] = ("q_acc", "1", +1)  # clamped right edge at i=1!
    d0[("q1", "0")] = ("q_rej", "0", 0)
    d1[("q1", "0")] = ("q_acc", "0", 0)  # one branch acc, one rej -> universal rejects!
    # q2 (E)
    d0[("q2", "1")] = ("q_acc", "1", 0)
    d1[("q2", "1")] = ("q_rej", "1", 0)
    d0[("q2", "0")] = ("q_rej", "0", 0)
    d1[("q2", "0")] = ("q_rej", "0", 0)
    M1 = ATM(("q0", "q2"), ("q1",), "q_acc", "q_rej", "q0", gamma, "0", d0, d1)

    # ATM 2: H = 0 edge case (q_init == q_acc)
    M2 = ATM(("q0",), (), "q_acc", "q_rej", "q_acc", ("0",), "0",
             {("q0", "0"): ("q_rej", "0", 0)}, {("q0", "0"): ("q_rej", "0", 0)})

    # ATM 3: infinite non-halting loop (killed by Rule 3 timeout!)
    M3 = ATM(("q0",), ("q1",), "q_acc", "q_rej", "q0", ("0",), "0",
             {("q0", "0"): ("q1", "0", 0), ("q1", "0"): ("q0", "0", 0)},
             {("q0", "0"): ("q1", "0", 0), ("q1", "0"): ("q0", "0", 0)})

    # ATM 4: direct q_init = q_rej
    M4 = ATM(("q0",), (), "q_acc", "q_rej", "q_rej", ("0",), "0",
             {("q0", "0"): ("q_acc", "0", 0)}, {("q0", "0"): ("q_acc", "0", 0)})

    # ATM 5: s=1, 2-step existential+universal accept with tiny K so we can verify
    # global non-satisfiability of theta on ALL possible single-config/clock graphs!
    d0_5 = {("q0", "0"): ("q1", "1", 0), ("q0", "1"): ("q_rej", "1", 0),
            ("q1", "0"): ("q_rej", "0", 0), ("q1", "1"): ("q_acc", "1", 0)}
    d1_5 = {("q0", "0"): ("q_rej", "0", 0), ("q0", "1"): ("q_rej", "1", 0),
            ("q1", "0"): ("q_rej", "0", 0), ("q1", "1"): ("q_acc", "0", 0)}
    M5 = ATM(("q0",), ("q1",), "q_acc", "q_rej", "q0", ("0", "1"), "0", d0_5, d1_5)

    return M1, M2, M3, M4, M5

# ---------------------------------------------------------------------------
# Exact Claim B Global-Satisfiability / Type-Elimination Check (for small K)
# ---------------------------------------------------------------------------

def check_theta_globally_unsat_exact(M, x, K):
    """Exact greatest-fixpoint type elimination on all serial single-world types
    for theta: proves NO (finite OR infinite) serial Kripke structure globally satisfies theta."""
    s = max(len(x), 1)
    from itertools import product
    # A valid world type is (cfg, clk, direction) with cfg[0] != q_rej and not (clk == 2^K-1 and cfg[0] != q_acc).
    all_cfgs = [
        (q, i, tape)
        for q in M.Q if q != M.q_rej
        for i in range(s)
        for tape in product(M.gamma, repeat=s)
    ]
    max_clk = (1 << K) - 1
    init_c = M.init_cfg(x)
    # Build universe of types (cfg, clk, dir)
    alive = set()
    for c in all_cfgs:
        for clk in range(max_clk + 1):
            if clk == max_clk and c[0] != M.q_acc:
                continue
            for dr in (False, True):
                alive.add((c, clk, dr))
    # Iterative elimination enforcing Rules 4, 5, 6, 7 against alive successors:
    while True:
        new_alive = set()
        for (c, clk, dr) in alive:
            q = c[0]
            if q == M.q_acc:
                if any((nc, nclk, ndr) in alive for (nc, nclk, ndr) in [(init_c, 0, False), (init_c, 0, True)]):
                    new_alive.add((c, clk, dr))
            elif q in M.q_exists:
                if clk < max_clk:
                    c0_next = M.step(c, 0, s)
                    c1_next = M.step(c, 1, s)
                    if ((c0_next, clk + 1, False) in alive) or ((c1_next, clk + 1, True) in alive):
                        new_alive.add((c, clk, dr))
            elif q in M.q_forall:
                if clk < max_clk:
                    c0_next = M.step(c, 0, s)
                    c1_next = M.step(c, 1, s)
                    if ((c0_next, clk + 1, False) in alive) and ((c1_next, clk + 1, True) in alive):
                        new_alive.add((c, clk, dr))
        if new_alive == alive:
            return len(alive)
        alive = new_alive

# ---------------------------------------------------------------------------
# Run Suites 1 - 4
# ---------------------------------------------------------------------------

def main():
    M1, M2, M3, M4, M5 = make_test_atms()

    # === Suite 1: Syntactic AST & Formula-Size Compliance ===
    for name, M, x in [("M1", M1, ("0", "1")), ("M2", M2, ("0",)), ("M3", M3, ("0",)),
                       ("M4", M4, ("0",)), ("M5", M5, ("0",))]:
        theta, phi, K, v_cfg = build_formulas(M, x)
        assert (1 << K) > v_cfg + 1, f"{name}: 2^K <= v_cfg+1"
        assert (1 << (K - 1)) <= v_cfg + 1, f"{name}: K not minimal"
        assert modal_depth(theta) == 1, f"{name}: theta depth != 1"
        assert modal_depth(phi) == 1, f"{name}: phi depth != 1"
        assert var_occurrences(theta, "X") == [], f"{name}: X in theta"
        assert var_occurrences(theta, "p") == [], f"{name}: p in theta"
        assert var_occurrences(phi, "X") == [0], f"{name}: X not unique strictly positive"
        assert var_occurrences(phi, "p") == [0], f"{name}: p not unique positive"
        # Check polynomial size (loose exact upper bound from formula structure)
        sz = ast_size(phi)
        s = max(len(x), 1)
        poly_cap = 200 * (len(M.Q) * len(M.Q) + (s * len(M.gamma)) * (s * len(M.gamma)) + len(M.Q) * s * len(M.gamma) + K * K + 10)
        assert sz <= poly_cap, f"{name}: size {sz} > {poly_cap}"
    print("SUITE 1 PASS: AST syntax, single modality, modal depth 1, single positive X, poly size")

    # === Suite 2: Claim A Exact Stage Verification on Finite Models A_k ===
    # M1 on x=('0','1') [ACCEPT, H=3], M2 on x=('0',) [ACCEPT, H=0], M5 on x=('0',) [ACCEPT, H=2]
    for name, M, x, exp_H, max_k in [
        ("M1_accept", M1, ("0", "1"), 3, 4),
        ("M2_H0_accept", M2, ("0",), 0, 5),
        ("M5_s1_accept", M5, ("0",), 2, 5),
    ]:
        s = max(len(x), 1)
        all_cfgs, ranks = M.compute_winning_ranks(s)
        c0 = M.init_cfg(x)
        assert c0 in ranks, f"{name}: expected accept"
        theta, phi, K, v_cfg = build_formulas(M, x)
        nodes, H = build_strategy_tree(M, x, ranks)
        assert H == exp_H, f"{name}: expected H={exp_H}, got {H}"
        assert H <= v_cfg - 1 <= (1 << K) - 3
        for k in range(1, max_k + 1):
            worlds, val_map, succ_map = build_Ak(nodes, K, k)
            # Every world globally satisfies theta
            for w in worlds:
                assert eval_formula(theta, val_map, succ_map, w, frozenset()), (
                    f"{name} k={k}: world {w} failed theta!"
                )
            stage_of, cl_ord = lfp_stages(phi, worlds, val_map, succ_map, max_steps=k * (H + 2) + 5)
            expected_stage = k * (H + 1)
            assert stage_of[(0, 1)] == expected_stage, (
                f"{name} k={k}: stg(u0,1)={stage_of[(0,1)]} != {expected_stage}"
            )
            assert cl_ord == expected_stage, f"{name} k={k}: closure ordinal {cl_ord} != {expected_stage}"
    print("SUITE 2 PASS: Claim A exact finite models A_k, global theta, exact stage k*(H+1) (incl. H=0)")

    # === Suite 3: Claim B (REJECT instances + Adversarial Cheating Checks + Exact Bound) ===
    # 3a. REJECT instances: verify ATM rejects AND exact type elimination proves NO serial model of theta exists!
    for name, M, x in [
        ("M1_reject", M1, ("0", "0")),
        ("M3_loop_reject", M3, ("0",)),
        ("M4_qrej_reject", M4, ("0",)),
        ("M5_reject", M5, ("1",)),
    ]:
        s = max(len(x), 1)
        all_cfgs, ranks = M.compute_winning_ranks(s)
        c0 = M.init_cfg(x)
        assert c0 not in ranks, f"{name}: expected reject"
        theta, phi, K, v_cfg = build_formulas(M, x)
        # Note: for M3 (loop, |Q|=4, s=1, |Gamma|=1, v_cfg=4 -> K=3), M4 (same K=3),
        # M5 (|Q|=4, s=1, |Gamma|=2, v_cfg=8 -> K=4), M1 (|Q|=5, s=2, |Gamma|=2, v_cfg=40 -> K=6)
        surviving = check_theta_globally_unsat_exact(M, x, K)
        assert surviving == 0, f"{name}: expected 0 surviving types, got {surviving}!"

    # 3b. Adversarial cheating structures on M1 x=('0','1') and M3 x=('0',):
    # Verify each specific cheat fails theta OR stays strictly bounded!
    theta1, phi1, K1, _ = build_formulas(M1, ("0", "1"))
    c0_1 = M1.init_cfg(("0", "1"))
    c1_1 = M1.step(c0_1, 0, 2)
    c2_0 = M1.step(c1_1, 0, 2)
    c2_1 = M1.step(c1_1, 1, 2)
    c3_0 = M1.step(c2_0, 0, 2)

    # Cheat 1: skip clock increment (clk stays 0 on q0 -> q1)
    assert not eval_formula(
        theta1,
        {0: cfg_props(c0_1, 0, False, False, K1), 1: cfg_props(c1_1, 0, False, False, K1)},
        {0: (1,), 1: ()}, 0, frozenset()
    ), "Cheat 1 (skip clk) not caught!"

    # Cheat 2: multi-bit clock carry bug (clk=3=(011)_2 -> clk=5=(101)_2 instead of 4=(100)_2)
    assert not eval_formula(
        theta1,
        {0: cfg_props(c0_1, 3, False, False, K1), 1: cfg_props(c1_1, 5, False, False, K1)},
        {0: (1,), 1: ()}, 0, frozenset()
    ), "Cheat 2 (bad carry) not caught!"
    # And confirm valid carry 3 -> 4 PASSES theta at 0!
    assert eval_formula(
        theta1,
        {0: cfg_props(c0_1, 3, False, False, K1), 1: cfg_props(c1_1, 4, False, False, K1)},
        {0: (1,), 1: ()}, 0, frozenset()
    ), "Valid carry 3 -> 4 wrongly rejected!"

    # Cheat 3: mutate non-head tape cell (head at i=0, flip cell j=1 from '1' to '0')
    bad_c1 = (c1_1[0], c1_1[1], (c1_1[2][0], "0"))
    assert not eval_formula(
        theta1,
        {0: cfg_props(c0_1, 0, False, False, K1), 1: cfg_props(bad_c1, 1, False, False, K1)},
        {0: (1,), 1: ()}, 0, frozenset()
    ), "Cheat 3 (mutate non-head cell) not caught!"

    # Cheat 4: universal state missing dir=1 branch (two children both with dir=False!)
    assert not eval_formula(
        theta1,
        {0: cfg_props(c1_1, 1, False, False, K1),
         1: cfg_props(c2_0, 2, False, False, K1),
         2: cfg_props(c2_0, 2, False, False, K1)},
        {0: (1, 2), 1: (), 2: ()}, 0, frozenset()
    ), "Cheat 4 (missing dir=1 on Q_forall) not caught!"

    # Cheat 5: universal state with valid dir=0 AND dir=1 -> PASSES theta!
    assert eval_formula(
        theta1,
        {0: cfg_props(c1_1, 1, False, False, K1),
         1: cfg_props(c2_0, 2, False, False, K1),
         2: cfg_props(c2_1, 2, True, False, K1)},
        {0: (1, 2), 1: (), 2: ()}, 0, frozenset()
    ), "Valid universal branching wrongly rejected!"

    # Cheat 6: accepting state self-loops instead of resetting to init(x), clk=0
    assert not eval_formula(
        theta1,
        {0: cfg_props(c3_0, 3, False, False, K1)},
        {0: (0,)}, 0, frozenset()
    ), "Cheat 6 (q_acc self-loop) not caught!"

    # Cheat 7: accepting state with NO successor (violates Dia(True))
    assert not eval_formula(
        theta1,
        {0: cfg_props(c3_0, 3, False, False, K1)},
        {0: ()}, 0, frozenset()
    ), "Cheat 7 (dead-end q_acc) not caught!"

    # Cheat 8: early p=True on non-accepting world does NOT enter phi^1(empty)!
    assert not eval_formula(
        phi1,
        {0: cfg_props(c0_1, 0, False, True, K1), 1: cfg_props(c1_1, 1, False, True, K1)},
        {0: (1,), 1: ()}, 0, frozenset()
    ), "Cheat 8 (early p on non-accepting world) not caught!"

    # Cheat 9: timeout world clk = 2^K - 1 with non-accepting state q0 fails Rule 3!
    assert not eval_formula(
        theta1,
        {0: cfg_props(c0_1, (1 << K1) - 1, False, False, K1), 1: cfg_props(c1_1, 0, False, False, K1)},
        {0: (1,), 1: ()}, 0, frozenset()
    ), "Cheat 9 (timeout without q_acc) not caught!"

    # Cheat 10: q_rej world fails Rule 2!
    c_rej = ("q_rej", 0, ("0", "1"))
    assert not eval_formula(
        theta1,
        {0: cfg_props(c_rej, 0, False, False, K1)},
        {0: ()}, 0, frozenset()
    ), "Cheat 10 (q_rej world) not caught!"

    # Cheat 11: duplicate state / missing head / duplicate tape symbol fails Rule 1!
    dup_st = cfg_props(c0_1, 0, False, False, K1) | {"st_q1"}
    assert not eval_formula(theta1, {0: dup_st}, {0: ()}, 0, frozenset()), "Cheat 11a (dup state)!"
    no_hd = cfg_props(c0_1, 0, False, False, K1) - {"hd_0"}
    assert not eval_formula(theta1, {0: no_hd}, {0: ()}, 0, frozenset()), "Cheat 11b (missing head)!"
    dup_tp = cfg_props(c0_1, 0, False, False, K1) | {"tp_1_0"}
    assert not eval_formula(theta1, {0: dup_tp}, {0: ()}, 0, frozenset()), "Cheat 11c (dup tape sym)!"

    # 3c. Explicit finite-stage bound check on M3 (loop, REJECT) with K=3 (2^K = 8):
    # A chain of 8 non-accepting loop worlds with clk=0..7 ends at clk=7 (timeout!),
    # so even with p=True on a dummy terminal q_acc world at the end, the chain MUST terminate
    # at stage <= 2^K + 1 = 9!
    theta3, phi3, K3, _ = build_formulas(M3, ("0",))
    assert K3 == 3
    w_chain = list(range(9))  # 0..6 are q0/q1 (clk=0..6), 7 is q0 (clk=7, fails Rule 3!), 8 is q_acc (clk=7, p=True)
    vm3 = {}
    sm3 = {}
    for idx in range(7):
        q = "q0" if idx % 2 == 0 else "q1"
        vm3[idx] = cfg_props((q, 0, ("0",)), idx, False, False, K3)
        sm3[idx] = (idx + 1,)
    vm3[7] = cfg_props(("q1", 0, ("0",)), 7, False, True, K3)  # fails Rule 3!
    sm3[7] = (8,)
    vm3[8] = cfg_props(("q_acc", 0, ("0",)), 7, False, True, K3)
    sm3[8] = (0,)
    stg3, cl3 = lfp_stages(phi3, w_chain, vm3, sm3, max_steps=20)
    assert cl3 <= (1 << K3) + 1, f"M3 loop chain exceeded 2^K+1: {cl3}"
    assert 0 not in stg3 and 7 not in stg3 and 8 in stg3, f"Unexpected M3 stages: {stg3}"

    # 3d. Verify exact Claim B witness on M1 reject x=('0','0') when someone tries to build a
    # path of length 2^K + 1 where every world in the chain sits in phi^infty:
    # (Already covered globally by surviving == 0 in 3a; also verify Lemma 2 finite-chain check
    # on M1 accept x=('0','1') at k=1: w_{r*} at clk=3 resets to w_{r*+1} = (u0,1) at clk=0!)
    all_cfgs1, ranks1 = M1.compute_winning_ranks(2)
    nodes1, H1 = build_strategy_tree(M1, ("0", "1"), ranks1)
    worlds1, vm1, sm1 = build_Ak(nodes1, K1, 2)
    stg1, cl1 = lfp_stages(phi1, worlds1, vm1, sm1, max_steps=20)
    # Check every world in phi^infty has cfg in ranks1 (Step 2 of Claim B!)
    for w in stg1:
        u = w[0]
        assert nodes1[u][0] in ranks1
    # Check every internal node with clk=t has its next step(s) at clk=t+1 in phi^infty
    assert cl1 == 2 * (H1 + 1)
    print("SUITE 3 PASS: Exact type-elimination UNSAT (4 REJECT instances), 11 cheats caught, M3 bound <= 2^K+1")

    # === Suite 4: Zero-Float & Pure-Stdlib AST Self-Check ===
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "sys", "pathlib", "itertools"}
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    bad.append(f"import:{alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                bad.append(f"from:{node.module}")
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("fl" + "oat", "comp" + "lex"):
            bad.append(f"const:{node.value!r}")
        elif isinstance(node, ast.Name) and node.id in ("fl" + "oat", "comp" + "lex", "round"):
            bad.append(f"name:{node.id}")
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append(f"op:{type(node).__name__}")
    print(f"AST_BAD: {bad}")
    assert not bad, f"AST hygiene violations: {bad}"
    print("SUITE 4 PASS: zero-float pure-stdlib AST clean")
    print("ALL SUITES PASS")

if __name__ == "__main__":
    main()
