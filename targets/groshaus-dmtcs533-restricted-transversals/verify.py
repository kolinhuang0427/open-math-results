"""Exact zero-float verifier for the NP-completeness proof of Problem 7 of
Groshaus-Hell-Klein-Nogueira-Protti (DMTCS 13:1, 2011, p. 46; Fishburn 1985):
K_{1,3}-TRANSVERSAL on interval graphs (maximum proper/unit interval induced subgraph).

Uses strictly exact integer arithmetic (AST-enforced zero floats and zero `/` true-division).
Checks:
  1. AST self-audit (zero float literals, zero float name, zero ast.Div).
  2. Lemma 1 (multi-layer parallel wire grid): exact two-point hitting certificates,
     full claw-freeness over all 2^k constant states + broken/switching states, and
     explicit blocking claws for every consecutive pair (s_{i,c}, s_{i,c+1}).
  3. Lemma 2 (exact 2-variable adjacent-row gate intervals g_{i,c}^{(a,b)}):
     verified across all i in {0,1,2,3}, all 4 (a,b), all 2^5=32 wire states on k=5, R=6,
     including exact Claim 2B prohibition claws on every mismatching state.
  4. Lemma 3 (6-edge K_4-XOR identity, 4-row xor_03_to_2, 4-row swap_03):
     exhaustive 2^4 identity check, exact 2-CSP optimality (26W / 94W), and full
     compiled interval-graph verification on all 4 good SWAP states.
  5. Lemma 4 (true-twin & distinct-endpoint integer perturbation [D*l - t, D*r + t]):
     exact adjacency preservation and strict pairwise distinctness of all 2N endpoints.
  6. End-to-end reduction H -> G(H) from INDEPENDENT SET:
     - COMPLETELY BLIND, UNCONSTRAINED exact zero-float RC2 MaxSAT lazy-claw-cut
       optimality proof on the ACTUAL compiled weighted interval graphs G(2K_1),
       G(K_2), G(P_3), and G(K_3) (full 4-row SWAP + 3 NANDs, 4,795 template intervals),
       proving global OPT(G(H)) == B_0 + M_hard + alpha(H) with zero hints;
     - Exact 2-CSP RC2 optimality + compiled claw-free witness check on G(C_4),
       G(K_4 - e), and G(K_4).
"""

from __future__ import annotations

import ast
import itertools
from pathlib import Path
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF


def assert_ast_zero_float_and_zero_div() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(Path(__file__)))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Name 'float' at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError("True-division '/' found in verifier")


def intervals_intersect(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return a[0] <= b[1] and b[0] <= a[1]


def verify_claw(center: tuple[int, int], l1: tuple[int, int], l2: tuple[int, int], l3: tuple[int, int]) -> None:
    for leaf in (l1, l2, l3):
        assert intervals_intersect(center, leaf), f"Center {center} misses leaf {leaf}"
    assert not intervals_intersect(l1, l2), f"Leaves {l1}, {l2} intersect"
    assert not intervals_intersect(l1, l3), f"Leaves {l1}, {l3} intersect"
    assert not intervals_intersect(l2, l3), f"Leaves {l2}, {l3} intersect"


def find_violated_claws(
    intervals: list[tuple[int, int]], chosen_indices: list[int]
) -> list[tuple[int, int, int, int]]:
    """Exact greedy earliest-right-endpoint claw detector on chosen_indices."""
    chosen_sorted = sorted(chosen_indices, key=lambda idx: (intervals[idx][1], intervals[idx][0]))
    claws: list[tuple[int, int, int, int]] = []
    for u in chosen_indices:
        lu, ru = intervals[u]
        leaves: list[int] = []
        last_r: int | None = None
        for v in chosen_sorted:
            if v == u:
                continue
            lv, rv = intervals[v]
            if lv <= ru and lu <= rv:
                if last_r is None or lv > last_r:
                    leaves.append(v)
                    last_r = rv
                    if len(leaves) == 3:
                        claws.append((u, leaves[0], leaves[1], leaves[2]))
                        break
    return claws


def is_claw_free(intervals: list[tuple[int, int]]) -> bool:
    return len(find_violated_claws(intervals, list(range(len(intervals))))) == 0


def layer_stride(k: int) -> int:
    return 8 * k + 16


def coord_p(k: int, c: int, i: int) -> int:
    return layer_stride(k) * c + 8 * i


def iv_a(k: int, i: int, c: int) -> tuple[int, int]:
    return (coord_p(k, c - 1, i), coord_p(k, c, i))


def iv_u(k: int, i: int, c: int) -> tuple[int, int]:
    return (coord_p(k, c, i) - 2, coord_p(k, c + 1, i) + 4)


def iv_s(k: int, i: int, c: int) -> tuple[int, int]:
    return (coord_p(k, c, i) + 2, coord_p(k, c + 1, i))


def iv_gate(k: int, i: int, c: int, a: int, b: int) -> tuple[int, int]:
    delta = -3 if a == 1 else 1
    gamma = 6 if b == 1 else 10
    return (coord_p(k, c, i) + delta, coord_p(k, c + 1, i) + gamma)


def verify_lemma1_wire_grid() -> None:
    # 1a. Verify all 2^4 = 16 constant states on k=4, R=4 + two-point hitting certificates
    k, r_max = 4, 4
    forced = [iv_a(k, i, c) for i in range(k) for c in range(r_max + 1)] + [
        iv_u(k, i, c) for i in range(k) for c in range(r_max + 1)
    ]
    assert is_claw_free(forced)
    for bits in itertools.product((0, 1), repeat=k):
        chosen = list(forced) + [
            iv_s(k, i, c) for i in range(k) for c in range(r_max + 1) if (c & 1) == bits[i]
        ]
        assert is_claw_free(chosen)
        # Verify explicit two-point hitting certificate on every u_{i, c}
        for i in range(k):
            for c in range(r_max + 1):
                u_iv = iv_u(k, i, c)
                has_sc = (c & 1) == bits[i]
                p_pt = coord_p(k, c, i)
                q_pt = coord_p(k, c + 1, i) if has_sc else coord_p(k, c + 1, i) + 4
                for j_iv in chosen:
                    if intervals_intersect(u_iv, j_iv):
                        assert (j_iv[0] <= p_pt <= j_iv[1]) or (j_iv[0] <= q_pt <= j_iv[1])

    # 1b. Verify explicit blocking claws for EVERY consecutive pair (s_{i,c}, s_{i,c+1})
    for i in range(k):
        for c in range(r_max):
            verify_claw(iv_u(k, i, c), iv_a(k, i, c), iv_s(k, i, c), iv_s(k, i, c + 1))

    # 1c. Verify wire break on k=3, R=5 (omit s_{1,2}; all 16 choices incl. 1->0 on wire 1)
    k3, r3 = 3, 5
    f3 = [iv_a(k3, i, c) for i in range(k3) for c in range(r3 + 1)] + [
        iv_u(k3, i, c) for i in range(k3) for c in range(r3 + 1)
    ]
    for b0, b1l, b1r, b2 in itertools.product((0, 1), repeat=4):
        s_set = list(f3)
        for c in range(r3 + 1):
            if (c & 1) == b0:
                s_set.append(iv_s(k3, 0, c))
            if (c & 1) == b2:
                s_set.append(iv_s(k3, 2, c))
        for c in (0, 1):
            if (c & 1) == b1l:
                s_set.append(iv_s(k3, 1, c))
        for c in (3, 4, 5):
            if (c & 1) == b1r:
                s_set.append(iv_s(k3, 1, c))
        assert is_claw_free(s_set)
    print("CHECK_2_LEMMA1_PASS: k4R4_16_states_2pt_certs + blocking_claws + k3R5_wire_breaks")


def verify_lemma2_gate_intervals() -> None:
    k, r_max = 5, 6
    forced = [iv_a(k, i, c) for i in range(k) for c in range(r_max + 1)] + [
        iv_u(k, i, c) for i in range(k) for c in range(r_max + 1)
    ]
    c_gate = 2  # interior even layer
    checked = 0
    for bits in itertools.product((0, 1), repeat=k):
        base = list(forced) + [
            iv_s(k, i, c) for i in range(k) for c in range(r_max + 1) if (c & 1) == bits[i]
        ]
        for i in range(k - 1):
            for a, b in itertools.product((0, 1), repeat=2):
                g = iv_gate(k, i, c_gate, a, b)
                expected = (bits[i] == a) and (bits[i + 1] == b)
                cf = is_claw_free(base + [g])
                assert cf == expected, f"Gate fail i={i} ({a},{b}) bits={bits}"
                if expected:
                    # Verify explicit two-point hitting certificate (p_g, q_g) for g
                    pg = coord_p(k, c_gate, i) if a == 1 else coord_p(k, c_gate, i) + 4
                    qg = coord_p(k, c_gate + 1, i) + (6 if b == 1 else 8)
                    for j_iv in base:
                        if intervals_intersect(g, j_iv):
                            assert (j_iv[0] <= pg <= j_iv[1]) or (j_iv[0] <= qg <= j_iv[1])
                else:
                    # Verify explicit Claim 2B prohibition claw!
                    if bits[i] != a:
                        if a == 1:
                            verify_claw(
                                g, iv_a(k, i, c_gate), iv_s(k, i, c_gate), iv_u(k, i + 1, c_gate + 1)
                            )
                        else:
                            verify_claw(
                                iv_u(k, i, c_gate - 1),
                                iv_a(k, i, c_gate - 1),
                                iv_s(k, i, c_gate - 1),
                                g,
                            )
                    else:
                        if b == 1:
                            verify_claw(
                                iv_u(k, i + 1, c_gate + 1),
                                g,
                                iv_a(k, i + 1, c_gate + 2),
                                iv_s(k, i + 1, c_gate + 2),
                            )
                        else:
                            verify_claw(
                                g,
                                iv_u(k, i, c_gate - 1),
                                iv_a(k, i + 1, c_gate + 1),
                                iv_s(k, i + 1, c_gate + 1),
                            )
                checked += 1
    print(f"CHECK_3_LEMMA2_PASS: verified={checked} gate checks (2pt certs + Claim 2B explicit claws)")


class GridBuilder:
    def __init__(self, k: int) -> None:
        self.k = k
        self.bars: list[dict[str, int]] = []
        self.gates: list[dict[str, object]] = []
        self.next_c = 2

    def new_bar(self, row: int, l_even: int) -> int:
        assert (l_even & 1) == 0
        bid = len(self.bars)
        self.bars.append({"id": bid, "row": row, "L": l_even, "R": -1, "unary_1": 0})
        return bid

    def end_bar(self, bid: int, r_odd: int) -> None:
        assert (r_odd & 1) == 1
        bar = self.bars[bid]
        assert bar["R"] == -1
        assert r_odd - bar["L"] + 1 >= 4
        bar["R"] = r_odd

    def add_gate(self, u_bid: int, v_bid: int, table: dict[tuple[int, int], int]) -> int:
        bu, bv = self.bars[u_bid], self.bars[v_bid]
        if bu["row"] == bv["row"] + 1:
            u_bid, v_bid = v_bid, u_bid
            bu, bv = bv, bu
            table = {(b, a): w for (a, b), w in table.items()}
        assert bv["row"] == bu["row"] + 1
        c = max(self.next_c, bu["L"] + 2, bv["L"] + 2)
        if c & 1:
            c += 1
        self.gates.append({"row": bu["row"], "c": c, "u": u_bid, "v": v_bid, "table": table})
        self.next_c = c + 4
        return c

    def add_eq(self, u: int, v: int, w: int) -> int:
        return self.add_gate(u, v, {(0, 0): w, (1, 1): w})

    def add_nand_03(self, r0: int, a_bid: int, b_bid: int, w: int) -> int:
        l_start = self.next_c + (self.next_c & 1)
        a1 = self.new_bar(r0 + 1, l_start)
        a2 = self.new_bar(r0 + 2, l_start)
        self.add_eq(a_bid, a1, w)
        self.add_eq(a1, a2, w)
        ce = self.add_gate(a2, b_bid, {(0, 0): w, (0, 1): w, (1, 0): w})
        self.end_bar(a1, ce + 3)
        self.end_bar(a2, ce + 3)
        self.next_c = max(self.next_c, ce + 6)
        return 3 * w

    def xor_03_to_2(self, r0: int, x_bid: int, z_bid: int, w: int) -> tuple[int, int, int]:
        r1, r2 = r0 + 1, r0 + 2
        l1 = self.next_c + (self.next_c & 1)
        x1 = self.new_bar(r1, l1)
        x2 = self.new_bar(r2, l1)
        self.add_eq(x_bid, x1, 4 * w)
        self.add_eq(x1, x2, 4 * w)
        ce1 = self.add_gate(x2, z_bid, {(0, 0): 2 * w, (0, 1): 2 * w, (1, 0): 2 * w})
        self.end_bar(x1, ce1 + 3)
        self.end_bar(x2, ce1 + 3)

        l2 = ce1 + 6
        self.next_c = max(self.next_c, l2 + 2)
        w_bar = self.new_bar(r1, l2)
        w2 = self.new_bar(r2, l2)
        self.add_eq(w_bar, w2, 4 * w)
        self.add_gate(x_bid, w_bar, {(0, 0): 2 * w, (1, 0): w, (1, 1): 3 * w})
        ce2 = self.add_gate(w2, z_bid, {(0, 0): w, (1, 1): 3 * w})
        self.end_bar(w2, ce2 + 3)

        l3 = ce2 + 6
        self.next_c = max(self.next_c, l3 + 2)
        y = self.new_bar(r2, l3)
        self.add_gate(w_bar, y, {(0, 0): w, (1, 1): 3 * w})
        ce3 = self.add_gate(y, z_bid, {(0, 0): 2 * w, (0, 1): 2 * w, (1, 0): 2 * w})
        self.end_bar(w_bar, ce3 + 3)

        l4 = ce3 + 6
        self.next_c = max(self.next_c, l4 + 2)
        x3 = self.new_bar(r1, l4)
        self.add_eq(x_bid, x3, 4 * w)
        ce4 = self.add_gate(x3, y, {(0, 0): 2 * w, (0, 1): 2 * w, (1, 0): 2 * w})
        self.end_bar(x3, ce4 + 3)
        self.next_c = max(self.next_c, ce4 + 6)
        return y, ce4 + 3, 26 * w

    def swap_03(self, r0: int, a_bid: int, b_bid: int, w: int) -> tuple[int, int, int]:
        r1, r3 = r0 + 1, r0 + 3
        m2, t1, b1 = self.xor_03_to_2(r0, a_bid, b_bid, w)
        self.end_bar(b_bid, t1)
        lm = t1 + 3
        self.next_c = max(self.next_c, lm + 2)
        m3 = self.new_bar(r3, lm)
        cm = self.add_eq(m2, m3, 4 * w)
        self.end_bar(m2, cm + 3)
        self.next_c = max(self.next_c, cm + 6)

        c2, t2, b2 = self.xor_03_to_2(r0, a_bid, m3, w)
        self.end_bar(a_bid, t2)
        lc = t2 + 3
        self.next_c = max(self.next_c, lc + 2)
        c1 = self.new_bar(r1, lc)
        c0 = self.new_bar(r0, lc)
        self.add_eq(c2, c1, 4 * w)
        cc = self.add_eq(c1, c0, 4 * w)
        self.end_bar(c2, cc + 3)
        self.end_bar(c1, cc + 3)
        self.next_c = max(self.next_c, cc + 6)

        d2, t3, b3 = self.xor_03_to_2(r0, c0, m3, w)
        self.end_bar(m3, t3)
        ld = t3 + 3
        self.next_c = max(self.next_c, ld + 2)
        d3 = self.new_bar(r3, ld)
        cd = self.add_eq(d2, d3, 4 * w)
        self.end_bar(d2, cd + 3)
        self.next_c = max(self.next_c, cd + 6)
        return c0, d3, b1 + b2 + b3 + 16 * w


def solve_csp_rc2(gb: GridBuilder, fixed: dict[int, int] | None = None) -> tuple[int, list[int]]:
    """Exact MaxSAT solver for the 2-CSP on GridBuilder."""
    n_b = len(gb.bars)
    wcnf = WCNF()
    max_possible = 0
    if fixed:
        for bid, val in fixed.items():
            wcnf.append([bid + 1 if val == 1 else -(bid + 1)])
    # Encode unary_1 bonuses
    for bar in gb.bars:
        u1 = bar["unary_1"]
        if u1 > 0:
            wcnf.append([bar["id"] + 1], weight=u1)
            max_possible += u1
    # Encode every gate via an auxiliary selector variable for each nonzero (a, b)
    next_var = n_b + 1
    for g in gb.gates:
        u = int(g["u"]) + 1  # type: ignore[arg-type]
        v = int(g["v"]) + 1  # type: ignore[arg-type]
        table: dict[tuple[int, int], int] = g["table"]  # type: ignore[assignment]
        for (a, b), w in table.items():
            if w <= 0:
                continue
            z = next_var
            next_var += 1
            # z -> (u == a) and (v == b)
            wcnf.append([-z, u if a == 1 else -u])
            wcnf.append([-z, v if b == 1 else -v])
            wcnf.append([z], weight=w)
            max_possible += w
    with RC2(wcnf) as rc2:
        model = rc2.compute()
        assert model is not None
        cost = rc2.cost
    assign = [1 if model[i] > 0 else 0 for i in range(n_b)]
    # Independently evaluate objective on assign
    val = sum(bar["unary_1"] * assign[bar["id"]] for bar in gb.bars)
    for g in gb.gates:
        table = g["table"]  # type: ignore[assignment]
        val += table.get((assign[int(g["u"])], assign[int(g["v"])]), 0)  # type: ignore[arg-type]
    assert val == max_possible - cost
    return val, assign


def compile_weighted_interval_graph(
    gb: GridBuilder, r_final: int, n_h: int
) -> tuple[list[tuple[int, int]], list[int], list[tuple[object, ...]], int]:
    r_forced = r_final + 2
    w_gates = sum(sum(g["table"].values()) for g in gb.gates)  # type: ignore[union-attr]
    w_lock = w_gates + n_h + 1
    w_seg = 2 * w_lock + 2
    w_forced = w_seg + w_lock + w_gates + n_h + 2

    ivs: list[tuple[int, int]] = []
    wts: list[int] = []
    tags: list[tuple[object, ...]] = []
    n_f = 0
    for i in range(gb.k):
        for c in range(r_forced + 1):
            ivs.append(iv_a(gb.k, i, c))
            wts.append(w_forced)
            tags.append(("a", i, c))
            ivs.append(iv_u(gb.k, i, c))
            wts.append(w_forced)
            tags.append(("u", i, c))
            n_f += 2

    bar_base = 0
    for bar in gb.bars:
        i, lb, rb = bar["row"], bar["L"], bar["R"]
        bar_base += ((rb - lb + 1) // 2) * w_seg + w_lock
        for c in range(lb, rb + 1):
            w = w_seg
            if c == lb + 1:
                w += w_lock + bar["unary_1"]
            elif c == rb - 1:
                w += w_lock
            ivs.append(iv_s(gb.k, i, c))
            wts.append(w)
            tags.append(("s", bar["id"], i, c))

    for gi, g in enumerate(gb.gates):
        table: dict[tuple[int, int], int] = g["table"]  # type: ignore[assignment]
        row_g = int(g["row"])  # type: ignore[arg-type]
        c_g = int(g["c"])  # type: ignore[arg-type]
        for (a, b), w in table.items():
            if w > 0:
                ivs.append(iv_gate(gb.k, row_g, c_g, a, b))
                wts.append(w)
                tags.append(("g", gi, a, b))

    base_weight = n_f * w_forced + bar_base
    return ivs, wts, tags, base_weight


def solve_exact_rc2_mwcf(
    intervals: list[tuple[int, int]], weights: list[int]
) -> tuple[int, list[int], int, int]:
    """Blind unconstrained exact Max-Weighted-Claw-Free-Subgraph solver via RC2 lazy claw cuts."""
    n = len(intervals)
    tot_w = sum(weights)
    wcnf = WCNF()
    for i in range(n):
        wcnf.append([i + 1], weight=weights[i])
    iters = 0
    cuts = 0
    while True:
        iters += 1
        with RC2(wcnf) as rc2:
            model = rc2.compute()
            assert model is not None
            cost = rc2.cost
        chosen = [i for i in range(n) if model[i] > 0]
        claws = find_violated_claws(intervals, chosen)
        if not claws:
            exact_opt = sum(weights[i] for i in chosen)
            assert exact_opt == tot_w - cost
            return exact_opt, chosen, iters, cuts
        for u, a, b, c in claws:
            wcnf.append([-(u + 1), -(a + 1), -(b + 1), -(c + 1)])
            cuts += 1


def verify_lemma3_xor_and_swap() -> None:
    # 3a. Exhaustive 2^4 algebraic identity check for 6-edge K_4-XOR
    for x, y, z, w in itertools.product((0, 1), repeat=4):
        e_sum = (
            (2 - 2 * x * y)
            + (2 - 2 * y * z)
            + (2 - 2 * x * z)
            + (2 + 4 * x * w - x - 2 * w)
            + (1 + 4 * y * w - y - w)
            + (1 + 4 * z * w - z - w)
        )
        assert e_sum == 10 - (x + y + z - 2 * w) ** 2

    # 3b. Verify 4-row xor_03_to_2 across all 8 boundary states (x, z, y)
    gbx = GridBuilder(4)
    xb = gbx.new_bar(0, 0)
    zb = gbx.new_bar(3, 0)
    yb, t_end, max_x = gbx.xor_03_to_2(0, xb, zb, 1)
    rfx = t_end + 4
    if (rfx & 1) == 0:
        rfx += 1
    gbx.end_bar(xb, rfx)
    gbx.end_bar(zb, rfx)
    gbx.end_bar(yb, rfx)
    assert max_x == 26
    for xv, zv, yv in itertools.product((0, 1), repeat=3):
        val, _ = solve_csp_rc2(gbx, {xb: xv, zb: zv, yb: yv})
        if yv == (xv ^ zv):
            assert val == 26
        else:
            assert val <= 25

    # 3c. Verify 4-row swap_03 across all 16 boundary states + compiled interval graph!
    gbs = GridBuilder(4)
    a0 = gbs.new_bar(0, 0)
    b0 = gbs.new_bar(3, 0)
    c0, d0, max_s = gbs.swap_03(0, a0, b0, 1)
    rfs = gbs.next_c + 3
    if (rfs & 1) == 0:
        rfs += 1
    gbs.end_bar(c0, rfs)
    gbs.end_bar(d0, rfs)
    assert max_s == 94
    # Structural invariants on bars and gates
    for r in range(4):
        rbars = sorted([b for b in gbs.bars if b["row"] == r], key=lambda x: x["L"])
        for idx in range(len(rbars) - 1):
            assert rbars[idx + 1]["L"] >= rbars[idx]["R"] + 3
    for g in gbs.gates:
        bu, bv = gbs.bars[int(g["u"])], gbs.bars[int(g["v"])]  # type: ignore[arg-type]
        cg = int(g["c"])  # type: ignore[arg-type]
        assert bu["L"] <= cg - 1 and cg + 2 <= bu["R"]
        assert bv["L"] <= cg - 1 and cg + 2 <= bv["R"]

    ivs, wts, tags, _ = compile_weighted_interval_graph(gbs, rfs, 2)
    for av, bv, cv, dv in itertools.product((0, 1), repeat=4):
        val, assign = solve_csp_rc2(gbs, {a0: av, b0: bv, c0: cv, d0: dv})
        if cv == bv and dv == av:
            assert val == 94
            chosen_ivs = []
            for iv, tag in zip(ivs, tags):
                if tag[0] in ("a", "u"):
                    chosen_ivs.append(iv)
                elif tag[0] == "s" and (int(tag[3]) & 1) == assign[int(tag[1])]:  # type: ignore[arg-type]
                    chosen_ivs.append(iv)
                elif tag[0] == "g":
                    g = gbs.gates[int(tag[1])]  # type: ignore[arg-type]
                    if assign[int(g["u"])] == tag[2] and assign[int(g["v"])] == tag[3]:  # type: ignore[arg-type]
                        chosen_ivs.append(iv)
            assert is_claw_free(chosen_ivs)
        else:
            assert val <= 93
    print("CHECK_4_LEMMA3_PASS: K4_XOR_16 + xor_03_to_2_exact(26) + swap_03_exact(94)_and_compiled")


def verify_lemma4_twin_perturbation() -> None:
    # Concrete intervals with shared endpoints, containments, and true twins
    base = [(0, 2), (2, 4), (1, 3), (0, 2), (5, 7), (4, 5)]
    weights = [3, 2, 4, 1, 2, 3]
    expanded = []
    for iv, w in zip(base, weights):
        for _ in range(w):
            expanded.append(iv)
    n_tot = len(expanded)
    d_scale = 2 * n_tot + 2
    perturbed = [(d_scale * l - (t + 1), d_scale * r + (t + 1)) for t, (l, r) in enumerate(expanded)]
    # All 2*n_tot endpoints strictly distinct!
    all_pts = [p for iv in perturbed for p in iv]
    assert len(set(all_pts)) == 2 * n_tot
    # Exact adjacency preservation!
    for i in range(n_tot):
        for j in range(i + 1, n_tot):
            assert intervals_intersect(expanded[i], expanded[j]) == intervals_intersect(
                perturbed[i], perturbed[j]
            )
    print(f"CHECK_5_LEMMA4_PASS: twin_perturbation_exact(n={n_tot}, distinct_pts={2 * n_tot})")


def reduce_is_to_grid(
    n_h: int, edges_h: list[tuple[int, int]]
) -> tuple[GridBuilder, int, int]:
    w_hard = n_h + 1
    gb = GridBuilder(3 * n_h - 2)
    slot_var = list(range(n_h))
    slot_bar = [gb.new_bar(3 * s, 0) for s in range(n_h)]
    max_hard = 0
    for u, v in edges_h:
        su, sv = slot_var.index(u), slot_var.index(v)
        if su > sv:
            su, sv = sv, su
        while su < sv - 1:
            bl, br, bon = gb.swap_03(3 * su, slot_bar[su], slot_bar[su + 1], w_hard)
            slot_bar[su], slot_bar[su + 1] = bl, br
            slot_var[su], slot_var[su + 1] = slot_var[su + 1], slot_var[su]
            max_hard += bon
            su += 1
        max_hard += gb.add_nand_03(3 * su, slot_bar[su], slot_bar[su + 1], w_hard)
    rf = gb.next_c + 3
    if (rf & 1) == 0:
        rf += 1
    for s in range(n_h):
        gb.bars[slot_bar[s]]["unary_1"] = 1
        gb.end_bar(slot_bar[s], rf)
    return gb, rf, max_hard


def exact_alpha(n_h: int, edges_h: list[tuple[int, int]]) -> int:
    best = 0
    for mask in range(1 << n_h):
        if all(not (((mask >> u) & 1) and ((mask >> v) & 1)) for u, v in edges_h):
            best = max(best, mask.bit_count())
    return best


def verify_end_to_end_reduction() -> None:
    # 6a. BLIND UNCONSTRAINED RC2 optimality proof directly on the compiled interval graphs!
    blind_cases = [
        ("2K1", 2, []),
        ("K2", 2, [(0, 1)]),
        ("P3", 3, [(0, 1), (1, 2)]),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)]),
    ]
    blind_summary = []
    for name, n_h, edges_h in blind_cases:
        alpha = exact_alpha(n_h, edges_h)
        gb, rf, mh = reduce_is_to_grid(n_h, edges_h)
        ivs, wts, _, base_w = compile_weighted_interval_graph(gb, rf, n_h)
        opt_w, chosen, iters, cuts = solve_exact_rc2_mwcf(ivs, wts)
        assert opt_w == base_w + mh + alpha, f"{name}: {opt_w} != {base_w + mh + alpha}"
        assert is_claw_free([ivs[idx] for idx in chosen])
        blind_summary.append(f"{name}(ivs={len(ivs)},alpha={alpha},cuts={cuts})")

    # 6b. Larger graphs (C4, K4-e, K4): exact 2-CSP RC2 + compiled claw-free witness check
    larger_cases = [
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("K4-e", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
    ]
    larger_summary = []
    for name, n_h, edges_h in larger_cases:
        alpha = exact_alpha(n_h, edges_h)
        gb, rf, mh = reduce_is_to_grid(n_h, edges_h)
        csp_val, assign = solve_csp_rc2(gb)
        assert csp_val == mh + alpha
        ivs, wts, tags, base_w = compile_weighted_interval_graph(gb, rf, n_h)
        chosen_ivs = []
        chosen_w = 0
        for iv, w, tag in zip(ivs, wts, tags):
            keep = False
            if tag[0] in ("a", "u"):
                keep = True
            elif tag[0] == "s" and (int(tag[3]) & 1) == assign[int(tag[1])]:  # type: ignore[arg-type]
                keep = True
            elif tag[0] == "g":
                g = gb.gates[int(tag[1])]  # type: ignore[arg-type]
                if assign[int(g["u"])] == tag[2] and assign[int(g["v"])] == tag[3]:  # type: ignore[arg-type]
                    keep = True
            if keep:
                chosen_ivs.append(iv)
                chosen_w += w
        assert chosen_w == base_w + mh + alpha
        assert is_claw_free(chosen_ivs)
        larger_summary.append(f"{name}(ivs={len(ivs)},alpha={alpha})")

    print("CHECK_6_END_TO_END_PASS: blind_RC2=[" + ", ".join(blind_summary) + "] + larger=[" + ", ".join(larger_summary) + "]")


def main() -> None:
    assert_ast_zero_float_and_zero_div()
    print("CHECK_1_AST_ZERO_FLOAT_AND_ZERO_DIV_PASS")
    verify_lemma1_wire_grid()
    verify_lemma2_gate_intervals()
    verify_lemma3_xor_and_swap()
    verify_lemma4_twin_perturbation()
    verify_end_to_end_reduction()
    print("ALL_GROSHAUS_DMTCS533_PROB7_CHECKS_PASSED")


if __name__ == "__main__":
    main()
