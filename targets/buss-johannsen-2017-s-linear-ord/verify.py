#!/usr/bin/env python3
"""Exact strict generator & independent verifier for O(n^3)-size s-linear resolution refutations of:
  1. Ord_n (Buss-Johannsen 2017, Definition 13, x_{j,i} === ~x_{i,j}), for all n >= 4.
  2. GGT_n (Buss-Johannsen 2017, Section 3, guarded ordering principle), for all n >= 5,
     for arbitrary cyclic-invariant guards {r,s} disjoint from {i,j,k}.
  3. GT'_{n,rho} (Alekhnovich-Johannsen-Pitassi-Urquhart 2007, Definition 3.3, separate variables
     x_{i,j} and x_{j,i} with x_{i,j} <-> ~x_{j,i} axioms, completely arbitrary guard function rho),
     for all n >= 4 (tested on random, overlapping, and adversarial rho).

Strictly verifies Definition 2 of Buss-Johannsen (2017):
  - C_0 in axioms
  - For each i < m: either C_{i+1} = Res(C_i, D) for D in axioms,
    or C_{i+1} = Res(C_i, C_k) for some k < i with C_{i+1} subsetneq C_i (strict subsumption!)
  - All clauses are non-tautological sets of literals
  - Final clause C_m is empty.

Zero floating point. Prints PASS or FAIL.
"""
import random


def resolve(c1, c2):
    opp = [l for l in c1 if -l in c2]
    if len(opp) != 1:
        return None, None
    l = opp[0]
    res = (c1 - {l}) | (c2 - {-l})
    for x in res:
        if -x in res:
            return None, None
    return res, l


def independent_verify_slinear(seq, axioms):
    """Independent checker of Definition 2 (with strict subclause check on every backarc)."""
    assert len(seq) >= 1
    c0, k0, _ = seq[0]
    assert k0 == 'START' and c0 in axioms
    clauses = [c0]
    backarcs = 0
    for i in range(len(seq) - 1):
        ci = clauses[i]
        ci1, kind, ref = seq[i + 1]
        for l in ci1:
            assert -l not in ci1, f"Step {i+1}: tautology {ci1}"
        if kind == 'IN':
            assert ref in axioms, f"Step {i+1}: input not in axioms"
            r, _ = resolve(ci, ref)
            assert r == ci1, f"Step {i+1}: invalid IN resolution"
        elif kind == 'BACK':
            assert isinstance(ref, int) and 0 <= ref < i, f"Step {i+1}: invalid backarc k={ref}, i={i}"
            r, _ = resolve(ci, clauses[ref])
            assert r == ci1, f"Step {i+1}: invalid BACK resolution"
            assert ci1.issubset(ci) and ci1 != ci, f"Step {i+1}: subsumption failed"
            backarcs += 1
        else:
            raise AssertionError(f"Unknown kind {kind}")
        clauses.append(ci1)
    assert clauses[-1] == frozenset(), "Final clause is not empty"
    return len(seq) - 1, backarcs


# --- Parts 1 & 2: Buss-Johannsen (2017) Ord_n and GGT_n (x_{j,i} === ~x_{i,j}) ---

def make_ord(n):
    vmap = {}
    nxt = 1
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            vmap[(i, j)] = nxt
            nxt += 1

    def lit(i, j):
        assert i != j
        return vmap[(i, j)] if i < j else -vmap[(j, i)]

    def M(m, i):
        assert 1 <= i <= m <= n
        return frozenset(lit(i, j) for j in range(1, m + 1) if j != i)

    def T(i, j, k):
        assert len({i, j, k}) == 3
        return frozenset([lit(j, i), lit(k, j), lit(i, k)])

    axioms = {M(n, i) for i in range(1, n + 1)}
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if j == i: continue
            for k in range(1, n + 1):
                if k == i or k == j: continue
                axioms.add(T(i, j, k))
    return axioms, lit, M, T


def make_guard_map_bj(n, rng=None):
    assert n >= 5
    gmap = {}
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if j == i: continue
            for k in range(1, n + 1):
                if k == i or k == j: continue
                cyc = min((i, j, k), (j, k, i), (k, i, j))
                if cyc not in gmap:
                    avail = [v for v in range(1, n + 1) if v not in cyc]
                    if rng is None:
                        r, s = avail[0], avail[1]
                    else:
                        r, s = rng.sample(avail, 2)
                    gmap[cyc] = (r, s)
                gmap[(i, j, k)] = gmap[cyc]
    return gmap


def make_ggt_bj(n, gmap):
    _, lit, M, T = make_ord(n)
    axioms = {M(n, i) for i in range(1, n + 1)}
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if j == i: continue
            for k in range(1, n + 1):
                if k == i or k == j: continue
                tc = T(i, j, k)
                r, s = gmap[(i, j, k)]
                g = lit(r, s)
                axioms.add(tc | {g})
                axioms.add(tc | {-g})
    return axioms, lit, M, T


class SLinearBJ:
    def __init__(self, axioms, lit, T, gmap=None):
        self.axioms = axioms
        self.lit = lit
        self.T = T
        self.gmap = gmap
        self.seq = []
        self.pos = {}

    def start(self, c):
        assert c in self.axioms
        self.seq.append((c, 'START', None))
        self.pos.setdefault(c, 0)

    def cur(self):
        return self.seq[-1][0]

    def step_in(self, d):
        assert d in self.axioms
        res, _ = resolve(self.cur(), d)
        assert res is not None
        idx = len(self.seq)
        self.seq.append((res, 'IN', d))
        self.pos.setdefault(res, idx)
        return res

    def step_back(self, far_c):
        k = self.pos[far_c]
        i = len(self.seq) - 1
        assert k < i
        res, _ = resolve(self.cur(), far_c)
        assert res is not None and res.issubset(self.cur()) and res != self.cur()
        self.seq.append((res, 'BACK', k))
        self.pos.setdefault(res, i + 1)
        return res

    def step_M(self, c):
        return self.step_in(c) if c in self.axioms else self.step_back(c)

    def step_T(self, i, j, k):
        tc = self.T(i, j, k)
        if self.gmap is None:
            return self.step_in(tc)
        r, s = self.gmap[(i, j, k)]
        g = self.lit(r, s)
        c = self.cur()
        if g in c:
            return self.step_in(tc | {g})
        elif -g in c:
            return self.step_in(tc | {-g})
        saved_idx = len(self.seq) - 1
        saved_c = c
        res_t, piv = resolve(c, tc)
        assert res_t is not None
        self.step_in(tc | {g})
        self.step_in(tc | {-g})
        res2, _ = resolve(self.cur(), saved_c)
        assert res2 == res_t and res2.issubset(self.cur()) and res2 != self.cur()
        self.seq.append((res2, 'BACK', saved_idx))
        self.pos.setdefault(res2, len(self.seq) - 1)
        return res2


def run_bj_protocol(b, n, M):
    b.start(M(n, n))
    for m in range(n, 3, -1):
        assert b.cur() == M(m, m)
        for k in range(2, m):
            b.step_T(m, k, 1)
        b.step_M(M(m, 1))
        assert b.cur() == M(m - 1, 1)
        for a in range(1, m - 1):
            a2 = a + 1
            S = [k for k in range(1, m) if k != a and k != a2]
            assert b.cur() == M(m - 1, a)
            for k in S:
                b.step_T(a, k, a2)
            b.step_T(a, a2, m)
            for k in S:
                b.step_T(a2, k, a)
            for k in S:
                b.step_T(a, k, m)
            b.step_M(M(m, m))
            for k in S:
                b.step_T(m, k, a2)
            b.step_M(M(m, a2))
            assert b.cur() == M(m - 1, a2)
    assert b.cur() == M(3, 3)
    b.step_T(3, 2, 1)
    b.step_M(M(3, 1))
    assert b.cur() == M(2, 1)
    b.step_T(1, 2, 3)
    b.step_T(1, 3, 4)
    b.step_T(3, 2, 1)
    b.step_T(1, 2, 4)
    b.step_M(M(4, 4))
    b.step_T(4, 2, 3)
    b.step_M(M(4, 3))
    b.step_T(3, 1, 2)
    b.step_M(M(3, 2))
    b.step_back(M(2, 1))
    assert b.cur() == frozenset()


# --- Part 3: AJPU07 Definition 3.3 GT'_{n,rho} (separate x_{i,j}, x_{j,i} + arbitrary rho) ---

def make_ajpu_gt_prime(n, rho):
    """Exact AJPU07 Definition 3.3:
    Variables x_{i,j} for all i != j in [n] (n(n-1) distinct variables).
    Equivalence axioms: x_{i,j} v x_{j,i} and ~x_{i,j} v ~x_{j,i} (1 <= i < j <= n).
    Maximality axioms: V_{k != j} x_{k,j} for j in [n].
    Guarded transitivity axioms for each 3-element cycle {i1, i2, i3}:
      (~x_{i1,i2} v ~x_{i2,i3} v ~x_{i3,i1} v g) and (~x_{i1,i2} v ~x_{i2,i3} v ~x_{i3,i1} v ~g)
      where g = rho((i1, i2, i3)) is ANY variable x_{r,s} (r != s).
    Note: substitute y_{i,j} := x_{j,i} so maximality clause for i is V_{k!=i} y_{i,k},
    and transitivity is ~y_{j,i} v ~y_{k,j} v ~y_{i,k} = T(i,j,k).
    """
    vmap = {}
    nxt = 1
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i != j:
                vmap[(i, j)] = nxt
                nxt += 1

    def y(i, j):
        assert i != j
        return vmap[(j, i)]  # y_{i,j} = x_{j,i}

    def M_raw(m, i):
        return frozenset(y(i, k) for k in range(1, m + 1) if k != i)

    def M_canon(m, i):
        return frozenset((y(i, k) if i < k else -y(k, i)) for k in range(1, m + 1) if k != i)

    def T_raw(i, j, k):
        # ~y_{j,i} v ~y_{k,j} v ~y_{i,k} = ~x_{i,j} v ~x_{j,k} v ~x_{k,i}
        return frozenset([-y(j, i), -y(k, j), -y(i, k)])

    axioms = set()
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            axioms.add(frozenset([y(i, j), y(j, i)]))
            axioms.add(frozenset([-y(i, j), -y(j, i)]))
    for i in range(1, n + 1):
        axioms.add(M_raw(n, i))
    for cyc, (r, s) in rho.items():
        i, j, k = cyc
        tc = T_raw(i, j, k)
        g = y(s, r)  # x_{r,s}
        # Include guarded pair (note if g happens to be a literal of tc or its negation, keep non-tautological clause(s))
        c_pos = tc | {g}
        c_neg = tc | {-g}
        if not any(-l in c_pos for l in c_pos):
            axioms.add(c_pos)
        if not any(-l in c_neg for l in c_neg):
            axioms.add(c_neg)
    return axioms, y, M_raw, M_canon, T_raw, vmap


class SLinearAJPU:
    """S-linear derivation maintaining canonical variable choice y_{u,v} with u < v."""
    def __init__(self, axioms, y, M_raw, M_canon, T_raw, rho):
        self.axioms = axioms
        self.y = y
        self.M_raw = M_raw
        self.M_canon = M_canon
        self.T_raw = T_raw
        self.rho = rho
        self.seq = []
        self.pos = {}
        # Lookup from unordered pair-oriented triple cyc to (cyc, g)
        self.cyc_info = {}
        for cyc, (r, s) in rho.items():
            i, j, k = cyc
            g = y(s, r)
            for rot in ((i, j, k), (j, k, i), (k, i, j)):
                self.cyc_info[rot] = (cyc, g)

    def start(self, c):
        assert c in self.axioms
        self.seq.append((c, 'START', None))
        self.pos.setdefault(c, 0)

    def cur(self):
        return self.seq[-1][0]

    def step_in(self, d):
        assert d in self.axioms
        res, _ = resolve(self.cur(), d)
        assert res is not None, f"IN failed: {self.cur()} with {d}"
        idx = len(self.seq)
        self.seq.append((res, 'IN', d))
        self.pos.setdefault(res, idx)
        return res

    def step_back(self, far_c):
        k = self.pos[far_c]
        i = len(self.seq) - 1
        assert k < i
        res, _ = resolve(self.cur(), far_c)
        assert res is not None and res.issubset(self.cur()) and res != self.cur()
        self.seq.append((res, 'BACK', k))
        self.pos.setdefault(res, i + 1)
        return res

    def flip_lit(self, u, v, target_sign_is_y_uv):
        """Replace -y(v,u) with y(u,v) via {y(u,v), y(v,u)}, or y(v,u) with -y(u,v) via {-y(u,v), -y(v,u)}."""
        if target_sign_is_y_uv:
            if -self.y(v, u) in self.cur():
                self.step_in(frozenset([self.y(u, v), self.y(v, u)]))
        else:
            if self.y(v, u) in self.cur():
                self.step_in(frozenset([-self.y(u, v), -self.y(v, u)]))

    def canonicalize(self, n):
        """Convert every literal using y(u,v) with u > v into canonical y(v,u) with v < u."""
        for u in range(1, n + 1):
            for v in range(1, u):
                if self.y(u, v) in self.cur():
                    self.step_in(frozenset([-self.y(v, u), -self.y(u, v)]))
                if -self.y(u, v) in self.cur():
                    self.step_in(frozenset([self.y(v, u), self.y(u, v)]))

    def step_T_ajpu(self, i, j, k, n):
        """Simulate resolving canonical cur() with canonical T(i,j,k) in GT'_{n,rho}."""
        # Find the exact guarded cycle for (j, i, k)? Wait: T(i,j,k) in BJ is ~y_{i,j} v ~y_{j,k} v ~y_{k,i}
        # In AJPU07, T_raw(a, b, c) = ~y_{b,a} v ~y_{c,b} v ~y_{a,c}.
        # Setting (a, b, c) = (k, j, i) gives ~y_{j,k} v ~y_{i,j} v ~y_{k,i} — EXACT MATCH!
        cyc, g = self.cyc_info[(k, j, i)]
        tc = self.T_raw(*cyc)  # {-y(j,k), -y(i,j), -y(k,i)}
        # Ensure the pivot literal in cur() uses the EXACT variable of tc
        # Canonical form of tc has 3 literals: for each (a, b) in [(j,i), (k,j), (i,k)] -> wait,
        # tc contains -y(b,a) = +y(a,b) in canonical form; cur() might contain +y(a,b) (if a<b) or -y(b,a) (if a>b).
        piv_pair = None
        for a, b in ((i, j), (j, k), (k, i)):
            # tc contains -y(a, b). Opposite in cur() is either +y(a, b) or -y(b, a)!
            if self.y(a, b) in self.cur() or -self.y(b, a) in self.cur():
                assert piv_pair is None, f"Multiple pivots in {self.cur()} vs {(i,j,k)}"
                piv_pair = (a, b)
        assert piv_pair is not None, f"No pivot in {self.cur()} for T({i},{j},{k})"
        pa, pb = piv_pair
        # Flip cur()'s pivot to +y(pa, pb) if it is currently -y(pb, pa)
        self.flip_lit(pa, pb, True)
        piv = self.y(pa, pb)
        # Check if tc itself is an axiom (happens when guard overlaps tc!)
        if tc in self.axioms:
            self.step_in(tc)
            self.canonicalize(n)
            return self.cur()
        # Check if g or -g (or its twin under y(u,v) <-> -y(v,u)) is already in cur()
        # Find (gu, gv) such that g == y(gu, gv)
        _, (r, s) = cyc, self.rho[cyc]
        gu, gv = s, r
        assert g == self.y(gu, gv)
        if {gu, gv} == {pa, pb}:
            # Note g != -y(pa, pb) since tc is not in axioms; hence g == y(pb, pa) (same pair as pivot, opposite direction)
            assert (gu, gv) == (pb, pa)
            saved_idx = len(self.seq) - 1
            saved_c = self.cur()
            self.step_in(tc | {g})
            self.step_in(frozenset([-self.y(pa, pb), -self.y(pb, pa)]))
            res2, _ = resolve(self.cur(), saved_c)
            assert res2 is not None and res2.issubset(self.cur()) and res2 != self.cur()
            self.seq.append((res2, 'BACK', saved_idx))
            self.pos.setdefault(res2, len(self.seq) - 1)
        elif g in self.cur():
            self.step_in(tc | {g})
        elif -g in self.cur():
            self.step_in(tc | {-g})
        elif -self.y(gv, gu) in self.cur():
            self.flip_lit(gu, gv, True)
            self.step_in(tc | {g})
        elif self.y(gv, gu) in self.cur():
            self.flip_lit(gu, gv, False)
            self.step_in(tc | {-g})
        else:
            # Figure 2!
            saved_idx = len(self.seq) - 1
            saved_c = self.cur()
            self.step_in(tc | {g})
            self.step_in(tc | {-g})
            res2, _ = resolve(self.cur(), saved_c)
            assert res2 is not None and res2.issubset(self.cur()) and res2 != self.cur()
            self.seq.append((res2, 'BACK', saved_idx))
            self.pos.setdefault(res2, len(self.seq) - 1)
        self.canonicalize(n)
        return self.cur()

    def step_M_ajpu(self, m, i, n):
        if m == n:
            # Input axiom M_raw(n, i) = V_{k!=i} y(i, k). Find pivot against canonical cur().
            piv_k = None
            for k in range(1, n + 1):
                if k == i: continue
                if -self.y(i, k) in self.cur() or self.y(k, i) in self.cur():
                    assert piv_k is None
                    piv_k = k
            assert piv_k is not None
            self.flip_lit(i, piv_k, False)  # ensure -y(i, piv_k) is in cur()
            self.step_in(self.M_raw(n, i))
            self.canonicalize(n)
            return self.cur()
        else:
            # Already derived in canonical form!
            return self.step_back(self.M_canon(m, i))


def build_ajpu_slinear(n, rho):
    axioms, y, M_raw, M_canon, T_raw, _ = make_ajpu_gt_prime(n, rho)
    b = SLinearAJPU(axioms, y, M_raw, M_canon, T_raw, rho)
    b.start(M_raw(n, n))
    b.canonicalize(n)
    for m in range(n, 3, -1):
        assert b.cur() == M_canon(m, m)
        for k in range(2, m):
            b.step_T_ajpu(m, k, 1, n)
        b.step_M_ajpu(m, 1, n)
        assert b.cur() == M_canon(m - 1, 1)
        for a in range(1, m - 1):
            a2 = a + 1
            S = [k for k in range(1, m) if k != a and k != a2]
            assert b.cur() == M_canon(m - 1, a)
            for k in S:
                b.step_T_ajpu(a, k, a2, n)
            b.step_T_ajpu(a, a2, m, n)
            for k in S:
                b.step_T_ajpu(a2, k, a, n)
            for k in S:
                b.step_T_ajpu(a, k, m, n)
            b.step_M_ajpu(m, m, n)
            for k in S:
                b.step_T_ajpu(m, k, a2, n)
            b.step_M_ajpu(m, a2, n)
            assert b.cur() == M_canon(m - 1, a2)
    assert b.cur() == M_canon(3, 3)
    b.step_T_ajpu(3, 2, 1, n)
    b.step_M_ajpu(3, 1, n)
    assert b.cur() == M_canon(2, 1)
    b.step_T_ajpu(1, 2, 3, n)
    b.step_T_ajpu(1, 3, 4, n)
    b.step_T_ajpu(3, 2, 1, n)
    b.step_T_ajpu(1, 2, 4, n)
    b.step_M_ajpu(4, 4, n)
    b.step_T_ajpu(4, 2, 3, n)
    b.step_M_ajpu(4, 3, n)
    b.step_T_ajpu(3, 1, 2, n)
    b.step_M_ajpu(3, 2, n)
    b.step_back(M_canon(2, 1))
    assert b.cur() == frozenset()
    return b.seq, axioms


def random_ajpu_rho(n, rng):
    rho = {}
    all_vars = [(r, s) for r in range(1, n + 1) for s in range(1, n + 1) if r != s]
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if j == i: continue
            for k in range(1, n + 1):
                if k == i or k == j: continue
                cyc = min((i, j, k), (j, k, i), (k, i, j))
                if cyc not in rho:
                    rho[cyc] = rng.choice(all_vars)
    return rho


def main():
    rng = random.Random(20261212)

    print("1. Buss-Johannsen Ord_n (n = 4..18):")
    for n in range(4, 19):
        axioms, lit, M, T = make_ord(n)
        b = SLinearBJ(axioms, lit, T, gmap=None)
        run_bj_protocol(b, n, M)
        steps, backs = independent_verify_slinear(b.seq, axioms)
        exact = sum((m - 1) + (m - 2) * (4 * m - 9) for m in range(4, n + 1)) + 12
        assert steps == exact
        if n in (4, 5, 8, 12, 18):
            print(f"   Ord_{n}: PASS, inferences={steps}, backarcs={backs}")

    print("2. Buss-Johannsen GGT_n (n = 5..14, deterministic & random cyclic guards):")
    for n in range(5, 15):
        for mode in ("det", "rand"):
            gmap = make_guard_map_bj(n, None if mode == "det" else rng)
            axioms, lit, M, T = make_ggt_bj(n, gmap)
            b = SLinearBJ(axioms, lit, T, gmap=gmap)
            run_bj_protocol(b, n, M)
            steps, backs = independent_verify_slinear(b.seq, axioms)
            ord_steps = sum((m - 1) + (m - 2) * (4 * m - 9) for m in range(4, n + 1)) + 12
            assert steps <= 3 * ord_steps
            if mode == "rand" and n in (5, 7, 10, 14):
                print(f"   GGT_{n} (rand): PASS, inferences={steps} (<= {3*ord_steps}), backarcs={backs}")

    print("3. AJPU07 GT'_{n,rho} (n = 4..10, separate x_{i,j}/x_{j,i}, arbitrary/overlapping rho):")
    for n in range(4, 11):
        for trial in range(3):
            rho = random_ajpu_rho(n, rng)
            # On trial 0, force overlapping guard rho((i,j,k)) = (i,j) or (j,i) for every triple!
            if trial == 0:
                rho = {cyc: (cyc[0], cyc[1]) for cyc in rho}
            elif trial == 1:
                rho = {cyc: (cyc[1], cyc[0]) for cyc in rho}
            seq, axioms = build_ajpu_slinear(n, rho)
            steps, backs = independent_verify_slinear(seq, axioms)
            if trial == 2 and n in (4, 6, 8, 10):
                print(f"   GT'_{n},rho (rand): PASS, inferences={steps}, backarcs={backs}")
        # Also verify adversarial disjoint guard map matching BJ
        if n >= 5:
            gmap = make_guard_map_bj(n, rng)
            rho_disj = {}
            for i in range(1, n + 1):
                for j in range(1, n + 1):
                    if j == i: continue
                    for k in range(1, n + 1):
                        if k == i or k == j: continue
                        cyc = min((i, j, k), (j, k, i), (k, i, j))
                        rho_disj[cyc] = gmap[cyc]
            seq, axioms = build_ajpu_slinear(n, rho_disj)
            steps, backs = independent_verify_slinear(seq, axioms)

    print("PASS")


if __name__ == "__main__":
    main()
