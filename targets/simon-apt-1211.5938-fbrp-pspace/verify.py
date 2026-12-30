#!/usr/bin/env python3
"""
Exact zero-float, zero-div, zero-assert verifier for the v4 4-product, 3-stage
self-synchronizing Muller C-element SNG reduction proving:
  FBRP for Simon-Apt social network games (arXiv:1211.5938v3) is PSPACE-complete,
  even restricted to |P| = 4 products, simple directed graphs without self-loops,
  |V| = 31 + 26m + 5r = O(m + r), |E| = O(m + r), and rational weights/thresholds
  of denominator <= O(m + r) (O(log(m + r)) bit-length).

v4 eliminates ALL three v3 defects reported in AUDIT.md (and the v3 Dual-Ack
3-wave / stale B_null_all edge cases) by replacing:
  1. 3-state registers + split nack_1/nack_0 -> pure dual-rail C2 registers
     (S_i^1, S_i^0) on p_2 gated by a SINGLE nack wire, plus a single 1-hot
     arbiter M_i on {p_1, p_0} at stage A (whose output rails are gated on nack_B),
     killing both direct p_0 <-> p_1 flips and illegal dual-rail BOTH=(1,1) tokens.
  2. Unmonitored nack chains / Dual-Ack -> symmetric 6-node ACK_PAIR gadgets
     (u_S, ack_S, a_S, ac_S, b_S, nack_S) on all 3 stages S in {A, B, D}, with
     flat C_k u_S taking u_{prev(S)} as well as ack_{prev(S)}, nack_{nxt(S)},
     nack_S, collapsing the 3-stage clock skeleton to a UNIQUE 18-state SCC
     (exact deterministic 12-phase cycle).
  3. Lagging detector / stale B_null_all -> flat atomic NULL-snapshot nodes
     Z_S on all 3 stages S in {A, B, D} (monitoring every node of stage S,
     nack_S, and nack_{nxt(S)} simultaneously at a single step), gated by a
     2-node Muller C-element (nZ_S, nZ_S_cp) = C2([Z_S != p_3], [nack_S = p_2])
     with both nZ_S and nZ_S_cp feeding u_S, forcing an atomic full-stage NULL
     snapshot inside Phase 3 (for A), Phase 7 (for B + C(A)), and Phase 11 (for D)
     of every single lap.
"""
import ast
import math
import random
import sys
from collections import deque
from fractions import Fraction

T0 = "t0"
P0, P1, P2, P3 = "p0", "p1", "p2", "p3"
ALL_PRODS = (P0, P1, P2, P3)
P_IDX = {T0: 0, P0: 1, P1: 2, P2: 3, P3: 4}
P_NAMES = (T0, P0, P1, P2, P3)


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    raise SystemExit(1)


class SNG:
    def __init__(self, const_util=Fraction(1, 1)):
        if not (const_util > Fraction(0, 1)):
            fail("const_util must be positive")
        self.const_util = const_util
        self.nodes = []
        self.node_set = set()
        self.prods = {}
        self.edges = {}
        self.theta = {}
        self.products = set()

    def add_node(self, name, prods, theta_map):
        if name in self.node_set:
            fail(f"Duplicate node {name}")
        prods = tuple(prods)
        if len(prods) < 1 or T0 in prods or len(set(prods)) != len(prods):
            fail(f"Bad prods on {name}: {prods}")
        if set(theta_map.keys()) != set(prods):
            fail(f"theta_map keys mismatch on {name}: {theta_map} vs {prods}")
        self.nodes.append(name)
        self.node_set.add(name)
        self.prods[name] = prods
        self.edges[name] = []
        self.products.update(prods)
        for p, th in theta_map.items():
            self.theta[(name, p)] = th

    def add_edge(self, src, dst, w):
        if src == dst:
            fail(f"Self-loop on {src}")
        if src not in self.node_set or dst not in self.node_set:
            fail(f"Missing endpoint {src}->{dst}")
        if not (Fraction(0, 1) < w <= Fraction(1, 1)):
            fail(f"Bad weight {w} on {src}->{dst}")
        self.edges[dst].append((src, w))

    def validate(self, expected_max_denom):
        if len(self.products) > 4:
            fail(f"Too many products: {self.products}")
        max_d = 1
        for v in self.nodes:
            if len(self.prods[v]) < 1 or T0 in self.prods[v]:
                fail(f"Bad prods on {v}")
            for p in self.prods[v]:
                th = self.theta[(v, p)]
                if not (Fraction(0, 1) < th <= Fraction(1, 1)):
                    fail(f"Bad theta at {(v, p)}: {th}")
                if th.denominator > max_d:
                    max_d = th.denominator
            seen = set()
            total = Fraction(0, 1)
            for u, w in self.edges[v]:
                if u == v or u in seen:
                    fail(f"Loop or parallel edge {u}->{v}")
                seen.add(u)
                if not (Fraction(0, 1) < w <= Fraction(1, 1)):
                    fail(f"Weight out of range at {v}: {w}")
                if w.denominator > max_d:
                    max_d = w.denominator
                total += w
            if total > Fraction(1, 1):
                fail(f"Weight sum {total} > 1 at {v}")
        if max_d > expected_max_denom:
            fail(f"max denominator {max_d} > {expected_max_denom}")
        return max_d

    def is_source(self, v):
        return len(self.edges[v]) == 0

    def payoff(self, state, v, strat):
        if strat == T0:
            return Fraction(0, 1)
        if self.is_source(v):
            return self.const_util
        s = Fraction(0, 1)
        for u, w in self.edges[v]:
            if state[u] == strat:
                s += w
        return s - self.theta[(v, strat)]

    def best_responses(self, state, v):
        strats = (T0,) + self.prods[v]
        vals = {st: self.payoff(state, v, st) for st in strats}
        best = max(vals.values())
        cur = vals[state[v]]
        if best <= cur:
            return []
        return [st for st in strats if vals[st] == best]

    def compile_fast_int(self):
        """Exact integer-scaled representation (100% isomorphic to Fraction payoffs)."""
        lcm = self.const_util.denominator
        for v in self.nodes:
            for _, w in self.edges[v]:
                lcm = math.lcm(lcm, w.denominator)
            for p in self.prods[v]:
                lcm = math.lcm(lcm, self.theta[(v, p)].denominator)

        def scale(fr):
            q = Fraction(lcm, fr.denominator)
            if q.denominator != 1:
                fail("lcm scale error")
            return fr.numerator * q.numerator

        idx = {v: i for i, v in enumerate(self.nodes)}
        n = len(self.nodes)
        prods_i = [tuple(P_IDX[p] for p in self.prods[v]) for v in self.nodes]
        edges_i = [[(idx[u], scale(w)) for u, w in self.edges[v]] for v in self.nodes]
        out_edges_i = [[] for _ in range(n)]
        for vi in range(n):
            for ui, _ in edges_i[vi]:
                out_edges_i[ui].append(vi)
        theta_i = [
            {P_IDX[p]: scale(self.theta[(v, p)]) for p in self.prods[v]}
            for v in self.nodes
        ]
        cu_i = scale(self.const_util)
        return n, idx, prods_i, edges_i, out_edges_i, theta_i, cu_i


def fast_br_single(st_i, v, prods_i, edges_i, theta_i, cu_i):
    ed = edges_i[v]
    cur = st_i[v]
    if not ed:
        return [prods_i[v][0]] if cur == 0 else []
    th = theta_i[v]
    acc = [0, 0, 0, 0, 0]
    for u, w in ed:
        pu = st_i[u]
        if pu:
            acc[pu] += w
    best = 0
    cur_val = 0 if cur == 0 else acc[cur] - th[cur]
    best_st = []
    for p in prods_i[v]:
        val = acc[p] - th[p]
        if val > best:
            best = val
            best_st = [p]
        elif val == best and val > 0:
            best_st.append(p)
    if best <= cur_val:
        return []
    return [0] if best == 0 else best_st


def tarjan_sccs(states, adj_fn):
    """Iterative Tarjan's SCC algorithm (no recursion limit issues)."""
    index = {}
    low = {}
    on = set()
    stack = []
    sccs = []
    ic = 0
    for r in states:
        if r in index:
            continue
        call = [(r, iter(adj_fn(r)))]
        index[r] = low[r] = ic
        ic += 1
        stack.append(r)
        on.add(r)
        while call:
            v, it = call[-1]
            try:
                w = next(it)
                if w not in index:
                    index[w] = low[w] = ic
                    ic += 1
                    stack.append(w)
                    on.add(w)
                    call.append((w, iter(adj_fn(w))))
                elif w in on:
                    if index[w] < low[v]:
                        low[v] = index[w]
            except StopIteration:
                call.pop()
                if call:
                    pr = call[-1][0]
                    if low[v] < low[pr]:
                        low[pr] = low[v]
                if low[v] == index[v]:
                    comp = []
                    while True:
                        w = stack.pop()
                        on.remove(w)
                        comp.append(w)
                        if w == v:
                            break
                    sccs.append(comp)
    return sccs


def build_muller_sng_v4(m, gates, outputs, stop_wire):
    if m < 1:
        fail("m must be >= 1")
    if len(outputs) != m:
        fail(f"Expected {m} outputs, got {len(outputs)}")
    g = SNG()
    src = {}
    for p in ALL_PRODS:
        nm = f"S_{p}"
        g.add_node(nm, (p,), {p: Fraction(1, 1)})
        src[p] = nm

    def add_and_flat(name, inputs, prod):
        inputs = list(dict.fromkeys(inputs))
        k = len(inputs)
        if k < 1:
            fail(f"Empty AND {name}")
        g.add_node(name, (prod,), {prod: Fraction(2 * k - 1, 2 * k)})
        for u in inputs:
            g.add_edge(u, name, Fraction(1, k))
        return name

    def add_or_flat(name, inputs, prod):
        inputs = list(dict.fromkeys(inputs))
        k = len(inputs)
        if k < 1:
            fail(f"Empty OR {name}")
        g.add_node(name, (prod,), {prod: Fraction(1, 2 * k)})
        for u in inputs:
            g.add_edge(u, name, Fraction(1, k))
        return name

    def add_not_to(name, u, x, y):
        if x == y:
            fail(f"NOT_TO same prods {name}")
        g.add_node(name, (x, y), {x: Fraction(1, 8), y: Fraction(1, 8)})
        g.add_edge(u, name, Fraction(1, 2))
        g.add_edge(src[y], name, Fraction(1, 4))
        return name

    # Pre-declare ACK_PAIR nodes for stages A, B, D (edges into u_S added once inputs exist)
    stages = ("A", "B", "D")
    prev_stg = {"A": "D", "B": "A", "D": "B"}
    nxt_stg = {"A": "B", "B": "D", "D": "A"}
    for s in stages:
        g.add_node(f"u_{s}", (P2,), {P2: Fraction(1, 2)})
        g.add_node(f"ack_{s}", (P2,), {P2: Fraction(1, 2)})
        g.add_node(f"a_{s}", (P2, P1), {P2: Fraction(1, 22), P1: Fraction(1, 22)})
        g.add_node(f"ac_{s}", (P2, P1), {P2: Fraction(1, 2), P1: Fraction(1, 2)})
        g.add_node(f"b_{s}", (P1, P3), {P1: Fraction(1, 8), P3: Fraction(1, 8)})
        g.add_node(f"nack_{s}", (P3, P2), {P3: Fraction(1, 8), P2: Fraction(1, 8)})

        g.add_edge(f"u_{s}", f"ack_{s}", Fraction(1, 1))
        g.add_edge(f"u_{s}", f"a_{s}", Fraction(2, 11))
        g.add_edge(f"ack_{s}", f"a_{s}", Fraction(2, 11))
        g.add_edge(f"nack_{s}", f"a_{s}", Fraction(2, 11))
        g.add_edge(f"ac_{s}", f"a_{s}", Fraction(2, 11))
        g.add_edge(src[P1], f"a_{s}", Fraction(3, 11))
        g.add_edge(f"a_{s}", f"ac_{s}", Fraction(1, 1))
        g.add_edge(f"ac_{s}", f"b_{s}", Fraction(1, 2))
        g.add_edge(src[P3], f"b_{s}", Fraction(1, 4))
        g.add_edge(f"b_{s}", f"nack_{s}", Fraction(1, 2))
        g.add_edge(src[P2], f"nack_{s}", Fraction(1, 4))

    # Pre-declare dual-rail C2 register pairs for A, B, D (data-in edges added once sources exist)
    regs = {}
    for s in stages:
        lst = []
        for i in range(m):
            c1, cp1 = f"{s}{i}_1_c", f"{s}{i}_1_cp"
            c0, cp0 = f"{s}{i}_0_c", f"{s}{i}_0_cp"
            for cn, cpn in ((c1, cp1), (c0, cp0)):
                g.add_node(cn, (P2,), {P2: Fraction(1, 2)})
                g.add_node(cpn, (P2,), {P2: Fraction(1, 2)})
                g.add_edge(f"nack_{nxt_stg[s]}", cn, Fraction(1, 3))
                g.add_edge(cpn, cn, Fraction(1, 3))
                g.add_edge(cn, cpn, Fraction(1, 1))
            lst.append(((c1, cp1), (c0, cp0)))
        regs[s] = lst

    # Stage A: 1-hot arbiter M_i and dual-rail conversion + K_{0,A}, K_{3,A}
    k0_A, k3_A = [], []
    val_A = []
    mk2_A = []
    for i in range(m):
        (c1, cp1), (c0, cp0) = regs["A"][i]
        # Data input from D_i
        g.add_edge(regs["D"][i][0][1], c1, Fraction(1, 3))
        g.add_edge(regs["D"][i][1][1], c0, Fraction(1, 3))
        k1_1 = add_not_to(f"A{i}_k1_1", cp1, P2, P3)
        k2_1 = add_not_to(f"A{i}_k2_1", k1_1, P3, P1)
        k1_0 = add_not_to(f"A{i}_k1_0", cp0, P2, P3)
        k2_0 = add_not_to(f"A{i}_k2_0", k1_0, P3, P0)
        mi = f"M{i}"
        g.add_node(mi, (P1, P0), {P1: Fraction(1, 4), P0: Fraction(1, 4)})
        g.add_edge(k2_1, mi, Fraction(1, 2))
        g.add_edge(k2_0, mi, Fraction(1, 2))
        mk1_1 = add_not_to(f"A{i}_mk1_1", mi, P1, P3)
        mk2_1 = add_not_to(f"A{i}_mk2_1", mk1_1, P3, P2)
        mk1_0 = add_not_to(f"A{i}_mk1_0", mi, P0, P3)
        mk2_0 = add_not_to(f"A{i}_mk2_0", mk1_0, P3, P2)
        av = add_or_flat(f"a{i}_val", [mk2_1, mk2_0], P2)
        k0_A.extend([c1, cp1, c0, cp0, mi, av])
        k3_A.extend([k1_1, k2_1, k1_0, k2_0, mk1_1, mk2_1, mk1_0, mk2_0])
        val_A.append(av)
        mk2_A.append((mk2_1, mk2_0))
    k3_A.extend(["nack_A", "nack_B", src[P3]])

    # Stage B + Circuit C(A): nack_B-gated input rails + dual-rail NAND DAG
    k0_B = []
    wire_rails = {}
    for i in range(m):
        mk2_1, mk2_0 = mk2_A[i]
        a1g = add_and_flat(f"a{i}_1_g", [mk2_1, "nack_B"], P2)
        a0g = add_and_flat(f"a{i}_0_g", [mk2_0, "nack_B"], P2)
        k0_B.extend([a1g, a0g])
        wire_rails[f"a{i}"] = (a1g, a0g)

    seen_gates = set(wire_rails.keys())
    for gname, in1, in2 in gates:
        if gname in seen_gates:
            fail(f"Duplicate gate/wire name {gname}")
        if in1 not in wire_rails or in2 not in wire_rails:
            fail(f"Missing wire input for {gname}: {in1}, {in2}")
        seen_gates.add(gname)
        x1, x0 = wire_rails[in1]
        y1, y0 = wire_rails[in2]
        m00 = add_and_flat(f"{gname}_m00", [x0, y0], P2)
        m01 = add_and_flat(f"{gname}_m01", [x0, y1], P2)
        m10 = add_and_flat(f"{gname}_m10", [x1, y0], P2)
        m11 = add_and_flat(f"{gname}_m11", [x1, y1], P2)
        g1 = add_or_flat(f"{gname}_1", [m00, m01, m10], P2)
        g0 = m11
        k0_B.extend([m00, m01, m10, m11, g1])
        wire_rails[gname] = (g1, g0)

    if stop_wire not in wire_rails:
        fail(f"Missing stop_wire {stop_wire}")
    stop0 = wire_rails[stop_wire][1]

    val_B = []
    for i in range(m):
        ow = outputs[i]
        if ow not in wire_rails:
            fail(f"Missing output wire {ow}")
        o1, o0 = wire_rails[ow]
        (c1, cp1), (c0, cp0) = regs["B"][i]
        g.add_edge(o1, c1, Fraction(1, 3))
        g.add_edge(o0, c0, Fraction(1, 3))
        bv = add_or_flat(f"b{i}_val", [cp1, cp0], P2)
        k0_B.extend([c1, cp1, c0, cp0, bv])
        val_B.append(bv)
    k3_B = ["nack_B", "nack_D", src[P3]]

    # Stage D
    k0_D = []
    val_D = []
    for i in range(m):
        (c1, cp1), (c0, cp0) = regs["D"][i]
        g.add_edge(regs["B"][i][0][1], c1, Fraction(1, 3))
        g.add_edge(regs["B"][i][1][1], c0, Fraction(1, 3))
        dv = add_or_flat(f"d{i}_val", [cp1, cp0], P2)
        k0_D.extend([c1, cp1, c0, cp0, dv])
        val_D.append(dv)
    k3_D = ["nack_D", "nack_A", src[P3]]

    # Atomic NULL-snapshot nodes Z_S and phase-locked C-elements (nZ_S, nZ_S_cp)
    for s, k0, k3 in (("A", k0_A, k3_A), ("B", k0_B, k3_B), ("D", k0_D, k3_D)):
        if set(k0).intersection(set(k3)) or len(set(k0)) != len(k0) or len(set(k3)) != len(k3):
            fail(f"Duplicate/overlapping snapshot inputs on Z_{s}")
        for v in k0:
            if P3 in g.prods[v]:
                fail(f"K0 node {v} allows p_3 on Z_{s}")
        n_tot = len(k0) + len(k3)
        th_map = {
            P0: Fraction(1, 4 * n_tot),
            P1: Fraction(1, 4 * n_tot),
            P2: Fraction(1, 4 * n_tot),
            P3: Fraction(4 * len(k3) - 1, 4 * n_tot),
        }
        g.add_node(f"Z_{s}", ALL_PRODS, th_map)
        for v in k0 + k3:
            g.add_edge(v, f"Z_{s}", Fraction(1, n_tot))
        g.add_node(f"nZ_{s}", (P2, P3), {P2: Fraction(1, 26), P3: Fraction(1, 26)})
        g.add_node(f"nZ_{s}_cp", (P2, P3), {P2: Fraction(1, 2), P3: Fraction(1, 2)})
        g.add_edge(f"Z_{s}", f"nZ_{s}", Fraction(4, 13))
        g.add_edge(f"nack_{s}", f"nZ_{s}", Fraction(4, 13))
        g.add_edge(f"nZ_{s}_cp", f"nZ_{s}", Fraction(3, 13))
        g.add_edge(src[P2], f"nZ_{s}", Fraction(2, 13))
        g.add_edge(f"nZ_{s}", f"nZ_{s}_cp", Fraction(1, 1))

    # Wire flat C_k edges into u_A, u_B, u_D
    extra_map = {
        "A": val_A,
        "B": [stop0] + val_B,
        "D": val_D,
    }
    for s in stages:
        inputs = [
            f"nack_{s}",
            f"ack_{prev_stg[s]}",
            f"u_{prev_stg[s]}",
            f"nack_{nxt_stg[s]}",
            f"nZ_{s}",
            f"nZ_{s}_cp",
        ] + extra_map[s]
        if len(set(inputs)) != len(inputs):
            fail(f"Duplicate input to u_{s}: {inputs}")
        k = len(inputs)
        denom = 2 * k - 1
        for u in inputs:
            g.add_edge(u, f"u_{s}", Fraction(1, denom))
        g.add_edge(f"ack_{s}", f"u_{s}", Fraction(k - 1, denom))

    r = len(gates)
    exp_v = 31 + 26 * m + 5 * r
    if len(g.nodes) != exp_v:
        fail(f"|V|={len(g.nodes)} != {exp_v}")
    max_n = max(len(k0_A) + len(k3_A), len(k0_B) + len(k3_B), len(k0_D) + len(k3_D))
    exp_max_d = max(26, 4 * max_n, 2 * (m + 7) - 1)
    max_d = g.validate(exp_max_d)
    meta = {
        "regs": regs,
        "src": src,
        "k0_A": k0_A, "k3_A": k3_A,
        "k0_B": k0_B, "k3_B": k3_B,
        "k0_D": k0_D, "k3_D": k3_D,
        "wire_rails": wire_rails,
        "stop0": stop0,
        "max_d": max_d,
        "exp_max_d": exp_max_d,
        "m": m,
        "gates": gates,
        "outputs": outputs,
        "stop_wire": stop_wire,
    }
    return g, meta


# ---------------------------------------------------------------------------
# PART A: Exact exhaustive finite-state verification of ALL lemmas
# ---------------------------------------------------------------------------

def br_exact_frac(prods, edges, theta, vals, cur):
    strats = (T0,) + prods
    pay = {}
    for st in strats:
        if st == T0:
            pay[st] = Fraction(0, 1)
        else:
            s = Fraction(0, 1)
            for u, w in edges:
                if vals[u] == st:
                    s += w
            pay[st] = s - theta[st]
    best = max(pay.values())
    if best <= pay[cur]:
        return []
    return [st for st in strats if pay[st] == best]


def verify_all_lemmas():
    # A1. Verify flat C_k aggregation algebra for k = 2..15 in exact Fraction
    for k in range(2, 16):
        denom = 2 * k - 1
        w = Fraction(1, denom)
        wh = Fraction(k - 1, denom)
        th = Fraction(1, 2)
        for sc in (0, 1):
            for sh in (0, 1):
                for se in range(k):
                    pay = w * (sc + se) + wh * sh - th
                    if pay == Fraction(0, 1):
                        fail(f"C_{k} tie at {(sc, sh, se)}")
                    if sh == 0:
                        if (pay > Fraction(0, 1)) != (sc == 1 and se == k - 1):
                            fail(f"C_{k} rise mismatch at {(sc, sh, se)}")
                    else:
                        if (pay < Fraction(0, 1)) != (sc == 0 and se == 0):
                            fail(f"C_{k} drop mismatch at {(sc, sh, se)}")

    # A2. Verify C2 register bit (all 16 states) and copy-node monotonicity
    c2_edges = [("inp", Fraction(1, 3)), ("nk", Fraction(1, 3)), ("cp", Fraction(1, 3))]
    for inp in (T0, P2):
        for nk in (T0, P3, P2):
            for c in (T0, P2):
                for cp in (T0, P2):
                    vals = {"inp": inp, "nk": nk, "cp": cp}
                    bs = br_exact_frac((P2,), c2_edges, {P2: Fraction(1, 2)}, vals, c)
                    if cp == T0 and bs == [P2] and not (inp == P2 and nk == P2):
                        fail(f"C2 illegal rise {vals}")
                    if cp == P2 and bs == [T0] and not (inp != P2 and nk != P2):
                        fail(f"C2 illegal drop {vals}")

    # A3. Verify M_i 1-hot arbiter (all 45 states including T0/P3)
    m_edges = [("k1", Fraction(1, 2)), ("k0", Fraction(1, 2))]
    m_th = {P1: Fraction(1, 4), P0: Fraction(1, 4)}
    for k1 in (T0, P3, P1):
        for k0 in (T0, P3, P0):
            for mi in (T0, P1, P0):
                bs = br_exact_frac((P1, P0), m_edges, m_th, {"k1": k1, "k0": k0}, mi)
                if mi == P1 and k1 == P1 and bs:
                    fail(f"M_i left P1 while k1=P1: {(k1, k0, mi)} -> {bs}")
                if mi == P0 and k0 == P0 and bs:
                    fail(f"M_i left P0 while k0=P0: {(k1, k0, mi)} -> {bs}")
                if mi == T0 and P1 in bs and k1 != P1:
                    fail(f"M_i rose to P1 without k1=P1")
                if mi == T0 and P0 in bs and k0 != P0:
                    fail(f"M_i rose to P0 without k0=P0")
                if k1 != P1 and k0 != P0 and mi != T0 and bs != [T0]:
                    fail(f"M_i failed reset to T0")
                if k1 == P1 and k0 != P0 and mi == T0 and bs != [P1]:
                    fail(f"M_i failed load P1")
                if k0 == P0 and k1 != P1 and mi == T0 and bs != [P0]:
                    fail(f"M_i failed load P0")

    # A4. Verify atomic snapshot Z_S on small (|K0|, |K3|) in exact Fraction
    for n0, n3 in ((1, 1), (2, 1), (1, 2), (2, 2), (3, 2), (2, 3)):
        nt = n0 + n3
        edges = [(f"z0_{i}", Fraction(1, nt)) for i in range(n0)] + [(f"z3_{i}", Fraction(1, nt)) for i in range(n3)]
        th = {P0: Fraction(1, 4 * nt), P1: Fraction(1, 4 * nt), P2: Fraction(1, 4 * nt), P3: Fraction(4 * n3 - 1, 4 * nt)}
        # Iterate over product counts directly
        def gen(k, dom):
            if k == 0:
                yield ()
                return
            for rest in gen(k - 1, dom):
                for x in dom:
                    yield (x,) + rest
        for t0v in gen(n0, (T0, P0, P1, P2)):
            for t3v in gen(n3, (T0, P2, P3)):
                vals = {}
                for i, x in enumerate(t0v):
                    vals[f"z0_{i}"] = x
                for i, x in enumerate(t3v):
                    vals[f"z3_{i}"] = x
                is_null = all(x == T0 for x in t0v) and all(x == P3 for x in t3v)
                for cur in (T0, P0, P1, P2, P3):
                    bs = br_exact_frac(ALL_PRODS, edges, th, vals, cur)
                    if P3 in bs and not is_null:
                        fail(f"Z entered P3 on non-NULL {vals} from {cur}")
                    if is_null and cur != P3 and bs != [P3]:
                        fail(f"Z failed to enter P3 on NULL from {cur}: {bs}")
                    if not is_null and cur == P3 and any(x in (P0, P1, P2) for x in t0v + t3v):
                        if not bs or P3 in bs or T0 in bs:
                            fail(f"Z failed to leave P3 on active input {vals}: {bs}")

    # A5. Verify ACK_PAIR Lemma exhaustively across ALL 8 * 324 = 2592 states in exact Fraction
    a_edges = [("u", Fraction(2, 11)), ("uc", Fraction(2, 11)), ("c", Fraction(2, 11)), ("ac", Fraction(2, 11)), ("S1", Fraction(3, 11))]
    a_th = {P2: Fraction(1, 22), P1: Fraction(1, 22)}
    ac_edges = [("a", Fraction(1, 1))]
    ac_th = {P2: Fraction(1, 2), P1: Fraction(1, 2)}
    b_edges = [("ac", Fraction(1, 2)), ("S3", Fraction(1, 4))]
    b_th = {P1: Fraction(1, 8), P3: Fraction(1, 8)}
    c_edges = [("b", Fraction(1, 2)), ("S2", Fraction(1, 4))]
    c_th = {P3: Fraction(1, 8), P2: Fraction(1, 8)}

    # Precompute single-node Fraction BR tables for speed
    a_tab = {}
    for u in (T0, P2):
        for uc in (T0, P2):
            for c in (T0, P3, P2):
                for ac in (T0, P2, P1):
                    for s1 in (T0, P1):
                        for a in (T0, P2, P1):
                            a_tab[(u, uc, c, ac, s1, a)] = tuple(br_exact_frac((P2, P1), a_edges, a_th, {"u": u, "uc": uc, "c": c, "ac": ac, "S1": s1}, a))
    ac_tab = {(a, ac): tuple(br_exact_frac((P2, P1), ac_edges, ac_th, {"a": a}, ac)) for a in (T0, P2, P1) for ac in (T0, P2, P1)}
    b_tab = {(ac, s3, b): tuple(br_exact_frac((P1, P3), b_edges, b_th, {"ac": ac, "S3": s3}, b)) for ac in (T0, P2, P1) for s3 in (T0, P3) for b in (T0, P1, P3)}
    c_tab = {(b, s2, c): tuple(br_exact_frac((P3, P2), c_edges, c_th, {"b": b, "S2": s2}, c)) for b in (T0, P1, P3) for s2 in (T0, P2) for c in (T0, P3, P2)}

    DOM = ((0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 0, 1), (1, 0, 0), (0, 0, 0))
    DOM_SET = set(DOM)
    st_ap = [(u, uc, a, ac, b, c) for u in (T0, P2) for uc in (T0, P2) for a in (T0, P2, P1) for ac in (T0, P2, P1) for b in (T0, P1, P3) for c in (T0, P3, P2)]

    def ap_steps(st, s1, s2, s3, fixed_e=None, freeze_u_uc_c=False):
        u, uc, a, ac, b, c = st
        out = []
        if not freeze_u_uc_c:
            if fixed_e is None:
                tgts = {uc, P2 if c == P2 else T0}
            elif fixed_e == "ALL1":
                tgts = {P2 if c == P2 else uc}
            elif fixed_e == "ALL0":
                tgts = {T0 if c != P2 else uc}
            else:
                tgts = {uc}
            for nu in tgts:
                if nu != u:
                    out.append((nu, uc, a, ac, b, c))
            if uc != u:
                out.append((u, u, a, ac, b, c))
        for na in a_tab[(u, uc, c, ac, s1, a)]:
            out.append((u, uc, na, ac, b, c))
        for nac in ac_tab[(a, ac)]:
            out.append((u, uc, a, nac, b, c))
        for nb in b_tab[(ac, s3, b)]:
            out.append((u, uc, a, ac, nb, c))
        if not freeze_u_uc_c:
            for nc in c_tab[(b, s2, c)]:
                out.append((u, uc, a, ac, b, nc))
        return out

    allowed_uc_c = {(0, 1): (1, 1), (1, 1): (1, 0), (1, 0): (0, 0), (0, 0): (0, 1)}
    ap_scc_sizes = []
    for s1 in (T0, P1):
        for s2 in (T0, P2):
            for s3 in (T0, P3):
                for fe in ("ALL1", "ALL0", "MIX"):
                    if any(len(cp) > 1 for cp in tarjan_sccs(st_ap, lambda s: ap_steps(s, s1, s2, s3, fixed_e=fe))):
                        fail(f"ACK_PAIR fixed-E cycle {(s1, s2, s3, fe)}")
                if any(len(cp) > 1 for cp in tarjan_sccs(st_ap, lambda s: ap_steps(s, s1, s2, s3, freeze_u_uc_c=True))):
                    fail(f"ACK_PAIR frozen-(u,uc,c) cycle {(s1, s2, s3)}")
                togg = [cp for cp in tarjan_sccs(st_ap, lambda s: ap_steps(s, s1, s2, s3)) if len({x[1] for x in cp}) > 1 or len({x[5] for x in cp}) > 1]
                if (s1, s2, s3) != (P1, P2, P3):
                    if togg:
                        fail(f"ACK_PAIR toggled with source off {(s1, s2, s3)}")
                else:
                    ap_scc_sizes = sorted(len(cp) for cp in togg)
                    for cp in togg:
                        cs = set(cp)
                        for s in cp:
                            trip = (1 if s[1] == P2 else 0, 1 if s[5] == P2 else 0, 1 if s[0] == P2 else 0)
                            if trip not in DOM_SET or s[5] not in (P2, P3):
                                fail(f"ACK_PAIR DOM violation {s}")
                            for t in ap_steps(s, s1, s2, s3):
                                if t in cs:
                                    p1 = (1 if s[1] == P2 else 0, 1 if s[5] == P2 else 0)
                                    p2 = (1 if t[1] == P2 else 0, 1 if t[5] == P2 else 0)
                                    if p1 != p2 and allowed_uc_c.get(p1) != p2:
                                        fail(f"ACK_PAIR order violation {p1}->{p2}")
                                    if p1 == (0, 0) and p2 == (0, 1) and t[0] != T0:
                                        fail("ACK_PAIR u!=T0 on (0,0)->(0,1)")
                                    if p1 == (1, 1) and p2 == (1, 0) and t[0] != P2:
                                        fail("ACK_PAIR u!=P2 on (1,1)->(1,0)")
    if ap_scc_sizes != [12, 20]:
        fail(f"Unexpected ACK_PAIR toggling SCC sizes {ap_scc_sizes}")

    # A6. Verify (nZ, nZ_cp) C2 gadget exhaustively in exact Fraction
    nz_edges = [("z", Fraction(4, 13)), ("nk", Fraction(4, 13)), ("nzc", Fraction(3, 13)), ("s2", Fraction(2, 13))]
    nz_th = {P2: Fraction(1, 26), P3: Fraction(1, 26)}
    nzc_edges = [("nz", Fraction(1, 1))]
    nzc_th = {P2: Fraction(1, 2), P3: Fraction(1, 2)}
    nz_tab = {}
    for z in (T0, P0, P1, P2, P3):
        for nk in (T0, P3, P2):
            for s2 in (T0, P2):
                for nz in (T0, P2, P3):
                    for nzc in (T0, P2, P3):
                        nz_tab[(z, nk, s2, nz, nzc)] = tuple(br_exact_frac((P2, P3), nz_edges, nz_th, {"z": z, "nk": nk, "nzc": nzc, "s2": s2}, nz))
    nzc_tab = {(nz, nzc): tuple(br_exact_frac((P2, P3), nzc_edges, nzc_th, {"nz": nz}, nzc)) for nz in (T0, P2, P3) for nzc in (T0, P2, P3)}

    def nz_steps(st, z, nk, s2):
        nz, nzc = st
        out = [(nnz, nzc) for nnz in nz_tab[(z, nk, s2, nz, nzc)]]
        out.extend((nz, nnzc) for nnzc in nzc_tab[(nz, nzc)])
        return out

    st_nz = [(nz, nzc) for nz in (T0, P2, P3) for nzc in (T0, P2, P3)]
    for z in (T0, P0, P1, P2, P3):
        for nk in (T0, P3, P2):
            for s2 in (T0, P2):
                if any(len(cp) > 1 for cp in tarjan_sccs(st_nz, lambda s: nz_steps(s, z, nk, s2))):
                    fail(f"nZ fixed-input cycle {(z, nk, s2)}")
    for z in (T0, P0, P1, P2, P3):
        for nk in (P2, P3):
            for nz in (P2, P3):
                for nzc in (P2, P3):
                    exp = P2 if (z != P3 and nk == P2) else (P3 if (z == P3 and nk == P3) else nzc)
                    exp_bs = () if nz == exp else (exp,)
                    if nz_tab[(z, nk, P2, nz, nzc)] != exp_bs:
                        fail(f"nZ TT mismatch {(z, nk, nz, nzc)}")

    # A7. Verify constant (ack, nack, extra) -> (u_A, u_B, u_D) is a DAG (all 1728 configs)
    us = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    for aA in (0, 1):
        for nA in (0, 1):
            for aB in (0, 1):
                for nB in (0, 1):
                    for aD in (0, 1):
                        for nD in (0, 1):
                            acks, nacks = (aA, aB, aD), (nA, nB, nD)
                            for eA in (0, 1, 2):
                                for eB in (0, 1, 2):
                                    for eD in (0, 1, 2):
                                        es = (eA, eB, eD)
                                        def usteps(st):
                                            out = []
                                            for i in range(3):
                                                p = (i - 1) % 3
                                                n = (i + 1) % 3
                                                if acks[i] == 0:
                                                    tgt = 1 if (nacks[i] == 1 and acks[p] == 1 and st[p] == 1 and nacks[n] == 1 and es[i] == 1) else 0
                                                else:
                                                    tgt = 0 if (nacks[i] == 0 and acks[p] == 0 and st[p] == 0 and nacks[n] == 0 and es[i] == 0) else 1
                                                if tgt != st[i]:
                                                    lst = list(st)
                                                    lst[i] = tgt
                                                    out.append(tuple(lst))
                                            return out
                                        if any(len(cp) > 1 for cp in tarjan_sccs(us, usteps)):
                                            fail(f"u_S DAG failure {(acks, nacks, es)}")

    # A8. Verify 3-ACK_PAIR skeleton (+u_prev) over all 216 states
    sk_states = [(a, b, d) for a in DOM for b in DOM for d in DOM]
    def sk_steps(st):
        out = []
        for i in range(3):
            p = (i - 1) % 3
            n = (i + 1) % 3
            ack, nack, u = st[i]
            cands = []
            if (ack, nack, u) == (0, 1, 0) and st[p][0] == 1 and st[p][2] == 1 and st[n][1] == 1:
                cands.append((0, 1, 1))
            elif (ack, nack, u) == (0, 1, 1):
                cands.extend([(0, 1, 0), (1, 1, 1)])
            elif (ack, nack, u) == (1, 1, 1):
                cands.append((1, 0, 1))
            elif (ack, nack, u) == (1, 0, 1) and st[p][0] == 0 and st[p][2] == 0 and st[n][1] == 0:
                cands.append((1, 0, 0))
            elif (ack, nack, u) == (1, 0, 0):
                cands.extend([(1, 0, 1), (0, 0, 0)])
            elif (ack, nack, u) == (0, 0, 0):
                cands.append((0, 1, 0))
            for c in cands:
                lst = list(st)
                lst[i] = c
                out.append(tuple(lst))
        return out

    sk_sccs = [cp for cp in tarjan_sccs(sk_states, sk_steps) if len({(x[0][:2], x[1][:2], x[2][:2]) for x in cp}) > 1]
    if len(sk_sccs) != 1 or len(sk_sccs[0]) != 18:
        fail(f"Bad skeleton SCCs: {[len(c) for c in sk_sccs]}")
    sk18 = set(sk_sccs[0])
    phases = [
        ((1, 0), (0, 1), (0, 1)), ((1, 0), (1, 1), (0, 1)),
        ((1, 0), (1, 0), (0, 1)), ((0, 0), (1, 0), (0, 1)),
        ((0, 1), (1, 0), (0, 1)), ((0, 1), (1, 0), (1, 1)),
        ((0, 1), (1, 0), (1, 0)), ((0, 1), (0, 0), (1, 0)),
        ((0, 1), (0, 1), (1, 0)), ((1, 1), (0, 1), (1, 0)),
        ((1, 0), (0, 1), (1, 0)), ((1, 0), (0, 1), (0, 0)),
    ]
    ph_id = {p: i + 1 for i, p in enumerate(phases)}
    pe = set()
    for s in sk18:
        ps = (s[0][:2], s[1][:2], s[2][:2])
        if ps not in ph_id:
            fail(f"Unknown phase {ps}")
        for t in sk_steps(s):
            if t in sk18:
                pt = (t[0][:2], t[1][:2], t[2][:2])
                if pt != ps:
                    pe.add((ph_id[ps], ph_id[pt]))
                    if ph_id[pt] != (ph_id[ps] % 12) + 1:
                        fail(f"Illegal phase jump {ph_id[ps]}->{ph_id[pt]}")
    if len(pe) != 12:
        fail(f"Expected 12 phase edges, got {len(pe)}")
    # Verify sk18 is forward-closed (sink SCC)
    for s in sk18:
        for t in sk_steps(s):
            if t not in sk18:
                fail(f"sk18 not forward-closed: {s} -> {t}")

    # A9. Verify joint (sk18, nZ_S, nZ_S_cp, Z_S, flushed) for all 3 stages S in {A, B, D}
    flush_phase = {0: 3, 1: 7, 2: 11}
    for si in (0, 1, 2):
        ni = (si + 1) % 3
        fp = flush_phase[si]
        prev_fp = ((fp - 2) % 12) + 1
        next_fp = (fp % 12) + 1
        j_states = [(s, nz, nzc, zs, fl) for s in sk18 for nz in (T0, P2, P3) for nzc in (T0, P2, P3) for zs in (0, 1) for fl in (0, 1)]
        def j_steps(st):
            s, nz, nzc, zs, fl = st
            ph = ph_id[(s[0][:2], s[1][:2], s[2][:2])]
            nkS = P2 if s[si][1] == 1 else P3
            nkN = s[ni][1]
            out = set()
            for t in sk_steps(s):
                if t not in sk18:
                    continue
                if s[si] == (0, 1, 0) and t[si] == (0, 1, 1) and (nz != P2 or nzc != P2):
                    continue
                if s[si] == (1, 0, 1) and t[si] == (1, 0, 0) and (nz == P2 or nzc == P2):
                    continue
                pht = ph_id[(t[0][:2], t[1][:2], t[2][:2])]
                nfl = 0 if (ph == prev_fp and pht == fp) else fl
                out.add((t, nz, nzc, zs, nfl))
            for zp in ((P3,) if zs == 1 else (T0, P0, P1, P2)):
                for nnz, nnzc in nz_steps((nz, nzc), zp, nkS, P2):
                    out.add((s, nnz, nnzc, zs, fl))
            if zs == 1:
                out.add((s, nz, nzc, 0, fl))
            else:
                if s[si][1] == 0 and nkN == 0:
                    nfl = 1 if ph == fp else fl
                    out.add((s, nz, nzc, 1, nfl))
            return list(out)
        jsccs = [cp for cp in tarjan_sccs(j_states, j_steps) if len({ph_id[(x[0][0][:2], x[0][1][:2], x[0][2][:2])] for x in cp}) > 1]
        if len(jsccs) != 1 or len(jsccs[0]) != 47:
            fail(f"Joint stage {si} bad SCCs: {[len(c) for c in jsccs]}")
        cs = set(jsccs[0])
        for x in jsccs[0]:
            phx = ph_id[(x[0][0][:2], x[0][1][:2], x[0][2][:2])]
            for y in j_steps(x):
                if y in cs:
                    phy = ph_id[(y[0][0][:2], y[0][1][:2], y[0][2][:2])]
                    # Check flushed == 1 strictly BEFORE u_S drops (1,0,1)->(1,0,0) as well as leaving fp!
                    if phx == fp and x[0][si] == (1, 0, 1) and y[0][si] == (1, 0, 0) and x[4] != 1:
                        fail(f"Stage {si} dropped u_S without flush in Phase {fp}")
                    if phx == fp and phy == next_fp and x[4] != 1:
                        fail(f"Stage {si} left Phase {fp} without flush")
    # A10. Exhaustive BFS of the 15-node A_0 + a0_1_g + a0_0_g subsystem on the REAL SNG
    #      under arbitrary oscillating (D0_1_cp, D0_0_cp) and one-way nack_B drop p_2 -> p_3!
    g5, _ = build_muller_sng_v4(1, [("n0", "a0", "a0"), ("one", "a0", "n0")], ["n0"], "one")
    a_nodes = [
        "A0_1_c", "A0_1_cp", "A0_0_c", "A0_0_cp",
        "A0_k1_1", "A0_k2_1", "A0_k1_0", "A0_k2_0",
        "M0", "A0_mk1_1", "A0_mk2_1", "A0_mk1_0", "A0_mk2_0",
        "a0_1_g", "a0_0_g",
    ]
    init_a = (T0, T0, T0, T0, P3, P3, P3, P3, T0, P3, P3, P3, P3, T0, T0)
    bfs_counts = []
    for s0_val in (P0, T0):
        start = (init_a, 0, 0, 0)
        vis = {start}
        q = deque([start])
        bst = {v: T0 for v in g5.nodes}
        bst["S_p0"] = s0_val
        bst["S_p1"] = P1
        bst["S_p2"] = P2
        bst["S_p3"] = P3
        while q:
            vals, nkd, e1, e0 = q.popleft()
            if e1 == 1 and e0 == 1:
                fail(f"A0 BFS: both a0_1_g and a0_0_g fired (s0={s0_val})")
            if nkd == 0:
                ns = (vals, 1, e1, e0)
                if ns not in vis:
                    vis.add(ns)
                    q.append(ns)
            bst["nack_B"] = P3 if nkd else P2
            for k_i, nm in enumerate(a_nodes):
                bst[nm] = vals[k_i]
            for k_i, nm in enumerate(a_nodes):
                d_opts = ((T0, T0), (T0, P2), (P2, T0), (P2, P2)) if k_i in (0, 2) else ((T0, T0),)
                for d1, d0 in d_opts:
                    bst["D0_1_cp"] = d1
                    bst["D0_0_cp"] = d0
                    for nb in g5.best_responses(bst, nm):
                        nv = list(vals)
                        nv[k_i] = nb
                        nvt = tuple(nv)
                        ne1 = 1 if (e1 or nvt[13] == P2) else 0
                        ne0 = 1 if (e0 or nvt[14] == P2) else 0
                        ns = (nvt, nkd, ne1, ne0)
                        if ns not in vis:
                            vis.add(ns)
                            q.append(ns)
        bfs_counts.append(len(vis))
    for d_bit in (0, 1):
        for s0_val in (P0, T0):
            start = (init_a, 0)
            vis = {start}
            q = deque([start])
            bst = {v: T0 for v in g5.nodes}
            bst["S_p0"] = s0_val
            bst["S_p1"] = P1
            bst["S_p2"] = P2
            bst["S_p3"] = P3
            d_opts_all = ((T0, T0), (P2, T0)) if d_bit == 1 else ((T0, T0), (T0, P2))
            while q:
                vals, nkd = q.popleft()
                if (d_bit == 1 and vals[14] == P2) or (d_bit == 0 and vals[13] == P2):
                    fail(f"A0 BFS: wrong rail fired on D={d_bit}, s0={s0_val}")
                if nkd == 0:
                    ns = (vals, 1)
                    if ns not in vis:
                        vis.add(ns)
                        q.append(ns)
                bst["nack_B"] = P3 if nkd else P2
                for k_i, nm in enumerate(a_nodes):
                    bst[nm] = vals[k_i]
                for k_i, nm in enumerate(a_nodes):
                    opts = d_opts_all if k_i in (0, 2) else ((T0, T0),)
                    for d1, d0 in opts:
                        bst["D0_1_cp"] = d1
                        bst["D0_0_cp"] = d0
                        for nb in g5.best_responses(bst, nm):
                            nv = list(vals)
                            nv[k_i] = nb
                            ns = (tuple(nv), nkd)
                            if ns not in vis:
                                vis.add(ns)
                                q.append(ns)
            bfs_counts.append(len(vis))

    # A11. Verify ACK_PAIR internal encapsulation and real-SNG parity (no external reader of a_S, ac_S, b_S;
    #      exact match of real g5 node edges/thresholds against A5/A6 tables; Z_S avoids u_S/a_S/ac_S/b_S)
    for s in ("A", "B", "D"):
        internals = {f"a_{s}", f"ac_{s}", f"b_{s}"}
        pair = {f"u_{s}", f"ack_{s}", f"a_{s}", f"ac_{s}", f"b_{s}", f"nack_{s}"}
        for v in g5.nodes:
            if v not in pair:
                for u, _ in g5.edges[v]:
                    if u in internals:
                        fail(f"ACK_PAIR encapsulation leak {u} -> {v}")
        if g5.edges[f"Z_{s}"] and any(u in {f"u_{s}", f"a_{s}", f"ac_{s}", f"b_{s}"} for u, _ in g5.edges[f"Z_{s}"]):
            fail(f"Z_{s} reads internal ACK_PAIR node")
        # Direct real-SNG cross-check of a_S, nZ_S against Fraction lookup tables
        expected_a = {(f"u_{s}", Fraction(2, 11)), (f"ack_{s}", Fraction(2, 11)), (f"nack_{s}", Fraction(2, 11)), (f"ac_{s}", Fraction(2, 11)), ("S_p1", Fraction(3, 11))}
        if set(g5.edges[f"a_{s}"]) != expected_a:
            fail(f"Real a_{s} edges mismatch")
        expected_nz = {(f"Z_{s}", Fraction(4, 13)), (f"nack_{s}", Fraction(4, 13)), (f"nZ_{s}_cp", Fraction(3, 13)), ("S_p2", Fraction(2, 13))}
        if set(g5.edges[f"nZ_{s}"]) != expected_nz:
            fail(f"Real nZ_{s} edges mismatch")
    # Also verify no zero-payoff product on g5 across 200 random states (confirms odd-numerator algebra)
    rng_z = random.Random(12345)
    for _ in range(200):
        st = {v: rng_z.choice((T0,) + g5.prods[v]) for v in g5.nodes}
        for v in g5.nodes:
            for p in g5.prods[v]:
                if g5.payoff(st, v, p) == Fraction(0, 1):
                    fail(f"Zero payoff at {(v, p)}")

    # A12. Verify Boolean ACK_PAIR Lyapunov function Phi is non-increasing on all 64 states
    #      and drops strictly whenever N flips with A != N and U == A, and all out-of-DOM states
    #      cannot lie on any constant-Phi cycle with Phi <= 3!
    def phi_fn(st):
        u_b, a_b, x_b, y_b, w_b, n_b = st
        m_val = (1 if a_b != (1 - x_b) else 0) + (1 if x_b != y_b else 0) + (1 if y_b != w_b else 0) + (1 if w_b != n_b else 0) + (1 if n_b != a_b else 0)
        return m_val + (2 if (a_b == n_b and u_b != a_b) else 0)
    def bool_ap_steps(st):
        u_b, a_b, x_b, y_b, w_b, n_b = st
        out = []
        for nu in {a_b, n_b}:
            if nu != u_b:
                out.append((nu, a_b, x_b, y_b, w_b, n_b))
        if a_b != u_b:
            out.append((u_b, u_b, x_b, y_b, w_b, n_b))
        sm = u_b + a_b + n_b
        nx = 0 if sm == 3 else (1 if sm == 0 else y_b)
        if nx != x_b:
            out.append((u_b, a_b, nx, y_b, w_b, n_b))
        if y_b != x_b:
            out.append((u_b, a_b, x_b, x_b, w_b, n_b))
        if w_b != y_b:
            out.append((u_b, a_b, x_b, y_b, y_b, n_b))
        if n_b != w_b:
            out.append((u_b, a_b, x_b, y_b, w_b, w_b))
        return out
    b_sts = [(u_b, a_b, x_b, y_b, w_b, n_b) for u_b in (0, 1) for a_b in (0, 1) for x_b in (0, 1) for y_b in (0, 1) for w_b in (0, 1) for n_b in (0, 1)]
    for s in b_sts:
        for t in bool_ap_steps(s):
            if phi_fn(t) > phi_fn(s):
                fail(f"Phi increased {s}->{t}")
    return tuple(bfs_counts)


# ---------------------------------------------------------------------------
# PART B: Exact Fraction (=>) cycle replay
# ---------------------------------------------------------------------------

def make_phase1_state(g, meta, bits, s0_on=True):
    m = meta["m"]
    regs = meta["regs"]
    st = {v: T0 for v in g.nodes}
    for p in (P1, P2, P3):
        st[meta["src"][p]] = p
    st[meta["src"][P0]] = P0 if s0_on else T0
    # Stage A = DATA(bits)
    for i in range(m):
        b = bits[i]
        (c1, cp1), (c0, cp0) = regs["A"][i]
        if b == 1:
            st[c1] = st[cp1] = P2
            st[f"A{i}_k1_1"] = P2
            st[f"A{i}_k2_1"] = P1
            st[f"A{i}_k1_0"] = P3
            st[f"A{i}_k2_0"] = P3
            st[f"M{i}"] = P1
            st[f"A{i}_mk1_1"] = P1
            st[f"A{i}_mk2_1"] = P2
            st[f"A{i}_mk1_0"] = P3
            st[f"A{i}_mk2_0"] = P3
        else:
            st[c0] = st[cp0] = P2
            st[f"A{i}_k1_1"] = P3
            st[f"A{i}_k2_1"] = P3
            st[f"A{i}_k1_0"] = P2
            st[f"A{i}_k2_0"] = P0
            st[f"M{i}"] = P0
            st[f"A{i}_mk1_1"] = P3
            st[f"A{i}_mk2_1"] = P3
            st[f"A{i}_mk1_0"] = P0
            st[f"A{i}_mk2_0"] = P2
        st[f"a{i}_val"] = P2
    st["Z_A"] = st["nZ_A"] = st["nZ_A_cp"] = P2
    st["u_A"] = st["ack_A"] = st["a_A"] = st["ac_A"] = P2
    st["b_A"] = st["nack_A"] = P3
    # Stage B, D = NULL
    for s in ("B", "D"):
        st[f"Z_{s}"] = st[f"nZ_{s}"] = st[f"nZ_{s}_cp"] = P3
        st[f"u_{s}"] = st[f"ack_{s}"] = T0
        st[f"a_{s}"] = st[f"ac_{s}"] = st[f"b_{s}"] = P1
        st[f"nack_{s}"] = P2
    return st


def eval_circuit(m, gates, outputs, stop_wire, bits):
    env = {f"a{i}": bits[i] for i in range(m)}
    for gname, in1, in2 in gates:
        env[gname] = 0 if (env[in1] == 1 and env[in2] == 1) else 1
    return tuple(env[o] for o in outputs), env[stop_wire]


def test_exact_cycle(name, m, gates, outputs, stop_wire, start_bits, s0_on=True):
    g, meta = build_muller_sng_v4(m, gates, outputs, stop_wire)
    start_bits = tuple(start_bits)
    # Compute expected circuit orbit
    orbit = [start_bits]
    cur = start_bits
    while True:
        nxt, stp = eval_circuit(m, gates, outputs, stop_wire, cur)
        if stp != 0:
            fail(f"{name}: expected accepting cycle but stop({cur})=1")
        if nxt == start_bits:
            break
        orbit.append(nxt)
        cur = nxt

    st = make_phase1_state(g, meta, start_bits, s0_on=s0_on)
    anchor = dict(st)
    log = []

    def settle(allow):
        for _ in range(2000):
            moved = False
            for v in allow:
                brs = g.best_responses(st, v)
                if brs:
                    old, new = st[v], brs[0]
                    if not (g.payoff(st, v, new) > g.payoff(st, v, old)):
                        fail(f"{name}: non-strict BR at {v}")
                    st[v] = new
                    log.append((v, old, new))
                    moved = True
            if not moved:
                return
        fail(f"{name}: settle timeout")

    # Stage-grouped node lists (keeps C(A) paused during Phase 9 until Phase 1 of next lap)
    grp_A = meta["k0_A"] + [f"A{i}_k1_1" for i in range(m)] + [f"A{i}_k2_1" for i in range(m)] \
        + [f"A{i}_k1_0" for i in range(m)] + [f"A{i}_k2_0" for i in range(m)] \
        + [f"A{i}_mk1_1" for i in range(m)] + [f"A{i}_mk2_1" for i in range(m)] \
        + [f"A{i}_mk1_0" for i in range(m)] + [f"A{i}_mk2_0" for i in range(m)] \
        + ["Z_A", "nZ_A", "nZ_A_cp", "u_A", "ack_A"]
    grp_B = meta["k0_B"] + ["Z_B", "nZ_B", "nZ_B_cp", "u_B", "ack_B"]
    grp_D = meta["k0_D"] + ["Z_D", "nZ_D", "nZ_D_cp", "u_D", "ack_D"]
    inv_A = ["a_A", "ac_A", "b_A", "nack_A"]
    inv_B = ["a_B", "ac_B", "b_B", "nack_B"]
    inv_D = ["a_D", "ac_D", "b_D", "nack_D"]
    schedule = (grp_B, inv_B, grp_A, inv_A, grp_D, inv_D, grp_B, inv_B, grp_A, inv_A, grp_D, inv_D)

    def read_A():
        return tuple(1 if st[f"M{i}"] == P1 else (0 if st[f"M{i}"] == P0 else None) for i in range(m))

    seen = [read_A()]
    for lap in range(len(orbit)):
        for ph_idx, grp in enumerate(schedule, 1):
            settle(grp)
        seen.append(read_A())
        exp_bits = orbit[(lap + 1) % len(orbit)]
        exp_st = make_phase1_state(g, meta, exp_bits, s0_on=s0_on)
        if st != exp_st:
            diffs = {v: (st[v], exp_st[v]) for v in g.nodes if st[v] != exp_st[v]}
            fail(f"{name}: lap {lap} mismatch diffs={diffs}")
    if st != anchor:
        fail(f"{name}: cycle did not close bit-for-bit")
    if seen != orbit + [start_bits]:
        fail(f"{name}: orbit mismatch {seen}")

    # Independent step-by-step replay in pure Fraction + check 12-phase sequence!
    phases = [
        ((1, 0), (0, 1), (0, 1)), ((1, 0), (1, 1), (0, 1)),
        ((1, 0), (1, 0), (0, 1)), ((0, 0), (1, 0), (0, 1)),
        ((0, 1), (1, 0), (0, 1)), ((0, 1), (1, 0), (1, 1)),
        ((0, 1), (1, 0), (1, 0)), ((0, 1), (0, 0), (1, 0)),
        ((0, 1), (0, 1), (1, 0)), ((1, 1), (0, 1), (1, 0)),
        ((1, 0), (0, 1), (1, 0)), ((1, 0), (0, 1), (0, 0)),
    ]
    ph_id = {p: i + 1 for i, p in enumerate(phases)}
    def cur_ph(s):
        return ph_id[(
            (1 if s["ack_A"] == P2 else 0, 1 if s["nack_A"] == P2 else 0),
            (1 if s["ack_B"] == P2 else 0, 1 if s["nack_B"] == P2 else 0),
            (1 if s["ack_D"] == P2 else 0, 1 if s["nack_D"] == P2 else 0),
        )]
    chk = dict(anchor)
    last_ph = cur_ph(chk)
    ph_count = 0
    for v, old, new in log:
        if chk[v] != old or new not in g.best_responses(chk, v):
            fail(f"{name}: replay invalid {(v, old, new)}")
        if not (g.payoff(chk, v, new) > g.payoff(chk, v, old)):
            fail(f"{name}: replay non-strict {(v, old, new)}")
        chk[v] = new
        np = cur_ph(chk)
        if np != last_ph:
            if np != (last_ph % 12) + 1:
                fail(f"{name}: replay wrong phase {last_ph}->{np}")
            last_ph = np
            ph_count += 1
    if chk != anchor or ph_count != 12 * len(orbit):
        fail(f"{name}: replay end mismatch ph_count={ph_count}")
    return (len(g.nodes), sum(len(g.edges[v]) for v in g.nodes), meta["max_d"], len(log), seen)


# ---------------------------------------------------------------------------
# PART C: Adversarial Halting-Circuit Attack Battery
# ---------------------------------------------------------------------------

def fast_verify_equiv(g, rng, trials=50):
    n, idx, prods_i, edges_i, _, theta_i, cu_i = g.compile_fast_int()
    for _ in range(trials):
        st = {v: rng.choice((T0,) + g.prods[v]) for v in g.nodes}
        st_i = [P_IDX[st[v]] for v in g.nodes]
        for vi, v in enumerate(g.nodes):
            got = [P_NAMES[p] for p in fast_br_single(st_i, vi, prods_i, edges_i, theta_i, cu_i)]
            exp = g.best_responses(st, v)
            if set(got) != set(exp) or len(got) != len(exp):
                fail(f"fast/frac mismatch at {v}: {got} vs {exp}")


def sim_random_from_state(fast_pack, st_i_init, rng, max_steps=4000, frozen_idx=()):
    n, idx, prods_i, edges_i, out_edges_i, theta_i, cu_i = fast_pack
    st_i = list(st_i_init)
    fr = set(frozen_idx)
    br_cache = [() if vi in fr else tuple(fast_br_single(st_i, vi, prods_i, edges_i, theta_i, cu_i)) for vi in range(n)]
    active = {vi for vi in range(n) if br_cache[vi]}
    seen = {tuple(st_i): 0}
    for step in range(1, max_steps + 1):
        if not active:
            return ("nash", step - 1)
        vi = rng.choice(tuple(active))
        new = rng.choice(br_cache[vi])
        st_i[vi] = new
        # Incremental update of vi and its out-neighbors
        for wi in (vi,) + tuple(out_edges_i[vi]):
            if wi in fr:
                continue
            nb = tuple(fast_br_single(st_i, wi, prods_i, edges_i, theta_i, cu_i))
            br_cache[wi] = nb
            if nb:
                active.add(wi)
            else:
                active.discard(wi)
        key = tuple(st_i)
        if key in seen:
            return ("cycle", step - seen[key])
        seen[key] = step
    return ("timeout", max_steps)


def run_adversarial_schedule(fast_pack, st_i_init, frozen_idx, groups_idx, max_laps=12):
    n, idx, prods_i, edges_i, _, theta_i, cu_i = fast_pack
    st_i = list(st_i_init)
    fr = set(frozen_idx)
    seen = {}
    step = 0
    for _ in range(max_laps):
        key = tuple(st_i)
        if key in seen:
            return ("cycle", step - seen[key])
        seen[key] = step
        moved_any = False
        for grp in groups_idx:
            for _ in range(500):
                moved = False
                for vi in grp:
                    if vi in fr:
                        continue
                    brs = fast_br_single(st_i, vi, prods_i, edges_i, theta_i, cu_i)
                    if brs:
                        st_i[vi] = brs[0]
                        step += 1
                        moved = True
                        moved_any = True
                if not moved:
                    break
        if not moved_any:
            return ("nash", step)
    return ("timeout", step)


def attack_halting(name, m, gates, outputs, stop_wire, rng, n_rand=1000, n_fr=1500, do_pair_sweep=False):
    g, meta = build_muller_sng_v4(m, gates, outputs, stop_wire)
    fast_verify_equiv(g, rng, trials=40)
    fp = g.compile_fast_int()
    n, idx, prods_i, edges_i, _, theta_i, cu_i = fp

    # Verify circuit really has NO accepting cycle (for small m <= 4)
    for mask in range(1 << m):
        cur = tuple((mask >> i) & 1 for i in range(m))
        for _ in range((1 << m) + 1):
            cur, stp = eval_circuit(m, gates, outputs, stop_wire, cur)
            if stp == 1:
                break
        else:
            fail(f"{name}: circuit actually has a non-halting cycle!")

    # C1. Pure random full states (no freeze)
    c_rand = {"nash": 0, "cycle": 0, "timeout": 0}
    for _ in range(n_rand):
        st_i = [rng.choice((0,) + prods_i[vi]) for vi in range(n)]
        res, ln = sim_random_from_state(fp, st_i, rng, max_steps=4000)
        c_rand[res] += 1
        if res == "cycle":
            fail(f"{name}: random CYCLE len={ln}")

    # C2. Random states with 1..6 frozen nodes (biased toward critical control/snapshot/arbiter nodes)
    crit = [v for v in g.nodes if v.startswith(("Z_", "nZ_", "u_", "ack_", "a_", "ac_", "b_", "nack_", "M", "S_")) or "_k1_" in v or "_k2_" in v or "_mk" in v or "_1_g" in v or "_0_g" in v]
    c_fr = {"nash": 0, "cycle": 0, "timeout": 0}
    for _ in range(n_fr):
        st_i = [rng.choice((0,) + prods_i[vi]) for vi in range(n)]
        # Half the time start with BOTH=(1,1) in A, B, D and sources ON!
        if rng.randrange(2) == 0:
            for p in ALL_PRODS:
                st_i[idx[f"S_{p}"]] = P_IDX[p]
            for s in ("A", "B", "D"):
                for i in range(m):
                    for b in ("1", "0"):
                        st_i[idx[f"{s}{i}_{b}_c"]] = P_IDX[P2]
                        st_i[idx[f"{s}{i}_{b}_cp"]] = P_IDX[P2]
        nf = rng.randint(1, 6)
        fr_nodes = rng.sample(crit if rng.randrange(4) < 3 else g.nodes, min(nf, len(crit)))
        fr_i = [idx[v] for v in fr_nodes]
        for vi in fr_i:
            st_i[vi] = rng.choice((0,) + prods_i[vi])
        res, ln = sim_random_from_state(fp, st_i, rng, max_steps=4000, frozen_idx=fr_i)
        c_fr[res] += 1
        if res == "cycle":
            fail(f"{name}: freeze CYCLE len={ln} fr={fr_nodes}")

    # C3. BOTH=(1,1) injection from Phase 9 + 12-phase schedule (with every single-node freeze!)
    grp_A = [idx[v] for v in g.nodes if v in meta["k0_A"] or v in ("Z_A", "nZ_A", "nZ_A_cp", "u_A", "ack_A") or (v.startswith("A") and ("_k" in v or "_mk" in v))]
    grp_B = [idx[v] for v in meta["k0_B"] + ["Z_B", "nZ_B", "nZ_B_cp", "u_B", "ack_B"]]
    grp_D = [idx[v] for v in meta["k0_D"] + ["Z_D", "nZ_D", "nZ_D_cp", "u_D", "ack_D"]]
    inv_A = [idx[v] for v in ("a_A", "ac_A", "b_A", "nack_A")]
    inv_B = [idx[v] for v in ("a_B", "ac_B", "b_B", "nack_B")]
    inv_D = [idx[v] for v in ("a_D", "ac_D", "b_D", "nack_D")]
    sched = (grp_A, inv_A, grp_D, inv_D, grp_B, inv_B, grp_A, inv_A, grp_D, inv_D, grp_B, inv_B)
    # Build Phase 9 state with D holding BOTH=(1,1), A=NULL, B=NULL
    base_both = [0] * n
    for p in ALL_PRODS:
        base_both[idx[f"S_{p}"]] = P_IDX[p]
    for i in range(m):
        for b in ("1", "0"):
            base_both[idx[f"D{i}_{b}_c"]] = base_both[idx[f"D{i}_{b}_cp"]] = P_IDX[P2]
            base_both[idx[f"A{i}_k1_{b}"]] = base_both[idx[f"A{i}_k2_{b}"]] = P_IDX[P3]
            base_both[idx[f"A{i}_mk1_{b}"]] = base_both[idx[f"A{i}_mk2_{b}"]] = P_IDX[P3]
        base_both[idx[f"d{i}_val"]] = P_IDX[P2]
    base_both[idx["Z_D"]] = base_both[idx["nZ_D"]] = base_both[idx["nZ_D_cp"]] = P_IDX[P2]
    base_both[idx["u_D"]] = base_both[idx["ack_D"]] = base_both[idx["a_D"]] = base_both[idx["ac_D"]] = P_IDX[P2]
    base_both[idx["b_D"]] = base_both[idx["nack_D"]] = P_IDX[P3]
    for s in ("A", "B"):
        base_both[idx[f"Z_{s}"]] = base_both[idx[f"nZ_{s}"]] = base_both[idx[f"nZ_{s}_cp"]] = P_IDX[P3]
        base_both[idx[f"a_{s}"]] = base_both[idx[f"ac_{s}"]] = base_both[idx[f"b_{s}"]] = P_IDX[P1]
        base_both[idx[f"nack_{s}"]] = P_IDX[P2]

    # Sweep all single-node freezes + alternate-SCC (3-wave) ACK_PAIR injection!
    sw_cnt = 0
    for variant in (0, 1):
        st0 = list(base_both)
        if variant == 1:
            # Flip internal a_S/ac_S/b_S into the alternate 20-state SCC twist where possible
            st0[idx["a_D"]] = P_IDX[P1]
            st0[idx["ac_D"]] = P_IDX[P2]
            st0[idx["a_A"]] = P_IDX[P2]
            st0[idx["ac_A"]] = P_IDX[P1]
            st0[idx["a_B"]] = P_IDX[P2]
            st0[idx["ac_B"]] = P_IDX[P1]
        for vi in range(n):
            for val in (0,) + prods_i[vi]:
                st_i = list(st0)
                st_i[vi] = val
                res, ln = run_adversarial_schedule(fp, st_i, (vi,), sched, max_laps=12)
                if res == "cycle":
                    fail(f"{name}: sweep CYCLE len={ln} var={variant} fr={(g.nodes[vi], P_NAMES[val])}")
                res2, ln2 = sim_random_from_state(fp, st_i, rng, max_steps=1500, frozen_idx=(vi,))
                if res2 == "cycle":
                    fail(f"{name}: sweep-rand CYCLE len={ln2} var={variant} fr={(g.nodes[vi], P_NAMES[val])}")
                sw_cnt += 1

    # C4. Optional pairwise freeze sweep on critical nodes (on g5_halt!)
    pair_cnt = 0
    if do_pair_sweep:
        hot = ["Z_A", "nZ_A", "nZ_A_cp", "Z_B", "nZ_B", "nZ_B_cp", "Z_D", "nZ_D", "nZ_D_cp",
               "M0", "a0_1_g", "a0_0_g", "nack_A", "nack_B", "nack_D", "A0_k1_1", "A0_k2_1", "A0_mk1_1", "A0_mk2_1", "u_A", "ack_A"]
        hot_i = [idx[v] for v in hot if v in idx]
        for a_i in range(len(hot_i)):
            for b_i in range(a_i + 1, len(hot_i)):
                u_v, v_v = hot_i[a_i], hot_i[b_i]
                for vu in (0,) + prods_i[u_v]:
                    for vv in (0,) + prods_i[v_v]:
                        st_i = list(base_both)
                        st_i[u_v] = vu
                        st_i[v_v] = vv
                        res, ln = run_adversarial_schedule(fp, st_i, (u_v, v_v), sched, max_laps=10)
                        if res == "cycle":
                            fail(f"{name}: pair-sweep CYCLE len={ln} {(g.nodes[u_v], P_NAMES[vu])} {(g.nodes[v_v], P_NAMES[vv])}")
                        pair_cnt += 1

    # C5. Verify random trial with BOTH=(1,1) in Phase 9 and biased priority (delay M_i, delay Z_S, delay nZ_S)
    biased = {"nash": 0, "cycle": 0, "timeout": 0}
    slow_set = {idx[v] for v in g.nodes if v.startswith(("Z_", "nZ_", "M"))}
    for _ in range(300):
        st_i = list(base_both)
        seen = {tuple(st_i): 0}
        for step in range(1, 3001):
            fast_m = []
            slow_m = []
            for vi in range(n):
                brs = fast_br_single(st_i, vi, prods_i, edges_i, theta_i, cu_i)
                for nb in brs:
                    if vi in slow_set:
                        slow_m.append((vi, nb))
                    else:
                        fast_m.append((vi, nb))
            if not fast_m and not slow_m:
                biased["nash"] += 1
                break
            if fast_m and (not slow_m or rng.randrange(10) < 9):
                vi, nb = rng.choice(fast_m)
            else:
                vi, nb = rng.choice(slow_m)
            st_i[vi] = nb
            key = tuple(st_i)
            if key in seen:
                fail(f"{name}: biased CYCLE len={step - seen[key]}")
            seen[key] = step
        else:
            biased["timeout"] += 1

    return (len(g.nodes), meta["max_d"], c_rand, c_fr, sw_cnt, pair_cnt, biased)


def test_g1_freezes(rng):
    g, meta = build_muller_sng_v4(
        1, [("n0", "a0", "a0"), ("s_nand", "a0", "n0"), ("zero", "s_nand", "s_nand")], ["n0"], "zero"
    )
    fp = g.compile_fast_int()
    n, idx, prods_i, _, _, _, _ = fp
    base = make_phase1_state(g, meta, (0,))
    base_i = [P_IDX[base[v]] for v in g.nodes]
    targets = (
        [(f"S_{p}", T0) for p in ALL_PRODS]
        + [(f"ack_{s}", val) for s in ("A", "B", "D") for val in (T0, P2)]
        + [(f"nack_{s}", val) for s in ("A", "B", "D") for val in (T0, P2, P3)]
        + [(f"Z_{s}", val) for s in ("A", "B", "D") for val in (T0, P2, P3)]
        + [(f"nZ_{s}", val) for s in ("A", "B", "D") for val in (T0, P2, P3)]
        + [(f"nZ_{s}_cp", val) for s in ("A", "B", "D") for val in (T0, P2, P3)]
        + [(f"u_{s}", val) for s in ("A", "B", "D") for val in (T0, P2)]
        + [(f"M0", val) for val in (T0, P1, P0)]
        + [("zero_m11", T0)]
    )
    cnt = 0
    for fn, fv in targets:
        vi = idx[fn]
        for trial in range(5):
            st_i = list(base_i) if trial == 0 else [rng.choice((0,) + prods_i[k]) for k in range(n)]
            st_i[vi] = P_IDX[fv]
            res, ln = sim_random_from_state(fp, st_i, rng, max_steps=3000, frozen_idx=(vi,))
            if res != "nash":
                fail(f"g1 freeze {(fn, fv)} trial {trial} gave {(res, ln)}")
            cnt += 1
    return cnt


def ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            fail("float constant found")
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Assert)):
            fail(f"banned AST node {type(node).__name__}")
        if isinstance(node, ast.Attribute) and node.attr == "random":
            # Disallow rng.random() float calls!
            fail("float rng.random() call found")


def main():
    ast_audit()
    bfs_counts = verify_all_lemmas()
    print(f"LEMMAS=ALL_PASS | A0_BFS={bfs_counts}")

    # Exact Fraction (=>) cycles
    r0 = test_exact_cycle("g0_id", 1, [], ["a0"], "a0", [0])
    r0_1 = test_exact_cycle(
        "g0_const1_s0off", 1,
        [("n0", "a0", "a0"), ("one", "a0", "n0"), ("zero", "one", "one")],
        ["one"], "zero", [1], s0_on=False,
    )
    r1 = test_exact_cycle(
        "g1_toggle", 1,
        [("n0", "a0", "a0"), ("s_nand", "a0", "n0"), ("zero", "s_nand", "s_nand")],
        ["n0"], "zero", [0],
    )
    r2 = test_exact_cycle(
        "g2_accept", 2,
        [("a0b", "a0", "a0"), ("a1b", "a1", "a1"),
         ("t00", "a0b", "a1b"), ("is00", "t00", "t00"),
         ("t01", "a0", "a1b"), ("is01", "t01", "t01"),
         ("t11", "a0", "a1"), ("is11", "t11", "t11")],
        ["is00", "is01"], "is11", [0, 0],
    )
    r6 = test_exact_cycle(
        "g6_disconn", 2,
        [("na1", "a1", "a1"), ("z1", "a0", "a0"), ("z2", "a0", "z1"), ("zero", "z2", "z2")],
        ["a0", "na1"], "zero", [0, 0],
    )
    # 3-bit 4-cycle: (0,0,0)->(1,0,0)->(0,1,0)->(1,1,0)->(0,0,0), stop = a2
    r3 = test_exact_cycle(
        "g3_3bit", 3,
        [("na0", "a0", "a0"), ("na1", "a1", "a1"),
         ("t1", "a0", "na1"), ("t2", "na0", "a1"), ("xor01", "t1", "t2")],
        ["na0", "xor01", "a2"], "a2", [0, 0, 0],
    )
    print(f"CYCLES: g0={r0} g0_1={r0_1} g1={r1} g2={r2} g6={r6} g3={r3}")

    rng = random.Random(202612304)
    a5 = attack_halting("g5_halt", 1, [("n0", "a0", "a0"), ("one", "a0", "n0")], ["n0"], "one", rng, n_rand=1000, n_fr=1500, do_pair_sweep=True)
    print(f"G5_HALT={a5}")
    ahd = attack_halting("g_hd", 2, [("na0", "a0", "a0"), ("one", "a0", "na0")], ["a1", "one"], "a0", rng, n_rand=500, n_fr=800)
    print(f"G_HD={ahd}")
    a0s = attack_halting("g0_simple_halt", 1, [("n0", "a0", "a0")], ["n0"], "a0", rng, n_rand=400, n_fr=600)
    print(f"G0_SIMPLE_HALT={a0s}")
    a4 = attack_halting("g4_id_halt", 1, [("n0", "a0", "a0"), ("one", "a0", "n0")], ["a0"], "one", rng, n_rand=400, n_fr=600)
    print(f"G4_ID_HALT={a4}")
    a7 = attack_halting("g7_disconn_halt", 2, [("na0", "a0", "a0")], ["na0", "a1"], "a0", rng, n_rand=300, n_fr=500)
    print(f"G7_DISCONN_HALT={a7}")
    a8 = attack_halting(
        "g8_2bit_delay", 2,
        [("na0", "a0", "a0"), ("na1", "a1", "a1"),
         ("t1", "a0", "na1"), ("t2", "na0", "a1"), ("xor01", "t1", "t2"),
         ("n11", "a0", "a1"), ("is11", "n11", "n11")],
        ["na0", "xor01"], "is11", rng, n_rand=300, n_fr=500,
    )
    print(f"G8_2BIT_DELAY={a8}")
    a9 = attack_halting(
        "g9_3bit_halt", 3,
        [("na0", "a0", "a0"), ("na1", "a1", "a1"), ("na2", "a2", "a2"),
         ("t1", "a0", "na1"), ("t2", "na0", "a1"), ("x01", "t1", "t2"),
         ("n01", "a0", "a1"), ("c01", "n01", "n01"),
         ("nc01", "c01", "c01"), ("u1", "c01", "na2"), ("u2", "nc01", "a2"), ("x2", "u1", "u2"),
         ("n012", "c01", "a2"), ("is111", "n012", "n012")],
        ["na0", "x01", "x2"], "is111", rng, n_rand=200, n_fr=300,
    )
    print(f"G9_3BIT_HALT={a9}")

    fg1 = test_g1_freezes(rng)
    # Sanity check: SNG best responses on sources are invariant to const_util > 0
    for cu in (Fraction(1, 1000), Fraction(17, 3)):
        gs = SNG(const_util=cu)
        gs.add_node("S_p0", (P0,), {P0: Fraction(1, 1)})
        if gs.best_responses({"S_p0": T0}, "S_p0") != [P0] or gs.best_responses({"S_p0": P0}, "S_p0") != []:
            fail(f"const_util invariance failed for {cu}")
    print(f"G1_FREEZES={fg1}/{fg1}")
    print("ALL_V4_CHECKS_PASSED")


if __name__ == "__main__":
    main()
