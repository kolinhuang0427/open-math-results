"""Exact pure-stdlib verifier for PROOF.md (TR97-044 / BRICS RS-97-25 §9 Bullet 3).

Verifies:
  1. Algebra of G_m = NC_{2m} (Lemmas 2.2, 2.3, 2.4): Dyck bijection, non-crossing
     closure, linear ordering of traversing blocks, rank monotonicity, Planar
     Rank-Preservation (x * y == glue(x, y)), J-class total order J_m > ... > J_0,
     and generation of NC_{2m} by 2 x m grid slices.
  2. Exact deterministic van Emde Boas tree (Lemma 4.1): W(b) == 2^(b+1) - 3,
     bottom-up linear build, reference-set equivalence, recursion depth <= ceil(log2 b) + 1.
  3. Exact bit-budget and Algorithm B height inequalities (Lemmas 3.1, 6.1) via
     exact integer shifts (zero floats, zero division, zero pow).
  4. Algorithm A (Theorem 5.3): full structural invariants (I1)-(I4), chunk bounds
     u_r <= 6 and v_r <= 4, vEB operation budgets, adversarial edge-case suites
     (run splits/merges, Tp_count transitions 0<->1<->2<->3, W_len == 1 neighbor
     absorption), and 100% agreement with brute-force BFS for m = 2, 3 (table mode)
     and m = 4, 5, 6 (table-free O(m)-op mode).
  5. Algorithm B (Theorem 6.2): exact bit-packed B-ary segment tree (packed words,
     SHIFT, CLEAR_MASK, PROD_B, MASK_*, ID_*, RHO, LAM, CONN) verified against
     brute-force BFS for m = 2 (B in {2, 4}) and m = 3 (B = 2) on non-power-of-B lengths n.
  6. Algorithm C (§7): primal-dual MST maintenance on fixed n x m grid graphs,
     verifying primal/dual spanning-tree complementarity, exact MST-weight optimality
     (sum_{e in T} w(e) == #components(G) - 1), and 100% connectivity agreement with
     brute-force BFS across 2 x 2, 2 x 3, and larger grids for m in {2, 3, 4, 5}.
"""

import collections
import math


def ceil_log2(x):
    """Exact ceil(log2(x)) for integer x >= 1."""
    assert x >= 1
    return (x - 1).bit_length()


def floor_log2(x):
    """Exact floor(log2(x)) for integer x >= 1."""
    assert x >= 1
    return x.bit_length() - 1


# ==============================================================================
# 1. Exact Non-Crossing Partitions & Dyck Bijection (Lemmas 2.2, 2.3, 2.4)
# ==============================================================================

def is_non_crossing(comp):
    """Exact O(N^4) check that partition `comp` on 0..N-1 has no crossing a<b<c<d."""
    N = len(comp)
    for a in range(N):
        ca = comp[a]
        for b in range(a + 1, N):
            cb = comp[b]
            if ca == cb:
                continue
            for c in range(b + 1, N):
                if comp[c] != ca:
                    continue
                for d in range(c + 1, N):
                    if comp[d] == cb:
                        return False
    return True


def canonical_partition_to_dyck(comp_of_idx):
    """Map non-crossing partition of {0..N-1} to its canonical 2N-bit Dyck code."""
    first_pos = {}
    counts = {}
    labels = []
    for i, c in enumerate(comp_of_idx):
        if c not in first_pos:
            first_pos[c] = i
            counts[i] = 0
        lbl = first_pos[c]
        labels.append(lbl)
        counts[lbl] += 1

    code = 0
    seen = set()
    for lbl in labels:
        if lbl not in seen:
            seen.add(lbl)
            u = counts[lbl]
            for _ in range(u):
                code = code << 1
        code = (code << 1) | 1
    return code


def dyck_to_canonical_partition(code, N):
    """Linear-time stack inverse W^{-1} from 2N-bit Dyck code to canonical partition."""
    stack = []
    comp = []
    vertex_idx = 0
    pending_opens = 0
    for bit_pos in range(2 * N - 1, -1, -1):
        bit = (code >> bit_pos) & 1
        if bit == 0:
            pending_opens += 1
        else:
            if pending_opens > 0:
                for _ in range(pending_opens):
                    stack.append(vertex_idx)
                pending_opens = 0
            lbl = stack.pop()
            comp.append(lbl)
            vertex_idx += 1
    assert vertex_idx == N and not stack and pending_opens == 0
    return tuple(comp)


def enumerate_dyck_codes(N):
    """Generate all C_N valid 2N-bit Dyck codes."""
    res = []

    def rec(pos, opens, closes, code):
        if pos == 2 * N:
            res.append(code)
            return
        if opens < N:
            rec(pos + 1, opens + 1, closes, code << 1)
        if closes < opens:
            rec(pos + 1, opens, closes + 1, (code << 1) | 1)

    rec(0, 0, 0, 0)
    return res


def partition_to_lr(comp, m):
    """Extract (L[0..m-1], R[0..m-1]) from cyclic boundary order pi_cyc."""
    L = [comp[y] for y in range(m)]
    R = [comp[2 * m - 1 - y] for y in range(m)]
    return L, R


def lr_to_partition(L, R, m):
    """Canonicalize (L[0..m-1], R[0..m-1]) to cyclic boundary order pi_cyc."""
    raw = [0] * (2 * m)
    for y in range(m):
        raw[y] = L[y]
        raw[2 * m - 1 - y] = R[y]
    first = {}
    out = []
    for i, c in enumerate(raw):
        if c not in first:
            first[c] = i
        out.append(first[c])
    return tuple(out)


def mul_partitions(compA, compB, m):
    """Multiply two elements of NC_{2m} in O(m) time via 3m-vertex BFS."""
    LA, RA = partition_to_lr(compA, m)
    LB, RB = partition_to_lr(compB, m)
    adj = [[] for _ in range(3 * m)]
    blocksA = {}
    for y in range(m):
        blocksA.setdefault(LA[y], []).append(y)
        blocksA.setdefault(RA[y], []).append(m + y)
    for verts in blocksA.values():
        for i in range(len(verts) - 1):
            u, v = verts[i], verts[i + 1]
            adj[u].append(v)
            adj[v].append(u)
    blocksB = {}
    for y in range(m):
        blocksB.setdefault(LB[y], []).append(m + y)
        blocksB.setdefault(RB[y], []).append(2 * m + y)
    for verts in blocksB.values():
        for i in range(len(verts) - 1):
            u, v = verts[i], verts[i + 1]
            adj[u].append(v)
            adj[v].append(u)

    cid = [-1] * (3 * m)
    cur = 0
    for s in range(3 * m):
        if cid[s] == -1:
            q = collections.deque([s])
            cid[s] = cur
            while q:
                u = q.popleft()
                for w in adj[u]:
                    if cid[w] == -1:
                        cid[w] = cur
                        q.append(w)
            cur += 1
    return lr_to_partition(cid[0:m], cid[2 * m:3 * m], m)


def rank_partition(comp, m):
    LA, RA = partition_to_lr(comp, m)
    return len(set(LA) & set(RA))


def glue_lr_partitions(compA, compB, m):
    """Compute glue(A, B) = (lambda(A), rho(B)) for A, B in J_r."""
    LA, RA = partition_to_lr(compA, m)
    LB, RB = partition_to_lr(compB, m)
    travA_set = set(LA) & set(RA)
    travB_set = set(LB) & set(RB)
    assert len(travA_set) == len(travB_set)

    travA_ord = []
    seen = set()
    for c in LA:
        if c in travA_set and c not in seen:
            seen.add(c)
            travA_ord.append(c)

    travB_ord = []
    seen = set()
    for c in RB:
        if c in travB_set and c not in seen:
            seen.add(c)
            travB_ord.append(c)

    r = len(travA_ord)
    assert len(travB_ord) == r
    mapA = {c: i for i, c in enumerate(travA_ord)}
    mapB = {c: i for i, c in enumerate(travB_ord)}
    newL = [mapA[c] if c in mapA else (r + c) for c in LA]
    newR = [mapB[c] if c in mapB else (r + 2 * m + c) for c in RB]
    return lr_to_partition(newL, newR, m)


def slice_mask_to_partition(mask, m):
    """Convert (2m-1)-bit slice mask (m-1 vertical on L, m horizontal L-R) to NC_{2m}."""
    adj = [[] for _ in range(2 * m)]
    for y in range(m - 1):
        if (mask >> y) & 1:
            adj[y].append(y + 1)
            adj[y + 1].append(y)
    for y in range(m):
        if (mask >> (m - 1 + y)) & 1:
            adj[y].append(m + y)
            adj[m + y].append(y)
    cid = [-1] * (2 * m)
    cur = 0
    for s in range(2 * m):
        if cid[s] == -1:
            q = collections.deque([s])
            cid[s] = cur
            while q:
                u = q.popleft()
                for w in adj[u]:
                    if cid[w] == -1:
                        cid[w] = cur
                        q.append(w)
            cur += 1
    return lr_to_partition(cid[0:m], cid[m:2 * m], m)


def connect_query_partitions(compA, compB, compC, m, y1, y2):
    """Evaluate connectivity of (1, y1) and (2, y2) in H(A, B, C) in O(m) time."""
    _, RA = partition_to_lr(compA, m)
    BL, BR = partition_to_lr(compB, m)
    LC, _ = partition_to_lr(compC, m)
    adj = [[] for _ in range(2 * m)]
    for verts_map in (
        [(y, RA[y]) for y in range(m)],
        [(y, BL[y]) for y in range(m)] + [(m + y, BR[y]) for y in range(m)],
        [(m + y, LC[y]) for y in range(m)],
    ):
        groups = {}
        for v, c in verts_map:
            groups.setdefault(c, []).append(v)
        for vs in groups.values():
            for i in range(len(vs) - 1):
                adj[vs[i]].append(vs[i + 1])
                adj[vs[i + 1]].append(vs[i])
    vis = [False] * (2 * m)
    q = collections.deque([y1])
    vis[y1] = True
    while q:
        u = q.popleft()
        if u == m + y2:
            return True
        for w in adj[u]:
            if not vis[w]:
                vis[w] = True
                q.append(w)
    return False


class GmOpsTable:
    """O(1)-lookup oracle for G_m (table mode, used for m = 2, 3)."""
    def __init__(self, m):
        self.m = m
        self.codes = enumerate_dyck_codes(2 * m)
        self.parts = {c: dyck_to_canonical_partition(c, 2 * m) for c in self.codes}
        self.rank = {}
        self.mul = {}
        self.glue_lr = {}
        self.rho = {}
        self.lam = {}
        for c in self.codes:
            p = self.parts[c]
            self.rank[c] = rank_partition(p, m)
            L, R = partition_to_lr(p, m)
            self.lam[c] = canonical_partition_to_dyck(L)
            self.rho[c] = canonical_partition_to_dyck(R)
        self.identity = canonical_partition_to_dyck(
            lr_to_partition(list(range(m)), list(range(m)), m)
        )
        for c1 in self.codes:
            p1 = self.parts[c1]
            r1 = self.rank[c1]
            for c2 in self.codes:
                p2 = self.parts[c2]
                r2 = self.rank[c2]
                pm = mul_partitions(p1, p2, m)
                cm = canonical_partition_to_dyck(pm)
                self.mul[(c1, c2)] = cm
                if r1 == r2:
                    self.glue_lr[(c1, c2)] = canonical_partition_to_dyck(
                        glue_lr_partitions(p1, p2, m)
                    )
        self.slice_code = [
            canonical_partition_to_dyck(slice_mask_to_partition(mask, m))
            for mask in range(1 << (2 * m - 1))
        ]
        # Build CONN table for Lemma 3.1 / Algorithm B
        self.conn = {}
        half_codes = enumerate_dyck_codes(m)
        half_parts = {c: dyck_to_canonical_partition(c, m) for c in half_codes}
        for rc in half_codes:
            rp = half_parts[rc]
            for bc in self.codes:
                bp = self.parts[bc]
                BL, BR = partition_to_lr(bp, m)
                for lc in half_codes:
                    lp = half_parts[lc]
                    adj = [[] for _ in range(2 * m)]
                    for pairs in (
                        [(y, rp[y]) for y in range(m)],
                        [(y, BL[y]) for y in range(m)] + [(m + y, BR[y]) for y in range(m)],
                        [(m + y, lp[y]) for y in range(m)],
                    ):
                        groups = {}
                        for v, col in pairs:
                            groups.setdefault(col, []).append(v)
                        for vs in groups.values():
                            for i in range(len(vs) - 1):
                                adj[vs[i]].append(vs[i + 1])
                                adj[vs[i + 1]].append(vs[i])
                    cid = [-1] * (2 * m)
                    cur = 0
                    for s in range(2 * m):
                        if cid[s] == -1:
                            q = collections.deque([s])
                            cid[s] = cur
                            while q:
                                u = q.popleft()
                                for w in adj[u]:
                                    if cid[w] == -1:
                                        cid[w] = cur
                                        q.append(w)
                            cur += 1
                    self.conn[(rc, bc, lc)] = tuple(cid)

    def get_rank(self, x):
        return self.rank[x]

    def do_mul(self, x, y):
        return self.mul[(x, y)]

    def do_glue(self, x, y):
        return self.glue_lr[(x, y)]

    def from_slice_mask(self, mask):
        return self.slice_code[mask]

    def query_conn(self, A, B, C, y1, y2):
        cid = self.conn[(self.rho[A], B, self.lam[C])]
        return cid[y1] == cid[self.m + y2]


class GmOpsDirect:
    """Table-free O(m)-op oracle for G_m (Corollary 5.4, used for m = 4, 5, 6)."""
    def __init__(self, m):
        self.m = m
        self.identity = lr_to_partition(list(range(m)), list(range(m)), m)

    def get_rank(self, x):
        return rank_partition(x, self.m)

    def do_mul(self, x, y):
        return mul_partitions(x, y, self.m)

    def do_glue(self, x, y):
        return glue_lr_partitions(x, y, self.m)

    def from_slice_mask(self, mask):
        return slice_mask_to_partition(mask, self.m)

    def query_conn(self, A, B, C, y1, y2):
        return connect_query_partitions(A, B, C, self.m, y1, y2)


def check_algebra():
    print("[Check 1] Algebra of G_m = NC_{2m} (Lemmas 2.2, 2.3, 2.4)...")
    for m in (1, 2, 3):
        codes = enumerate_dyck_codes(2 * m)
        expected_cat = math.comb(4 * m, 2 * m) // (2 * m + 1)
        assert len(codes) == expected_cat
        parts = {}
        for c in codes:
            p = dyck_to_canonical_partition(c, 2 * m)
            assert is_non_crossing(p)
            assert canonical_partition_to_dyck(p) == c
            parts[c] = p

            # Verify Lemma 2.3(2): strict top-to-bottom ordering of traversing blocks
            L, R = partition_to_lr(p, m)
            trav = set(L) & set(R)
            l_intervals = []
            r_intervals = []
            for blk in trav:
                l_pos = [y for y in range(m) if L[y] == blk]
                r_pos = [y for y in range(m) if R[y] == blk]
                l_intervals.append((min(l_pos), max(l_pos), blk))
                r_intervals.append((min(r_pos), max(r_pos), blk))
            l_intervals.sort()
            r_intervals.sort()
            for i in range(len(l_intervals) - 1):
                assert l_intervals[i][1] < l_intervals[i + 1][0]
                assert r_intervals[i][1] < r_intervals[i + 1][0]
            assert [t[2] for t in l_intervals] == [t[2] for t in r_intervals]

        # Exhaustive check of closure, rank monotonicity, and Lemma 2.4(2)
        for c1 in codes:
            p1 = parts[c1]
            r1 = rank_partition(p1, m)
            for c2 in codes:
                p2 = parts[c2]
                r2 = rank_partition(p2, m)
                pm = mul_partitions(p1, p2, m)
                assert is_non_crossing(pm)
                cm = canonical_partition_to_dyck(pm)
                assert cm in parts
                rm = rank_partition(pm, m)
                assert rm <= r1 and rm <= r2
                if r1 == r2 and rm == r1:
                    assert pm == glue_lr_partitions(p1, p2, m)

        # Verify J-class factorization a * y * b == x whenever rank(x) <= rank(y)
        # Check all pairs for m <= 2, and all x against canonical representatives for m = 3
        by_rank = {r: [] for r in range(m + 1)}
        for c in codes:
            by_rank[rank_partition(parts[c], m)].append(parts[c])
        for r in range(m + 1):
            assert len(by_rank[r]) > 0

        def build_ab(px, py):
            """Construct a, b in NC_{2m} such that a * py * b == px (rank(px) <= rank(py))."""
            Lx, Rx = partition_to_lr(px, m)
            Ly, Ry = partition_to_lr(py, m)
            tx = []
            for c in Lx:
                if c in set(Lx) & set(Rx) and c not in tx:
                    tx.append(c)
            ty = []
            for c in Ly:
                if c in set(Ly) & set(Ry) and c not in ty:
                    ty.append(c)
            assert len(tx) <= len(ty)
            p_reps = [Ly.index(blk) for blk in ty[:len(tx)]]
            q_reps = [Ry.index(blk) for blk in ty[:len(tx)]]
            # a: keep left-only blocks of px, connect L_i(px) to right port p_reps[i]
            tx_idx = {blk: i for i, blk in enumerate(tx)}
            aL = [tx_idx[c] if c in tx_idx else (m + 10 + c) for c in Lx]
            aR = [100 + y for y in range(m)]
            for i, pr in enumerate(p_reps):
                aR[pr] = i
            pa = lr_to_partition(aL, aR, m)
            # b: keep right-only blocks of px, connect left port q_reps[i] to R_i(px)
            bR = [tx_idx[c] if c in tx_idx else (m + 10 + c) for c in Rx]
            bL = [100 + y for y in range(m)]
            for i, qr in enumerate(q_reps):
                bL[qr] = i
            pb = lr_to_partition(bL, bR, m)
            assert is_non_crossing(pa) and is_non_crossing(pb)
            return pa, pb

        if m <= 2:
            for cx in codes:
                px = parts[cx]
                rx = rank_partition(px, m)
                for cy in codes:
                    py = parts[cy]
                    ry = rank_partition(py, m)
                    if rx <= ry:
                        pa, pb = build_ab(px, py)
                        assert mul_partitions(mul_partitions(pa, py, m), pb, m) == px
        else:
            # For m = 3, test every x against a representative of every rank r >= rank(x)
            reps = [by_rank[r][0] for r in range(m + 1)]
            for cx in codes:
                px = parts[cx]
                rx = rank_partition(px, m)
                for r in range(rx, m + 1):
                    py = reps[r]
                    pa, pb = build_ab(px, py)
                    assert mul_partitions(mul_partitions(pa, py, m), pb, m) == px

        # Verify generation of ALL NC_{2m} by 2 x m grid slices (so G_m == NC_{2m})
        gens = {slice_mask_to_partition(mask, m) for mask in range(1 << (2 * m - 1))}
        # Also include vertical edges on R (pure vertical column) via slice with full horiz
        closure = set(gens)
        frontier = list(gens)
        while frontier:
            cur = frontier.pop()
            for g in gens:
                nxt = mul_partitions(cur, g, m)
                if nxt not in closure:
                    closure.add(nxt)
                    frontier.append(nxt)
        assert len(closure) == expected_cat
        print(f"  m={m}: |G_m| = |NC_{2*m}| = C_{2*m} = {expected_cat}, all {expected_cat * expected_cat} products & J-classes PASS")


# ==============================================================================
# 2. Exact Deterministic van Emde Boas Tree (Lemma 4.1)
# ==============================================================================

class VEBTree:
    """Deterministic van Emde Boas tree on universe 2^b with exact bottom-up build."""
    def __init__(self, b):
        self.b = b
        self.mn = -1
        self.mx = -1
        if b > 1:
            self.h = b >> 1
            self.l = b - self.h
            self.mask_l = (1 << self.l) - 1
            self.summary = VEBTree(self.h)
            self.cluster = [VEBTree(self.l) for _ in range(1 << self.h)]
        else:
            self.h = 0
            self.l = 0
            self.mask_l = 0
            self.summary = None
            self.cluster = None

    def word_recurrence_count(self):
        if self.b <= 1:
            return 1
        return (1 << self.h) + self.summary.word_recurrence_count() + sum(
            c.word_recurrence_count() for c in self.cluster
        )

    def build_from_present(self, present, offset=0, work_counter=None):
        """True bottom-up O(2^b) initialization from boolean array `present`."""
        if self.b == 1:
            if work_counter is not None:
                work_counter[0] += 1
            p0 = present[offset]
            p1 = present[offset + 1]
            if p0 and p1:
                self.mn = 0
                self.mx = 1
            elif p0:
                self.mn = 0
                self.mx = 0
            elif p1:
                self.mn = 1
                self.mx = 1
            else:
                self.mn = -1
                self.mx = -1
            return

        num_c = 1 << self.h
        for hi in range(num_c):
            self.cluster[hi].build_from_present(
                present, offset + (hi << self.l), work_counter
            )

        hi_0 = -1
        for hi in range(num_c):
            if self.cluster[hi].mn != -1:
                hi_0 = hi
                break
        if work_counter is not None:
            work_counter[0] += num_c

        sum_pres = [False] * num_c
        if hi_0 == -1:
            self.mn = -1
            self.mx = -1
            self.summary.build_from_present(sum_pres, 0, work_counter)
            return

        lo_0 = self.cluster[hi_0].mn
        self.mn = (hi_0 << self.l) | lo_0
        del_cnt = [0]
        self.cluster[hi_0].delete(lo_0, del_cnt)
        assert del_cnt[0] <= ceil_log2(self.l) + 1 <= num_c
        if work_counter is not None:
            work_counter[0] += del_cnt[0]

        last_nonempty = -1
        for hi in range(num_c):
            if self.cluster[hi].mn != -1:
                sum_pres[hi] = True
                last_nonempty = hi
        if work_counter is not None:
            work_counter[0] += num_c

        self.summary.build_from_present(sum_pres, 0, work_counter)
        if last_nonempty == -1:
            self.mx = self.mn
        else:
            self.mx = (last_nonempty << self.l) | self.cluster[last_nonempty].mx

    def insert(self, x, counter=None):
        if counter is not None:
            counter[0] += 1
        if self.mn == -1:
            self.mn = x
            self.mx = x
            return
        if x == self.mn or x == self.mx:
            return
        if x < self.mn:
            x, self.mn = self.mn, x
        if self.b > 1:
            hi = x >> self.l
            lo = x & self.mask_l
            c = self.cluster[hi]
            if c.mn == -1:
                self.summary.insert(hi, counter)
                c.mn = lo
                c.mx = lo
            else:
                c.insert(lo, counter)
        if x > self.mx:
            self.mx = x

    def delete(self, x, counter=None):
        if counter is not None:
            counter[0] += 1
        if self.mn == -1:
            return
        if self.mn == self.mx:
            if x == self.mn:
                self.mn = -1
                self.mx = -1
            return
        if self.b == 1:
            self.mn = 1 if x == 0 else 0
            self.mx = self.mn
            return
        if x == self.mn:
            first_c = self.summary.mn
            x = (first_c << self.l) | self.cluster[first_c].mn
            self.mn = x
        hi = x >> self.l
        lo = x & self.mask_l
        c = self.cluster[hi]
        if c.mn == c.mx:
            assert c.mn == lo
            c.mn = -1
            c.mx = -1
            self.summary.delete(hi, counter)
            if x == self.mx:
                sum_max = self.summary.mx
                if sum_max == -1:
                    self.mx = self.mn
                else:
                    self.mx = (sum_max << self.l) | self.cluster[sum_max].mx
        else:
            c.delete(lo, counter)
            if x == self.mx:
                self.mx = (hi << self.l) | c.mx

    def pred_le(self, x, counter=None):
        if counter is not None:
            counter[0] += 1
        if self.mn == -1 or x < self.mn:
            return -1
        if x >= self.mx:
            return self.mx
        if self.b == 1:
            return 0
        hi = x >> self.l
        lo = x & self.mask_l
        c = self.cluster[hi]
        if c.mn != -1 and lo >= c.mn:
            return (hi << self.l) | c.pred_le(lo, counter)
        pred_c = self.summary.pred_le(hi - 1, counter)
        if pred_c == -1:
            return self.mn
        return (pred_c << self.l) | self.cluster[pred_c].mx


def check_veb():
    print("[Check 2] Deterministic van Emde Boas tree (Lemma 4.1)...")
    W = {1: 1}
    for b in range(2, 65):
        h = b >> 1
        l = b - h
        assert ceil_log2(l) + 1 <= (1 << h)
        W[b] = (1 << h) + W[h] + (1 << h) * W[l]
        assert W[b] == (1 << (b + 1)) - 3
    for b in range(1, 13):
        t = VEBTree(b)
        assert t.word_recurrence_count() == (1 << (b + 1)) - 3

    seed = 987654321
    def next_u32():
        nonlocal seed
        seed = (1664525 * seed + 1013904223) & 0xFFFFFFFF
        return seed

    for b in (1, 2, 3, 5, 8):
        U = 1 << b
        depth_cap = ceil_log2(b) + 1
        # Verify strictly linear O(W(b)) bottom-up build on empty, edge singletons, full, and random sets
        edge_cases = [
            [False] * U,
            [i == 0 for i in range(U)],
            [i == U - 1 for i in range(U)],
            [True] * U,
            [(next_u32() & 3) == 0 for _ in range(U)],
        ]
        for present in edge_cases:
            snap = list(present)
            ref = {i for i, flg in enumerate(present) if flg}
            veb = VEBTree(b)
            work = [0]
            veb.build_from_present(present, 0, work)
            assert present == snap
            assert work[0] <= 3 * W[b], f"b={b}, build work={work[0]} > 3*W(b)={3 * W[b]}"
            for q in range(U):
                cnt = [0]
                got = veb.pred_le(q, cnt)
                assert cnt[0] <= depth_cap
                cands = [x for x in ref if x <= q]
                exp = max(cands) if cands else -1
                assert got == exp

        # Dynamic insert/delete/pred_le stress starting from last random case
        for _ in range(400):
            x = next_u32() & (U - 1)
            cnt = [0]
            if x in ref:
                ref.remove(x)
                veb.delete(x, cnt)
            else:
                ref.add(x)
                veb.insert(x, cnt)
            assert cnt[0] <= depth_cap, f"b={b}, depth={cnt[0]} > {depth_cap}"
            for _ in range(4):
                q = next_u32() & (U - 1)
                cnt = [0]
                got = veb.pred_le(q, cnt)
                assert cnt[0] <= depth_cap
                cands = [y for y in ref if y <= q]
                exp = max(cands) if cands else -1
                assert got == exp

    # Also verify O(W(b)) build work on larger b = 12 (U = 4096) for empty & late-singleton inputs
    b = 12
    U = 1 << b
    for present in ([False] * U, [i == U - 1 for i in range(U)], [(i & 7) == 0 for i in range(U)]):
        veb = VEBTree(b)
        work = [0]
        veb.build_from_present(present, 0, work)
        assert work[0] <= 3 * W[b]
    print("  W(b) == 2^(b+1) - 3 (b=1..64), true O(W(b)) bottom-up build, and depth <= ceil(log2 b)+1 PASS")


# ==============================================================================
# 3. Exact Integer Verification of Bit Budget & Height Bounds (Lemmas 3.1, 6.1)
# ==============================================================================

def check_bit_budgets_and_heights():
    print("[Check 3] Exact bit-budget & height inequalities (Lemmas 3.1, 6.1)...")
    # Test all integer L = floor(log2 n) in [64, 1024] and all 2 <= m <= L // 32
    count = 0
    for L in range(64, 1025):
        for m in range(2, (L // 32) + 1):
            count += 1
            # Lemma 3.1(1)
            q_floor = L // (16 * m)
            assert q_floor >= 2
            k = floor_log2(q_floor)
            B = 1 << k
            assert B >= 2
            assert 4 * m <= L // 8
            assert 8 * m <= L // 4
            assert 4 * m * B <= L // 4
            assert 8 * m + 2 * ceil_log2(m) <= L // 2
            # Lemma 6.1(3): log2(2 + (L+1)/m) <= 7 * log2(B) = 7 * k
            # Exact integer check: 2^(7k) * m >= (2m + L + 1)
            assert (1 << (7 * k)) * m >= 2 * m + L + 1
    # Check Section 7 crossover: for L >= 64 and m > L // 32 (so m >= (L // 32) + 1):
    #   L / m < 32  =>  2 + (L+1)/m <= 35 < 64 = 2^6, and 6 * m >= 6*(L/32) = 3L/16 > L/6
    for L in range(64, 1025):
        m_min = (L // 32) + 1
        assert 2 * m_min + (L + 1) < (1 << 6) * m_min
        assert 6 * m_min * 6 >= L  # actually m * floor_log2(L) >= m * 6 > L/6
        assert floor_log2(L) * m_min * 6 >= L
    print(f"  Verified {count} exact (L, m) pairs across L in [64, 1024]: all inequalities PASS")


# ==============================================================================
# 4. Algorithm A: J-Class Contiguous-Chunk vEB Decomposition (Theorem 5.3)
# ==============================================================================

class AlgorithmA:
    def __init__(self, n, m, ops):
        self.n = n
        self.m = m
        self.ops = ops
        self.b = ceil_log2(n + 2)

        self.slice_mask = [0] * (n + 1)
        self.slice_mask[n] = ((1 << m) - 1) << (m - 1)

        self.T_val = [[None] * (n + 1) for _ in range(m + 1)]
        self.T_prev = [[0] * (n + 1) for _ in range(m + 1)]
        self.T_next = [[0] * (n + 1) for _ in range(m + 1)]
        self.T_head = [0] * (m + 1)
        self.T_tail = [0] * (m + 1)

        self.Tp_val = [[None] * (n + 1) for _ in range(m + 1)]
        self.Tp_end = [[0] * (n + 1) for _ in range(m + 1)]
        self.Tp_is_Jr = [[False] * (n + 1) for _ in range(m + 1)]
        self.Tp_prev = [[0] * (n + 1) for _ in range(m + 1)]
        self.Tp_next = [[0] * (n + 1) for _ in range(m + 1)]
        self.Tp_group = [[0] * (n + 1) for _ in range(m + 1)]
        self.Tp_head = [0] * (m + 1)
        self.Tp_tail = [0] * (m + 1)
        self.Tp_count = [0] * (m + 1)

        self.G_members = [[None] * (n + 1) for _ in range(m + 1)]
        self.V = [None] + [VEBTree(self.b) for _ in range(m)]

        self.max_u = 0
        self.max_v = 0
        self.max_veb_ops_update = 0
        self.max_veb_ops_query = 0
        self.hit_case_A = 0
        self.hit_case_B = 0
        self.hit_case_C_absorb_left = 0
        self.hit_case_C_absorb_right = 0
        self.hit_case_C_empty_W = 0

        self._build_initial()

    def _build_initial(self):
        n, m, ops = self.n, self.m, self.ops
        for i in range(1, n + 1):
            self.T_val[m][i] = ops.from_slice_mask(self.slice_mask[i])
            self.T_prev[m][i] = i - 1
            self.T_next[m][i] = i + 1 if i < n else 0
        self.T_head[m] = 1
        self.T_tail[m] = n

        U = 1 << self.b
        for r in range(m, 0, -1):
            cur = self.T_head[r]
            runs = []
            while cur != 0:
                val = self.T_val[r][cur]
                is_jr = (ops.get_rank(val) == r)
                if runs and runs[-1][3] and is_jr and ops.get_rank(ops.do_mul(runs[-1][2], val)) == r:
                    s0, _, v0, _ = runs[-1]
                    runs[-1] = (s0, cur, ops.do_glue(v0, val), True)
                else:
                    runs.append((cur, cur, val, is_jr))
                cur = self.T_next[r][cur]

            self.Tp_count[r] = len(runs)
            present = [False] * U
            for idx, (s, e, v, is_jr) in enumerate(runs):
                self.Tp_val[r][s] = v
                self.Tp_end[r][s] = e
                self.Tp_is_Jr[r][s] = is_jr
                self.Tp_prev[r][s] = runs[idx - 1][0] if idx > 0 else 0
                self.Tp_next[r][s] = runs[idx + 1][0] if idx + 1 < len(runs) else 0
                self.Tp_group[r][s] = 0
                present[s] = True
            self.Tp_head[r] = runs[0][0] if runs else 0
            self.Tp_tail[r] = runs[-1][0] if runs else 0
            self.V[r].build_from_present(present)

            if len(runs) >= 2:
                groups = self._make_groups(r, [s for (s, _, _, _) in runs])
                for idx, (gk, gval) in enumerate(groups):
                    self.T_val[r - 1][gk] = gval
                    self.T_prev[r - 1][gk] = groups[idx - 1][0] if idx > 0 else 0
                    self.T_next[r - 1][gk] = groups[idx + 1][0] if idx + 1 < len(groups) else 0
                self.T_head[r - 1] = groups[0][0]
                self.T_tail[r - 1] = groups[-1][0]

    def _partition_23(self, seq):
        L = len(seq)
        if L == 0:
            return []
        assert L >= 2
        chunks = []
        i = 0
        rem = L
        while rem > 0:
            if rem == 4:
                chunks.append(seq[i:i + 2])
                chunks.append(seq[i + 2:i + 4])
                break
            elif rem == 2:
                chunks.append(seq[i:i + 2])
                break
            else:
                chunks.append(seq[i:i + 3])
                i += 3
                rem -= 3
        return chunks

    def _make_groups(self, r, run_keys):
        ops = self.ops
        chunks = self._partition_23(run_keys)
        groups = []
        for ch in chunks:
            gk = ch[0]
            gval = ops.do_mul(self.Tp_val[r][ch[0]], self.Tp_val[r][ch[1]])
            if len(ch) == 3:
                gval = ops.do_mul(gval, self.Tp_val[r][ch[2]])
            assert ops.get_rank(gval) <= r - 1
            self.G_members[r][gk] = list(ch)
            for mk in ch:
                self.Tp_group[r][mk] = gk
            groups.append((gk, gval))
        return groups

    def _splice_list(self, prev_arr, next_arr, head_arr, tail_arr, r, x_left, x_right, new_keys):
        if not new_keys:
            if x_left != 0:
                next_arr[r][x_left] = x_right
            else:
                head_arr[r] = x_right
            if x_right != 0:
                prev_arr[r][x_right] = x_left
            else:
                tail_arr[r] = x_left
            return
        first_k = new_keys[0]
        last_k = new_keys[-1]
        if x_left != 0:
            next_arr[r][x_left] = first_k
        else:
            head_arr[r] = first_k
        if x_right != 0:
            prev_arr[r][x_right] = last_k
        else:
            tail_arr[r] = last_k
        for idx, k in enumerate(new_keys):
            prev_arr[r][k] = x_left if idx == 0 else new_keys[idx - 1]
            next_arr[r][k] = x_right if idx + 1 == len(new_keys) else new_keys[idx + 1]

    def _update_level(self, r, old_keys, new_items, x_left, x_right, veb_op_count):
        u_r = len(old_keys)
        v_r = len(new_items)
        if u_r > self.max_u:
            self.max_u = u_r
        if v_r > self.max_v:
            self.max_v = v_r
        assert u_r <= 6 and v_r <= 6, f"Chunk invariant failed: u={u_r}, v={v_r}"
        if u_r == 0 and v_r == 0:
            return

        ops = self.ops
        if r == 0:
            for k, val in new_items:
                assert ops.get_rank(val) == 0
                self.T_val[0][k] = val
            self._splice_list(self.T_prev, self.T_next, self.T_head, self.T_tail,
                              0, x_left, x_right, [k for k, _ in new_items])
            return

        # Phase 1a
        if x_left != 0:
            first_touch = x_left
        elif old_keys:
            first_touch = old_keys[0]
        else:
            first_touch = x_right

        if x_right != 0:
            last_touch = x_right
        elif old_keys:
            last_touch = old_keys[-1]
        else:
            last_touch = x_left

        if first_touch == 0:
            old_runs = []
            a_L = 0
            b_R = 0
            run_prev = 0
            run_next = 0
        else:
            r_start = self.V[r].pred_le(first_touch)
            r_end = self.V[r].pred_le(last_touch)
            veb_op_count[0] += 2
            assert r_start != -1 and r_end != -1 and r_start <= r_end
            old_runs = []
            cur = r_start
            while True:
                old_runs.append(cur)
                if cur == r_end:
                    break
                cur = self.Tp_next[r][cur]
                assert cur != 0
            assert len(old_runs) <= u_r + 2
            a_L = r_start
            b_R = self.Tp_end[r][r_end]
            run_prev = self.Tp_prev[r][r_start]
            run_next = self.Tp_next[r][r_end]

        # Phase 1b
        for k, val in new_items:
            assert ops.get_rank(val) <= r
            self.T_val[r][k] = val
        self._splice_list(self.T_prev, self.T_next, self.T_head, self.T_tail,
                          r, x_left, x_right, [k for k, _ in new_items])

        # Phase 1c
        pieces = []
        if x_left != 0:
            vxL = self.T_val[r][x_left]
            if ops.get_rank(vxL) == r:
                vL = vxL if a_L == x_left else ops.do_glue(self.T_val[r][a_L], vxL)
                pieces.append((a_L, x_left, vL, True))
            else:
                assert a_L == x_left
                pieces.append((x_left, x_left, vxL, False))
        for k, val in new_items:
            pieces.append((k, k, val, ops.get_rank(val) == r))
        if x_right != 0:
            vxR = self.T_val[r][x_right]
            if ops.get_rank(vxR) == r:
                vR = vxR if x_right == b_R else ops.do_glue(vxR, self.T_val[r][b_R])
                pieces.append((x_right, b_R, vR, True))
            else:
                assert b_R == x_right
                pieces.append((x_right, x_right, vxR, False))

        new_runs = []
        for s, e, v, is_jr in pieces:
            if new_runs and new_runs[-1][3] and is_jr and ops.get_rank(ops.do_mul(new_runs[-1][2], v)) == r:
                s0, _, v0, _ = new_runs[-1]
                new_runs[-1] = (s0, e, ops.do_glue(v0, v), True)
            else:
                new_runs.append((s, e, v, is_jr))
        assert len(new_runs) <= v_r + 2

        # Phase 2
        old_count = self.Tp_count[r]
        new_count = old_count - len(old_runs) + len(new_runs)
        old_groups = []
        left_rem = []
        right_rem = []
        g_left = 0
        g_right = 0

        if old_count <= 1:
            self.hit_case_A += 1
        elif new_count <= 1:
            self.hit_case_B += 1
            cur = self.T_head[r - 1]
            while cur != 0:
                old_groups.append(cur)
                cur = self.T_next[r - 1][cur]
        else:
            assert len(old_runs) >= 1
            g_first = self.Tp_group[r][old_runs[0]]
            g_last = self.Tp_group[r][old_runs[-1]]
            cur = g_first
            while True:
                old_groups.append(cur)
                if cur == g_last:
                    break
                cur = self.T_next[r - 1][cur]
                assert cur != 0
            for mk in self.G_members[r][g_first]:
                if mk < old_runs[0]:
                    left_rem.append(mk)
            for mk in self.G_members[r][g_last]:
                if mk > old_runs[-1]:
                    right_rem.append(mk)

            W_len = len(left_rem) + len(new_runs) + len(right_rem)
            if W_len == 0:
                self.hit_case_C_empty_W += 1
            elif W_len == 1:
                g_p = self.T_prev[r - 1][g_first]
                if g_p != 0:
                    self.hit_case_C_absorb_left += 1
                    old_groups = [g_p] + old_groups
                    left_rem = list(self.G_members[r][g_p]) + left_rem
                else:
                    g_n = self.T_next[r - 1][g_last]
                    assert g_n != 0
                    self.hit_case_C_absorb_right += 1
                    old_groups = old_groups + [g_n]
                    right_rem = right_rem + list(self.G_members[r][g_n])

            g_left = self.T_prev[r - 1][old_groups[0]]
            g_right = self.T_next[r - 1][old_groups[-1]]

        # Mutate T'_r and V[r]
        for k in old_runs:
            self.V[r].delete(k)
            veb_op_count[0] += 1
            self.Tp_group[r][k] = 0
        new_run_keys = []
        for s, e, v, is_jr in new_runs:
            self.Tp_val[r][s] = v
            self.Tp_end[r][s] = e
            self.Tp_is_Jr[r][s] = is_jr
            self.Tp_group[r][s] = 0
            self.V[r].insert(s)
            veb_op_count[0] += 1
            new_run_keys.append(s)
        self._splice_list(self.Tp_prev, self.Tp_next, self.Tp_head, self.Tp_tail,
                          r, run_prev, run_next, new_run_keys)
        self.Tp_count[r] = new_count

        if new_count <= 1:
            if old_groups:
                for gk in old_groups:
                    self.G_members[r][gk] = None
                assert len(old_groups) <= 6
                self._update_level(r - 1, old_groups, [], 0, 0, veb_op_count)
            return

        if old_count <= 1:
            W = []
            cur = self.Tp_head[r]
            while cur != 0:
                W.append(cur)
                cur = self.Tp_next[r][cur]
            new_groups = self._make_groups(r, W)
            assert len(new_groups) <= 4
            self._update_level(r - 1, [], new_groups, 0, 0, veb_op_count)
        else:
            for gk in old_groups:
                self.G_members[r][gk] = None
            W = left_rem + new_run_keys + right_rem
            new_groups = self._make_groups(r, W)
            assert len(old_groups) <= 6 and len(new_groups) <= 4
            self._update_level(r - 1, old_groups, new_groups, g_left, g_right, veb_op_count)

    def check_all_invariants(self):
        """Exhaustively verify invariants (I1)-(I4) across every level r = 0..m."""
        ops = self.ops
        for r in range(self.m + 1):
            # Walk T_r
            t_keys = []
            cur = self.T_head[r]
            prev = 0
            while cur != 0:
                assert self.T_prev[r][cur] == prev
                if t_keys:
                    assert t_keys[-1] < cur
                assert ops.get_rank(self.T_val[r][cur]) <= r
                t_keys.append(cur)
                prev = cur
                cur = self.T_next[r][cur]
            assert prev == self.T_tail[r]
            if r == self.m:
                assert t_keys == list(range(1, self.n + 1))

            if r == 0:
                continue

            # Walk T'_r and verify (I2), (I3), V[r]
            tp_keys = []
            cur = self.Tp_head[r]
            prev = 0
            while cur != 0:
                assert self.Tp_prev[r][cur] == prev
                if tp_keys:
                    assert tp_keys[-1] < cur
                tp_keys.append(cur)
                prev = cur
                cur = self.Tp_next[r][cur]
            assert prev == self.Tp_tail[r]
            assert len(tp_keys) == self.Tp_count[r]

            # Recompute maximal runs from T_r independently
            exp_runs = []
            for k in t_keys:
                val = self.T_val[r][k]
                is_jr = (ops.get_rank(val) == r)
                if exp_runs and exp_runs[-1][3] and is_jr and ops.get_rank(ops.do_mul(exp_runs[-1][2], val)) == r:
                    s0, _, v0, _ = exp_runs[-1]
                    exp_runs[-1] = (s0, k, ops.do_glue(v0, val), True)
                else:
                    exp_runs.append((k, k, val, is_jr))
            assert len(exp_runs) == len(tp_keys)
            for (s, e, v, is_jr), k in zip(exp_runs, tp_keys):
                assert s == k
                assert self.Tp_end[r][k] == e
                assert self.Tp_val[r][k] == v
                assert self.Tp_is_Jr[r][k] == is_jr

            # Verify V[r] matches tp_keys on all endpoints
            for k in t_keys:
                got = self.V[r].pred_le(k)
                exp = max(s for s in tp_keys if s <= k)
                assert got == exp

            # Verify (I3): pair-collapsing
            for i in range(len(tp_keys) - 1):
                p = ops.do_mul(self.Tp_val[r][tp_keys[i]], self.Tp_val[r][tp_keys[i + 1]])
                assert ops.get_rank(p) <= r - 1

            # Verify (I4): 2-3 grouping matches T_{r-1}
            t_below = []
            cur = self.T_head[r - 1]
            while cur != 0:
                t_below.append(cur)
                cur = self.T_next[r - 1][cur]
            if len(tp_keys) <= 1:
                assert t_below == []
            else:
                flat = []
                for g in t_below:
                    mems = self.G_members[r][g]
                    assert len(mems) in (2, 3) and mems[0] == g
                    prod = self.Tp_val[r][mems[0]]
                    for mk in mems[1:]:
                        prod = ops.do_mul(prod, self.Tp_val[r][mk])
                    assert prod == self.T_val[r - 1][g]
                    for mk in mems:
                        assert self.Tp_group[r][mk] == g
                        flat.append(mk)
                assert flat == tp_keys

    def toggle_edge(self, kind, col, row):
        m = self.m
        bit = row if kind == 'V' else (m - 1) + row
        self.slice_mask[col] ^= (1 << bit)
        new_val = self.ops.from_slice_mask(self.slice_mask[col])
        veb_ops = [0]
        x_left = col - 1 if col > 1 else 0
        x_right = col + 1 if col < self.n else 0
        self._update_level(m, [col], [(col, new_val)], x_left, x_right, veb_ops)
        assert veb_ops[0] <= 18 * m, f"Exceeded 18m vEB op budget: {veb_ops[0]} > {18 * m}"
        if veb_ops[0] > self.max_veb_ops_update:
            self.max_veb_ops_update = veb_ops[0]

    def _range_eval(self, r, p, q, veb_ops):
        ops = self.ops
        if r == 0:
            if p == q:
                return self.T_val[0][p]
            return ops.do_glue(self.T_val[0][p], self.T_val[0][q])

        a1 = self.V[r].pred_le(p)
        a2 = self.V[r].pred_le(q)
        veb_ops[0] += 2
        if a1 == a2:
            if p == q:
                return self.T_val[r][p]
            return ops.do_glue(self.T_val[r][p], self.T_val[r][q])

        b1 = self.Tp_end[r][a1]
        p_left = self.T_val[r][p] if p == b1 else ops.do_glue(self.T_val[r][p], self.T_val[r][b1])
        p_right = self.T_val[r][q] if a2 == q else ops.do_glue(self.T_val[r][a2], self.T_val[r][q])

        u = self.Tp_next[r][a1]
        v = self.Tp_prev[r][a2]
        if u == 0 or v == 0 or u > v:
            return ops.do_mul(p_left, p_right)

        g1 = self.Tp_group[r][u]
        g2 = self.Tp_group[r][v]
        if g1 == g2:
            mid = self.Tp_val[r][u]
            cur = u
            while cur != v:
                cur = self.Tp_next[r][cur]
                mid = ops.do_mul(mid, self.Tp_val[r][cur])
            return ops.do_mul(ops.do_mul(p_left, mid), p_right)

        m1 = self.G_members[r][g1]
        idx1 = m1.index(u)
        q_left = self.Tp_val[r][m1[idx1]]
        for mk in m1[idx1 + 1:]:
            q_left = ops.do_mul(q_left, self.Tp_val[r][mk])

        m2 = self.G_members[r][g2]
        idx2 = m2.index(v)
        q_right = self.Tp_val[r][m2[0]]
        for mk in m2[1:idx2 + 1]:
            q_right = ops.do_mul(q_right, self.Tp_val[r][mk])

        p_next = self.T_next[r - 1][g1]
        q_prev = self.T_prev[r - 1][g2]
        if p_next == 0 or q_prev == 0 or p_next > q_prev:
            mid = ops.do_mul(q_left, q_right)
        else:
            inner = self._range_eval(r - 1, p_next, q_prev, veb_ops)
            mid = ops.do_mul(ops.do_mul(q_left, inner), q_right)
        return ops.do_mul(ops.do_mul(p_left, mid), p_right)

    def range_prod(self, L, R, veb_ops):
        if L > R:
            return self.ops.identity
        return self._range_eval(self.m, L, R, veb_ops)

    def connected(self, x1, y1, x2, y2):
        if x1 > x2:
            x1, y1, x2, y2 = x2, y2, x1, y1
        veb_ops = [0]
        A = self.range_prod(1, x1 - 1, veb_ops)
        B = self.range_prod(x1, x2 - 1, veb_ops)
        C = self.range_prod(x2, self.n, veb_ops)
        assert veb_ops[0] <= 6 * self.m, f"Exceeded 6m vEB op budget: {veb_ops[0]} > {6 * self.m}"
        if veb_ops[0] > self.max_veb_ops_query:
            self.max_veb_ops_query = veb_ops[0]
        return self.ops.query_conn(A, B, C, y1, y2)


# ==============================================================================
# 5. Algorithm B: Word-Packed B-ary Segment Tree over G_m (Theorem 6.2)
# ==============================================================================

class AlgorithmB:
    """Exact bit-packed B-ary segment tree over G_m (B = 2^k)."""
    def __init__(self, n, m, k, ops_table):
        self.n = n
        self.m = m
        self.k = k
        self.B = 1 << k
        self.ops = ops_table
        self.bits = 4 * m
        self.slot_mask = (1 << self.bits) - 1
        self.id_code = ops_table.identity

        # Precompute PROD_B over all B-tuples of valid Dyck codes
        self.prod_B = {}

        def fill_prod(slot, word, acc):
            if slot == self.B:
                self.prod_B[word] = acc
                return
            shift = slot * self.bits
            for g in ops_table.codes:
                fill_prod(slot + 1, word | (g << shift), ops_table.do_mul(acc, g))

        fill_prod(0, 0, self.id_code)

        # Precompute SHIFT, CLEAR_MASK, MASK_SUFFIX, MASK_PREFIX, ID_PREFIX, ID_SUFFIX
        self.shift = [0] * self.B
        self.clear_mask = [0] * self.B
        full_mask = (1 << (self.B * self.bits)) - 1
        cur_shift = 0
        for c in range(self.B):
            self.shift[c] = cur_shift
            self.clear_mask[c] = full_mask ^ (self.slot_mask << cur_shift)
            cur_shift += self.bits

        self.mask_suffix = [0] * self.B
        self.mask_prefix = [0] * self.B
        self.id_prefix = [0] * self.B
        self.id_suffix = [0] * self.B
        for c in range(self.B):
            ms = 0
            ip = 0
            for j in range(self.B):
                if j >= c:
                    ms |= self.slot_mask << self.shift[j]
                else:
                    ip |= self.id_code << self.shift[j]
            self.mask_suffix[c] = ms
            self.id_prefix[c] = ip

            mp = 0
            isuf = 0
            for j in range(self.B):
                if j <= c:
                    mp |= self.slot_mask << self.shift[j]
                else:
                    isuf |= self.id_code << self.shift[j]
            self.mask_prefix[c] = mp
            self.id_suffix[c] = isuf

        # Edge masks (0-indexed leaves 0..n-1)
        self.slice_mask = [0] * n
        self.slice_mask[n - 1] = ((1 << m) - 1) << (m - 1)

        # Build bottom-up levels
        self.vals = [[ops_table.from_slice_mask(self.slice_mask[i]) for i in range(n)]]
        self.packed = [None]
        cur_n = n
        while cur_n > 1:
            prev_vals = self.vals[-1]
            nxt_n = (cur_n + self.B - 1) >> self.k
            p_arr = [0] * nxt_n
            v_arr = [0] * nxt_n
            for p in range(nxt_n):
                w = 0
                base = p << self.k
                for c in range(self.B):
                    code = prev_vals[base + c] if base + c < cur_n else self.id_code
                    w |= code << self.shift[c]
                p_arr[p] = w
                v_arr[p] = self.prod_B[w]
            self.packed.append(p_arr)
            self.vals.append(v_arr)
            cur_n = nxt_n

        self.height = len(self.vals) - 1
        total_nodes = sum(len(lvl) for lvl in self.vals)
        assert total_nodes <= 2 * n + self.height - 1

    def toggle_edge(self, kind, col, row):
        # col is 1-based; convert to 0-based leaf index
        idx = col - 1
        bit = row if kind == 'V' else (self.m - 1) + row
        self.slice_mask[idx] ^= (1 << bit)
        code = self.ops.from_slice_mask(self.slice_mask[idx])
        self.vals[0][idx] = code
        u = idx
        for lvl in range(1, self.height + 1):
            p = u >> self.k
            c = u & (self.B - 1)
            w = (self.packed[lvl][p] & self.clear_mask[c]) | (code << self.shift[c])
            self.packed[lvl][p] = w
            code = self.prod_B[w]
            self.vals[lvl][p] = code
            u = p

    def range_prod(self, L, R):
        # 1-based inclusive [L, R]
        if L > R:
            return self.id_code
        u = L - 1
        v = R - 1
        if self.height == 0:
            return self.vals[0][u]
        left_p = self.id_code
        right_p = self.id_code
        lvl = 1
        while (u >> self.k) != (v >> self.k):
            pu = u >> self.k
            cu = u & (self.B - 1)
            sub_L = (self.packed[lvl][pu] & self.mask_suffix[cu]) | self.id_prefix[cu]
            left_p = self.ops.do_mul(left_p, self.prod_B[sub_L])
            u = pu + 1

            pv = v >> self.k
            cv = v & (self.B - 1)
            sub_R = (self.packed[lvl][pv] & self.mask_prefix[cv]) | self.id_suffix[cv]
            right_p = self.ops.do_mul(self.prod_B[sub_R], right_p)
            v = pv - 1

            lvl += 1
            if u > v:
                return self.ops.do_mul(left_p, right_p)

        p = u >> self.k
        cu = u & (self.B - 1)
        cv = v & (self.B - 1)
        mask = self.mask_suffix[cu] & self.mask_prefix[cv]
        fill = self.id_prefix[cu] | self.id_suffix[cv]
        mid_p = self.prod_B[(self.packed[lvl][p] & mask) | fill]
        return self.ops.do_mul(self.ops.do_mul(left_p, mid_p), right_p)

    def connected(self, x1, y1, x2, y2):
        if x1 > x2:
            x1, y1, x2, y2 = x2, y2, x1, y1
        A = self.range_prod(1, x1 - 1)
        B = self.range_prod(x1, x2 - 1)
        C = self.range_prod(x2, self.n)
        return self.ops.query_conn(A, B, C, y1, y2)


# ==============================================================================
# 6. Algorithm C: Primal-Dual MST on Fixed n x m Grid (§7)
# ==============================================================================

class AlgorithmCPrimalDual:
    """Exact primal-dual MST maintenance on the fixed embedded n x m grid graph G_0."""
    def __init__(self, n, m):
        self.n = n
        self.m = m
        self.N = n * m
        # Primal vertices: (col 1..n, row 0..m-1) -> (col - 1) * m + row
        # Dual faces: interior squares (c in 1..n-1, r in 0..m-2) -> (c - 1)*(m - 1) + r;
        # outer face INF -> (n - 1)*(m - 1)
        self.F = (n - 1) * (m - 1) + 1
        self.INF = self.F - 1

        # Build all grid edges with primal endpoints (u, v) and dual endpoints (f1, f2)
        self.edges = {}  # key (kind, col, row) -> edge_id
        self.primal_uv = []
        self.dual_ff = []
        self.weight = []  # 1 = absent, 0 = present

        def face_id(c, r):
            if 1 <= c <= n - 1 and 0 <= r <= m - 2:
                return (c - 1) * (m - 1) + r
            return self.INF

        for col in range(1, n + 1):
            for row in range(m - 1):
                eid = len(self.primal_uv)
                self.edges[('V', col, row)] = eid
                u = (col - 1) * m + row
                v = (col - 1) * m + (row + 1)
                f1 = face_id(col - 1, row)
                f2 = face_id(col, row)
                self.primal_uv.append((u, v))
                self.dual_ff.append((f1, f2))
                self.weight.append(1)

        for col in range(1, n):
            for row in range(m):
                eid = len(self.primal_uv)
                self.edges[('H', col, row)] = eid
                u = (col - 1) * m + row
                v = col * m + row
                f1 = face_id(col, row - 1)
                f2 = face_id(col, row)
                self.primal_uv.append((u, v))
                self.dual_ff.append((f1, f2))
                self.weight.append(1)

        # Initialize spanning tree T (all vertical edges + bottom horizontal edges)
        self.in_T = [False] * len(self.primal_uv)
        for col in range(1, n + 1):
            for row in range(m - 1):
                self.in_T[self.edges[('V', col, row)]] = True
        for col in range(1, n):
            self.in_T[self.edges[('H', col, 0)]] = True

        self.T_adj = [set() for _ in range(self.N)]
        self.D_adj = [set() for _ in range(self.F)]
        for eid, is_t in enumerate(self.in_T):
            if is_t:
                u, v = self.primal_uv[eid]
                self.T_adj[u].add((v, eid))
                self.T_adj[v].add((u, eid))
            else:
                f1, f2 = self.dual_ff[eid]
                self.D_adj[f1].add((f2, eid))
                self.D_adj[f2].add((f1, eid))
        self.verify_primal_dual_trees()

    def _find_tree_path_edges(self, adj, s, t):
        parent = {s: None}
        q = collections.deque([s])
        while q:
            u = q.popleft()
            if u == t:
                break
            for w, eid in adj[u]:
                if w not in parent:
                    parent[w] = (u, eid)
                    q.append(w)
        assert t in parent
        path = []
        cur = t
        while parent[cur] is not None:
            prev, eid = parent[cur]
            path.append(eid)
            cur = prev
        return path

    def _swap(self, out_T, in_T):
        assert self.in_T[out_T] and not self.in_T[in_T]
        u, v = self.primal_uv[out_T]
        self.T_adj[u].remove((v, out_T))
        self.T_adj[v].remove((u, out_T))
        f1, f2 = self.dual_ff[out_T]
        self.D_adj[f1].add((f2, out_T))
        self.D_adj[f2].add((f1, out_T))
        self.in_T[out_T] = False

        f1, f2 = self.dual_ff[in_T]
        self.D_adj[f1].remove((f2, in_T))
        self.D_adj[f2].remove((f1, in_T))
        u, v = self.primal_uv[in_T]
        self.T_adj[u].add((v, in_T))
        self.T_adj[v].add((u, in_T))
        self.in_T[in_T] = True

    def verify_primal_dual_trees(self):
        # Verify T is a spanning tree of G_0 (N-1 edges, connected)
        t_edges = sum(1 for flg in self.in_T if flg)
        d_edges = len(self.in_T) - t_edges
        assert t_edges == self.N - 1
        assert d_edges == self.F - 1
        # BFS on T
        vis = {0}
        q = collections.deque([0])
        while q:
            u = q.popleft()
            for w, _ in self.T_adj[u]:
                if w not in vis:
                    vis.add(w)
                    q.append(w)
        assert len(vis) == self.N
        # BFS on T*
        vis = {0}
        q = collections.deque([0])
        while q:
            u = q.popleft()
            for w, _ in self.D_adj[u]:
                if w not in vis:
                    vis.add(w)
                    q.append(w)
        assert len(vis) == self.F
        # Verify MST-weight optimality: sum_{e in T} w(e) == (#components of G) - 1
        g_adj = [[] for _ in range(self.N)]
        for eid, wt in enumerate(self.weight):
            if wt == 0:
                u, v = self.primal_uv[eid]
                g_adj[u].append(v)
                g_adj[v].append(u)
        comp_vis = [False] * self.N
        num_comps = 0
        for s in range(self.N):
            if not comp_vis[s]:
                num_comps += 1
                comp_vis[s] = True
                q = collections.deque([s])
                while q:
                    u = q.popleft()
                    for nb in g_adj[u]:
                        if not comp_vis[nb]:
                            comp_vis[nb] = True
                            q.append(nb)
        mst_weight = sum(self.weight[eid] for eid, flg in enumerate(self.in_T) if flg)
        assert mst_weight == num_comps - 1, (
            f"MST optimality violated: weight={mst_weight}, expected {num_comps - 1}"
        )

    def toggle_edge(self, kind, col, row):
        eid = self.edges[(kind, col, row)]
        if self.weight[eid] == 1:
            # Insert: weight 1 -> 0
            self.weight[eid] = 0
            if not self.in_T[eid]:
                u, v = self.primal_uv[eid]
                path = self._find_tree_path_edges(self.T_adj, u, v)
                max_e = max(path, key=lambda e: self.weight[e])
                if self.weight[max_e] == 1:
                    self._swap(max_e, eid)
        else:
            # Delete: weight 0 -> 1
            self.weight[eid] = 1
            if self.in_T[eid]:
                f1, f2 = self.dual_ff[eid]
                path = self._find_tree_path_edges(self.D_adj, f1, f2)
                min_e = min(path, key=lambda e: self.weight[e])
                if self.weight[min_e] == 0:
                    self._swap(eid, min_e)

    def connected(self, x1, y1, x2, y2):
        s = (x1 - 1) * self.m + y1
        t = (x2 - 1) * self.m + y2
        if s == t:
            return True
        path = self._find_tree_path_edges(self.T_adj, s, t)
        return max(self.weight[e] for e in path) == 0


# ==============================================================================
# Ground-Truth Naive BFS on n x m Grid
# ==============================================================================

class NaiveGrid:
    def __init__(self, n, m):
        self.n = n
        self.m = m
        self.V_edges = [[False] * (m - 1) for _ in range(n + 1)]
        self.H_edges = [[False] * m for _ in range(n + 1)]

    def toggle_edge(self, kind, col, row):
        if kind == 'V':
            self.V_edges[col][row] = not self.V_edges[col][row]
        else:
            self.H_edges[col][row] = not self.H_edges[col][row]

    def connected(self, x1, y1, x2, y2):
        if x1 == x2 and y1 == y2:
            return True
        vis = {(x1, y1)}
        q = collections.deque([(x1, y1)])
        while q:
            x, y = q.popleft()
            if y > 0 and self.V_edges[x][y - 1] and (x, y - 1) not in vis:
                if (x, y - 1) == (x2, y2):
                    return True
                vis.add((x, y - 1))
                q.append((x, y - 1))
            if y + 1 < self.m and self.V_edges[x][y] and (x, y + 1) not in vis:
                if (x, y + 1) == (x2, y2):
                    return True
                vis.add((x, y + 1))
                q.append((x, y + 1))
            if x > 1 and self.H_edges[x - 1][y] and (x - 1, y) not in vis:
                if (x - 1, y) == (x2, y2):
                    return True
                vis.add((x - 1, y))
                q.append((x - 1, y))
            if x < self.n and self.H_edges[x][y] and (x + 1, y) not in vis:
                if (x + 1, y) == (x2, y2):
                    return True
                vis.add((x + 1, y))
                q.append((x + 1, y))
        return False


def run_adversarial_and_random_A(n, m, ops, n_rand_ops, full_inv_every):
    alg = AlgorithmA(n, m, ops)
    naive = NaiveGrid(n, m)
    alg.check_all_invariants()

    def do_toggle(kind, col, row, check_inv=False):
        alg.toggle_edge(kind, col, row)
        naive.toggle_edge(kind, col, row)
        if check_inv:
            alg.check_all_invariants()

    # Phase 1: insert ALL horizontal edges (forces 1 single full-length J_m run!)
    for col in range(1, n):
        for row in range(m):
            do_toggle('H', col, row, check_inv=(n <= 15))
    alg.check_all_invariants()

    # Phase 2: split the single J_m run in the middle, then at left, then at right, then merge back!
    mid = max(1, n // 2)
    do_toggle('H', mid, 0, check_inv=True)
    do_toggle('H', 1, 0, check_inv=True)
    if n >= 3:
        do_toggle('H', n - 1, 0, check_inv=True)
    # Restore to merge runs back into 1 run (exercises Case B: Tp_count >= 2 -> 1!)
    do_toggle('H', mid, 0, check_inv=True)
    do_toggle('H', 1, 0, check_inv=True)
    if n >= 3:
        do_toggle('H', n - 1, 0, check_inv=True)

    # Phase 3: insert vertical edges at every even col, then delete horizontal edges back to empty
    for col in range(1, n + 1, 2):
        for row in range(m - 1):
            do_toggle('V', col, row, check_inv=False)
    alg.check_all_invariants()
    for col in range(1, n):
        for row in range(m):
            do_toggle('H', col, row, check_inv=False)
    alg.check_all_invariants()

    # Phase 4: deterministic PRNG mixed toggles & queries
    seed = (1337 * n + 97 * m + 1) & 0xFFFFFFFF
    def next_u32():
        nonlocal seed
        seed = (1664525 * seed + 1013904223) & 0xFFFFFFFF
        return seed

    for step in range(n_rand_ops):
        if (next_u32() & 1) == 0:
            col = 1 + (next_u32() % n)
            row = next_u32() % (m - 1)
            do_toggle('V', col, row, check_inv=((step % full_inv_every) == 0))
        else:
            col = 1 + (next_u32() % (n - 1))
            row = next_u32() % m
            do_toggle('H', col, row, check_inv=((step % full_inv_every) == 0))
        for _ in range(4):
            x1 = 1 + (next_u32() % n)
            y1 = next_u32() % m
            x2 = 1 + (next_u32() % n)
            y2 = next_u32() % m
            assert alg.connected(x1, y1, x2, y2) == naive.connected(x1, y1, x2, y2)
        # Also test same-column and boundary queries
        x_same = 1 + (next_u32() % n)
        assert alg.connected(x_same, 0, x_same, m - 1) == naive.connected(x_same, 0, x_same, m - 1)
        assert alg.connected(1, 0, n, m - 1) == naive.connected(1, 0, n, m - 1)

    alg.check_all_invariants()
    return alg


def check_algorithm_A(tables2, tables3):
    print("[Check 4] Algorithm A (Theorem 5.3 & Corollary 5.4)...")
    tot_A = tot_B = tot_AL = tot_AR = tot_EW = 0
    for m, ops, n_list, n_ops, inv_ev in (
        (2, tables2, (2, 3, 4, 7, 15, 32, 64), 250, 25),
        (3, tables3, (2, 3, 5, 13, 32), 200, 25),
        (4, GmOpsDirect(4), (3, 8, 20), 120, 20),
        (5, GmOpsDirect(5), (3, 10, 24), 100, 20),
        (6, GmOpsDirect(6), (4, 12, 20), 80, 20),
    ):
        max_u = max_v = max_upd = max_qry = 0
        for n in n_list:
            alg = run_adversarial_and_random_A(n, m, ops, n_ops, inv_ev)
            max_u = max(max_u, alg.max_u)
            max_v = max(max_v, alg.max_v)
            max_upd = max(max_upd, alg.max_veb_ops_update)
            max_qry = max(max_qry, alg.max_veb_ops_query)
            tot_A += alg.hit_case_A
            tot_B += alg.hit_case_B
            tot_AL += alg.hit_case_C_absorb_left
            tot_AR += alg.hit_case_C_absorb_right
            tot_EW += alg.hit_case_C_empty_W
        print(f"  m={m}, n in {n_list}: PASS (max_u={max_u}<=6, max_v={max_v}<=6, max_veb_upd={max_upd}<={18*m}, max_veb_qry={max_qry}<={6*m})")
    assert tot_A > 0 and tot_B > 0 and tot_AL > 0 and tot_AR > 0
    print(f"  Branch coverage: CaseA={tot_A}, CaseB={tot_B}, AbsorbL={tot_AL}, AbsorbR={tot_AR}, EmptyW={tot_EW} PASS")


def check_algorithm_B(tables2, tables3):
    print("[Check 5] Algorithm B — Word-Packed B-ary Segment Tree (Theorem 6.2)...")
    seed = 42424242
    def next_u32():
        nonlocal seed
        seed = (1664525 * seed + 1013904223) & 0xFFFFFFFF
        return seed

    for m, k, ops, n_list in (
        (2, 1, tables2, (2, 3, 5, 13, 17, 33)),
        (2, 2, tables2, (2, 4, 5, 13, 17, 33, 65)),
        (3, 1, tables3, (2, 3, 5, 13, 21)),
    ):
        B = 1 << k
        for n in n_list:
            alg = AlgorithmB(n, m, k, ops)
            naive = NaiveGrid(n, m)
            for step in range(250):
                if (next_u32() & 1) == 0:
                    col = 1 + (next_u32() % n)
                    row = next_u32() % (m - 1)
                    alg.toggle_edge('V', col, row)
                    naive.toggle_edge('V', col, row)
                else:
                    col = 1 + (next_u32() % (n - 1))
                    row = next_u32() % m
                    alg.toggle_edge('H', col, row)
                    naive.toggle_edge('H', col, row)
                for _ in range(5):
                    x1 = 1 + (next_u32() % n)
                    y1 = next_u32() % m
                    x2 = 1 + (next_u32() % n)
                    y2 = next_u32() % m
                    assert alg.connected(x1, y1, x2, y2) == naive.connected(x1, y1, x2, y2)
                assert alg.connected(1, 0, n, m - 1) == naive.connected(1, 0, n, m - 1)
                x_s = 1 + (next_u32() % n)
                assert alg.connected(x_s, 0, x_s, m - 1) == naive.connected(x_s, 0, x_s, m - 1)
        print(f"  m={m}, B={B} (k={k}), n in {n_list}: all updates & queries 100% MATCH PASS")


def check_algorithm_C():
    print("[Check 6] Algorithm C — Primal-Dual MST on Fixed Grid (§7)...")
    seed = 7777777
    def next_u32():
        nonlocal seed
        seed = (1664525 * seed + 1013904223) & 0xFFFFFFFF
        return seed

    # Exhaustive Gray-code sweeps over ALL edge subsets of 2x2 (4 edges) and 2x3 / 3x2 (7 edges)
    # to stress corner parallel dual edges incident to the outer face INF.
    for n, m in ((2, 2), (2, 3), (3, 2)):
        alg = AlgorithmCPrimalDual(n, m)
        naive = NaiveGrid(n, m)
        edge_keys = list(alg.edges.keys())
        num_e = len(edge_keys)
        prev_gray = 0
        for step in range(1, 1 << num_e):
            gray = step ^ (step >> 1)
            diff_bit = (gray ^ prev_gray).bit_length() - 1
            prev_gray = gray
            kind, col, row = edge_keys[diff_bit]
            alg.toggle_edge(kind, col, row)
            naive.toggle_edge(kind, col, row)
            alg.verify_primal_dual_trees()
            for x1 in range(1, n + 1):
                for y1 in range(m):
                    for x2 in range(1, n + 1):
                        for y2 in range(m):
                            assert alg.connected(x1, y1, x2, y2) == naive.connected(x1, y1, x2, y2)
        print(f"  exhaustive {n}x{m} ({1 << num_e} states, all corner parallel dual edges): MST optimality & connectivity PASS")

    for m, n_list in ((2, (2, 3, 8)), (3, (2, 3, 7)), (4, (4, 8)), (5, (5, 9))):
        for n in n_list:
            alg = AlgorithmCPrimalDual(n, m)
            naive = NaiveGrid(n, m)
            check_every = 1 if n * m <= 12 else 10
            for step in range(200):
                if (next_u32() & 1) == 0:
                    col = 1 + (next_u32() % n)
                    row = next_u32() % (m - 1)
                    alg.toggle_edge('V', col, row)
                    naive.toggle_edge('V', col, row)
                else:
                    col = 1 + (next_u32() % (n - 1))
                    row = next_u32() % m
                    alg.toggle_edge('H', col, row)
                    naive.toggle_edge('H', col, row)
                if step % check_every == 0:
                    alg.verify_primal_dual_trees()
                for _ in range(4):
                    x1 = 1 + (next_u32() % n)
                    y1 = next_u32() % m
                    x2 = 1 + (next_u32() % n)
                    y2 = next_u32() % m
                    assert alg.connected(x1, y1, x2, y2) == naive.connected(x1, y1, x2, y2)
            alg.verify_primal_dual_trees()
        print(f"  m={m}, n in {n_list}: primal/dual spanning trees, MST optimality & connectivity 100% MATCH PASS")


def main():
    check_algebra()
    check_veb()
    check_bit_budgets_and_heights()
    tables2 = GmOpsTable(2)
    tables3 = GmOpsTable(3)
    check_algorithm_A(tables2, tables3)
    check_algorithm_B(tables2, tables3)
    check_algorithm_C()
    print("PASS")


if __name__ == "__main__":
    main()
