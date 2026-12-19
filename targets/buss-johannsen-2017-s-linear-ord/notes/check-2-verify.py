"""Independent zero-float verifier for buss-johannsen-2017-s-linear-ord.

Written strictly from:
  - Buss & Johannsen (2016/2017), 'On Linear Resolution', JSAT 10(1):23-35
    (linres.pdf: Definition 2 p. 3, Definition 13 p. 8, Guarded Ordering p. 10)
  - Alekhnovich, Johannsen, Pitassi & Urquhart (2007), Theory of Computing
    3(5):81-102 (ajpu07.pdf: Definition 3.3 p. 85)
  - targets/buss-johannsen-2017-s-linear-ord/PROOF.md

Does NOT import or consult the author's verify.py.
Uses exact integer / Fraction arithmetic only (zero floating point).
"""

from collections import Counter
from fractions import Fraction
import random
import sys


# ---------------------------------------------------------------------------
# Exact clause & Definition 2 s-linear resolution checker
# ---------------------------------------------------------------------------

def is_tautology(clause):
    """Return True iff clause contains both (v, True) and (v, False)."""
    pos = set()
    neg = set()
    for var, sign in clause:
        if sign:
            if var in neg:
                return True
            pos.add(var)
        else:
            if var in pos:
                return True
            neg.add(var)
    return False


def neg_lit(lit):
    return (lit[0], not lit[1])


def resolve(c1, c2):
    """Compute the unique resolvent of two non-tautological clauses.

    Returns (resolvent_frozenset, pivot_var).
    Raises AssertionError if either parent is tautological, there is not a
    unique complementary variable, or the resolvent is tautological.
    """
    assert not is_tautology(c1), f"Tautological left parent: {c1}"
    assert not is_tautology(c2), f"Tautological right parent: {c2}"
    pivots = []
    for var, sign in c1:
        if (var, not sign) in c2:
            pivots.append((var, sign))
    assert len(pivots) == 1, f"Expected unique pivot, got {pivots} between {c1} and {c2}"
    pvar, psign = pivots[0]
    res = (c1 - {(pvar, psign)}) | (c2 - {(pvar, not psign)})
    assert not is_tautology(res), f"Tautological resolvent: {res}"
    return res, pvar


def check_s_linear_refutation(gamma, seq, hints, label, require_strict_subsumption=True):
    """Strictly check Buss-Johannsen Definition 2 (p. 3) + non-tautology (p. 2).

    seq: list of frozenset clauses [C_0, ..., C_L] (0-indexed).
    hints: list of length L where hints[i] is ('IN', D) or ('BACK', k).
    Returns dict of stats.
    """
    assert len(seq) >= 1, f"{label}: empty sequence"
    assert len(hints) == len(seq) - 1, f"{label}: hint length mismatch"
    assert seq[0] in gamma, f"{label}: C_0 not in Gamma"
    assert not is_tautology(seq[0]), f"{label}: C_0 is tautological"
    assert seq[-1] == frozenset(), f"{label}: final clause is not empty"

    in_steps = 0
    back_steps = 0
    strict_back_steps = 0
    seen_non_taut_axioms = 0
    for c in gamma:
        if not is_tautology(c):
            seen_non_taut_axioms += 1

    for i, (kind, ref) in enumerate(hints):
        cur = seq[i]
        nxt = seq[i + 1]
        if kind == "IN":
            assert ref in gamma, f"{label} step {i}: input clause not in Gamma: {ref}"
            assert not is_tautology(ref), f"{label} step {i}: used tautological input clause"
            res, _ = resolve(cur, ref)
            assert res == nxt, f"{label} step {i} IN mismatch:\n  cur={cur}\n  ref={ref}\n  res={res}\n  nxt={nxt}"
            in_steps += 1
        elif kind == "BACK":
            k = ref
            assert isinstance(k, int) and 0 <= k < i, (
                f"{label} step {i}: invalid backarc index k={k} (must satisfy 0 <= k < {i})"
            )
            res, _ = resolve(cur, seq[k])
            assert res == nxt, (
                f"{label} step {i} BACK to {k} mismatch:\n  cur={cur}\n  far={seq[k]}\n  res={res}\n  nxt={nxt}"
            )
            assert nxt.issubset(cur), (
                f"{label} step {i} BACK to {k}: subsumption C_{{i+1}} <= C_i violated"
            )
            if require_strict_subsumption:
                assert nxt < cur, (
                    f"{label} step {i} BACK to {k}: STRICT subsumption C_{{i+1}} < C_i violated"
                )
            back_steps += 1
            if nxt < cur:
                strict_back_steps += 1
        else:
            raise AssertionError(f"{label} step {i}: unknown kind {kind}")

    return {
        "inferences": len(hints),
        "in_steps": in_steps,
        "back_steps": back_steps,
        "strict_back_steps": strict_back_steps,
        "non_taut_axioms": seen_non_taut_axioms,
    }


def check_unsat_bruteforce(gamma, variables, label):
    """Exact brute-force UNSAT check over all 2^|vars| assignments."""
    var_list = list(variables)
    nvars = len(var_list)
    idx = {v: i for i, v in enumerate(var_list)}
    encoded = []
    for c in gamma:
        if is_tautology(c):
            continue
        pos_mask = 0
        neg_mask = 0
        for v, s in c:
            bit = 1 << idx[v]
            if s:
                pos_mask |= bit
            else:
                neg_mask |= bit
        encoded.append((pos_mask, neg_mask))
    for mask in range(1 << nvars):
        sat = True
        for pm, nm in encoded:
            if ((mask & pm) == 0) and (((~mask) & nm) == 0):
                sat = False
                break
        assert not sat, f"{label}: formula is SAT under mask={bin(mask)}"


# ---------------------------------------------------------------------------
# Part 1: Buss-Johannsen Ord_n (Definition 13, p. 8)
# ---------------------------------------------------------------------------

def ord_lit(i, j):
    assert i != j
    if i < j:
        return ((i, j), True)
    return ((j, i), False)


def ord_M(i, m):
    return frozenset(ord_lit(i, j) for j in range(1, m + 1) if j != i)


def ord_T(i, j, k):
    assert len({i, j, k}) == 3
    return frozenset({neg_lit(ord_lit(i, j)), neg_lit(ord_lit(j, k)), neg_lit(ord_lit(k, i))})


def build_ord_gamma(n):
    gamma = set()
    for i in range(1, n + 1):
        gamma.add(ord_M(i, n))
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if j == i:
                continue
            for k in range(1, n + 1):
                if k == i or k == j:
                    continue
                gamma.add(ord_T(i, j, k))
    return gamma


class OrdProofBuilder:
    def __init__(self, n):
        self.n = n
        self.seq = [ord_M(n, n)]
        self.hints = []
        # Map clause -> earliest index where it appears in seq
        self.first_idx = {self.seq[0]: 0}
        # Also track semantic steps (for Theorem 2 & Theorem 3 translations)
        self.meta = []  # parallel to hints

    def _emit_in(self, clause, meta):
        res, _ = resolve(self.seq[-1], clause)
        self.seq.append(res)
        self.hints.append(("IN", clause))
        self.meta.append(meta)
        if res not in self.first_idx:
            self.first_idx[res] = len(self.seq) - 1

    def _emit_back(self, target_clause, meta):
        k = self.first_idx[target_clause]
        i = len(self.seq) - 1
        assert k < i, f"Backarc target not strictly earlier: k={k}, i={i}"
        res, _ = resolve(self.seq[-1], self.seq[k])
        assert res < self.seq[-1]
        self.seq.append(res)
        self.hints.append(("BACK", k))
        self.meta.append(meta)
        if res not in self.first_idx:
            self.first_idx[res] = len(self.seq) - 1

    def _emit_M(self, i, m):
        c = ord_M(i, m)
        if m == self.n:
            self._emit_in(c, ("M_IN", i, m))
        else:
            self._emit_back(c, ("M_BACK", i, m))

    def _emit_T(self, i, j, k):
        # Record ordered triple (i, j, k) for Theorem 2/3 guard lookup
        self._emit_in(ord_T(i, j, k), ("T", i, j, k))

    def lemma_A(self, m):
        assert self.seq[-1] == ord_M(m, m)
        for j in range(2, m):
            self._emit_T(m, j, 1)
        self._emit_M(1, m)
        assert self.seq[-1] == ord_M(1, m - 1)

    def lemma_B(self, m, a, b):
        assert self.seq[-1] == ord_M(a, m - 1)
        S = [k for k in range(1, m) if k != a and k != b]
        assert len(S) == m - 3 and len(S) >= 1
        for s in S:
            self._emit_T(a, s, b)
        self._emit_T(a, b, m)
        for s in S:
            self._emit_T(b, s, a)
        for s in S:
            self._emit_T(a, s, m)
        self._emit_M(m, m)
        for s in S:
            self._emit_T(m, s, b)
        self._emit_M(b, m)
        assert self.seq[-1] == ord_M(b, m - 1)

    def build(self):
        n = self.n
        assert n >= 4
        for m in range(n, 3, -1):
            start_len = len(self.hints)
            self.lemma_A(m)
            for a in range(1, m - 1):
                self.lemma_B(m, a, a + 1)
            assert len(self.hints) - start_len == 4 * m * m - 16 * m + 17
        # Finale (m = 3, 12 steps)
        fstart = len(self.hints)
        self.lemma_A(3)
        assert self.seq[-1] == ord_M(1, 2)
        t0 = len(self.seq) - 1
        assert self.first_idx[ord_M(1, 2)] <= t0
        self._emit_T(1, 2, 3)
        self._emit_T(1, 3, 4)
        self._emit_T(3, 2, 1)
        self._emit_T(1, 2, 4)
        self._emit_M(4, 4)
        self._emit_T(4, 2, 3)
        self._emit_M(3, 4)
        self._emit_T(3, 1, 2)
        self._emit_M(2, 3)
        self._emit_M(1, 2)
        assert len(self.hints) - fstart == 12
        assert self.seq[-1] == frozenset()
        return self.seq, self.hints, self.meta


def ord_exact_formula(n):
    num = 4 * n**3 - 18 * n**2 + 29 * n + 3
    assert num % 3 == 0
    return num // 3


# ---------------------------------------------------------------------------
# Part 2: Buss-Johannsen GGT_n (linres.pdf, p. 10)
# ---------------------------------------------------------------------------

def cycle_rep(i, j, k):
    """Canonical representative of directed 3-cycle (i, j, k)."""
    m = min(i, j, k)
    if i == m:
        return (i, j, k)
    if j == m:
        return (j, k, i)
    return (k, i, j)


def make_ggt_guards(n, mode="det", seed=0):
    """Return dict mapping cycle_rep(i,j,k) -> (r, s) with r != s, {r,s} disjoint from {i,j,k}."""
    assert n >= 5
    rng = random.Random(seed)
    guards = {}
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if j == i:
                continue
            for k in range(1, n + 1):
                if k == i or k == j:
                    continue
                rep = cycle_rep(i, j, k)
                if rep in guards:
                    continue
                avail = [v for v in range(1, n + 1) if v not in rep]
                if mode == "det":
                    r, s = avail[0], avail[1]
                elif mode == "det_rev":
                    r, s = avail[-1], avail[-2]
                else:
                    r, s = rng.sample(avail, 2)
                guards[rep] = (r, s)
    return guards


def build_ggt_gamma(n, guards):
    gamma = set()
    for i in range(1, n + 1):
        gamma.add(ord_M(i, n))
    for rep, (r, s) in guards.items():
        i, j, k = rep
        assert r != s and len({i, j, k, r, s}) == 5
        t = ord_T(i, j, k)
        g = ord_lit(r, s)
        gamma.add(t | {g})
        gamma.add(t | {neg_lit(g)})
    return gamma


def translate_ord_to_ggt(n, guards):
    builder = OrdProofBuilder(n)
    ord_seq, ord_hints, ord_meta = builder.build()

    seq = [ord_M(n, n)]
    hints = []
    # Map canonical clause -> earliest index in ggt seq
    first_idx = {seq[0]: 0}
    gadget_counts = Counter()

    def push_in(clause):
        res, _ = resolve(seq[-1], clause)
        seq.append(res)
        hints.append(("IN", clause))
        if res not in first_idx:
            first_idx[res] = len(seq) - 1

    def push_back(k):
        i = len(seq) - 1
        assert 0 <= k < i
        res, _ = resolve(seq[-1], seq[k])
        assert res < seq[-1]
        seq.append(res)
        hints.append(("BACK", k))
        if res not in first_idx:
            first_idx[res] = len(seq) - 1

    for step_idx, (hint, meta) in enumerate(zip(ord_hints, ord_meta)):
        assert seq[-1] == ord_seq[step_idx]
        if meta[0] == "M_IN":
            push_in(hint[1])
        elif meta[0] == "M_BACK":
            target = ord_seq[hint[1]]
            push_back(first_idx[target])
        else:
            _, i, j, k = meta
            rep = cycle_rep(i, j, k)
            r, s = guards[rep]
            g = ord_lit(r, s)
            t = ord_T(i, j, k)
            cur = seq[-1]
            if g in cur:
                push_in(t | {g})
                gadget_counts["g_in_C"] += 1
            elif neg_lit(g) in cur:
                push_in(t | {neg_lit(g)})
                gadget_counts["neg_g_in_C"] += 1
            else:
                t_idx = len(seq) - 1
                push_in(t | {g})
                push_in(t | {neg_lit(g)})
                push_back(t_idx)
                gadget_counts["3step"] += 1
        assert seq[-1] == ord_seq[step_idx + 1]

    return seq, hints, gadget_counts


# ---------------------------------------------------------------------------
# Part 3: AJPU07 GT'_{n, rho} (Definition 3.3, p. 85)
# ---------------------------------------------------------------------------

def ajpu_var(i, j):
    """Exact AJPU07 variable x_{i,j} (distinct from x_{j,i})."""
    assert i != j
    return ("x", i, j)


def ajpu_P(u, v):
    """x_{u,v} v x_{v,u} (from x_{u,v} <-> ~x_{v,u})."""
    return frozenset({(ajpu_var(u, v), True), (ajpu_var(v, u), True)})


def ajpu_N(u, v):
    """~x_{u,v} v ~x_{v,u} (from x_{u,v} <-> ~x_{v,u})."""
    return frozenset({(ajpu_var(u, v), False), (ajpu_var(v, u), False)})


def ajpu_M_raw(j):
    """AJPU07 maximality axiom: bigvee_{k != j} x_{k,j} (here for fixed n passed by caller)."""
    raise NotImplementedError


def ajpu_T_raw(i1, i2, i3):
    """~x_{i1,i2} v ~x_{i2,i3} v ~x_{i3,i1}."""
    assert len({i1, i2, i3}) == 3
    return frozenset({
        (ajpu_var(i1, i2), False),
        (ajpu_var(i2, i3), False),
        (ajpu_var(i3, i1), False),
    })


def build_ajpu_gamma(n, rho):
    """Build exact AJPU07 Definition 3.3 clauses (omitting tautological clauses per linres p. 2)."""
    gamma = set()
    # 1. Equivalence axioms x_{i,j} <-> ~x_{j,i} for 1 <= i < j <= n
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            gamma.add(ajpu_P(i, j))
            gamma.add(ajpu_N(i, j))
    # 2. Maximality axioms bigvee_{k != j} x_{k,j} for j in [n]
    for j in range(1, n + 1):
        gamma.add(frozenset((ajpu_var(k, j), True) for k in range(1, n + 1) if k != j))
    # 3. Guarded transitivity axioms for each directed 3-cycle (represented by rep)
    taut_omitted = 0
    for rep, (r, s) in rho.items():
        i1, i2, i3 = rep
        assert r != s and 1 <= r <= n and 1 <= s <= n
        t = ajpu_T_raw(i1, i2, i3)
        g = (ajpu_var(r, s), True)
        ng = (ajpu_var(r, s), False)
        c1 = t | {g}
        c2 = t | {ng}
        if not is_tautology(c1):
            gamma.add(c1)
        else:
            taut_omitted += 1
        if not is_tautology(c2):
            gamma.add(c2)
        else:
            taut_omitted += 1
    return gamma, taut_omitted


def make_ajpu_rho(n, mode, seed=0):
    """Generate rho mapping every directed 3-cycle rep to a pair (r, s) meaning x_{r,s}."""
    rng = random.Random(seed)
    all_pairs = [(r, s) for r in range(1, n + 1) for s in range(1, n + 1) if r != s]
    rho = {}
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if j == i:
                continue
            for k in range(1, n + 1):
                if k == i or k == j:
                    continue
                rep = cycle_rep(i, j, k)
                if rep in rho:
                    continue
                i1, i2, i3 = rep
                if mode == "edge1":
                    rho[rep] = (i1, i2)
                elif mode == "edge2":
                    rho[rep] = (i2, i3)
                elif mode == "edge3":
                    rho[rep] = (i3, i1)
                elif mode == "rev1":
                    rho[rep] = (i2, i1)
                elif mode == "rev2":
                    rho[rep] = (i3, i2)
                elif mode == "rev3":
                    rho[rep] = (i1, i3)
                elif mode.startswith("const_"):
                    _, a, b = mode.split("_")
                    rho[rep] = (int(a), int(b))
                elif mode == "disjoint":
                    avail = [v for v in range(1, n + 1) if v not in rep]
                    rho[rep] = tuple(rng.sample(avail, 2))
                elif mode == "ajpu_arith":
                    # AJPU07 p. 88 style formula mapped onto valid distinct pairs
                    idx = (n * (i1 + i2) + i1 + i3) % len(all_pairs)
                    rho[rep] = all_pairs[idx]
                elif mode == "random":
                    rho[rep] = rng.choice(all_pairs)
                else:
                    raise ValueError(f"Unknown mode: {mode}")
    return rho


def canon_ord_lit_to_ajpu(lit):
    """Map Ord_n canonical literal ((u, v), s) (u < v) to AJPU07 x-variables via y_{i,j} = x_{j,i}.

    In PROOF.md: y_{u,v} = x_{v,u}. Canonical literal on {u, v} (u < v) uses y_{u,v} = x_{v,u}.
    """
    (u, v), s = lit
    assert u < v
    return (ajpu_var(v, u), s)


def canon_ord_clause_to_ajpu(c):
    return frozenset(canon_ord_lit_to_ajpu(l) for l in c)


def translate_ord_to_ajpu(n, rho, gamma):
    """Implement PROOF.md Theorem 3 directly in AJPU07 x_{i,j} variables."""
    builder = OrdProofBuilder(n)
    ord_seq, ord_hints, ord_meta = builder.build()

    # Step 1: Initialization from raw maximality axiom for n: bigvee_{k=1}^{n-1} x_{k,n}
    # Note: for k < n, x_{k,n} = y_{n,k} is non-canonical; flip to ~x_{n,k} = ~y_{k,n} via N_{k,n}.
    m_n_raw = frozenset((ajpu_var(k, n), True) for k in range(1, n))
    assert m_n_raw in gamma
    seq = [m_n_raw]
    hints = []
    first_idx = {}
    branch_counts = Counter()
    max_canon_after_T = 0

    def push_in(clause):
        res, _ = resolve(seq[-1], clause)
        seq.append(res)
        hints.append(("IN", clause))

    def push_back(k):
        i = len(seq) - 1
        assert 0 <= k < i
        res, _ = resolve(seq[-1], seq[k])
        assert res < seq[-1]
        seq.append(res)
        hints.append(("BACK", k))

    def record_canonical():
        c = seq[-1]
        # Verify strictly canonical: every literal is on x_{v,u} with u < v (i.e. v > u)
        for (_, a, b), _ in c:
            assert a > b, f"Not canonical: {c}"
        if c not in first_idx:
            first_idx[c] = len(seq) - 1

    def canonicalize_current():
        """Flip every non-canonical literal (x_{a,b} with a < b) to canonical x_{b,a}."""
        flips = 0
        non_canon = sorted(l for l in seq[-1] if l[0][1] < l[0][2])
        for (_, a, b), s in non_canon:
            # Flip x_{a,b} (sign s) using N_{a,b} if s=True else P_{a,b}
            if s:
                push_in(ajpu_N(a, b))
            else:
                push_in(ajpu_P(a, b))
            flips += 1
        return flips

    # Initialization
    init_flips = canonicalize_current()
    assert init_flips == n - 1
    assert seq[-1] == canon_ord_clause_to_ajpu(ord_seq[0])
    record_canonical()

    for step_idx, (hint, meta) in enumerate(zip(ord_hints, ord_meta)):
        assert seq[-1] == canon_ord_clause_to_ajpu(ord_seq[step_idx])
        if meta[0] == "M_BACK":
            target = canon_ord_clause_to_ajpu(ord_seq[hint[1]])
            push_back(first_idx[target])
            branch_counts["M_BACK"] += 1
        elif meta[0] == "M_IN":
            _, i, m = meta
            assert m == n
            m_raw = frozenset((ajpu_var(k, i), True) for k in range(1, n + 1) if k != i)
            assert m_raw in gamma
            # Find unique canonical pivot in ord_seq[step_idx] against hint[1]
            _, pvar = resolve(ord_seq[step_idx], hint[1])
            u, v = pvar
            p = v if u == i else u
            # m_raw contains +x_{p,i} = +y_{i,p}; we need ~x_{p,i} = ~y_{i,p} in current clause.
            # If p < i, canonical lit is +x_{i,p} = +y_{p,i} -> flip via N_{p,i}.
            if p < i:
                assert (ajpu_var(i, p), True) in seq[-1]
                push_in(ajpu_N(p, i))
                branch_counts["M_IN_flip"] += 1
            else:
                assert (ajpu_var(p, i), False) in seq[-1]
                branch_counts["M_IN_noflip"] += 1
            push_in(m_raw)
            canonicalize_current()
        else:
            # Theorem 3 Step 4: simulate T_{i,j,k} = ~y_{i,j} v ~y_{j,k} v ~y_{k,i} = T^{raw}_{k,j,i}
            _, i, j, k = meta
            rep = cycle_rep(k, j, i)
            i1, i2, i3 = rep
            t_raw = ajpu_T_raw(i1, i2, i3)
            r, s = rho[rep]
            # In y-variables: y_{a,b} = x_{b,a}, so g = x_{r,s} = y_{s,r}, i.e. (q1, q2) = (s, r)
            g = (ajpu_var(r, s), True)
            ng = (ajpu_var(r, s), False)
            g_rev = (ajpu_var(s, r), True)
            ng_rev = (ajpu_var(s, r), False)

            # Find unique canonical pivot edge (p1, p2) in y-variables, i.e., ~x_{p2, p1} in t_raw.
            _, pvar = resolve(ord_seq[step_idx], hint[1])
            cyc_y = {(i, j), (j, k), (k, i)}
            matches = [(a, b) for (a, b) in cyc_y if (min(a, b), max(a, b)) == pvar]
            assert len(matches) == 1
            p1, p2 = matches[0]
            assert (ajpu_var(p2, p1), False) in t_raw

            # In current canonical clause, we need +y_{p1,p2} = +x_{p2,p1}.
            # If p1 < p2, canonical variable is y_{p1,p2} = x_{p2,p1} -> already +x_{p2,p1}.
            # If p1 > p2, canonical variable is y_{p2,p1} = x_{p1,p2} -> currently ~x_{p1,p2}, flip via P_{p2,p1}.
            if p1 > p2:
                assert (ajpu_var(p1, p2), False) in seq[-1]
                push_in(ajpu_P(p2, p1))
                branch_counts["T_pivot_flip"] += 1
            else:
                assert (ajpu_var(p2, p1), True) in seq[-1]
                branch_counts["T_pivot_noflip"] += 1

            c0 = seq[-1]
            t_idx = len(seq) - 1
            t_vars = {ajpu_var(i1, i2), ajpu_var(i2, i3), ajpu_var(i3, i1)}
            non_pivot_r_rev = {
                ajpu_var(a, b) for (a, b) in cyc_y if (a, b) != (p1, p2)
            }  # note: x_{a,b} = y_{b,a}

            if ajpu_var(r, s) in t_vars:
                # T_raw itself equals T_raw v ~g (and T_raw v g is tautological)
                assert t_raw in gamma
                push_in(t_raw)
                branch_counts["case1_T_axiom"] += 1
            elif {r, s} == {p1, p2}:
                # Must be (r, s) = (p1, p2), i.e., (q1, q2) = (p2, p1), since (p2, p1) in t_vars
                assert (r, s) == (p1, p2)
                push_in(t_raw | {g})
                push_in(ajpu_N(p1, p2))
                push_back(t_idx)
                branch_counts["case2_rev_pivot"] += 1
            elif g in c0:
                if ajpu_var(r, s) in non_pivot_r_rev:
                    branch_counts["sub_rev_nonpivot_g_in_c0"] += 1
                push_in(t_raw | {g})
                branch_counts["case3_g_in_c0"] += 1
            elif ng in c0:
                push_in(t_raw | {ng})
                branch_counts["case3_ng_in_c0"] += 1
            elif ng_rev in c0:
                # ~y_{q2,q1} = ~x_{q1,q2} = ~x_{s,r} in c0 -> flip via P_{r,s} to +x_{r,s} = g
                if ajpu_var(r, s) in non_pivot_r_rev:
                    branch_counts["sub_rev_nonpivot_flipped"] += 1
                push_in(ajpu_P(min(r, s), max(r, s)))
                push_in(t_raw | {g})
                branch_counts["case4_flip_to_g"] += 1
            elif g_rev in c0:
                # +y_{q2,q1} = +x_{q1,q2} = +x_{s,r} in c0 -> flip via N_{r,s} to ~x_{r,s} = ~g
                assert ajpu_var(r, s) not in non_pivot_r_rev
                push_in(ajpu_N(min(r, s), max(r, s)))
                push_in(t_raw | {ng})
                branch_counts["case4_flip_to_ng"] += 1
            else:
                if ajpu_var(r, s) in non_pivot_r_rev:
                    branch_counts["sub_rev_nonpivot_absent"] += 1
                push_in(t_raw | {g})
                push_in(t_raw | {ng})
                push_back(t_idx)
                branch_counts["case5_3step"] += 1

            flips = canonicalize_current()
            assert flips <= 3, f"Expected <= 3 canonicalization flips, got {flips}"
            if flips > max_canon_after_T:
                max_canon_after_T = flips

        record_canonical()
        assert seq[-1] == canon_ord_clause_to_ajpu(ord_seq[step_idx + 1])

    assert seq[-1] == frozenset()
    return seq, hints, branch_counts, max_canon_after_T


def main():
    # 1. Verify Ord_n (n = 4..20) + UNSAT at n = 4
    print("=== [1] Buss-Johannsen Ord_n (Definition 13) ===")
    ord4_gamma = build_ord_gamma(4)
    ord4_vars = {(i, j) for i in range(1, 5) for j in range(i + 1, 5)}
    check_unsat_bruteforce(ord4_gamma, ord4_vars, "Ord_4")
    for n in range(4, 21):
        gamma = build_ord_gamma(n)
        seq, hints, _ = OrdProofBuilder(n).build()
        stats = check_s_linear_refutation(gamma, seq, hints, f"Ord_{n}", require_strict_subsumption=True)
        expected = ord_exact_formula(n)
        assert stats["inferences"] == expected, f"Ord_{n}: {stats['inferences']} != {expected}"
        if n in (4, 5, 10, 15, 20):
            print(f"  Ord_{n}: PASS (inferences={stats['inferences']}, back={stats['back_steps']}, strict={stats['strict_back_steps']})")

    # 2. Verify GGT_n (n = 5..15) + UNSAT at n = 5
    print("=== [2] Buss-Johannsen GGT_n (p. 10) ===")
    g5 = make_ggt_guards(5, mode="det")
    g5_gamma = build_ggt_gamma(5, g5)
    g5_vars = {(i, j) for i in range(1, 6) for j in range(i + 1, 6)}
    check_unsat_bruteforce(g5_gamma, g5_vars, "GGT_5")
    ggt_counts = Counter()
    max_ggt_ratio = Fraction(0)
    for n in range(5, 16):
        modes = [("det", 0), ("det_rev", 0), ("rand", 1), ("rand", 2), ("rand", 3)]
        for mode, seed in modes:
            guards = make_ggt_guards(n, mode=mode, seed=seed)
            gamma = build_ggt_gamma(n, guards)
            seq, hints, gc = translate_ord_to_ggt(n, guards)
            stats = check_s_linear_refutation(gamma, seq, hints, f"GGT_{n}_{mode}_{seed}", require_strict_subsumption=True)
            ord_len = ord_exact_formula(n)
            assert stats["inferences"] <= 3 * ord_len
            ratio = Fraction(stats["inferences"], ord_len)
            if ratio > max_ggt_ratio:
                max_ggt_ratio = ratio
            ggt_counts.update(gc)
    print(f"  GGT_n (n=5..15, 55 instances): PASS (max ratio vs Ord_n = {max_ggt_ratio} = {max_ggt_ratio.numerator}/{max_ggt_ratio.denominator})")
    print(f"  GGT gadget coverage: {dict(ggt_counts)}")
    # In Theorem 1, every clause C with a T-step only contains vertex pairs incident to
    # {m,1} (Lemma A), {a,b,m} (Lemma B), or inside {1,2,3,4} (Finale), so a disjoint
    # guard {r,s} disjoint from {i,j,k} never appears in C; all T-steps use the 3-step gadget.
    assert ggt_counts["3step"] > 0 and ggt_counts["g_in_C"] == 0 and ggt_counts["neg_g_in_C"] == 0
    # Unit-test the g_in_C and neg_g_in_C 1-step rules directly:
    ut_t = ord_T(1, 2, 3)
    ut_g = ord_lit(4, 5)
    ut_c_pos = frozenset({ord_lit(1, 2), ut_g})
    ut_c_neg = frozenset({ord_lit(1, 2), neg_lit(ut_g)})
    assert resolve(ut_c_pos, ut_t | {ut_g})[0] == frozenset({neg_lit(ord_lit(2, 3)), neg_lit(ord_lit(3, 1)), ut_g})
    assert resolve(ut_c_neg, ut_t | {neg_lit(ut_g)})[0] == frozenset({neg_lit(ord_lit(2, 3)), neg_lit(ord_lit(3, 1)), neg_lit(ut_g)})

    # 3. Verify AJPU07 GT'_{n, rho} (Definition 3.3, p. 85)
    print("=== [3] AJPU07 GT'_{n, rho} (Definition 3.3) ===")
    ajpu_counts = Counter()
    max_canon = 0
    max_ratio_n3 = Fraction(0)
    max_ratio_n = None
    total_instances = 0
    # Exhaustive all 12 constant rho for n = 4 + UNSAT checks
    for a in range(1, 5):
        for b in range(1, 5):
            if a == b:
                continue
            rho = make_ajpu_rho(4, f"const_{a}_{b}")
            gamma, tauts = build_ajpu_gamma(4, rho)
            if (a, b) in ((1, 2), (2, 1)):
                vars4 = [ajpu_var(i, j) for i in range(1, 5) for j in range(1, 5) if i != j]
                check_unsat_bruteforce(gamma, vars4, f"GT'_4_const_{a}_{b}")
            seq, hints, bc, mc = translate_ord_to_ajpu(4, rho, gamma)
            stats = check_s_linear_refutation(gamma, seq, hints, f"GT'_4_const_{a}_{b}", require_strict_subsumption=True)
            ajpu_counts.update(bc)
            max_canon = max(max_canon, mc)
            ratio = Fraction(stats["inferences"], 4**3)
            if ratio > max_ratio_n3:
                max_ratio_n3 = ratio
                max_ratio_n = 4
            total_instances += 1
    # Random UNSAT check at n = 4
    r4 = make_ajpu_rho(4, "random", seed=99)
    g4r, _ = build_ajpu_gamma(4, r4)
    vars4 = [ajpu_var(i, j) for i in range(1, 5) for j in range(1, 5) if i != j]
    check_unsat_bruteforce(g4r, vars4, "GT'_4_rand99")

    # Full adversarial suite for n = 4..10 (+ n = 12)
    adv_modes = ["edge1", "edge2", "edge3", "rev1", "rev2", "rev3", "const_1_2", "const_2_1", "ajpu_arith"]
    for n in [4, 5, 6, 7, 8, 9, 10, 12]:
        cases = [(m, 0) for m in adv_modes]
        if n >= 5:
            cases.append(("disjoint", n))
        for seed in range(3 if n <= 10 else 1):
            cases.append(("random", 100 * n + seed))
        for mode, seed in cases:
            rho = make_ajpu_rho(n, mode, seed=seed)
            gamma, _ = build_ajpu_gamma(n, rho)
            seq, hints, bc, mc = translate_ord_to_ajpu(n, rho, gamma)
            stats = check_s_linear_refutation(
                gamma, seq, hints, f"GT'_{n}_{mode}_{seed}", require_strict_subsumption=True
            )
            ajpu_counts.update(bc)
            max_canon = max(max_canon, mc)
            ratio = Fraction(stats["inferences"], n**3)
            if ratio > max_ratio_n3:
                max_ratio_n3 = ratio
                max_ratio_n = n
            total_instances += 1

    print(f"  GT'_{{n,rho}} ({total_instances} instances, n=4..10,12): PASS")
    print(f"  max canonicalization flips after Step 4 = {max_canon} (bound <= 3)")
    print(f"  max inferences / n^3 = {max_ratio_n3} at n={max_ratio_n}")
    print(f"  AJPU branch coverage: {dict(sorted(ajpu_counts.items()))}")
    for required in [
        "case1_T_axiom",
        "case2_rev_pivot",
        "case3_g_in_c0",
        "case3_ng_in_c0",
        "case4_flip_to_g",
        "case4_flip_to_ng",
        "case5_3step",
        "sub_rev_nonpivot_g_in_c0",
        "sub_rev_nonpivot_flipped",
        "sub_rev_nonpivot_absent",
        "T_pivot_flip",
        "T_pivot_noflip",
        "M_IN_flip",
        "M_IN_noflip",
        "M_BACK",
    ]:
        assert ajpu_counts[required] > 0, f"Missing branch coverage for {required}"

    # Verify exact algebraic identities in PROOF.md (zero float)
    for m in range(4, 21):
        assert (m - 1) + (m - 2) * (4 * m - 9) == 4 * m * m - 16 * m + 17
    for n in range(4, 21):
        s = sum(4 * m * m - 16 * m + 17 for m in range(4, n + 1)) + 12
        assert s == ord_exact_formula(n)
    print("PASS")


if __name__ == "__main__":
    main()
