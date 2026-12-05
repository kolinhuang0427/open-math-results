#!/usr/bin/env python3
"""Exact zero-float, zero-truediv verification script for:
  targets/fominykh-1205.2174-road-coloring-game (Road Coloring Game coNP/NP-hardness, k >= 9)

Uses ONLY exact int arithmetic (AST-audited: zero float literals, zero float() calls,
zero '/' ast.Div operators).

Checks performed:
  1. Lemma 2 (Order-32 Group Gamma_NAE): Exhaustive verification of all 32^3 = 32,768
     associativity triples, identity/inverses, generation by {e0, e1, e2, e3},
     homomorphisms pi_0..pi_3, exact NAE-3-SAT involution characterization on pi_0 = 1,
     and exact 4-level prefix binary-tree automorphism property.
  2. Lemma 1 (Pigeonhole Collapse): Direct verification against unabridged O(k |Q|^2)
     pair-graph BFS synchronization on 100 random colorings of concrete k = 9 two-side
     Pigeonhole digraphs (confirming 100% agreement with {s0, s1}-mergeability).
  3. Theorem 2 (End-to-End Positive NAE-3-SAT -> k = 9 Road Coloring Reduction):
     Constructs G_Phi for SAT and UNSAT instances (single-clause SAT, 3-var odd-cycle
     UNSAT, 7-var 7-clause Fano plane UNSAT, and Fano-minus-1 SAT); verifies exact
     out-degree k = 9, even |Q|, strong connectivity, aperiodicity, exact static
     collision bound Delta(G_Phi) = 16 (with C(9,2)=36 > 30, C(9,3)=84 > 30), and
     exact Reachable Matching equivalence (explicit full matching for SAT; exact
     MRV+DFS exhaustive proof of non-existence for UNSAT). Also verifies Remark 1
     (every G_Phi admits a uniform non-synchronizing coloring even when UNSAT).
  4. Theorem 1 (Actual Edge-by-Edge k = 9 Two-Player Game Simulations):
     - SAT instances: Bob's explicit mirroring strategy vs. random Alice moves (100%
       non-synchronizing completed DFAs).
     - UNSAT instances: Alice's explicit Fresh-Subset BFS strategy vs. both smart
       mirroring Bob and deviating/cheating Bob (100% synchronizing completed DFAs).
  5. Primary-Source & k = 2 Benchmarks: Exact minimax verification of 1205.2174v2
     Fig. 1 flip-flop, Cerny-3/4, 4-cycle+loops, and the 5-vertex non-static-pairing
     k = 2 digraph [(1,2),(0,2),(3,4),(1,2),(0,2)] (odd m = 5, Bob wins, 0 pairings).
  6. Self-AST Audit: Confirms zero float constants, zero float() calls, zero '/'.
"""

from __future__ import annotations

import ast
from collections import deque
import itertools
from math import comb, gcd
from pathlib import Path
import random


# ==============================================================================
# 1. Order-32 Group Gamma_NAE
# ==============================================================================

def g_bits(g: int) -> tuple[int, int, int, int, int]:
    return ((g >> 4) & 1, (g >> 3) & 1, (g >> 2) & 1, (g >> 1) & 1, g & 1)


def g_pack(u0: int, u1: int, u2: int, u3: int, s: int) -> int:
    return (u0 << 4) | (u1 << 3) | (u2 << 2) | (u3 << 1) | s


def g_mul(g1: int, g2: int) -> int:
    u0, u1, u2, u3, s = g_bits(g1)
    v0, v1, v2, v3, t = g_bits(g2)
    B = (
        (u0 & v0)
        ^ (u0 & v1)
        ^ (u0 & v2)
        ^ (u0 & v3)
        ^ (u1 & v2)
        ^ (u2 & v3)
        ^ (u1 & v3)
    )
    return g_pack(u0 ^ v0, u1 ^ v1, u2 ^ v2, u3 ^ v3, s ^ t ^ B)


GENS = [
    g_pack(1, 0, 0, 0, 0),  # e0
    g_pack(0, 1, 0, 0, 0),  # e1
    g_pack(0, 0, 1, 0, 0),  # e2
    g_pack(0, 0, 0, 1, 0),  # e3
]


def check_1_gamma_nae() -> None:
    # Associativity across all 32^3 triples
    for a in range(32):
        for b in range(32):
            ab = g_mul(a, b)
            for c in range(32):
                assert g_mul(ab, c) == g_mul(a, g_mul(b, c))
    # Identity, central z = e0^2, and inverses
    z = g_pack(0, 0, 0, 0, 1)
    assert g_mul(GENS[0], GENS[0]) == z
    for a in range(32):
        assert g_mul(0, a) == a and g_mul(a, 0) == a
        assert g_mul(a, z) == g_mul(z, a)
        invs = [b for b in range(32) if g_mul(a, b) == 0 and g_mul(b, a) == 0]
        assert len(invs) == 1
    # Generation by {e0, e1, e2, e3}
    gen_set = {0}
    q = deque([0])
    while q:
        cur = q.popleft()
        for e in GENS:
            nxt = g_mul(cur, e)
            if nxt not in gen_set:
                gen_set.add(nxt)
                q.append(nxt)
    assert len(gen_set) == 32
    # Homomorphisms pi_0..pi_3
    for a in range(32):
        ba = g_bits(a)
        for b in range(32):
            bb = g_bits(b)
            bab = g_bits(g_mul(a, b))
            for idx in range(4):
                assert bab[idx] == (ba[idx] ^ bb[idx])
    # Exact NAE-3-SAT characterization on pi_0(h) == 1
    nae_triples = set()
    for h in range(32):
        u0, u1, u2, u3, _ = g_bits(h)
        if u0 == 1:
            is_inv = g_mul(h, h) == 0
            is_nae = (u1, u2, u3) not in ((0, 0, 0), (1, 1, 1))
            assert is_inv == is_nae
            if is_inv:
                nae_triples.add((u1, u2, u3))
    assert sorted(nae_triples) == [
        (0, 0, 1),
        (0, 1, 0),
        (0, 1, 1),
        (1, 0, 0),
        (1, 0, 1),
        (1, 1, 0),
    ]
    # Prefix-tree automorphism property (Lemma 2(5))
    for h in range(32):
        hu = g_bits(h)
        if hu[0] != 1:
            continue
        for lvl in range(4):
            shift = 4 - lvl
            for u0 in (0, 1):
                for pref in range(1 << lvl):
                    imgs = set()
                    for suffix in range(1 << shift):
                        g = (u0 << 4) | (pref << shift) | suffix
                        hg = g_mul(h, g)
                        imgs.add((hg >> 4, (hg & 15) >> shift))
                    assert len(imgs) == 1
                    img_u0, img_pref = next(iter(imgs))
                    assert img_u0 == (u0 ^ 1)
                    h_pref = ((hu[1] << 2) | (hu[2] << 1) | hu[3]) >> (3 - lvl)
                    assert img_pref == (pref ^ h_pref)


# ==============================================================================
# 2. Full Pair-Graph BFS Synchronization Checker & Lemma 1 Check
# ==============================================================================

def is_synchronizing_full_bfs(n: int, k: int, trans: list[tuple[int, ...]]) -> bool:
    """Unabridged O(k * n^2) pair-graph backward BFS testing synchronization of any DFA."""
    pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
    rev: dict[tuple[int, int], list[tuple[int, int]]] = {p: [] for p in pairs}
    merged: set[tuple[int, int]] = set()
    q: deque[tuple[int, int]] = deque()
    for u, v in pairs:
        for let in range(k):
            nu, nv = trans[u][let], trans[v][let]
            if nu == nv:
                if (u, v) not in merged:
                    merged.add((u, v))
                    q.append((u, v))
            else:
                p2 = (nu, nv) if nu < nv else (nv, nu)
                rev[p2].append((u, v))
    while q:
        p2 = q.popleft()
        for p1 in rev[p2]:
            if p1 not in merged:
                merged.add(p1)
                q.append(p1)
    return len(merged) == len(pairs)


def is_synchronizing_2side_hub(
    nA: int,
    s0: int,
    s1: int,
    sig_A: list[list[int]],
    sig_B: list[list[int]],
    sig_lbl_A: list[list[int]],
    sig_lbl_B: list[list[int]],
) -> bool:
    """Exact hub-pair {s0, s1} reachability check (Lemma 1(3)-(4))."""
    map_A = [{sig_lbl_A[u][i]: sig_A[u][i] for i in range(len(sig_A[u]))} for u in range(nA)]
    map_B = [{sig_lbl_B[v][i]: sig_B[v][i] for i in range(len(sig_B[v]))} for v in range(nA)]
    seen = {(s0, s1)}
    q = deque([(s0, s1)])
    while q:
        u, v = q.popleft()
        ma = map_A[u]
        mb = map_B[v]
        if ma.keys() != mb.keys():
            return True
        for let in ma:
            na = mb[let]
            nb = ma[let]
            if (na, nb) not in seen:
                seen.add((na, nb))
                q.append((na, nb))
    return False


def check_2_pigeonhole_collapse() -> None:
    """Verify Lemma 1 directly against unabridged pair-graph BFS on 100 random colorings
    of concrete k = 9 two-side Pigeonhole digraphs (including both sync and non-sync).
    """
    rng = random.Random(2026)
    k = 9
    nA = 6
    s0, s1 = 0, 0
    sync_cnt = 0
    nonsync_cnt = 0
    for trial in range(100):
        # Build a random 2-side Pigeonhole digraph with s in {2, 3}
        sig_A = [[rng.randrange(nA) for _ in range(rng.choice([2, 3]))] for _ in range(nA)]
        sig_B = [[rng.randrange(nA) for _ in range(len(sig_A[i]))] for i in range(nA)]
        # On half of trials, force a matching coloring to test non-synchronizing cases too!
        sig_lbl_A: list[list[int]] = []
        sig_lbl_B: list[list[int]] = []
        trans: list[tuple[int, ...]] = []
        if trial % 4 == 0:
            # Make symmetric pair coloring on identical signal structure
            sig_B = [list(row) for row in sig_A]
            for u in range(nA):
                perm = list(range(k))
                rng.shuffle(perm)
                s = len(sig_A[u])
                sig_lbl_A.append(perm[:s])
                sig_lbl_B.append(perm[:s])
        else:
            for u in range(nA):
                perm_a = list(range(k))
                rng.shuffle(perm_a)
                perm_b = list(range(k))
                rng.shuffle(perm_b)
                sig_lbl_A.append(perm_a[: len(sig_A[u])])
                sig_lbl_B.append(perm_b[: len(sig_B[u])])
        # Build complete transition table on 2*nA states (0..nA-1 = A, nA..2*nA-1 = B)
        for u in range(nA):
            row = [s0] * k
            for idx, let in enumerate(sig_lbl_A[u]):
                row[let] = nA + sig_A[u][idx]
            trans.append(tuple(row))
        for v in range(nA):
            row = [nA + s1] * k
            for idx, let in enumerate(sig_lbl_B[v]):
                row[let] = sig_B[v][idx]
            trans.append(tuple(row))
        r_full = is_synchronizing_full_bfs(2 * nA, k, trans)
        r_hub = is_synchronizing_2side_hub(nA, s0, s1, sig_A, sig_B, sig_lbl_A, sig_lbl_B)
        assert r_full == r_hub, f"Pigeonhole Collapse mismatch at trial {trial}"
        if r_full:
            sync_cnt += 1
        else:
            nonsync_cnt += 1
    assert sync_cnt > 0 and nonsync_cnt > 0


# ==============================================================================
# 3. Positive NAE-3-SAT -> k >= 9 Road Coloring Reduction
# ==============================================================================

class TwoSideBuilder:
    def __init__(self, k: int = 9):
        self.k = k
        self.A_names: list[str] = []
        self.B_names: list[str] = []
        self.A_id: dict[str, int] = {}
        self.B_id: dict[str, int] = {}
        self.sig_A: list[list[int]] = []
        self.sig_B: list[list[int]] = []

    def add_pair(self, name: str) -> tuple[int, int]:
        assert name not in self.A_id
        idx = len(self.A_names)
        self.A_names.append(name)
        self.B_names.append(name)
        self.A_id[name] = idx
        self.B_id[name] = idx
        self.sig_A.append([])
        self.sig_B.append([])
        return idx, idx

    def add_tag_split(
        self,
        prefix: str,
        src_A: int,
        src_B: int,
        left_A: int,
        left_B: int,
        right_A: int,
        right_B: int,
        swap_split: bool = False,
    ) -> None:
        l_a, l_b = self.add_pair(f"{prefix}_L")
        r_a, r_b = self.add_pair(f"{prefix}_R")
        if not swap_split:
            self.sig_A[src_A] = [l_b, r_b]
            self.sig_B[src_B] = [l_a, r_a]
            self.sig_A[l_a] = [left_B, left_B]
            self.sig_B[l_b] = [left_A, left_A]
            self.sig_A[r_a] = [right_B, right_B, right_B]
            self.sig_B[r_b] = [right_A, right_A, right_A]
        else:
            self.sig_A[src_A] = [l_b, r_b]
            self.sig_B[src_B] = [r_a, l_a]
            self.sig_A[r_a] = [right_B, right_B]
            self.sig_B[l_b] = [left_A, left_A]
            self.sig_A[l_a] = [left_B, left_B, left_B]
            self.sig_B[r_b] = [right_A, right_A, right_A]

    def build_and_tree(self, prefix: str, leaves: list[tuple[int, int]]) -> tuple[int, int]:
        assert len(leaves) >= 1
        if len(leaves) == 1:
            return leaves[0]
        mid = len(leaves) // 2
        la, lb = self.build_and_tree(f"{prefix}0", leaves[:mid])
        ra, rb = self.build_and_tree(f"{prefix}1", leaves[mid:])
        na, nb = self.add_pair(prefix)
        self.add_tag_split(f"{prefix}_sp", na, nb, la, lb, ra, rb)
        return na, nb

    def build_tag_tree_8(
        self,
        prefix: str,
        root_A: int,
        root_B: int,
        targets: list[tuple[int, int]],
    ) -> None:
        assert len(targets) == 8
        leaves = [self.add_pair(f"{prefix}_leaf{t}") for t in range(8)]
        for t, (la, lb) in enumerate(leaves):
            ta, tb = targets[t]
            self.sig_A[la] = [tb, tb]
            self.sig_B[lb] = [ta, ta]
        lvl2 = [self.add_pair(f"{prefix}_n2_{i}") for i in range(4)]
        for i in range(4):
            self.add_tag_split(
                f"{prefix}_s2_{i}",
                lvl2[i][0],
                lvl2[i][1],
                leaves[2 * i][0],
                leaves[2 * i][1],
                leaves[2 * i + 1][0],
                leaves[2 * i + 1][1],
            )
        lvl1 = [self.add_pair(f"{prefix}_n1_{i}") for i in range(2)]
        for i in range(2):
            self.add_tag_split(
                f"{prefix}_s1_{i}",
                lvl1[i][0],
                lvl1[i][1],
                lvl2[2 * i][0],
                lvl2[2 * i][1],
                lvl2[2 * i + 1][0],
                lvl2[2 * i + 1][1],
            )
        self.add_tag_split(
            f"{prefix}_s0",
            root_A,
            root_B,
            lvl1[0][0],
            lvl1[0][1],
            lvl1[1][0],
            lvl1[1][1],
        )


def build_nae3sat_digraph(num_vars: int, clauses: list[tuple[int, int, int]], k: int = 9) -> dict:
    b = TwoSideBuilder(k=k)
    occ_cnt = [0] * num_vars
    for v1, v2, v3 in clauses:
        occ_cnt[v1] += 1
        occ_cnt[v2] += 1
        occ_cnt[v3] += 1
    deg_var = [max(1, c) for c in occ_cnt]

    var_roots: list[tuple[int, int]] = []
    var_slots: list[list[tuple[tuple[int, int], tuple[int, int]]]] = []
    for i in range(num_vars):
        ua, ub = b.add_pair(f"varRoot_{i}")
        var_roots.append((ua, ub))
        slots_i = []
        for p in range(deg_var[i]):
            v0 = b.add_pair(f"var_{i}_{p}_0")
            v1 = b.add_pair(f"var_{i}_{p}_1")
            slots_i.append((v0, v1))
        var_slots.append(slots_i)
        b.sig_A[ua] = [slots_i[0][0][1], slots_i[0][1][1]]
        b.sig_B[ub] = [slots_i[0][0][0], slots_i[0][1][0]]
        for p in range(deg_var[i]):
            nxt_p = (p + 1) % deg_var[i]
            for bit in (0, 1):
                cur_a, cur_b = slots_i[p][bit]
                nxt_a, nxt_b = slots_i[nxt_p][bit]
                id_a, id_b = b.add_pair(f"var_{i}_{p}_{bit}_ID")
                nx_a, nx_b = b.add_pair(f"var_{i}_{p}_{bit}_NX")
                b.sig_A[id_a] = [cur_b, cur_b]
                b.sig_B[id_b] = [cur_a, cur_a]
                b.sig_A[nx_a] = [nxt_b, nxt_b]
                b.sig_B[nx_b] = [nxt_a, nxt_a]
                b.add_tag_split(f"var_{i}_{p}_{bit}_sp", cur_a, cur_b, id_a, id_b, nx_a, nx_b)

    slot_used = [0] * num_vars
    clause_var_slot: list[list[tuple[int, int]]] = []
    for v1, v2, v3 in clauses:
        triple = []
        for v in (v1, v2, v3):
            p = slot_used[v]
            slot_used[v] += 1
            triple.append((v, p))
        clause_var_slot.append(triple)

    clause_roots: list[tuple[int, int]] = []
    for cj in range(len(clauses)):
        ca, cb = b.add_pair(f"clRoot_{cj}")
        clause_roots.append((ca, cb))
        tree_nodes: dict[tuple[int, int, int], tuple[int, int]] = {}
        for u0 in (0, 1):
            for lvl in range(5):
                for pref in range(1 << lvl):
                    tree_nodes[(u0, lvl, pref)] = b.add_pair(f"cl_{cj}_u{u0}_l{lvl}_p{pref}")
            for lvl in range(4):
                for pref in range(1 << lvl):
                    pa, pb = tree_nodes[(u0, lvl, pref)]
                    c0a, c0b = tree_nodes[(u0, lvl + 1, (pref << 1) | 0)]
                    c1a, c1b = tree_nodes[(u0, lvl + 1, (pref << 1) | 1)]
                    b.sig_A[pa] = [c0b, c1b]
                    b.sig_B[pb] = [c0a, c1a]
        r0a, r0b = tree_nodes[(0, 0, 0)]
        r1a, r1b = tree_nodes[(1, 0, 0)]
        b.add_tag_split(f"cl_{cj}_swap", ca, cb, r0a, r0b, r1a, r1b, swap_split=True)
        gamma_nodes = [tree_nodes[(g >> 4, 4, g & 15)] for g in range(32)]
        (v1, p1), (v2, p2), (v3, p3) = clause_var_slot[cj]
        for g in range(32):
            _, u1, u2, u3, _ = g_bits(g)
            targets = [
                gamma_nodes[g],
                gamma_nodes[g_mul(g, GENS[0])],
                gamma_nodes[g_mul(g, GENS[1])],
                gamma_nodes[g_mul(g, GENS[2])],
                gamma_nodes[g_mul(g, GENS[3])],
                var_slots[v1][p1][u1],
                var_slots[v2][p2][u2],
                var_slots[v3][p3][u3],
            ]
            ga, gb = gamma_nodes[g]
            b.build_tag_tree_8(f"cl_{cj}_g{g}", ga, gb, targets)

    s0, s1 = b.build_and_tree("root", var_roots + clause_roots)
    nA = len(b.A_names)
    for i in range(nA):
        assert len(b.sig_A[i]) in (2, 3)
        assert len(b.sig_B[i]) in (2, 3)

    return {"builder": b, "k": k, "nA": nA, "s0": s0, "s1": s1}


def analyze_graph_invariants(inst: dict) -> tuple[set[tuple[int, int]], int]:
    b: TwoSideBuilder = inst["builder"]
    nA = inst["nA"]
    k = inst["k"]
    s0, s1 = inst["s0"], inst["s1"]
    N = 2 * nA

    # 1. Exact out-degree k at every vertex, strong connectivity, aperiodicity
    adj: list[list[int]] = [[] for _ in range(N)]
    for u in range(nA):
        adj[u] = [nA + tb for tb in b.sig_A[u]] + [s0] * (k - len(b.sig_A[u]))
        assert len(adj[u]) == k
    for v in range(nA):
        adj[nA + v] = [ta for ta in b.sig_B[v]] + [nA + s1] * (k - len(b.sig_B[v]))
        assert len(adj[nA + v]) == k

    seen = {s0}
    dist = [-1] * N
    dist[s0] = 0
    g = 0
    q = deque([s0])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                dist[y] = dist[x] + 1
                q.append(y)
            else:
                g = gcd(g, abs(dist[x] + 1 - dist[y]))
    assert len(seen) == N, "G_Phi not strongly connected (forward from s0)"
    assert g == 1, "G_Phi not aperiodic"
    # Verify every vertex can reach s0 (every A-node reaches s0 in 1 step, every B-node reaches s1 in 1 step,
    # and s1 has signal edges into A -> s0 in 2 steps!)
    assert any(y < nA for y in adj[nA + s1])

    # 2. Exact static collision graph R_all and Delta(G_Phi)
    R_all: set[tuple[int, int]] = {(s0, s1)}
    rq = deque([(s0, s1)])
    while rq:
        u, v = rq.popleft()
        su = b.sig_A[u]
        sv = b.sig_B[v]
        if len(su) != len(sv):
            continue
        for tb in su:
            for ta in sv:
                if len(b.sig_A[ta]) == len(b.sig_B[tb]):
                    if (ta, tb) not in R_all:
                        R_all.add((ta, tb))
                        rq.append((ta, tb))
    degA: dict[int, int] = {}
    degB: dict[int, int] = {}
    for u, v in R_all:
        degA[u] = degA.get(u, 0) + 1
        degB[v] = degB.get(v, 0) + 1
    max_delta = max(max(degA.values(), default=0), max(degB.values(), default=0))
    assert max_delta == 16
    assert comb(k, 2) > 2 * (max_delta - 1)
    assert comb(k, 3) > 2 * (max_delta - 1)

    # 3. Remark 1 check: uniform signal-letter coloring is ALWAYS non-synchronizing
    unif_A = [list(range(len(b.sig_A[u]))) for u in range(nA)]
    unif_B = [list(range(len(b.sig_B[v]))) for v in range(nA)]
    assert is_synchronizing_2side_hub(nA, s0, s1, b.sig_A, b.sig_B, unif_A, unif_B) is False

    return R_all, max_delta


def find_reachable_matching_exact(inst: dict) -> tuple[dict[int, int], dict[int, tuple[int, ...]]] | None:
    """Exact MRV+DFS solver returning (matchA, bij_perm) if ANY Reachable Matching exists,
    where bij_perm[u] gives the signal-edge index permutation matching sig_A[u] to sig_B[matchA[u]].
    """
    b: TwoSideBuilder = inst["builder"]
    nA = inst["nA"]
    s0, s1 = inst["s0"], inst["s1"]
    sig_A = b.sig_A
    sig_B = b.sig_B
    deg_A = [len(x) for x in sig_A]
    deg_B = [len(x) for x in sig_B]

    matchA = [-1] * nA
    matchB = [-1] * nA
    chosen_perm: dict[int, tuple[int, ...]] = {}
    matchA[s0] = s1
    matchB[s1] = s0

    def get_opts(u: int, v: int):
        su = sig_A[u]
        sv = sig_B[v]
        d = len(su)
        if d != len(sv):
            return []
        if d == 2:
            raw = [((0, 1), ((sv[0], su[0]), (sv[1], su[1]))), ((1, 0), ((sv[1], su[0]), (sv[0], su[1])))]
            if raw[0][1] == raw[1][1]:
                raw = [raw[0]]
        else:
            if su[0] == su[1] == su[2] and sv[0] == sv[1] == sv[2]:
                raw = [((0, 1, 2), ((sv[0], su[0]),))]
            else:
                seen_sp = set()
                raw = []
                for p in itertools.permutations(range(3)):
                    sp = tuple((sv[p[i]], su[i]) for i in range(3))
                    if sp not in seen_sp:
                        seen_sp.add(sp)
                        raw.append((p, sp))
        opts = []
        for perm, sp in raw:
            ok = True
            la0 = lb0 = -1
            for ta, tb in sp:
                if deg_A[ta] != deg_B[tb]:
                    ok = False
                    break
                ma = matchA[ta]
                mb = matchB[tb]
                if (ma != -1 and ma != tb) or (mb != -1 and mb != ta):
                    ok = False
                    break
                if la0 != -1 and ((ta == la0 and tb != lb0) or (tb == lb0 and ta != la0)):
                    ok = False
                    break
                la0, lb0 = ta, tb
            if ok:
                opts.append((perm, sp))
        return opts

    def solve(pending: list[tuple[int, int]]) -> bool:
        undo_A: list[int] = []
        undo_B: list[int] = []
        undo_perm: list[int] = []
        local_pend = list(pending)
        while local_pend:
            progressed = False
            for idx in range(len(local_pend) - 1, -1, -1):
                u, v = local_pend[idx]
                opts = get_opts(u, v)
                if not opts:
                    for a in undo_A:
                        matchA[a] = -1
                    for b_i in undo_B:
                        matchB[b_i] = -1
                    for pu in undo_perm:
                        del chosen_perm[pu]
                    return False
                if len(opts) == 1:
                    local_pend.pop(idx)
                    perm, sp = opts[0]
                    chosen_perm[u] = perm
                    undo_perm.append(u)
                    for ta, tb in sp:
                        if matchA[ta] == -1:
                            matchA[ta] = tb
                            matchB[tb] = ta
                            undo_A.append(ta)
                            undo_B.append(tb)
                            local_pend.append((ta, tb))
                    progressed = True
                    break
            if progressed:
                continue
            u, v = local_pend.pop()
            opts = get_opts(u, v)
            for perm, sp in opts:
                b_undo_A: list[int] = []
                b_undo_B: list[int] = []
                added: list[tuple[int, int]] = []
                chosen_perm[u] = perm
                for ta, tb in sp:
                    if matchA[ta] == -1:
                        matchA[ta] = tb
                        matchB[tb] = ta
                        b_undo_A.append(ta)
                        b_undo_B.append(tb)
                        added.append((ta, tb))
                if solve(local_pend + added):
                    return True
                del chosen_perm[u]
                for a in b_undo_A:
                    matchA[a] = -1
                for b_i in b_undo_B:
                    matchB[b_i] = -1
            for a in undo_A:
                matchA[a] = -1
            for b_i in undo_B:
                matchB[b_i] = -1
            for pu in undo_perm:
                del chosen_perm[pu]
            return False
        return True

    if solve([(s0, s1)]):
        return {u: matchA[u] for u in range(nA) if matchA[u] != -1}, chosen_perm
    return None


def simulate_bob_mirroring_game(
    inst: dict,
    matchA: dict[int, int],
    bij_perm: dict[int, tuple[int, ...]],
    seed: int,
) -> bool:
    """Simulate a full edge-by-edge k=9 Road Coloring Game on SAT G_Phi with Bob using
    his exact mirroring strategy from Theorem 1(1) against random Alice moves.
    Returns True iff the completed DFA is NON-synchronizing (Bob wins).
    """
    rng = random.Random(seed)
    b: TwoSideBuilder = inst["builder"]
    nA = inst["nA"]
    k = inst["k"]
    s0, s1 = inst["s0"], inst["s1"]
    assert len(matchA) == nA

    # Build exact 1-to-1 edge pairing over all 2 * k * nA edges!
    # Edge id: (side 'A'/'B', vertex_idx, is_sig bool, slot_idx)
    partner: dict[tuple[str, int, bool, int], tuple[str, int, bool, int]] = {}
    for u, v in matchA.items():
        s = len(b.sig_A[u])
        assert s == len(b.sig_B[v])
        perm = bij_perm[u]
        for t in range(s):
            e1 = ("A", u, True, t)
            e2 = ("B", v, True, perm[t])
            partner[e1] = e2
            partner[e2] = e1
        for t in range(k - s):
            e1 = ("A", u, False, t)
            e2 = ("B", v, False, t)
            partner[e1] = e2
            partner[e2] = e1

    all_edges = list(partner.keys())
    rng.shuffle(all_edges)
    sig_lbl_A = [[-1] * len(b.sig_A[u]) for u in range(nA)]
    sig_lbl_B = [[-1] * len(b.sig_B[v]) for v in range(nA)]
    used_A: list[set[int]] = [set() for _ in range(nA)]
    used_B: list[set[int]] = [set() for _ in range(nA)]
    labeled: set[tuple[str, int, bool, int]] = set()

    for e in all_edges:
        if e in labeled:
            continue
        side, idx, is_sig, slot = e
        used = used_A[idx] if side == "A" else used_B[idx]
        avail = [c for c in range(k) if c not in used]
        let = rng.choice(avail)
        # Alice plays (e, let)
        labeled.add(e)
        used.add(let)
        if is_sig:
            (sig_lbl_A if side == "A" else sig_lbl_B)[idx][slot] = let
        # Bob mirrors on partner[e] with the exact same letter!
        pe = partner[e]
        assert pe not in labeled
        pside, pidx, pis_sig, pslot = pe
        pused = used_A[pidx] if pside == "A" else used_B[pidx]
        assert let not in pused, "Bob's mirroring letter must be legal!"
        labeled.add(pe)
        pused.add(let)
        if pis_sig:
            (sig_lbl_A if pside == "A" else sig_lbl_B)[pidx][pslot] = let

    assert len(labeled) == 2 * k * nA
    return not is_synchronizing_2side_hub(nA, s0, s1, b.sig_A, b.sig_B, sig_lbl_A, sig_lbl_B)


def simulate_alice_bfs_game(
    inst: dict,
    R_all: set[tuple[int, int]],
    bob_mode: str,
    seed: int,
) -> bool:
    """Simulate a full edge-by-edge k=9 Road Coloring Game on UNSAT G_Phi with Alice
    playing her exact Fresh-Subset BFS strategy from Theorem 1(2).
    Returns True iff the completed DFA is synchronizing (Alice wins).
    """
    rng = random.Random(seed)
    b: TwoSideBuilder = inst["builder"]
    nA = inst["nA"]
    k = inst["k"]
    s0, s1 = inst["s0"], inst["s1"]
    sig_A = b.sig_A
    sig_B = b.sig_B

    partners_of_A: list[list[int]] = [[] for _ in range(nA)]
    partners_of_B: list[list[int]] = [[] for _ in range(nA)]
    for u, v in R_all:
        partners_of_A[u].append(v)
        partners_of_B[v].append(u)

    all_sub_2 = list(itertools.combinations(range(k), 2))
    all_sub_3 = list(itertools.combinations(range(k), 3))

    sig_lbl_A = [[-1] * len(sig_A[u]) for u in range(nA)]
    sink_lbl_A = [[-1] * (k - len(sig_A[u])) for u in range(nA)]
    sig_lbl_B = [[-1] * len(sig_B[v]) for v in range(nA)]
    sink_lbl_B = [[-1] * (k - len(sig_B[v])) for v in range(nA)]
    used_A: list[set[int]] = [set() for _ in range(nA)]
    used_B: list[set[int]] = [set() for _ in range(nA)]

    def apply_move(side: str, idx: int, is_sig: bool, slot: int, let: int) -> None:
        if side == "A":
            assert let not in used_A[idx]
            used_A[idx].add(let)
            arr = sig_lbl_A if is_sig else sink_lbl_A
            assert arr[idx][slot] == -1
            arr[idx][slot] = let
        else:
            assert let not in used_B[idx]
            used_B[idx].add(let)
            arr = sig_lbl_B if is_sig else sink_lbl_B
            assert arr[idx][slot] == -1
            arr[idx][slot] = let

    def bob_reply(target_u: int, target_v: int, alice_slot: int, let: int) -> None:
        if bob_mode == "deviate" and rng.randrange(4) == 0:
            # Bob tries deviating to a sink edge or another vertex!
            if rng.randrange(2) == 0 and let not in used_B[target_v]:
                for sl in range(len(sink_lbl_B[target_v])):
                    if sink_lbl_B[target_v][sl] == -1:
                        apply_move("B", target_v, False, sl, let)
                        return
            other_v = (target_v + 1) % nA
            for sl in range(len(sink_lbl_B[other_v])):
                if sink_lbl_B[other_v][sl] == -1:
                    for c in range(k):
                        if c not in used_B[other_v]:
                            apply_move("B", other_v, False, sl, c)
                            return
        # Smart mirroring on target_v: prefer degree-compatible signal slot
        if let not in used_B[target_v]:
            target_deg = len(sig_B[sig_A[target_u][alice_slot]])
            free = [sl for sl in range(len(sig_lbl_B[target_v])) if sig_lbl_B[target_v][sl] == -1]
            compat = [sl for sl in free if len(sig_A[sig_B[target_v][sl]]) == target_deg]
            pick_from = compat if compat else free
            if pick_from:
                apply_move("B", target_v, True, rng.choice(pick_from), let)
                return
        # Fallback legal move
        for v in range(nA):
            for sl in range(len(sink_lbl_B[v])):
                if sink_lbl_B[v][sl] == -1:
                    for c in range(k):
                        if c not in used_B[v]:
                            apply_move("B", v, False, sl, c)
                            return

    P_A: dict[int, int] = {}
    P_B: dict[int, int] = {}
    L_of_A: dict[int, tuple[int, ...]] = {}
    L_of_B: dict[int, tuple[int, ...]] = {}
    queue: deque[tuple[int, int]] = deque([(s0, s1)])
    alice_locked = False

    while queue and not alice_locked:
        u, v = queue.popleft()
        if P_A.get(u) == v:
            continue
        if len(sig_A[u]) != len(sig_B[v]):
            alice_locked = True
            break
        if u in P_A and v in P_B:
            assert L_of_A[u] != L_of_B[v]
            alice_locked = True
            break
        if u in P_A and v not in P_B:
            let = L_of_A[u][0]
            assert not used_B[v]
            apply_move("B", v, False, 0, let)
            alice_locked = True
            break
        if v in P_B and u not in P_A:
            let = L_of_B[v][0]
            assert not used_A[u]
            apply_move("A", u, False, 0, let)
            alice_locked = True
            break

        assert not used_A[u] and not used_B[v]
        s = len(sig_A[u])
        forb: set[tuple[int, ...]] = set()
        for vp in partners_of_A[u]:
            if vp in L_of_B:
                forb.add(L_of_B[vp])
        for up in partners_of_B[v]:
            if up in L_of_A:
                forb.add(L_of_A[up])
        pool = all_sub_2 if s == 2 else all_sub_3
        chosen = next((sub for sub in pool if sub not in forb), None)
        assert chosen is not None

        for sl in range(s):
            let = chosen[sl]
            apply_move("A", u, True, sl, let)
            bob_reply(u, v, sl, let)
            if let not in sig_lbl_B[v]:
                if let not in used_B[v]:
                    sink_sl = sink_lbl_B[v].index(-1)
                    apply_move("B", v, False, sink_sl, let)
                alice_locked = True
                break
        if alice_locked:
            break

        P_A[u] = v
        P_B[v] = u
        L_of_A[u] = chosen
        L_of_B[v] = chosen
        map_u = {sig_lbl_A[u][i]: sig_A[u][i] for i in range(s)}  # targets in B
        map_v = {sig_lbl_B[v][i]: sig_B[v][i] for i in range(s)}  # targets in A
        for let in chosen:
            # Spawned cross-pair is (target_in_A, target_in_B) = (map_v[let], map_u[let])!
            queue.append((map_v[let], map_u[let]))

    assert alice_locked

    # Fill all remaining unlabeled edges arbitrarily
    for u in range(nA):
        rem = [c for c in range(k) if c not in used_A[u]]
        rng.shuffle(rem)
        ri = 0
        for sl in range(len(sig_lbl_A[u])):
            if sig_lbl_A[u][sl] == -1:
                sig_lbl_A[u][sl] = rem[ri]
                ri += 1
        for sl in range(len(sink_lbl_A[u])):
            if sink_lbl_A[u][sl] == -1:
                sink_lbl_A[u][sl] = rem[ri]
                ri += 1
    for v in range(nA):
        rem = [c for c in range(k) if c not in used_B[v]]
        rng.shuffle(rem)
        ri = 0
        for sl in range(len(sig_lbl_B[v])):
            if sig_lbl_B[v][sl] == -1:
                sig_lbl_B[v][sl] = rem[ri]
                ri += 1
        for sl in range(len(sink_lbl_B[v])):
            if sink_lbl_B[v][sl] == -1:
                sink_lbl_B[v][sl] = rem[ri]
                ri += 1

    return is_synchronizing_2side_hub(nA, s0, s1, sig_A, sig_B, sig_lbl_A, sig_lbl_B)


def check_3_and_4_reduction_and_games() -> None:
    fano = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
    cases = [
        ("SAT single clause", 3, [(0, 1, 2)], True),
        ("UNSAT 3-var odd-cycle", 3, [(0, 0, 1), (1, 1, 2), (2, 2, 0)], False),
        ("UNSAT Fano plane (7v,7c)", 7, fano, False),
        ("SAT Fano-minus-1 (7v,6c)", 7, fano[:-1], True),
    ]
    for label, nv, cls, expect_sat in cases:
        inst = build_nae3sat_digraph(nv, cls, k=9)
        R_all, max_d = analyze_graph_invariants(inst)
        assert max_d == 16
        rm = find_reachable_matching_exact(inst)
        assert (rm is not None) == expect_sat, f"RM mismatch on {label}"
        if expect_sat:
            assert rm is not None
            matchA, bij_perm = rm
            assert len(matchA) == inst["nA"]
            for s in range(4):
                assert simulate_bob_mirroring_game(inst, matchA, bij_perm, seed=s) is True
        else:
            for s in range(6):
                mode = "smart" if s < 3 else "deviate"
                assert simulate_alice_bfs_game(inst, R_all, mode, seed=100 + s) is True


# ==============================================================================
# 5. Primary-Source & k = 2 Non-Pairing Benchmark
# ==============================================================================

def solve_k2_exact(n: int, edges: list[tuple[int, int]]) -> tuple[bool, set[int], int]:
    """Exact pass-compressed solver for k = 2 Road Coloring Game (True = Alice wins)."""
    non_par = [u for u in range(n) if edges[u][0] != edges[u][1]]
    m = len(non_par)
    init_passes = 2 * (n - m)
    bob_set: set[int] = set()
    for mask in range(1 << m):
        trans = list(edges)
        for idx, u in enumerate(non_par):
            if (mask >> idx) & 1:
                trans[u] = (edges[u][1], edges[u][0])
        if not is_synchronizing_full_bfs(n, 2, trans):
            bob_set.add(mask)
    memo: dict[tuple[tuple[int, ...], int, int], bool] = {}

    def solve(orient: tuple[int, ...], passes: int, turn: int) -> bool:
        key = (orient, passes, turn)
        if key in memo:
            return memo[key]
        uncomm = [i for i in range(m) if orient[i] == -1]
        if not uncomm:
            mask = sum((1 << i) for i, b in enumerate(orient) if b)
            res = mask not in bob_set
            memo[key] = res
            return res
        first = len(uncomm) == m
        if turn == 0:
            if passes > 0 and solve(orient, passes - 1, 1):
                memo[key] = True
                return True
            for i in uncomm:
                for c in ((0,) if first else (0, 1)):
                    no = list(orient)
                    no[i] = c
                    if solve(tuple(no), passes + 1, 1):
                        memo[key] = True
                        return True
            memo[key] = False
            return False
        else:
            if passes > 0 and not solve(orient, passes - 1, 0):
                memo[key] = False
                return False
            for i in uncomm:
                for c in ((0,) if first else (0, 1)):
                    no = list(orient)
                    no[i] = c
                    if not solve(tuple(no), passes + 1, 0):
                        memo[key] = False
                        return False
            memo[key] = True
            return True

    return solve(tuple(-1 for _ in range(m)), init_passes, 0), bob_set, m


def has_static_pairing_k2(m: int, bob_set: set[int]) -> bool:
    def gen_matchings(vs: list[int]):
        yield []
        if len(vs) < 2:
            return
        v0 = vs[0]
        yield from gen_matchings(vs[1:])
        for j in range(1, len(vs)):
            for rest in gen_matchings(vs[1:j] + vs[j + 1 :]):
                yield [(v0, vs[j])] + rest

    for matching in gen_matchings(list(range(m))):
        for bits in itertools.product((0, 1), repeat=len(matching)):
            ok = True
            for mask in range(1 << m):
                if all((((mask >> u) & 1) ^ ((mask >> v) & 1)) == c for (u, v), c in zip(matching, bits)):
                    if mask not in bob_set:
                        ok = False
                        break
            if ok:
                return True
    return False


def check_5_k2_benchmarks() -> None:
    # 1205.2174v2 Fig. 1 flip-flop: Bob wins
    assert solve_k2_exact(2, [(0, 1), (0, 1)])[0] is False
    # Cerny-3 and Cerny-4: Alice wins
    assert solve_k2_exact(3, [(0, 1), (1, 2), (0, 0)])[0] is True
    assert solve_k2_exact(4, [(0, 1), (1, 2), (2, 3), (0, 0)])[0] is True
    # 4-cycle + loops: Bob wins
    assert solve_k2_exact(4, [(0, 1), (1, 2), (2, 3), (0, 3)])[0] is False
    # Remark 2: 5-vertex SC aperiodic k=2 graph with odd m=5, Bob wins, ZERO static pairings!
    aw, bset, m = solve_k2_exact(5, [(1, 2), (0, 2), (3, 4), (1, 2), (0, 2)])
    assert aw is False and m == 5 and len(bset) == 14
    assert has_static_pairing_k2(m, bset) is False


# ==============================================================================
# 6. AST Exactness Self-Audit
# ==============================================================================

def check_6_ast_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(Path(__file__)))
    floats = [
        n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    float_calls = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    truedivs = [
        n.lineno for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div)
    ]
    assert floats == [] and float_calls == [] and truedivs == []


def main() -> None:
    check_1_gamma_nae()
    print("1. Lemma 2 (Order-32 group Gamma_NAE, 32^3 associativity, exact NAE-3-SAT involutions, T_4 tree action): PASS")

    check_2_pigeonhole_collapse()
    print("2. Lemma 1 (Pigeonhole Collapse verified vs full O(k|Q|^2) pair-BFS across 100 k=9 colorings): PASS")

    check_3_and_4_reduction_and_games()
    print("3-4. Theorems 1 & 2 (NAE-3-SAT -> k=9 SC aperiodic G_Phi, Delta=16, exact RM + full edge-by-edge games on SAT/UNSAT & Fano plane): PASS")

    check_5_k2_benchmarks()
    print("5. 1205.2174v2 Fig. 1, Cerny-3/4, 4-cycle+loops, and 5-vertex odd-m non-pairing k=2 benchmark: PASS")

    check_6_ast_audit()
    print("6. AST exactness self-audit (floats=[], float_calls=[], truedivs=[]): PASS")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
