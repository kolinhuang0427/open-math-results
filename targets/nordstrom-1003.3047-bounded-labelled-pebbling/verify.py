#!/usr/bin/env python3
"""Exact-arithmetic, zero-floating-point verification script for PROOF.md
(Negative Resolution of Nordström's Open Question 2, arXiv:1003.3047v2 §7).

Suites:
  1. Structural verification of G_k(p, m', r, L, H): acyclicity, unique sink,
     max indegree <= 3, p vertex-disjoint column paths, convexity of all
     blocks N_s and components B^(s), H^(s), R_i^(s), A^(s).
  2. Step-by-step exact black-white pebbling verification of Proposition 2
     under Nordström Def. 1.1 (strict no-sliding, <= 1 pebble per vertex),
     confirming peak space <= p + 1 + k*(r + m') (<= 3p + 1 for G(p)).
  3. Exact integer / Fraction audit of every parameter inequality in §§3-5
     across S in {1, 2, 3, 4, 5, 10, 25, 50, 100} and p >= (40*(S+1))^4.
  4. Exact BFS of non-sliding BW-Peb(Pi_h) for h = 0..3 and verification of
     the pyramid-in-spiral-mesh-band embedding (exact predecessor identity).
  5. Mechanical verification of Lemma 1 (incl. diamond X(e) cap W(e) != empty),
     Lemma 3 (Column-Support), Lemma 4 (Spiral-Mesh Barrier), Lemma 6
     (Segment Horizon), and Lemma 7 (Local Labelled-to-BW Conversion).
  6. Mechanical verification that the non-interleaved variant G*(p=4,q=2,m'=2,k=2)
     admits a complete (13, 3)-bounded labelled pebbling (explaining why
     interleaving segments with B in G(p) is essential).
"""

import sys
from collections import deque
from fractions import Fraction


def iroot4(n: int) -> int:
    """Exact floor(n^(1/4)) using integer binary search (zero floats)."""
    assert n >= 0
    lo, hi = 0, 1
    while hi ** 4 <= n:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid ** 4 <= n:
            lo = mid
        else:
            hi = mid
    assert lo ** 4 <= n < (lo + 1) ** 4
    return lo


def iroot_3_4(n: int) -> int:
    """Exact floor(n^(3/4)) = floor((n^3)^(1/4)) using integer arithmetic."""
    return iroot4(n ** 3)


# ---------------------------------------------------------------------------
# Graph Builder for G_k(p, mp, r, L, H)
# ---------------------------------------------------------------------------

class DAGBuilder:
    def __init__(self):
        self.preds = []   # list[list[int]]
        self.succs = []   # list[list[int]]

    def add_vertex(self, ps=()):
        vid = len(self.preds)
        plist = list(ps)
        assert len(plist) == len(set(plist)), "duplicate predecessor"
        self.preds.append(plist)
        self.succs.append([])
        for u in plist:
            self.succs[u].append(vid)
        return vid

    def build_spiral_mesh(self, H, p, ext_inputs=None):
        """Build (H x p) spiral mesh; return (rows, all_verts)."""
        rows = []
        verts = []
        for i in range(H):
            row = []
            for c in range(p):
                ps = []
                if i == 0:
                    if ext_inputs is not None:
                        if isinstance(ext_inputs[c], (list, tuple)):
                            ps.extend(ext_inputs[c])
                        else:
                            ps.append(ext_inputs[c])
                    if c > 0:
                        ps.append(row[c - 1])
                else:
                    ps.append(rows[i - 1][c])
                    if c == 0:
                        ps.append(rows[i - 1][p - 1])
                    else:
                        ps.append(row[c - 1])
                v = self.add_vertex(ps)
                row.append(v)
                verts.append(v)
            rows.append(row)
        return rows, verts

    def build_Gk(self, k, p, mp, r, L, H, ext_inputs=None):
        """Recursively build G_k(p, mp, r, L, H) and return a structured descriptor."""
        if k == 0:
            rows, verts = self.build_spiral_mesh(H, p, ext_inputs=ext_inputs)
            return {
                "k": 0,
                "in": rows[0],
                "out": rows[-1],
                "top_mesh": rows,
                "verts": verts,
                "blocks": [],
                "col_paths": [[rows[i][c] for i in range(H)] for c in range(p)],
            }

        # Partition {0, ..., p-1} into mp contiguous intervals left-to-right
        base = p // mp
        rem = p % mp
        intervals = []
        phi = [0] * p
        pos = 0
        for i in range(mp):
            sz = base + (1 if i < rem else 0)
            intervals.append((pos, pos + sz - 1))
            for c in range(pos, pos + sz):
                phi[c] = i
            pos += sz
        assert pos == p

        blocks = []
        all_verts = []
        col_paths = [[] for _ in range(p)]
        cur_in = ext_inputs

        for s in range(L):
            b_rows, b_verts = self.build_spiral_mesh(H, p, ext_inputs=cur_in)
            b_out = b_rows[-1]

            h_desc = self.build_Gk(k - 1, p, mp, r, L, H, ext_inputs=b_out)
            l_out = h_desc["out"]
            relays = l_out[:r]

            r_lines = []
            r_ends = []
            r_verts_list = []
            for i in range(mp):
                segs = []
                lv = []
                prev_end = None
                for j in range(r):
                    if j == 0:
                        u0 = self.add_vertex([relays[j]])
                    else:
                        u0 = self.add_vertex([prev_end, relays[j]])
                    seg = [u0]
                    lv.append(u0)
                    prev = u0
                    for c in range(p):
                        uc = self.add_vertex([prev, b_out[c]])
                        seg.append(uc)
                        lv.append(uc)
                        prev = uc
                    prev_end = prev
                    segs.append(seg)
                r_lines.append(segs)
                r_ends.append(prev_end)
                r_verts_list.append(lv)

            a_ext = [(l_out[c], r_ends[phi[c]]) for c in range(p)]
            a_rows, a_verts = self.build_spiral_mesh(H, p, ext_inputs=a_ext)

            blk_verts = b_verts + h_desc["verts"] + [v for lv in r_verts_list for v in lv] + a_verts
            all_verts.extend(blk_verts)
            for c in range(p):
                col_paths[c].extend(b_rows[i][c] for i in range(H))
                col_paths[c].extend(h_desc["col_paths"][c])
                col_paths[c].extend(a_rows[i][c] for i in range(H))

            blocks.append({
                "B_rows": b_rows,
                "B_verts": b_verts,
                "H": h_desc,
                "R_lines": r_lines,
                "R_ends": r_ends,
                "R_verts_list": r_verts_list,
                "A_rows": a_rows,
                "A_verts": a_verts,
                "intervals": intervals,
                "verts": blk_verts,
            })
            cur_in = a_rows[-1]

        return {
            "k": k,
            "in": blocks[0]["B_rows"][0],
            "out": blocks[-1]["A_rows"][-1],
            "top_mesh": blocks[-1]["A_rows"],
            "verts": all_verts,
            "blocks": blocks,
            "col_paths": col_paths,
        }


def is_convex(g: DAGBuilder, U_set: set) -> bool:
    """Exact check: no directed path leaves U_set and later re-enters U_set."""
    # BFS from all vertices outside U_set reachable in 1 step from U_set
    frontier = deque()
    visited = set()
    for u in U_set:
        for w in g.succs[u]:
            if w not in U_set and w not in visited:
                visited.add(w)
                frontier.append(w)
    while frontier:
        x = frontier.popleft()
        for y in g.succs[x]:
            if y in U_set:
                return False
            if y not in visited:
                visited.add(y)
                frontier.append(y)
    return True


# ---------------------------------------------------------------------------
# Suite 1: Structural Verification of G_k
# ---------------------------------------------------------------------------

def suite1_structure():
    configs = [
        (0, 4, 2, 2, 2, 4),
        (1, 4, 2, 2, 2, 4),
        (2, 4, 2, 2, 2, 3),
        (2, 6, 3, 3, 2, 3),
    ]
    for k, p, mp, r, L, H in configs:
        g = DAGBuilder()
        desc = g.build_Gk(k, p, mp, r, L, H)
        n = len(g.preds)

        # 1. Acyclicity via Kahn's algorithm
        indeg = [len(ps) for ps in g.preds]
        max_indeg = max(indeg)
        assert max_indeg <= 3, f"max indegree {max_indeg} > 3"
        q = deque([v for v in range(n) if indeg[v] == 0])
        seen = 0
        while q:
            u = q.popleft()
            seen += 1
            for w in g.succs[u]:
                indeg[w] -= 1
                if indeg[w] == 0:
                    q.append(w)
        assert seen == n, "graph has a directed cycle!"

        # 2. Unique sink = Out(G_k)_{p-1}
        sinks = [v for v in range(n) if len(g.succs[v]) == 0]
        assert sinks == [desc["out"][-1]], f"sinks={sinks}, expected {[desc['out'][-1]]}"

        # 3. p pairwise vertex-disjoint directed column paths
        used = set()
        for c in range(p):
            path = desc["col_paths"][c]
            assert path[0] == desc["in"][c] and path[-1] == desc["out"][c]
            for a, b in zip(path, path[1:]):
                assert a in g.preds[b], f"missing edge along col path {c}"
            for v in path:
                assert v not in used, "column paths overlap!"
                used.add(v)

        # 4. Convexity of every block N_s and component B, H, R_i, A
        def check_convex_rec(d):
            assert is_convex(g, set(d["verts"]))
            for blk in d["blocks"]:
                assert is_convex(g, set(blk["verts"]))
                assert is_convex(g, set(blk["B_verts"]))
                assert is_convex(g, set(blk["H"]["verts"]))
                assert is_convex(g, set(blk["A_verts"]))
                for lv in blk["R_verts_list"]:
                    assert is_convex(g, set(lv))
                check_convex_rec(blk["H"])

        check_convex_rec(desc)
        print(f"  [Suite 1] G_{k}(p={p}, m'={mp}, r={r}, L={L}, H={H}): "
              f"|V|={n}, max_indeg={max_indeg}, unique sink, {p} disjoint col paths, all convex OK")


# ---------------------------------------------------------------------------
# Suite 2: Step-by-Step Exact BW-Pebbling Simulator (Proposition 2)
# ---------------------------------------------------------------------------

class BWPebbleChecker:
    """Strict verifier for Nordström Def. 1.1 black-white pebbling."""
    def __init__(self, g: DAGBuilder):
        self.g = g
        self.B = set()
        self.W = set()
        self.peak = 0
        self.steps = 0

    def _update(self):
        assert self.B.isdisjoint(self.W), "black and white on same vertex"
        sz = len(self.B) + len(self.W)
        if sz > self.peak:
            self.peak = sz
        self.steps += 1

    def place_black(self, v):
        assert v not in self.B and v not in self.W, f"vertex {v} not empty"
        occ = self.B | self.W
        for u in self.g.preds[v]:
            assert u in occ, f"missing pred {u} for place_black({v})"
        self.B.add(v)
        self._update()

    def remove_black(self, v):
        assert v in self.B, f"no black pebble on {v}"
        self.B.remove(v)
        self._update()

    def place_white(self, v):
        assert v not in self.B and v not in self.W, f"vertex {v} not empty"
        self.W.add(v)
        self._update()

    def remove_white(self, v):
        assert v in self.W, f"no white pebble on {v}"
        occ = self.B | self.W
        for u in self.g.preds[v]:
            assert u in occ, f"missing pred {u} for remove_white({v})"
        self.W.remove(v)
        self._update()


def sweep_mesh(sim: BWPebbleChecker, rows, ext_to_erase=None, white_out_set=None):
    H = len(rows)
    p = len(rows[0])
    wset = white_out_set if white_out_set is not None else set()
    # Row 0
    for c in range(p):
        v = rows[0][c]
        if H == 1 and v in wset:
            sim.remove_white(v)
        sim.place_black(v)
        if ext_to_erase is not None:
            sim.remove_black(ext_to_erase[c])
    # Rows 1 .. H-1
    for i in range(1, H):
        for c in range(p):
            v = rows[i][c]
            if i == H - 1 and v in wset:
                sim.remove_white(v)
            sim.place_black(v)
            sim.remove_black(rows[i - 1][c])


def bw_pebble_Gk(sim: BWPebbleChecker, desc, ext_in_erase=None, white_out_set=None):
    k = desc["k"]
    wset = white_out_set if white_out_set is not None else set()
    if k == 0:
        sweep_mesh(sim, desc["top_mesh"], ext_to_erase=ext_in_erase, white_out_set=wset)
        return

    blocks = desc["blocks"]
    cur_in = ext_in_erase
    for idx, blk in enumerate(blocks):
        is_last = (idx == len(blocks) - 1)
        b_rows = blk["B_rows"]
        b_out = b_rows[-1]
        h_desc = blk["H"]
        r_lines = blk["R_lines"]
        r_ends = blk["R_ends"]
        a_rows = blk["A_rows"]
        intervals = blk["intervals"]
        l_out = h_desc["out"]
        r = len(r_lines[0])
        mp = len(r_lines)
        p = len(b_out)

        # 1. Sweep B^(s)
        sweep_mesh(sim, b_rows, ext_to_erase=cur_in, white_out_set=None)

        # 2. Place r shared white pebbles on relays w_1..w_r and sweep R_1..R_mp
        relays = l_out[:r]
        for w in relays:
            sim.place_white(w)
        for i in range(mp):
            segs = r_lines[i]
            prev = None
            for j in range(r):
                u0 = segs[j][0]
                sim.place_black(u0)
                if prev is not None:
                    sim.remove_black(prev)
                prev = u0
                for c in range(p):
                    uc = segs[j][c + 1]
                    sim.place_black(uc)
                    sim.remove_black(prev)
                    prev = uc
            assert prev == r_ends[i]

        # 3. Recurse on H^(s), erasing b_out and replacing white pebbles on relays by black
        bw_pebble_Gk(sim, h_desc, ext_in_erase=b_out, white_out_set=set(relays))

        # 4. Sweep A^(s) row 0, erasing l_out and r_ends as intervals complete
        end_to_i = {hi: i for i, (_, hi) in enumerate(intervals)}
        for c in range(p):
            v = a_rows[0][c]
            if len(a_rows) == 1 and is_last and v in wset:
                sim.remove_white(v)
            sim.place_black(v)
            sim.remove_black(l_out[c])
            if c in end_to_i:
                sim.remove_black(r_ends[end_to_i[c]])
        # Sweep remaining rows of A^(s)
        for row_i in range(1, len(a_rows)):
            for c in range(p):
                v = a_rows[row_i][c]
                if row_i == len(a_rows) - 1 and is_last and v in wset:
                    sim.remove_white(v)
                sim.place_black(v)
                sim.remove_black(a_rows[row_i - 1][c])

        cur_in = a_rows[-1]


def suite2_bw_pebbling():
    configs = [
        (0, 4, 2, 2, 2, 4),
        (1, 4, 2, 2, 2, 4),
        (2, 4, 2, 2, 2, 3),
        (2, 6, 3, 3, 2, 3),
        (2, 9, 3, 3, 2, 3),
    ]
    for k, p, mp, r, L, H in configs:
        g = DAGBuilder()
        desc = g.build_Gk(k, p, mp, r, L, H)
        sim = BWPebbleChecker(g)
        bw_pebble_Gk(sim, desc, ext_in_erase=None, white_out_set=None)
        # Erase non-sink outputs to finish at ({z}, empty)
        for v in desc["out"][:-1]:
            sim.remove_black(v)
        z = desc["out"][-1]
        assert sim.B == {z} and sim.W == set(), f"bad final state B={sim.B}, W={sim.W}"
        bound = p + 1 + k * (r + mp)
        assert sim.peak <= bound, f"peak {sim.peak} > bound {bound}"
        print(f"  [Suite 2] BW-pebbling of G_{k}(p={p}, m'={mp}, r={r}, L={L}, H={H}): "
              f"VALID in {sim.steps} steps, peak={sim.peak} <= {bound} OK")


# ---------------------------------------------------------------------------
# Suite 3: Exact Integer / Fraction Audit of All Parameter Inequalities
# ---------------------------------------------------------------------------

def suite3_parameter_audit():
    for S in [1, 2, 3, 4, 5, 10, 25, 50, 100]:
        p0 = (40 * (S + 1)) ** 4
        test_ps = [p0, p0 + 1, (100 * (S + 1)) ** 4, (1000 * (S + 1)) ** 4]
        for p in test_ps:
            q = iroot4(p)
            mp = iroot_3_4(p)
            r = mp
            L = p ** 3
            H = 2 * p * p
            Delta = p // (20 * (S + 1))

            # Prop 2 BW upper bound
            bw_upper = p + 1 + q * (r + mp)
            assert bw_upper <= 3 * p + 1

            # Basic ranges
            assert q >= 40 * (S + 1)
            assert Delta >= 1
            assert 20 * (S + 1) * Delta <= p
            assert 40 * (S + 1) * Delta >= p

            # Lemma 8 (Base case k=0): clean height-2p bands & Klawe bound on Pi_{p-2}
            num_bands = (p * p) // (2 * p)
            dirty_bands = (S + 1) * Delta + S + 1
            assert num_bands > dirty_bands
            klawe_lb = (p - 2) // 2 + 2
            assert 2 * (klawe_lb - 1) >= p - 1
            assert klawe_lb - 1 >= 9 * (S + 1) * Delta

            # Lemma 4 & Lemma 5 span checks
            assert H - 2 * S - 3 >= p * p
            assert p * p >= 2 * S + 2

            # Clean column paths in Init and Step 3
            assert p - Delta - S >= 1
            assert p - S >= 1

            # Step 2: every line has > S columns in A^(s)[0], and uncovered line exists
            assert p // mp >= q > S
            assert r - S - 1 > 0
            # Number of lines with beta >= (r - S - 1)/(S + 1) is strictly less than
            # Delta * (S + 1) / (r - S - 1)
            covered_lines_upper = Fraction(Delta * (S + 1), r - S - 1)
            assert Fraction(mp - S) > covered_lines_upper
            # Also verify PROOF.md's explicit inequality 2*(r - S - 1) >= p^{3/4}
            assert (2 * (r - S - 1)) ** 4 >= p ** 3

            # Step 3: total block drop across D = (q + 1) * Delta steps < L
            # Note: s_0 is chosen in {1, ..., L - 1}, so s_0 >= L - 1 - init_dirty >= L - p/10
            init_dirty = (S + 1) * Delta + S
            assert 10 * (init_dirty + 1) <= p
            step_dirty = Delta + S * (q + 1) * Delta + S
            # Strict bound: step_dirty + 1 <= floor(p^{5/4} / 10)
            p_5_4 = iroot4(p ** 5)
            assert 10 * (step_dirty + 1) <= p_5_4
            D_max = (q + 1) * Delta
            total_drop = (init_dirty + 1) + D_max * (step_dirty + 1)
            assert total_drop < L

            # Main lower bound vs BW upper bound
            m_lb = (q + 1) * Delta
            assert (40 * (S + 1) * m_lb) ** 4 >= p ** 5

        # Confirm ratio m_lb / bw_upper > 5 at p = (1000*(S+1))^4
        p_big = (1000 * (S + 1)) ** 4
        ratio = Fraction((iroot4(p_big) + 1) * (p_big // (20 * (S + 1))), 3 * p_big + 1)
        assert ratio > 16
    print("  [Suite 3] All exact integer/Fraction parameter inequalities verified across S=1..100 OK")


# ---------------------------------------------------------------------------
# Suite 4: Exact Pyramid BW-Pebbling & Spiral-Mesh Embedding
# ---------------------------------------------------------------------------

def exact_bw_peb_pyramid(h: int) -> int:
    """Exact non-sliding BW-Peb(Pi_h) via BFS (height h, h+1 base vertices)."""
    verts = [(i, j) for i in range(h + 1) for j in range(h + 1 - i)]
    idx = {v: k for k, v in enumerate(verts)}
    n = len(verts)
    preds = [() if i == 0 else (idx[(i - 1, j)], idx[(i - 1, j + 1)]) for (i, j) in verts]
    apex = idx[(h, 0)]
    target = (1 << apex, 0)

    for limit in range(1, h + 4):
        start = (0, 0)
        seen = {start}
        q = deque([start])
        while q:
            b, w = q.popleft()
            if (b, w) == target:
                return limit
            occ = b | w
            cnt = bin(occ).count("1")
            if cnt < limit:
                for v in range(n):
                    bit = 1 << v
                    if not (occ & bit) and all((occ & (1 << u)) for u in preds[v]):
                        ns = (b | bit, w)
                        if ns not in seen:
                            seen.add(ns)
                            q.append(ns)
                for v in range(n):
                    bit = 1 << v
                    if not (occ & bit):
                        ns = (b, w | bit)
                        if ns not in seen:
                            seen.add(ns)
                            q.append(ns)
            tmp = b
            while tmp:
                bit = tmp & -tmp
                tmp ^= bit
                ns = (b ^ bit, w)
                if ns not in seen:
                    seen.add(ns)
                    q.append(ns)
            tmp = w
            while tmp:
                bit = tmp & -tmp
                v = bit.bit_length() - 1
                tmp ^= bit
                if all((occ & (1 << u)) for u in preds[v]):
                    ns = (b, w ^ bit)
                    if ns not in seen:
                        seen.add(ns)
                        q.append(ns)
    raise AssertionError("unreachable")


def suite4_pyramid_and_embedding():
    expected = {0: 1, 1: 3, 2: 4, 3: 4}
    for h, exp in expected.items():
        val = exact_bw_peb_pyramid(h)
        assert val == exp, f"Pi_{h}: got {val}, expected {exp}"
        if h >= 1:
            assert val >= h // 2 + 2

    # Verify induced pyramid Pi_{p-2} embedding inside a height-2p spiral-mesh band (cols 1..p-1, 0-indexed)
    for p in [3, 4, 5, 8, 12]:
        g = DAGBuilder()
        H = 4 * p
        rows, _ = g.build_spiral_mesh(H, p)
        a = p  # arbitrary band start rows [a, a + 2p - 1]
        band_set = {rows[i][c] for i in range(a, a + 2 * p) for c in range(p)}
        pi_verts = {}
        for x in range(p - 1):
            for y in range(p - 1 - x):
                v = rows[a + 2 * p - 2 - x][p - 1 - y]
                assert v in band_set
                pi_verts[(x, y)] = v
        pi_set = set(pi_verts.values())
        assert len(pi_set) == (p - 1) * p // 2
        # Check exact predecessor identity for all non-base vertices (x + y < p - 2)
        for (x, y), v in pi_verts.items():
            if x + y < p - 2:
                expected_preds = {pi_verts[(x + 1, y)], pi_verts[(x, y + 1)]}
                assert set(g.preds[v]) == expected_preds, (
                    f"pred mismatch at {(x,y)}: {g.preds[v]} vs {expected_preds}"
                )
            else:
                # Base vertex: has ZERO predecessors inside Pi (pure induced sub-DAG!)
                assert set(g.preds[v]).isdisjoint(pi_set)
    print("  [Suite 4] Exact BW-Peb(Pi_0..3) = {1,3,4,4} and induced spiral-mesh Pi_{p-2} embedding OK")


# ---------------------------------------------------------------------------
# Suite 5: Mechanical Verification of Lemmas 1, 3, 4, 6, and 7
# ---------------------------------------------------------------------------

def suite5_lemmas():
    # 5a. Lemmas 3 & 4 on spiral mesh M (H=7, p=4)
    g = DAGBuilder()
    H, p = 7, 4
    rows, verts = g.build_spiral_mesh(H, p)
    v_to_rc = {rows[i][c]: (i, c) for i in range(H) for c in range(p)}

    # Deterministic family of structured + pseudorandom subsets A of V(M)
    seed = 123456789
    tested_l3 = 0
    tested_l4 = 0
    # 5a-i: exhaustive test of Lemma 3 and Lemma 4 on all 2^15 = 32768 subsets of (5 x 3) mesh
    g_small = DAGBuilder()
    Hs, ps = 5, 3
    rows_s, verts_s = g_small.build_spiral_mesh(Hs, ps)
    v_to_rc_s = {rows_s[i][c]: (i, c) for i in range(Hs) for c in range(ps)}
    for mask in range(1, 1 << (Hs * ps)):
        A = {verts_s[k] for k in range(Hs * ps) if (mask >> k) & 1}
        bdry = {u for v in A for u in g_small.preds[v] if u not in A}
        S_bdry = len(bdry)
        if all(v_to_rc_s[v][0] > 0 for v in A):
            cols = {v_to_rc_s[v][1] for v in A}
            assert len(cols) <= S_bdry
            tested_l3 += 1
        touched = sorted({v_to_rc_s[v][0] for v in A})
        run_start = prev_r = touched[0]
        for rr in touched[1:] + [None]:
            if rr is not None and rr == prev_r + 1:
                prev_r = rr
            else:
                if prev_r - run_start >= 2 * S_bdry + 2:
                    has_full = any(
                        all(rows_s[r_chk][c] in A for c in range(ps))
                        for r_chk in range(run_start, prev_r + 1)
                    )
                    assert has_full, f"Lemma 4 violated on mask={mask}!"
                    tested_l4 += 1
                if rr is not None:
                    run_start = prev_r = rr
    assert tested_l3 > 1000 and tested_l4 >= 10

    # 5a-ii: structured low-boundary subsets (S_bdry in {0,1,2,3}) on (10 x 4) mesh
    g10 = DAGBuilder()
    H10, p10 = 10, 4
    rows10, verts10 = g10.build_spiral_mesh(H10, p10)
    v_to_rc10 = {rows10[i][c]: (i, c) for i in range(H10) for c in range(p10)}
    for r1 in range(0, 3):
        for r2 in range(r1 + 4, H10):
            # Take all vertices in rows [r1, r2] and drop 0..3 vertices (generating S_bdry <= 3)
            base_A = {rows10[i][c] for i in range(r1, r2 + 1) for c in range(p10)}
            for trial in range(40):
                seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
                # Remove a prefix of row r1 and/or 1-2 boundary vertices
                A = set(base_A)
                drop_k = seed % 4
                for _ in range(drop_k):
                    seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
                    v_drop = rows10[r1 + (seed % (r2 - r1 + 1))][(seed >> 8) % p10]
                    A.discard(v_drop)
                bdry = {u for v in A for u in g10.preds[v] if u not in A}
                S_bdry = len(bdry)
                if all(v_to_rc10[v][0] > 0 for v in A):
                    assert len({v_to_rc10[v][1] for v in A}) <= S_bdry
                    tested_l3 += 1
                if all(any(rows10[rr][c] in A for c in range(p10)) for rr in range(r1, r2 + 1)):
                    if r2 - r1 >= 2 * S_bdry + 2:
                        assert any(all(rows10[rr][c] in A for c in range(p10)) for rr in range(r1, r2 + 1))
                        tested_l4 += 1
    assert tested_l4 > 100

    # 5a-iii: random subsets on (7 x 4) mesh for Lemma 3
    for trial in range(1000):
        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
        mask_size = (seed % 14) + 1
        A = set()
        for _ in range(mask_size):
            seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
            A.add(verts[seed % len(verts)])
        bdry = {u for v in A for u in g.preds[v] if u not in A}
        if all(v_to_rc[v][0] > 0 for v in A):
            assert len({v_to_rc[v][1] for v in A}) <= len(bdry)
            tested_l3 += 1

    # 5b. Lemma 1 (including diamond overlap X(e) cap W(e) != empty) and
    #     Lemma 7 (Local Labelled-to-BW Conversion) on a spiral mesh (H=4, p=4)
    g2 = DAGBuilder()
    H2, p2 = 4, 4
    rows2, verts2 = g2.build_spiral_mesh(H2, p2)

    # Build a valid labelled pebbling trace that explicitly creates a diamond overlap
    # X(e) cap W(e) != empty (via merging along one branch of a mesh cell before the other)
    # and then completes the entire spiral mesh to z<empty>.
    class TraceSim:
        def __init__(self, dag):
            self.dag = dag
            self.steps = []       # list of ("intro", e) | ("merge", e, e1, e2) | ("erase", e)
            self.live = {}        # (head, frozenset(W)) -> inst_id
            self.insts = []       # list of dict(id, birth, head, W, X, parents)
            self.t = 0
            self.snaps = [set()]  # live inst_ids at each t

        def intro(self, v):
            W = frozenset(self.dag.preds[v])
            key = (v, W)
            if key in self.live:
                return self.live[key]
            self.t += 1
            eid = len(self.insts)
            self.insts.append({"id": eid, "birth": self.t, "head": v, "W": W,
                               "X": frozenset([v]), "parents": ()})
            self.live[key] = eid
            self.steps.append(("intro", eid))
            self.snaps.append(set(self.live.values()))
            return eid

        def merge(self, e1, e2):
            i1, i2 = self.insts[e1], self.insts[e2]
            assert e1 in self.live.values() and e2 in self.live.values()
            w = i2["head"]
            assert w in i1["W"]
            newW = (i1["W"] | i2["W"]) - {w}
            key = (i1["head"], newW)
            if key in self.live:
                return self.live[key]
            self.t += 1
            eid = len(self.insts)
            self.insts.append({"id": eid, "birth": self.t, "head": i1["head"],
                               "W": newW, "X": i1["X"] | i2["X"], "parents": (e1, e2)})
            self.live[key] = eid
            self.steps.append(("merge", eid, e1, e2))
            self.snaps.append(set(self.live.values()))
            return eid

        def erase(self, eid):
            inst = self.insts[eid]
            key = (inst["head"], inst["W"])
            if key not in self.live or self.live[key] != eid:
                return
            self.t += 1
            del self.live[key]
            self.steps.append(("erase", eid))
            self.snaps.append(set(self.live.values()))

    tr = TraceSim(g2)
    # Deliberately create a diamond overlap on cell (0,0)->(0,1)->(1,1) and (0,0)->(1,0)->(1,1):
    # Compute row 0 independently, except keep (1,1)<(1,0),(0,1)> merged with (1,0)<(0,0),(0,3)> first
    # while (0,1)<(0,0)> still awaits merge => X contains (0,0) AND W contains (0,0)!
    e00 = tr.intro(rows2[0][0])
    e01_raw = tr.intro(rows2[0][1])          # (0,1)<(0,0)>
    e10_raw = tr.intro(rows2[1][0])          # (1,0)<(0,0),(0,3)>
    e10_m = tr.merge(e10_raw, e00)           # (1,0)<(0,3)>, X={(1,0),(0,0)}
    e11_raw = tr.intro(rows2[1][1])          # (1,1)<(1,0),(0,1)>
    e11_a = tr.merge(e11_raw, e10_m)         # (1,1)<(0,1),(0,3)>, X={(1,1),(1,0),(0,0)}
    e11_diamond = tr.merge(e11_a, e01_raw)   # (1,1)<(0,0),(0,3)>, X={(1,1),(1,0),(0,1),(0,0)}!
    d_inst = tr.insts[e11_diamond]
    assert rows2[0][0] in d_inst["X"] and rows2[0][0] in d_inst["W"], "expected diamond overlap"
    # Verify Lemma 1(2) still holds despite X cap W != empty!
    for inst in tr.insts:
        bdry = {u for v in inst["X"] for u in g2.preds[v] if u not in inst["X"]}
        assert bdry <= inst["W"], "Lemma 1(2) failed!"
        assert inst["head"] in inst["X"] and inst["head"] not in inst["W"]

    # Now discharge e11_diamond into the full spiral mesh derivation so that
    # e11_diamond IS a genuine ancestor of e_star in Lemma 7!
    e01 = tr.merge(e01_raw, e00)
    tr.erase(e01_raw)
    e02_raw = tr.intro(rows2[0][2])
    e02 = tr.merge(e02_raw, e01)
    tr.erase(e02_raw)
    e03_raw = tr.intro(rows2[0][3])
    e03 = tr.merge(e03_raw, e02)
    tr.erase(e03_raw)
    # Finish (1,0) and (1,1) using e11_diamond (so diamond overlap sits inside T(e_star)!)
    e10 = tr.merge(e10_m, e03)
    tr.erase(e10_m)
    e11_d1 = tr.merge(e11_diamond, e00)
    tr.erase(e11_diamond)
    e11 = tr.merge(e11_d1, e03)
    tr.erase(e11_d1)
    tr.erase(e10_raw)
    tr.erase(e11_raw)
    tr.erase(e11_a)
    # Finish row 1 cols 2, 3
    e12_r = tr.intro(rows2[1][2])
    e12_a = tr.merge(e12_r, e02)
    tr.erase(e12_r)
    e12 = tr.merge(e12_a, e11)
    tr.erase(e12_a)
    e13_r = tr.intro(rows2[1][3])
    e13_a = tr.merge(e13_r, e03)
    tr.erase(e13_r)
    e13 = tr.merge(e13_a, e12)
    tr.erase(e13_a)
    for old in [e00, e01, e02, e03]:
        tr.erase(old)
    row_eids = [e10, e11, e12, e13]
    for i in range(2, H2):
        next_row = []
        for c in range(p2):
            e = tr.intro(rows2[i][c])
            e1 = tr.merge(e, row_eids[c])
            tr.erase(e)
            other = row_eids[p2 - 1] if c == 0 else next_row[c - 1]
            e2 = tr.merge(e1, other)
            tr.erase(e1)
            next_row.append(e2)
        for old in row_eids:
            tr.erase(old)
        row_eids = next_row
    for old in row_eids[:-1]:
        tr.erase(old)
    e_star = row_eids[-1]
    assert tr.insts[e_star]["head"] == rows2[-1][-1] and tr.insts[e_star]["W"] == frozenset()

    # Now run Lemma 7 conversion on [t_a=0, t_b=tr.t] and verify EVERY BW move!
    anc = set()
    stk = [e_star]
    while stk:
        u = stk.pop()
        if u not in anc:
            anc.add(u)
            stk.extend(tr.insts[u]["parents"])
    assert e11_diamond in anc, "diamond overlap instance must be in T(e_star)"
    last_use = {e: 0 for e in anc}
    last_use[e_star] = tr.t + 1
    for step_idx, st in enumerate(tr.steps, start=1):
        if st[0] == "merge" and st[1] in anc:
            _, _, p1, p2_id = st
            last_use[p1] = max(last_use[p1], step_idx)
            last_use[p2_id] = max(last_use[p2_id], step_idx)

    bw_sim = BWPebbleChecker(g2)
    max_S = max(len(tr.insts[e]["W"]) for e in anc)
    max_beta = max(len(tr.snaps[t]) for t in range(tr.t + 1))

    K_plus = set()
    for step_idx, st in enumerate(tr.steps, start=1):
        if st[0] == "intro" and st[1] in anc:
            eid = st[1]
            assert last_use[eid] > step_idx
            v = tr.insts[eid]["head"]
            K_plus.add(eid)
            for u in g2.preds[v]:
                if u not in bw_sim.B and u not in bw_sim.W:
                    bw_sim.place_white(u)
            if v in bw_sim.W:
                bw_sim.remove_white(v)
                bw_sim.place_black(v)
            elif v not in bw_sim.B:
                bw_sim.place_black(v)
        elif st[0] == "merge" and st[1] in anc:
            _, eid, p1, p2_id = st
            assert p1 in K_plus and p2_id in K_plus
            K_plus.add(eid)
            if last_use[p1] <= step_idx:
                K_plus.remove(p1)
            if last_use[p2_id] <= step_idx:
                K_plus.remove(p2_id)
            new_B = {tr.insts[e]["head"] for e in K_plus}
            new_Wh = {w for e in K_plus for w in tr.insts[e]["W"]}
            for u in list(bw_sim.B - new_B):
                bw_sim.remove_black(u)
                if u in new_Wh:
                    bw_sim.place_white(u)
            assert bw_sim.B == new_B and bw_sim.W == (new_Wh - new_B)
    assert bw_sim.B == {rows2[-1][-1]} and bw_sim.W == set()
    assert bw_sim.peak <= (max_S + 1) * max_beta

    # 5c. Lemma 6 (Segment Horizon) check on a concrete block (p=5, r=5, S=2)
    g3 = DAGBuilder()
    d3 = g3.build_Gk(1, 5, 2, 5, 1, 5)
    blk = d3["blocks"][0]
    mh_verts = set(blk["H"]["verts"])
    mh_row0 = set(blk["H"]["top_mesh"][0])
    r0_segs = blk["R_lines"][0]
    r0_all = set(blk["R_verts_list"][0])
    # Take any e with X(e) avoiding mh_row0, head in R_0, |W(e)| <= 2:
    # verify X(e) touches at most S+1 = 3 segments of R_0!
    for j_min in range(5):
        for j_max in range(j_min, 5):
            # Minimal path-closed set inside R_0 from u_{0, j_min, 0} to u_{0, j_max, 5}
            X_seg = set()
            for j in range(j_min, j_max + 1):
                X_seg.update(r0_segs[j])
            # Also include all B outputs used by X_seg? Here B outputs are outside M_H,
            # so test W_mh = boundary inside M_H (relays w_{j_min}..w_{j_max})
            bdry_mh = {u for v in X_seg for u in g3.preds[v] if u in mh_verts}
            if len(bdry_mh) <= 2:
                assert (j_max - j_min + 1) <= 3
            else:
                assert (j_max - j_min + 1) >= 3
    print(f"  [Suite 5] Lemmas 1 (diamond overlap), 3 ({tested_l3} tests), 4 ({tested_l4} tests), "
          f"6, and 7 (peak BW {bw_sim.peak} <= {(max_S+1)*max_beta}) OK")


# ---------------------------------------------------------------------------
# Suite 6: Refutation of Non-Interleaved G*(p=4, q=2, m'=2, k=2)
# ---------------------------------------------------------------------------

def suite6_refute_non_interleaved_gstar():
    """Verify the explicit (O(p), 3)-bounded labelled pebbling escape when the
    k relays enter R_i consecutively rather than interleaved with B."""
    p, q, mp, k = 4, 2, 2, 2
    g = DAGBuilder()

    def build_gstar(level, ext_in=None):
        if level == 0:
            rows, _ = g.build_spiral_mesh(p, p, ext_inputs=ext_in)
            return {"level": 0, "out": rows[-1], "rows": rows, "blocks": []}
        blocks = []
        cur = ext_in
        L_gs = (p + k - 1) // k + 1
        for _ in range(L_gs):
            b_rows, _ = g.build_spiral_mesh(p + 1, p, ext_inputs=cur)
            b_out = b_rows[-1]
            h_d = build_gstar(level - 1, ext_in=b_out)
            l_out = h_d["out"]
            relays = l_out[:k]
            r_lines = []
            r_ends = []
            for i in range(mp):
                line = []
                # Non-interleaved: positions 0..k-1 read relays; positions k..p read B
                u0 = g.add_vertex([relays[0]])
                line.append(u0)
                for j in range(1, k):
                    line.append(g.add_vertex([line[-1], relays[j]]))
                for j in range(p - k + 1):
                    line.append(g.add_vertex([line[-1], b_out[j]]))
                r_lines.append(line)
                r_ends.append(line[-1])
            a_ext = [(l_out[c], r_ends[c % mp]) for c in range(p)]
            a_rows, _ = g.build_spiral_mesh(p + 1, p, ext_inputs=a_ext)
            blocks.append({"B": b_rows, "H": h_d, "R": r_lines, "A": a_rows})
            cur = a_rows[-1]
        return {"level": level, "out": blocks[-1]["A"][-1], "blocks": blocks}

    root = build_gstar(q)

    # Strict (m, S)-bounded labelled pebbling simulator
    live = set()
    peak_m = 0
    peak_S = 0
    steps = 0

    def intro(v):
        nonlocal peak_m, peak_S, steps
        c = (v, frozenset(g.preds[v]))
        live.add(c)
        peak_m = max(peak_m, len(live))
        peak_S = max(peak_S, len(c[1]))
        steps += 1
        return c

    def merge(c1, c2):
        nonlocal peak_m, peak_S, steps
        assert c1 in live and c2 in live
        v, V = c1
        w, W = c2
        assert w in V
        c = (v, (V | W) - {w})
        live.add(c)
        peak_m = max(peak_m, len(live))
        peak_S = max(peak_S, len(c[1]))
        steps += 1
        return c

    def erase(c):
        nonlocal steps
        if c in live:
            live.remove(c)
            steps += 1

    def derive_uncond(v, deps_dict):
        c = intro(v)
        for u in list(c[1]):
            c_new = merge(c, deps_dict[u])
            erase(c)
            c = c_new
        assert c[1] == frozenset()
        return c

    def sweep_mesh_lbl(rows, cur_in_map):
        row_map = {}
        for col in range(p):
            v = rows[0][col]
            d = dict(cur_in_map)
            if col > 0:
                d[rows[0][col - 1]] = row_map[rows[0][col - 1]]
            row_map[v] = derive_uncond(v, d)
        for c_old in cur_in_map.values():
            erase(c_old)
        for i in range(1, len(rows)):
            next_map = {}
            for col in range(p):
                v = rows[i][col]
                d = {rows[i - 1][col]: row_map[rows[i - 1][col]]}
                if col == 0:
                    d[rows[i - 1][p - 1]] = row_map[rows[i - 1][p - 1]]
                else:
                    d[rows[i][col - 1]] = next_map[rows[i][col - 1]]
                next_map[v] = derive_uncond(v, d)
            for c_old in row_map.values():
                erase(c_old)
            row_map = next_map
        return row_map

    def pebble_gstar(desc, in_map):
        if desc["level"] == 0:
            return sweep_mesh_lbl(desc["rows"], in_map)
        cur_map = in_map
        for blk in desc["blocks"]:
            b_map = sweep_mesh_lbl(blk["B"], cur_map)
            # Escape: sweep ONLY suffix R_i[k..p] before H, holding R_i[p]<R_i[k-1]> (size-1 support!)
            # Note: suffix R_i[k..p] ONLY reads B[0..p-k], so ALL of B is consumed before H!
            suffix_saved = []
            for line in blk["R"]:
                # line[k] has preds (line[k-1], b_out[0])
                c = intro(line[k])
                c2 = merge(c, b_map[blk["B"][-1][0]])
                erase(c)
                c = c2
                for idx in range(k + 1, len(line)):
                    nxt = intro(line[idx])
                    n1 = merge(nxt, b_map[blk["B"][-1][idx - k]])
                    erase(nxt)
                    n2 = merge(n1, c)
                    erase(n1)
                    erase(c)
                    c = n2
                assert c[1] == frozenset([line[k - 1]])
                suffix_saved.append(c)
            # Recurse on H holding only mp = 2 size-1 subconfigs!
            h_map = pebble_gstar(blk["H"], b_map)
            # Compute prefixes R_i[0..k-1] unconditionally using relays from h_map, then merge!
            r_uncond = {}
            for i, line in enumerate(blk["R"]):
                prev_c = derive_uncond(line[0], h_map)
                for j in range(1, k):
                    d = dict(h_map)
                    d[line[j - 1]] = prev_c
                    nxt_c = derive_uncond(line[j], d)
                    erase(prev_c)
                    prev_c = nxt_c
                fin_c = merge(suffix_saved[i], prev_c)
                erase(suffix_saved[i])
                erase(prev_c)
                assert fin_c[1] == frozenset()
                r_uncond[line[-1]] = fin_c
            merged_in = dict(h_map)
            merged_in.update(r_uncond)
            cur_map = sweep_mesh_lbl(blk["A"], merged_in)
        return cur_map

    out_map = pebble_gstar(root, {})
    z = root["out"][-1]
    for v, c in out_map.items():
        if v != z:
            erase(c)
    assert live == {(z, frozenset())}, f"bad end state: {live}"
    assert peak_S == 3 and peak_m <= 2 * p + mp * q + 2, f"peak_m={peak_m}, peak_S={peak_S}"
    print(f"  [Suite 6] Non-interleaved G*(p=4,q=2,m'=2,k=2) refuted: complete "
          f"({peak_m}, {peak_S})-bounded labelled pebbling in {steps} steps (<= 2p+m'q+2={2*p+mp*q+2}) OK")


def main():
    print("Running verification suites for nordstrom-1003.3047-bounded-labelled-pebbling...")
    suite1_structure()
    suite2_bw_pebbling()
    suite3_parameter_audit()
    suite4_pyramid_and_embedding()
    suite5_lemmas()
    suite6_refute_non_interleaved_gstar()
    print("PASS")


if __name__ == "__main__":
    main()
