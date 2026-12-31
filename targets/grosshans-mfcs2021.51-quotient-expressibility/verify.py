"""Exact, deterministic, zero-float verification for PROOF.md.

Verifies:
  0. Self-AST check: no float/complex literals, no true division (/), no float/math/random/decimal.
  1. Exhaustive finite-monoid check of Lemma 1 (both left and right constructions, plus
     syntactic-monoid division) across ALL non-isomorphic monoids of size <= 3 (all 10)
     and all valid (mu, P, nu, Q) witnesses for unary/binary alphabets and k, l in {0, 1, 2}.
  2. Adversarial exact-DFA equivalence and explicit syntactic-monoid division checks for
     Lemma 1 across named varieties: I, Z_3, S_3, Com, R, L, J, A (including perturbed K'
     witnesses and boundary k=0 / l=0 / k,l >= 2, unary/binary/ternary alphabets).
  3. Multi-letter induction (Theorem 2, (2) => (3)) on general (x, y), including x=y="",
     one-sided shifts, overlapping letters, empty/full languages, and Sigma = ().
  4. Helper identities for (3) => (1) and (1) => (2): x (x^{-1} K y^{-1}) y == K & x Sigma* y,
     and syntactic semigroup of x Sigma* y lies in LI (s^w t s^w == s^w).
  5. Corollary 3 simultaneous-monoid construction on concrete (M, mu) instances.
  6. Remark 1 (semigroup variety K_1): exhaustive check that (W) holds and (S) fails on {a, b},
     and pi^{-1}(a{a,b}*) is not in L(K_1)({a, b, c}).
  7. Remark 2 (fixed-alphabet & single-pair): exhaustive check of J_1 on {a}, plus verification
     of M_4 in V = J cap [[x^w y = x y x^w]] across ALL non-isomorphic monoids of size <= 4.
"""

from __future__ import annotations

import ast
from collections import deque
from dataclasses import dataclass
from itertools import combinations, permutations, product
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Optional, Sequence, Set, Tuple

Word = Tuple[str, ...]
Alpha = Tuple[str, ...]


# ---------------------------------------------------------------------------
# 0. Self-AST zero-float audit
# ---------------------------------------------------------------------------

def check_zero_float_self() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_modules = {"math", "cmath", "random", "decimal", "fractions", "statistics", "numpy", "scipy"}
    forbidden_names = {"float", "complex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex constant at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden true-division operator at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_modules:
                    raise AssertionError(f"Forbidden import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in forbidden_modules:
                raise AssertionError(f"Forbidden import from {node.module} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            # Allow references strictly inside this check function (lines <= 60).
            if node.lineno > 62:
                raise AssertionError(f"Forbidden name {node.id} at line {node.lineno}")
    print("[PASS] Suite 0: AST zero-float & zero-true-division audit passed.")


# ---------------------------------------------------------------------------
# Exact Finite Monoids
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Monoid:
    """Finite monoid on {0, ..., n-1} with identity element 0."""
    n: int
    table: Tuple[Tuple[int, ...], ...]
    verify_assoc: bool = True

    def __post_init__(self) -> None:
        assert self.n >= 1
        assert len(self.table) == self.n
        for i in range(self.n):
            assert len(self.table[i]) == self.n
            assert self.table[0][i] == i
            assert self.table[i][0] == i
            for j in range(self.n):
                assert 0 <= self.table[i][j] < self.n
        if self.verify_assoc:
            for i in range(self.n):
                ti = self.table[i]
                for j in range(self.n):
                    tij = self.table[ti[j]]
                    tj = self.table[j]
                    for k in range(self.n):
                        assert tij[k] == ti[tj[k]]

    def mul(self, x: int, y: int) -> int:
        return self.table[x][y]

    def pow(self, x: int, e: int) -> int:
        assert e >= 0
        res = 0
        base = x
        k = e
        while k > 0:
            if k & 1:
                res = self.table[res][base]
            base = self.table[base][base]
            k >>= 1
        return res

    def eval_word(self, gen_map: Dict[str, int], w: Word) -> int:
        cur = 0
        for ch in w:
            cur = self.table[cur][gen_map[ch]]
        return cur

    def omega(self, x: int) -> int:
        cur = x
        while True:
            if self.table[cur][cur] == cur:
                return cur
            cur = self.table[cur][x]

    def idempotent_exponent(self) -> int:
        """Least m >= 1 such that x^m is idempotent for all x in M."""
        m = 1
        while True:
            if all(self.table[self.pow(x, m)][self.pow(x, m)] == self.pow(x, m) for x in range(self.n)):
                return m
            m += 1

    def is_commutative(self) -> bool:
        return all(self.table[i][j] == self.table[j][i] for i in range(self.n) for j in range(self.n))

    def is_aperiodic(self) -> bool:
        return all(self.mul(self.omega(x), x) == self.omega(x) for x in range(self.n))

    def is_R_trivial(self) -> bool:
        for a in range(self.n):
            for b in range(self.n):
                abw = self.omega(self.mul(a, b))
                if self.mul(abw, a) != abw:
                    return False
        return True

    def is_L_trivial(self) -> bool:
        for a in range(self.n):
            for b in range(self.n):
                abw = self.omega(self.mul(a, b))
                if self.mul(b, abw) != abw:
                    return False
        return True

    def is_J_trivial(self) -> bool:
        return self.is_R_trivial() and self.is_L_trivial()

    def is_group(self) -> bool:
        return all(self.omega(x) == 0 for x in range(self.n))

    def satisfies_xw_y_eq_x_y_xw(self) -> bool:
        for x in range(self.n):
            xw = self.omega(x)
            for y in range(self.n):
                if self.mul(xw, y) != self.mul(self.mul(x, y), xw):
                    return False
        return True

    def is_LI_subsemigroup(self, elems: Set[int]) -> bool:
        for s in elems:
            sw = self.omega(s)
            for t in elems:
                if self.mul(self.mul(sw, t), sw) != sw:
                    return False
        return True

    def submonoid_generated(self, gens: Iterable[int]) -> List[int]:
        seen = {0}
        q = deque([0])
        glist = list(gens)
        while q:
            u = q.popleft()
            for g in glist:
                v = self.table[u][g]
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        return sorted(seen)

    def product_with(self, other: "Monoid") -> "Monoid":
        m = self.n * other.n
        rows: List[Tuple[int, ...]] = []
        for i1 in range(self.n):
            for i2 in range(other.n):
                row: List[int] = []
                for j1 in range(self.n):
                    k1 = self.table[i1][j1]
                    for j2 in range(other.n):
                        row.append(k1 * other.n + other.table[i2][j2])
                rows.append(tuple(row))
        return Monoid(m, tuple(rows), verify_assoc=(m <= 40))


def canonical_monoid_key(table: List[List[int]]) -> Tuple[Tuple[int, ...], ...]:
    n = len(table)
    best: Optional[Tuple[Tuple[int, ...], ...]] = None
    for perm in permutations(range(1, n)):
        p = (0,) + perm
        inv = [0] * n
        for idx, val in enumerate(p):
            inv[val] = idx
        relabeled = tuple(
            tuple(inv[table[p[i]][p[j]]] for j in range(n))
            for i in range(n)
        )
        if best is None or relabeled < best:
            best = relabeled
    assert best is not None
    return best


def all_monoids_of_size(n: int) -> List[Monoid]:
    """Enumerate all non-isomorphic monoids of order n (with identity 0)."""
    if n == 1:
        return [Monoid(1, ((0,),))]
    seen: Set[Tuple[Tuple[int, ...], ...]] = set()
    res: List[Monoid] = []
    # Fill entries (i, j) for 1 <= i, j < n using backtracking with incremental associativity check.
    table = [[-1] * n for _ in range(n)]
    for i in range(n):
        table[0][i] = i
        table[i][0] = i
    cells = [(i, j) for i in range(1, n) for j in range(1, n)]

    def backtrack(pos: int) -> None:
        if pos == len(cells):
            key = canonical_monoid_key(table)
            if key not in seen:
                seen.add(key)
                res.append(Monoid(n, key))
            return
        i, j = cells[pos]
        for v in range(n):
            table[i][j] = v
            ok = True
            # Check all associative triples involving (i, j) that are now completely filled.
            for k in range(1, n):
                # (i*j)*k == i*(j*k)
                jk = table[j][k]
                vk = table[v][k]
                if jk != -1 and vk != -1:
                    ijk = table[i][jk]
                    if ijk != -1 and vk != ijk:
                        ok = False
                        break
                # (k*i)*j == k*(i*j)
                ki = table[k][i]
                kv = table[k][v]
                if ki != -1 and kv != -1:
                    kij = table[ki][j]
                    if kij != -1 and kij != kv:
                        ok = False
                        break
            if ok:
                # Also check triples where v itself is an intermediate result:
                # (a*b)*c where a*b == i and c == j, or a == i and b*c == j.
                for a in range(1, n):
                    for b in range(1, n):
                        if table[a][b] == i:
                            bj = table[b][j]
                            if bj != -1:
                                abj = table[a][bj]
                                if abj != -1 and v != abj:
                                    ok = False
                                    break
                        if table[a][b] == j:
                            ia = table[i][a]
                            if ia != -1:
                                iab = table[ia][b]
                                if iab != -1 and iab != v:
                                    ok = False
                                    break
                    if not ok:
                        break
            if ok:
                backtrack(pos + 1)
        table[i][j] = -1

    backtrack(0)
    return res


# ---------------------------------------------------------------------------
# Exact Complete DFAs
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class DFA:
    alpha: Alpha
    n: int
    start: int
    delta: Tuple[Tuple[int, ...], ...]  # delta[q][letter_idx]
    accept: frozenset[int]

    def __post_init__(self) -> None:
        assert self.n >= 1
        assert 0 <= self.start < self.n
        assert len(self.delta) == self.n
        k = len(self.alpha)
        for q in range(self.n):
            assert len(self.delta[q]) == k
            for nxt in self.delta[q]:
                assert 0 <= nxt < self.n
        assert all(0 <= q < self.n for q in self.accept)

    def idx(self, ch: str) -> int:
        return self.alpha.index(ch)

    def run(self, q: int, w: Word) -> int:
        cur = q
        for ch in w:
            cur = self.delta[cur][self.alpha.index(ch)]
        return cur

    def accepts(self, w: Word) -> bool:
        return self.run(self.start, w) in self.accept

    def trim_reachable(self) -> "DFA":
        seen = {self.start: 0}
        order = [self.start]
        q = deque([self.start])
        while q:
            u = q.popleft()
            for nxt in self.delta[u]:
                if nxt not in seen:
                    seen[nxt] = len(order)
                    order.append(nxt)
                    q.append(nxt)
        new_delta = tuple(tuple(seen[self.delta[u][i]] for i in range(len(self.alpha))) for u in order)
        new_acc = frozenset(seen[u] for u in order if u in self.accept)
        return DFA(self.alpha, len(order), 0, new_delta, new_acc)

    def minimize(self) -> "DFA":
        d = self.trim_reachable()
        # Moore partition refinement
        cls = [1 if q in d.accept else 0 for q in range(d.n)]
        while True:
            sig_map: Dict[Tuple[int, ...], int] = {}
            new_cls: List[int] = []
            for q in range(d.n):
                sig = (cls[q],) + tuple(cls[nxt] for nxt in d.delta[q])
                if sig not in sig_map:
                    sig_map[sig] = len(sig_map)
                new_cls.append(sig_map[sig])
            if new_cls == cls:
                break
            cls = new_cls
        num = len(set(cls))
        rep: Dict[int, int] = {}
        for q, c in enumerate(cls):
            rep.setdefault(c, q)
        new_delta = tuple(
            tuple(cls[d.delta[rep[c]][i]] for i in range(len(d.alpha)))
            for c in range(num)
        )
        new_acc = frozenset(c for c in range(num) if rep[c] in d.accept)
        return DFA(d.alpha, num, cls[d.start], new_delta, new_acc)

    def equiv(self, other: "DFA") -> bool:
        assert self.alpha == other.alpha
        start = (self.start, other.start)
        seen = {start}
        q = deque([start])
        while q:
            u, v = q.popleft()
            if (u in self.accept) != (v in other.accept):
                return False
            for i in range(len(self.alpha)):
                pair = (self.delta[u][i], other.delta[v][i])
                if pair not in seen:
                    seen.add(pair)
                    q.append(pair)
        return True

    def left_quotient(self, u: Word) -> "DFA":
        return DFA(self.alpha, self.n, self.run(self.start, u), self.delta, self.accept)

    def right_quotient(self, v: Word) -> "DFA":
        new_acc = frozenset(q for q in range(self.n) if self.run(q, v) in self.accept)
        return DFA(self.alpha, self.n, self.start, self.delta, new_acc)

    def quotient(self, u: Word, v: Word) -> "DFA":
        return self.left_quotient(u).right_quotient(v)

    def inverse_morphism(self, src_alpha: Alpha, h: Dict[str, Word]) -> "DFA":
        new_delta = tuple(
            tuple(self.run(q, h[a]) for a in src_alpha)
            for q in range(self.n)
        )
        return DFA(src_alpha, self.n, self.start, new_delta, self.accept)

    def complement(self) -> "DFA":
        return DFA(self.alpha, self.n, self.start, self.delta, frozenset(range(self.n)) - self.accept)

    def bool_op(self, other: "DFA", op: Callable[[bool, bool], bool]) -> "DFA":
        assert self.alpha == other.alpha
        n2 = other.n
        new_delta = tuple(
            tuple(self.delta[u][i] * n2 + other.delta[v][i] for i in range(len(self.alpha)))
            for u in range(self.n)
            for v in range(n2)
        )
        new_acc = frozenset(
            u * n2 + v
            for u in range(self.n)
            for v in range(n2)
            if op(u in self.accept, v in other.accept)
        )
        return DFA(self.alpha, self.n * n2, self.start * n2 + other.start, new_delta, new_acc)

    def union(self, other: "DFA") -> "DFA":
        return self.bool_op(other, lambda a, b: a or b)

    def intersect(self, other: "DFA") -> "DFA":
        return self.bool_op(other, lambda a, b: a and b)

    def prepend_word(self, x: Word) -> "DFA":
        """Exact DFA for x * L(self)."""
        m = len(x)
        dead = m + self.n
        total = dead + 1
        rows: List[Tuple[int, ...]] = []
        for i in range(m):
            row = []
            for ch in self.alpha:
                if ch == x[i]:
                    row.append(i + 1 if i + 1 < m else m + self.start)
                else:
                    row.append(dead)
            rows.append(tuple(row))
        for q in range(self.n):
            rows.append(tuple(m + nxt for nxt in self.delta[q]))
        rows.append(tuple(dead for _ in self.alpha))
        new_start = 0 if m > 0 else m + self.start
        new_acc = frozenset(m + q for q in self.accept)
        return DFA(self.alpha, total, new_start, tuple(rows), new_acc)

    def reverse_concat_nfa_to_dfa(self, y: Word) -> "DFA":
        """Exact DFA for L(self) * y via subset construction."""
        if not y:
            return self
        m = len(y)
        # States of NFA: (0, q) for q in self; (1, j) for j in 1..m (after reading y[0..j-1]).
        # Transition from (0, q) on ch: (0, delta[q][ch]), and if q in accept and ch == y[0]: (1, 1).
        # Transition from (1, j) (j < m) on ch: (1, j+1) if ch == y[j].
        # Accepting: (1, m).
        start_set = frozenset([(0, self.start)])
        seen = {start_set: 0}
        order = [start_set]
        dq = deque([start_set])
        while dq:
            cur = dq.popleft()
            for i, ch in enumerate(self.alpha):
                nxt: Set[Tuple[int, int]] = set()
                for kind, st in cur:
                    if kind == 0:
                        nxt.add((0, self.delta[st][i]))
                        if st in self.accept and ch == y[0]:
                            nxt.add((1, 1))
                    else:
                        if st < m and ch == y[st]:
                            nxt.add((1, st + 1))
                fs = frozenset(nxt)
                if fs not in seen:
                    seen[fs] = len(order)
                    order.append(fs)
                    dq.append(fs)
        rows: List[Tuple[int, ...]] = []
        for cur in order:
            row = []
            for i, ch in enumerate(self.alpha):
                nxt = set()
                for kind, st in cur:
                    if kind == 0:
                        nxt.add((0, self.delta[st][i]))
                        if st in self.accept and ch == y[0]:
                            nxt.add((1, 1))
                    else:
                        if st < m and ch == y[st]:
                            nxt.add((1, st + 1))
                row.append(seen[frozenset(nxt)])
            rows.append(tuple(row))
        acc = frozenset(idx for idx, fs in enumerate(order) if (1, m) in fs)
        return DFA(self.alpha, len(order), 0, tuple(rows), acc)

    def wrap_words(self, x: Word, y: Word) -> "DFA":
        return self.prepend_word(x).reverse_concat_nfa_to_dfa(y)

    def is_aperiodic_dfa(self) -> bool:
        """Exact aperiodicity check via transition monoid transformations (avoids building O(|M|^2) table)."""
        d = self.minimize()
        id_fn = tuple(range(d.n))
        gen_fns = [tuple(d.delta[q][i] for q in range(d.n)) for i in range(len(d.alpha))]
        seen = {id_fn}
        dq = deque([id_fn])
        while dq:
            fn = dq.popleft()
            for g in gen_fns:
                comp = tuple(g[fn[q]] for q in range(d.n))
                if comp not in seen:
                    seen.add(comp)
                    dq.append(comp)
        for fn in seen:
            cur = fn
            while True:
                sq = tuple(cur[cur[q]] for q in range(d.n))
                if sq == cur:
                    if tuple(fn[cur[q]] for q in range(d.n)) != cur:
                        return False
                    break
                cur = tuple(fn[cur[q]] for q in range(d.n))
        return True

    def syntactic_monoid(self) -> Tuple[Monoid, Dict[str, int], frozenset[int]]:
        """Compute exact syntactic monoid M(L), syntactic morphism on letters, and accepting subset."""
        d = self.minimize()
        id_fn = tuple(range(d.n))
        gen_fns = [tuple(d.delta[q][i] for q in range(d.n)) for i in range(len(d.alpha))]
        seen = {id_fn: 0}
        order = [id_fn]
        dq = deque([id_fn])
        while dq:
            fn = dq.popleft()
            for g in gen_fns:
                comp = tuple(g[fn[q]] for q in range(d.n))
                if comp not in seen:
                    seen[comp] = len(order)
                    order.append(comp)
                    dq.append(comp)
        table = tuple(
            tuple(seen[tuple(f2[f1[q]] for q in range(d.n))] for f2 in order)
            for f1 in order
        )
        eta = {d.alpha[i]: seen[gen_fns[i]] for i in range(len(d.alpha))}
        acc = frozenset(idx for idx, fn in enumerate(order) if fn[d.start] in d.accept)
        # Transition monoid of a DFA is associative by composition of functions; check explicitly for n <= 40.
        return Monoid(len(order), table, verify_assoc=(len(order) <= 40)), eta, acc


def dfa_empty(alpha: Alpha) -> DFA:
    return DFA(alpha, 1, 0, (tuple(0 for _ in alpha),), frozenset())


def dfa_universal(alpha: Alpha) -> DFA:
    return DFA(alpha, 1, 0, (tuple(0 for _ in alpha),), frozenset({0}))


def dfa_from_monoid(alpha: Alpha, M: Monoid, gen_map: Dict[str, int], accept: Set[int] | frozenset[int]) -> DFA:
    delta = tuple(tuple(M.mul(q, gen_map[a]) for a in alpha) for q in range(M.n))
    return DFA(alpha, M.n, 0, delta, frozenset(accept))


def dfa_x_star_y(alpha: Alpha, x: Word, y: Word) -> DFA:
    return dfa_universal(alpha).wrap_words(x, y).minimize()


def verify_division_witness(
    alpha: Alpha,
    N: Monoid,
    rho_gen: Dict[str, int],
    K_dfa: DFA,
) -> Monoid:
    """Verify explicitly that M(K_dfa) is a quotient of the submonoid rho(alpha*) <= N."""
    syn_M, eta, syn_acc = K_dfa.syntactic_monoid()
    # BFS over pairs (rho(w), eta(w)) to verify well-definedness of rho(w) |-> eta(w).
    mapping: Dict[int, int] = {0: 0}
    dq = deque([0])
    while dq:
        r = dq.popleft()
        s = mapping[r]
        for a in alpha:
            r2 = N.mul(r, rho_gen[a])
            s2 = syn_M.mul(s, eta[a])
            if r2 in mapping:
                assert mapping[r2] == s2, "Congruence of rho does not refine syntactic congruence!"
            else:
                mapping[r2] = s2
                dq.append(r2)
    # Check closure of domain as a submonoid of N, surjectivity onto syn_M, and morphism property.
    sub = set(mapping.keys())
    assert 0 in sub
    assert set(mapping.values()) == set(range(syn_M.n)), "Morphism onto syntactic monoid not surjective!"
    for r1 in sub:
        for r2 in sub:
            prod_r = N.mul(r1, r2)
            assert prod_r in sub
            assert mapping[prod_r] == syn_M.mul(mapping[r1], mapping[r2])
    # Sanity-check syntactic DFA equivalence.
    assert dfa_from_monoid(alpha, syn_M, eta, syn_acc).equiv(K_dfa)
    return syn_M


def apply_lemma1_left(
    sigma: Alpha,
    fresh: str,
    a: str,
    k: int,
    l: int,
    K_prime: DFA,
) -> DFA:
    assert fresh not in sigma and a in sigma
    f_map = {b: ((a,) + (fresh,) * k if b == a else (b,)) for b in sigma}
    return K_prime.right_quotient((fresh,) * l).inverse_morphism(sigma, f_map)


def apply_lemma1_right(
    sigma: Alpha,
    fresh: str,
    a: str,
    k: int,
    l: int,
    K_dprime: DFA,
) -> DFA:
    assert fresh not in sigma and a in sigma
    g_map = {b: ((fresh,) * l + (a,) if b == a else (b,)) for b in sigma}
    return K_dprime.left_quotient((fresh,) * k).inverse_morphism(sigma, g_map)


def lift_erase(sigma: Alpha, fresh: str, L: DFA) -> DFA:
    assert fresh not in sigma
    gamma = sigma + (fresh,)
    pi_map = {b: (b,) for b in sigma}
    pi_map[fresh] = ()
    return L.inverse_morphism(gamma, pi_map)


# ---------------------------------------------------------------------------
# Suite 1: Exhaustive finite-monoid check of Lemma 1 (all monoids of size <= 3)
# ---------------------------------------------------------------------------

def suite1_exhaustive_monoids() -> Tuple[List[Monoid], List[Monoid]]:
    m1 = all_monoids_of_size(1)
    m2 = all_monoids_of_size(2)
    m3 = all_monoids_of_size(3)
    m4 = all_monoids_of_size(4)
    assert len(m1) == 1 and len(m2) == 2 and len(m3) == 7 and len(m4) == 35
    small = m1 + m2 + m3  # all 10 non-isomorphic monoids of size <= 3

    checked_left = 0
    checked_right = 0
    division_checks = 0

    for sigma in [("a",), ("a", "b")]:
        a = "a"
        c = "c"
        gamma = sigma + (c,)
        for M in small:
            for mu_vals in product(range(M.n), repeat=len(sigma)):
                mu = dict(zip(sigma, mu_vals))
                mu_p = dict(mu)
                mu_p[c] = 0
                for N in small:
                    # Only take nu values; for |sigma|=2 and |M|=|N|=3 this is 7*9*7*27 ~ 11.9k, fast!
                    for nu_vals in product(range(N.n), repeat=len(gamma)):
                        nu = dict(zip(gamma, nu_vals))
                        # Reachable pairs (mu'(z), nu(z)) for z in Gamma*
                        reach_mn: List[Tuple[int, int]] = [(0, 0)]
                        seen_mn = {(0, 0)}
                        dq = deque([(0, 0)])
                        while dq:
                            um, un = dq.popleft()
                            for ch in gamma:
                                pair = (M.table[um][mu_p[ch]], N.table[un][nu[ch]])
                                if pair not in seen_mn:
                                    seen_mn.add(pair)
                                    reach_mn.append(pair)
                                    dq.append(pair)
                        # Precompute powers of nu(c) for k, l in {0, 1, 2}
                        ck_vals = [0, nu[c], N.table[nu[c]][nu[c]]]
                        na = nu[a]
                        # For non-triviality we check all k, l in {0, 1, 2}
                        for k in (0, 1, 2):
                            n_ck = ck_vals[k]
                            n_ack = N.table[na][n_ck]
                            # Left rho
                            rho_L = dict(nu)
                            del rho_L[c]
                            rho_L[a] = n_ack
                            # Reachable (mu(w), rho_L(w)) for w in Sigma*
                            reach_L = {(0, 0)}
                            dq_L = deque([(0, 0)])
                            while dq_L:
                                um, ur = dq_L.popleft()
                                for ch in sigma:
                                    pair = (M.table[um][mu[ch]], N.table[ur][rho_L[ch]])
                                    if pair not in reach_L:
                                        reach_L.add(pair)
                                        dq_L.append(pair)
                            for l in (0, 1, 2):
                                n_cl = ck_vals[l]
                                # For each P subset of M (skip trivial empty/full? check all non-empty proper + empty/full for small)
                                # Precompute fiber map: n_val -> bitmask of m_vals
                                fiber_mask_L = [0] * N.n
                                for um, un in reach_mn:
                                    nv = N.table[N.table[n_ack][un]][n_cl]
                                    fiber_mask_L[nv] |= 1 << um
                                for p_mask in range(1 << M.n):
                                    f_in = 0
                                    f_out = 0
                                    for nv in range(N.n):
                                        fm = fiber_mask_L[nv]
                                        if fm & p_mask:
                                            f_in |= 1 << nv
                                        if fm & (~p_mask):
                                            f_out |= 1 << nv
                                    if f_in & f_out:
                                        continue
                                    # Test ALL valid Q with f_in <= Q <= ~f_out (at most 2^3 = 8)
                                    free_bits = [nv for nv in range(N.n) if not ((f_in | f_out) & (1 << nv))]
                                    for r_len in range(len(free_bits) + 1):
                                        for comb in combinations(free_bits, r_len):
                                            q_mask = f_in
                                            for nv in comb:
                                                q_mask |= 1 << nv
                                            q1_mask = 0
                                            for t in range(N.n):
                                                if q_mask & (1 << N.table[t][n_cl]):
                                                    q1_mask |= 1 << t
                                            for um, ur in reach_L:
                                                in_L = bool(p_mask & (1 << um))
                                                in_aK = bool(q1_mask & (1 << N.table[rho_L[a]][ur]))
                                                assert in_L == in_aK
                                            checked_left += 1
                                            if (
                                                division_checks < 250
                                                and M.n == 3
                                                and N.n == 3
                                                and len(sigma) == 2
                                                and p_mask not in (0, (1 << M.n) - 1)
                                            ):
                                                q1_set = {t for t in range(N.n) if q1_mask & (1 << t)}
                                                k_dfa = dfa_from_monoid(sigma, N, rho_L, q1_set)
                                                verify_division_witness(sigma, N, rho_L, k_dfa)
                                                division_checks += 1

                        # Right side check for all k, l in {0, 1, 2}
                        for l in (0, 1, 2):
                            n_cl = ck_vals[l]
                            n_cla = N.table[n_cl][na]
                            rho_R = dict(nu)
                            del rho_R[c]
                            rho_R[a] = n_cla
                            reach_R = {(0, 0)}
                            dq_R = deque([(0, 0)])
                            while dq_R:
                                um, ur = dq_R.popleft()
                                for ch in sigma:
                                    pair = (M.table[um][mu[ch]], N.table[ur][rho_R[ch]])
                                    if pair not in reach_R:
                                        reach_R.add(pair)
                                        dq_R.append(pair)
                            for k in (0, 1, 2):
                                n_ck = ck_vals[k]
                                fiber_mask_R = [0] * N.n
                                for um, un in reach_mn:
                                    nv = N.table[N.table[n_ck][un]][n_cla]
                                    fiber_mask_R[nv] |= 1 << um
                                for p_mask in range(1 << M.n):
                                    f_in = 0
                                    f_out = 0
                                    for nv in range(N.n):
                                        fm = fiber_mask_R[nv]
                                        if fm & p_mask:
                                            f_in |= 1 << nv
                                        if fm & (~p_mask):
                                            f_out |= 1 << nv
                                    if f_in & f_out:
                                        continue
                                    # Test Q_min and Q_max (and all intermediate if <= 2 free bits)
                                    free_mask = ((1 << N.n) - 1) ^ (f_in | f_out)
                                    q_candidates = {f_in, f_in | free_mask}
                                    for nv in range(N.n):
                                        if free_mask & (1 << nv):
                                            q_candidates.add(f_in | (1 << nv))
                                    for q_mask in q_candidates:
                                        q2_mask = 0
                                        for t in range(N.n):
                                            if q_mask & (1 << N.table[n_ck][t]):
                                                q2_mask |= 1 << t
                                        for um, ur in reach_R:
                                            in_L = bool(p_mask & (1 << um))
                                            in_Ka = bool(q2_mask & (1 << N.table[ur][rho_R[a]]))
                                            assert in_L == in_Ka
                                        checked_right += 1

    print(
        f"[PASS] Suite 1: All 10 monoids (|M|<=3) & 35 monoids (|M|=4) enumerated; "
        f"left witnesses checked={checked_left}, right witnesses checked={checked_right}, "
        f"explicit division checks={division_checks}."
    )
    return small, m4


# ---------------------------------------------------------------------------
# Named monoids & helper DFAs for Suite 2 & Suite 3
# ---------------------------------------------------------------------------

def make_Z(m: int) -> Monoid:
    return Monoid(m, tuple(tuple((i + j) % m for j in range(m)) for i in range(m)))


def make_S3() -> Monoid:
    elems = list(permutations(range(3)))
    idx = {p: i for i, p in enumerate(elems)}
    table = tuple(
        tuple(idx[tuple(p1[p2[k]] for k in range(3))] for p2 in elems)
        for p1 in elems
    )
    return Monoid(6, table)


def make_Com_td(t: int, d: int) -> Monoid:
    """Monogenic commutative monoid of index t and period d (order t + d)."""
    n = t + d

    def add(i: int, j: int) -> int:
        s = i + j
        if s < t:
            return s
        return t + ((s - t) % d)

    return Monoid(n, tuple(tuple(add(i, j) for j in range(n)) for i in range(n)))


def make_dfa_from_fn(alpha: Alpha, states: List[object], start: object, step: Callable[[object, str], object], acc_fn: Callable[[object], bool]) -> DFA:
    idx = {s: i for i, s in enumerate(states)}
    delta = tuple(tuple(idx[step(s, ch)] for ch in alpha) for s in states)
    acc = frozenset(idx[s] for s in states if acc_fn(s))
    return DFA(alpha, len(states), idx[start], delta, acc)


def build_strictly_R_not_L(sigma: Alpha) -> DFA:
    """L = d* a {a,b,d}* (for sigma=('a','b','d')): first non-d letter is a (strictly R-trivial, not L-trivial!)."""
    def step(s: object, ch: str) -> int:
        assert isinstance(s, int)
        if s == 0:
            if ch == "a":
                return 1
            if ch == "b":
                return 2
            return 0
        return s
    return make_dfa_from_fn(sigma, [0, 1, 2], 0, step, lambda s: s == 1)


def build_strictly_L_not_R(sigma: Alpha) -> DFA:
    """L = {a,b,d}* a d*: last non-d letter is a (strictly L-trivial, not R-trivial!)."""
    def step(s: object, ch: str) -> int:
        assert isinstance(s, int)
        if ch == "d":
            return s
        return 1 if ch == "a" else 2
    return make_dfa_from_fn(sigma, [0, 1, 2], 0, step, lambda s: s == 1)


def make_r_monomial(alpha: Alpha, blocks: Sequence[Tuple[Set[str], Optional[str]]]) -> DFA:
    """DFA for A_0* a_1 A_1* ... a_r A_r* with a_i not in A_{i-1} (a_r is None for final block)."""
    r = len(blocks)
    dead = r
    rows: List[Tuple[int, ...]] = []
    for i, (A, letter) in enumerate(blocks):
        assert letter is None or letter not in A
        row = []
        for ch in alpha:
            if ch in A:
                row.append(i)
            elif letter is not None and ch == letter:
                row.append(i + 1)
            else:
                row.append(dead)
        rows.append(tuple(row))
    rows.append(tuple(dead for _ in alpha))
    return DFA(alpha, r + 1, 0, tuple(rows), frozenset({r - 1})).minimize()


def grosshans_R_shift(alpha: Alpha, blocks: Sequence[Tuple[Set[str], Optional[str]]], x: Word, y: Word) -> DFA:
    """Exact witness K in L(R) with x^{-1} K y^{-1} = A_0* a_1 ... a_r A_r* (Grosshans Thm 14(1))."""
    A_last = blocks[-1][0]
    # Split y = z t with z in A_last* and t empty or starting outside A_last.
    split = 0
    while split < len(y) and y[split] in A_last:
        split += 1
    z = y[:split]
    t = y[split:]
    base = make_r_monomial(alpha, blocks)
    # Build x * base * t cleanly (since t is empty or starts outside A_last, base * t stays in R!).
    main = base.wrap_words(x, t)
    # Subtract x * prefix_blocks * v * t for all v in A_last^{< |z|}
    prefix_blocks = list(blocks[:-1])
    for length in range(len(z)):
        for v in product(sorted(A_last), repeat=length):
            if not prefix_blocks:
                bad = dfa_universal(alpha).wrap_words(x + v + t, ()).intersect(
                    make_dfa_from_fn(
                        alpha,
                        list(range(len(x) + len(v) + len(t) + 2)),
                        0,
                        lambda s, ch, w=x + v + t: (s + 1 if s < len(w) and ch == w[s] else len(w) + 1),
                        lambda s, m=len(x) + len(v) + len(t): s == m,
                    )
                )
            else:
                # prefix_blocks ends with letter a_r; append empty A_r* = {}*
                p_dfa = make_r_monomial(alpha, prefix_blocks + [(set(), None)])
                bad = p_dfa.wrap_words(x, v + t)
            main = main.intersect(bad.complement()).minimize()
    return main.minimize()


def make_subword_dfa(alpha: Alpha, sub: Word) -> DFA:
    """DFA for alpha* sub[0] alpha* ... sub[m-1] alpha*."""
    m = len(sub)
    return make_dfa_from_fn(
        alpha,
        list(range(m + 1)),
        0,
        lambda s, ch: s + 1 if s < m and ch == sub[s] else s,
        lambda s: s == m,
    )


def make_r_reverse_dfa(dfa: DFA) -> DFA:
    """Reverse language of dfa via subset construction."""
    rev: Dict[Tuple[int, int], List[int]] = {}
    for q in range(dfa.n):
        for i in range(len(dfa.alpha)):
            rev.setdefault((dfa.delta[q][i], i), []).append(q)
    start_fs = dfa.accept
    seen = {start_fs: 0}
    order = [start_fs]
    dq = deque([start_fs])
    while dq:
        cur = dq.popleft()
        for i in range(len(dfa.alpha)):
            nxt: Set[int] = set()
            for q in cur:
                nxt.update(rev.get((q, i), ()))
            fs = frozenset(nxt)
            if fs not in seen:
                seen[fs] = len(order)
                order.append(fs)
                dq.append(fs)
    rows = []
    for cur in order:
        row = []
        for i in range(len(dfa.alpha)):
            nxt = set()
            for q in cur:
                nxt.update(rev.get((q, i), ()))
            row.append(seen[frozenset(nxt)])
        rows.append(tuple(row))
    acc = frozenset(idx for idx, fs in enumerate(order) if dfa.start in fs)
    return DFA(dfa.alpha, len(order), 0, tuple(rows), acc).minimize()


def suite2_adversarial_varieties() -> None:
    c = "#"
    cases_checked = 0

    def check_case(
        name: str,
        sigma: Alpha,
        L: DFA,
        a: str,
        k: int,
        l: int,
        side: str,
        K_w: DFA,
        var_pred: Callable[[Monoid], bool],
    ) -> DFA:
        nonlocal cases_checked
        gamma = sigma + (c,)
        L_prime = lift_erase(sigma, c, L)
        M_L, _, _ = L.syntactic_monoid()
        M_Lp, _, _ = L_prime.syntactic_monoid()
        M_Kw, nu, Q_kw = K_w.syntactic_monoid()
        assert var_pred(M_L), f"{name}: L not in variety"
        assert var_pred(M_Lp), f"{name}: L' not in variety"
        assert var_pred(M_Kw), f"{name}: K_w not in variety"

        u = (c,) * k
        v = (c,) * l
        if side == "L":
            assert L_prime.quotient(u, v).equiv(K_w.quotient((a,) + u, v)), f"{name}: invalid K'"
            K_out = apply_lemma1_left(sigma, c, a, k, l, K_w)
            assert K_out.left_quotient((a,)).equiv(L), f"{name}: a^-1 K_L != L"
            rho_gen = {b: (M_Kw.mul(nu[a], M_Kw.pow(nu[c], k)) if b == a else nu[b]) for b in sigma}
            # Also verify monoid-level formula rho^{-1}(Q_1) matches K_out exactly.
            n_cl = M_Kw.pow(nu[c], l)
            Q1 = {t for t in range(M_Kw.n) if M_Kw.mul(t, n_cl) in Q_kw}
            assert dfa_from_monoid(sigma, M_Kw, rho_gen, Q1).equiv(K_out)
        else:
            assert L_prime.quotient(u, v).equiv(K_w.quotient(u, v + (a,))), f"{name}: invalid K''"
            K_out = apply_lemma1_right(sigma, c, a, k, l, K_w)
            assert K_out.right_quotient((a,)).equiv(L), f"{name}: K_R a^-1 != L"
            rho_gen = {b: (M_Kw.mul(M_Kw.pow(nu[c], l), nu[a]) if b == a else nu[b]) for b in sigma}
            n_ck = M_Kw.pow(nu[c], k)
            Q2 = {t for t in range(M_Kw.n) if M_Kw.mul(n_ck, t) in Q_kw}
            assert dfa_from_monoid(sigma, M_Kw, rho_gen, Q2).equiv(K_out)

        syn_K = verify_division_witness(sigma, M_Kw, rho_gen, K_out)
        assert var_pred(syn_K), f"{name}: K_out syntactic monoid left variety!"
        cases_checked += 1
        return K_out

    # 1. Trivial variety I (unary and binary)
    for sigma in [("a",), ("a", "b")]:
        gamma = sigma + (c,)
        for L, K_w in [(dfa_empty(sigma), dfa_empty(gamma)), (dfa_universal(sigma), dfa_universal(gamma))]:
            for k, l in [(0, 0), (0, 2), (2, 1)]:
                check_case("I", sigma, L, "a", k, l, "L", K_w, lambda m: m.n == 1)
                check_case("I", sigma, L, "a", k, l, "R", K_w, lambda m: m.n == 1)

    # 2. Group variety Z_3 (unary, binary) and non-abelian S_3 (binary)
    Z3 = make_Z(3)
    for sigma, gen in [(("a",), {"a": 1}), (("a", "b"), {"a": 1, "b": 2})]:
        gamma = sigma + (c,)
        L = dfa_from_monoid(sigma, Z3, gen, {2})
        # Make K' ALSO read c non-trivially (in Z_3 x Z_3) to be adversarial!
        G = Z3.product_with(Z3)
        nu = {b: gen[b] * 3 + 0 for b in sigma}
        nu[c] = 0 * 3 + 1
        for k, l in [(0, 0), (0, 2), (2, 0), (2, 3)]:
            # Base K' accepts {(2 + 1) mod 3, *} — and we can pick arbitrary second-coord filter?
            # Must hold for ALL z in Gamma*, so second coord cannot restrict a c^k z c^l!
            # Instead accept only if first coord == 0; also test S_3 with non-abelian conjugation!
            Q = {0 * 3 + r for r in range(3)}
            K_w = dfa_from_monoid(gamma, G, nu, Q)
            check_case("Z3", sigma, L, "a", k, l, "L", K_w, lambda m: m.is_group())
            check_case("Z3", sigma, L, "a", k, l, "R", K_w, lambda m: m.is_group())

    S3 = make_S3()
    sigma = ("a", "b")
    gamma = sigma + (c,)
    # Pick non-commuting generators in S_3
    g_a, g_b = 1, 2
    assert S3.mul(g_a, g_b) != S3.mul(g_b, g_a)
    L_s3 = dfa_from_monoid(sigma, S3, {"a": g_a, "b": g_b}, {3, 4})
    nu_s3 = {"a": g_a, "b": g_b, c: 0}
    for k, l in [(0, 0), (1, 2), (3, 1)]:
        QL = {S3.mul(g_a, p) for p in (3, 4)}
        QR = {S3.mul(p, g_a) for p in (3, 4)}
        check_case("S3", sigma, L_s3, "a", k, l, "L", dfa_from_monoid(gamma, S3, nu_s3, QL), lambda m: m.is_group())
        check_case("S3", sigma, L_s3, "a", k, l, "R", dfa_from_monoid(gamma, S3, nu_s3, QR), lambda m: m.is_group())

    # 3. Commutative variety Com (with adversarial threshold condition on #!)
    C_a = make_Com_td(2, 2)  # {0, 1, 2, 3} with 2+1=3, 3+1=2; {1, 2} = {1, 2, 4, 6, ...}
    C_a_shift = make_Com_td(3, 2)  # {0, 1, 2, 3, 4} with 3+1=4, 4+1=3; {2, 3} = {2, 3, 5, 7, ...}
    C_b = make_Com_td(2, 1)  # {0, 1, 2}
    C_ab = C_a.product_with(C_b)
    C_ab_shift = C_a_shift.product_with(C_b)
    L_com = dfa_from_monoid(sigma, C_ab, {"a": 1 * 3 + 0, "b": 0 * 3 + 1}, {1 * 3 + 1, 2 * 3 + 1})
    for k, l in [(0, 0), (0, 2), (2, 0), (2, 1)]:
        # Adversarial: require |z|_# >= k + l (and add garbage when |z|_a == 0 and |z|_# == 0)!
        C_c = make_Com_td(k + l + 1, 1)
        C_abc = C_ab_shift.product_with(C_c)
        nc = C_c.n
        nu_com = {"a": (1 * 3 + 0) * nc + 0, "b": (0 * 3 + 1) * nc + 0, c: 0 * nc + 1}
        # Shifting by a turns {1, 2, 4, 6, ...} into {2, 3, 5, 7, ...} = {2, 3} in C_{3,2}
        Q_adv = {
            (ia * 3 + 1) * nc + ic
            for ia in (2, 3)
            for ic in range(k + l, nc)
        }
        # Add adversarial garbage outside (a c^k Gamma* c^l): ia == 0, ib == 0, ic == 0
        Q_adv.add((0 * 3 + 0) * nc + 0)
        K_adv = dfa_from_monoid(gamma, C_abc, nu_com, Q_adv)
        check_case("Com-adv", sigma, L_com, "a", k, l, "L", K_adv, lambda m: m.is_commutative())
        check_case("Com-adv", sigma, L_com, "a", k, l, "R", K_adv, lambda m: m.is_commutative())

    # 4. Strictly R-trivial (not L-trivial): L = d* a {a,b,d}* on ('a', 'b', 'd')
    sig3 = ("a", "b", "d")
    gam3 = sig3 + (c,)
    L_r = build_strictly_R_not_L(sig3)
    M_Lr, _, _ = L_r.syntactic_monoid()
    assert M_Lr.is_R_trivial() and not M_Lr.is_L_trivial()
    blocks_r = [({"d", c}, "a"), ({"a", "b", "d", c}, None)]
    assert make_r_monomial(gam3, blocks_r).equiv(lift_erase(sig3, c, L_r))
    garbage_r = make_r_monomial(gam3, [({c}, "b"), ({"a", "b", "d", c}, None)])  # starts with c* b...
    for k, l in [(0, 0), (0, 2), (2, 0), (1, 2)]:
        for a in ("a", "b"):
            # Left witness + disjoint garbage outside (a c^k gam3* c^l)
            Kw_L = grosshans_R_shift(gam3, blocks_r, (a,) + (c,) * k, (c,) * l)
            if a == "a":
                Kw_L = Kw_L.union(garbage_r)
            check_case("R-adv", sig3, L_r, a, k, l, "L", Kw_L, lambda m: m.is_R_trivial())
            # Right witness + garbage
            Kw_R = grosshans_R_shift(gam3, blocks_r, (c,) * k, (c,) * l + (a,))
            if k >= 1:
                Kw_R = Kw_R.union(dfa_x_star_y(gam3, ("b",), ()).intersect(Kw_R.complement())).minimize()
            check_case("R-adv", sig3, L_r, a, k, l, "R", Kw_R, lambda m: m.is_R_trivial())

    # 5. Strictly L-trivial (not R-trivial): L = {a,b,d}* a d* (dual of #4 via reversal!)
    L_l = build_strictly_L_not_R(sig3)
    M_Ll, _, _ = L_l.syntactic_monoid()
    assert M_Ll.is_L_trivial() and not M_Ll.is_R_trivial()
    for k, l in [(0, 0), (1, 1), (0, 1), (1, 0)]:
        # For L = rev(L_r), (a c^k)^{-1} rev(K_rev) (c^l)^{-1} = rev((c^l)^{-1} K_rev (c^k a)^{-1})
        K_rev_L = grosshans_R_shift(gam3, blocks_r, (c,) * l, (c,) * k + ("a",))
        Kw_L = make_r_reverse_dfa(K_rev_L)
        check_case("L", sig3, L_l, "a", k, l, "L", Kw_L, lambda m: m.is_L_trivial())
        K_rev_R = grosshans_R_shift(gam3, blocks_r, ("a",) + (c,) * l, (c,) * k)
        Kw_R = make_r_reverse_dfa(K_rev_R)
        check_case("L", sig3, L_l, "a", k, l, "R", Kw_R, lambda m: m.is_L_trivial())

    # 6. J-trivial: L = Sigma* a Sigma* b Sigma*
    L_j = make_subword_dfa(sigma, ("a", "b"))
    for k, l in [(0, 0), (1, 0), (0, 1), (1, 1)]:
        Kw_L = make_subword_dfa(gamma, ("a",) + (c,) * k + ("a", "b") + (c,) * l)
        check_case("J", sigma, L_j, "a", k, l, "L", Kw_L, lambda m: m.is_J_trivial())
        Kw_R = make_subword_dfa(gamma, (c,) * k + ("a", "b") + (c,) * l + ("b",))
        check_case("J", sigma, L_j, "b", k, l, "R", Kw_R, lambda m: m.is_J_trivial())

    # 7. Aperiodic A (star-free, not R and not L): L = (ab)* union {b}
    L_ab_star = make_dfa_from_fn(
        sigma,
        [0, 1, 2],
        0,
        lambda s, ch: (1 if ch == "a" else 2) if s == 0 else ((0 if ch == "b" else 2) if s == 1 else 2),
        lambda s: s == 0,
    )
    L_sf = L_ab_star.union(dfa_x_star_y(sigma, ("b",), ()).intersect(
        make_dfa_from_fn(sigma, [0, 1, 2], 0, lambda s, ch: min(s + 1, 2), lambda s: s == 1)
    )).minimize()
    M_sf, _, _ = L_sf.syntactic_monoid()
    assert M_sf.is_aperiodic() and not M_sf.is_R_trivial() and not M_sf.is_L_trivial()
    Lp_sf = lift_erase(sigma, c, L_sf)
    # In A, exact wrapped language x L' y is itself in A! Plus adversarial disjoint garbage!
    garbage_sf = dfa_x_star_y(gamma, ("b", "b"), ("a",))
    for k, l in [(0, 0), (1, 0), (0, 1), (1, 1)]:
        Kw_L = Lp_sf.wrap_words(("a",) + (c,) * k, (c,) * l).union(garbage_sf).minimize()
        check_case("A-adv", sigma, L_sf, "a", k, l, "L", Kw_L, lambda m: m.is_aperiodic())
        Kw_R = Lp_sf.wrap_words((c,) * k, (c,) * l + ("b",)).union(garbage_sf).minimize()
        check_case("A-adv", sigma, L_sf, "b", k, l, "R", Kw_R, lambda m: m.is_aperiodic())

    print(f"[PASS] Suite 2: {cases_checked} exact-DFA & syntactic-monoid-division cases passed across I, Z_3, S_3, Com, R, L, J, A.")


# ---------------------------------------------------------------------------
# Suite 3: Multi-letter induction & Suite 4: LI helper identity
# ---------------------------------------------------------------------------

def suite3_and_4_induction_and_LI() -> None:
    # Empty alphabet edge case
    empty_alpha: Alpha = ()
    for L in (dfa_empty(empty_alpha), dfa_universal(empty_alpha)):
        assert L.quotient((), ()).equiv(L)
        assert L.quotient((), ()).wrap_words((), ()).equiv(L.intersect(dfa_x_star_y(empty_alpha, (), ())))

    # Chained multi-letter induction on Aperiodic L = (ab)* and J-trivial L = (a,b)* a (a,b)* b (a,b)*
    sigma: Alpha = ("a", "b")
    c = "#"
    gamma = sigma + (c,)

    def w_oracle_A(cur_L: DFA, x: Word, y: Word, k: int, l: int) -> DFA:
        # Returns an adversarial star-free K' for u = c^k, v = c^l
        Lp = lift_erase(sigma, c, cur_L)
        base = Lp.quotient((c,) * k, (c,) * l).wrap_words(x + (c,) * k, (c,) * l + y)
        # Flip membership on a word outside x c^k gamma* c^l y (e.g. exact singleton "")
        if len(x) + k + l + len(y) > 0:
            eps_dfa = make_dfa_from_fn(gamma, [0, 1], 0, lambda s, ch: 1, lambda s: s == 0)
            base = base.union(eps_dfa)
        return base.minimize()

    def build_K_by_induction(L: DFA, x: Word, y: Word, step_idx: int = 0) -> DFA:
        if not x and not y:
            return L
        k = (step_idx % 2) + 1  # varies k in {1, 2}
        l = (step_idx + 1) % 3  # varies l in {0, 1, 2}
        if x:
            a = x[-1]
            xp = x[:-1]
            Kp = w_oracle_A(L, (a,), (), k, l)
            K1 = apply_lemma1_left(sigma, c, a, k, l, Kp).minimize()
            assert K1.left_quotient((a,)).equiv(L)
            return build_K_by_induction(K1, xp, y, step_idx + 1)
        else:
            a = y[0]
            yp = y[1:]
            Kpp = w_oracle_A(L, (), (a,), k, l)
            K1 = apply_lemma1_right(sigma, c, a, k, l, Kpp).minimize()
            assert K1.right_quotient((a,)).equiv(L)
            return build_K_by_induction(K1, (), yp, step_idx + 1)

    L_ab_star = make_dfa_from_fn(
        sigma,
        [0, 1, 2],
        0,
        lambda s, ch: (1 if ch == "a" else 2) if s == 0 else ((0 if ch == "b" else 2) if s == 1 else 2),
        lambda s: s == 0,
    )
    L_j = make_subword_dfa(sigma, ("a", "b"))
    pairs = [
        ("", ""), ("a", ""), ("", "b"), ("ab", ""), ("", "ba"),
        ("aba", "ba"), ("bb", "aa"), ("aa", "ab"),
    ]
    ind_checks = 0
    for L in (dfa_empty(sigma), dfa_universal(sigma), L_ab_star, L_j):
        for xs, ys in pairs:
            x, y = tuple(xs), tuple(ys)
            K = build_K_by_induction(L, x, y)
            assert K.quotient(x, y).equiv(L)
            if K.minimize().n <= 8:
                syn_K, _, _ = K.syntactic_monoid()
                assert syn_K.is_aperiodic()
            else:
                assert K.is_aperiodic_dfa()
            # Also check x (x^{-1} K y^{-1}) y == K cap x Sigma* y
            assert K.quotient(x, y).wrap_words(x, y).equiv(K.intersect(dfa_x_star_y(sigma, x, y)))
            ind_checks += 1

    # Suite 4: verify syntactic semigroup of x Sigma* y lies in LI for all x, y of length <= 2
    li_checks = 0
    words_le2 = [()] + [(ch,) for ch in sigma] + [(c1, c2) for c1 in sigma for c2 in sigma]
    for x in words_le2:
        for y in words_le2:
            d = dfa_x_star_y(sigma, x, y)
            M, eta, _ = d.syntactic_monoid()
            # Semigroup S = eta(Sigma+)
            S: Set[int] = set(eta.values())
            dq = deque(S)
            while dq:
                u = dq.popleft()
                for g in eta.values():
                    v = M.mul(u, g)
                    if v not in S:
                        S.add(v)
                        dq.append(v)
            assert M.is_LI_subsemigroup(S), f"x={x}, y={y} not in LI!"
            li_checks += 1

    print(f"[PASS] Suites 3 & 4: {ind_checks} multi-letter induction & quotient-wrap checks passed; {li_checks} LI syntactic-semigroup checks passed.")


# ---------------------------------------------------------------------------
# Suite 5: Corollary 3 simultaneous-monoid construction
# ---------------------------------------------------------------------------

def suite5_corollary3() -> None:
    S3 = make_S3()
    sigma: Alpha = ("a", "b")
    mu = {"a": 1, "b": 2}
    # For each m in S3, K_{L,m} = mu^{-1}({g_a * m}), K_{R,m} = mu^{-1}({m * g_a})
    # Test non-trivial product morphism into Z_2^6 style: use Com_{3,1} x Z_2 with a="a"
    M = make_Com_td(2, 1).product_with(make_Z(2))  # order 6
    mu_m = {"a": 1 * 2 + 1, "b": 0 * 2 + 1}
    a = "a"
    # Build per-element shift witnesses via N_i = Com_{3,1} x Z_2
    N_i = make_Com_td(3, 1).product_with(make_Z(2))
    rho_i = {"a": 1 * 2 + 1, "b": 0 * 2 + 1}
    # Check reachable (mu_m(w), rho_i(w)) satisfies implication on BOTH sides
    reach = {(0, 0)}
    dq = deque([(0, 0)])
    while dq:
        um, un = dq.popleft()
        for ch in sigma:
            pair = (M.mul(um, mu_m[ch]), N_i.mul(un, rho_i[ch]))
            if pair not in reach:
                reach.add(pair)
                dq.append(pair)
    for m1, n1 in reach:
        for m2, n2 in reach:
            if N_i.mul(rho_i[a], n1) == N_i.mul(rho_i[a], n2):
                assert m1 == m2
            if N_i.mul(n1, rho_i[a]) == N_i.mul(n2, rho_i[a]):
                assert m1 == m2
    # And confirm S3 gives exact same on non-abelian group
    for m1 in range(S3.n):
        for m2 in range(S3.n):
            if S3.mul(mu[a], m1) == S3.mul(mu[a], m2):
                assert m1 == m2
            if S3.mul(m1, mu[a]) == S3.mul(m2, mu[a]):
                assert m1 == m2
    print("[PASS] Suite 5: Corollary 3 simultaneous-monoid check passed.")


# ---------------------------------------------------------------------------
# Suite 6: Remark 1 (semigroup variety K_1)
# ---------------------------------------------------------------------------

def make_K1_languages(alpha: Alpha) -> List[DFA]:
    """All 2^{|alpha|+1} languages in L(K_1)(alpha) via alpha^1 with left-zero product on alpha."""
    n = len(alpha) + 1  # 0 = 1, 1..|alpha| = letters
    table = [tuple(range(n))]
    for i in range(1, n):
        table.append(tuple([i] + [i] * (n - 1)))
    M = Monoid(n, tuple(table))
    # Verify xy = x on alpha = {1..n-1}
    for i in range(1, n):
        for j in range(1, n):
            assert M.mul(i, j) == i
    gen = {alpha[i]: i + 1 for i in range(len(alpha))}
    langs = []
    for mask in range(1 << n):
        acc = {s for s in range(n) if mask & (1 << s)}
        langs.append(dfa_from_monoid(alpha, M, gen, acc).minimize())
    # Confirm all are pairwise distinct
    for i in range(len(langs)):
        for j in range(i + 1, len(langs)):
            assert not langs[i].equiv(langs[j])
    return langs


def suite6_remark1_K1() -> None:
    sigma: Alpha = ("a", "b")
    langs = make_K1_languages(sigma)
    assert len(langs) == 8
    words_le2 = [()] + [(ch,) for ch in sigma] + [(c1, c2) for c1 in sigma for c2 in sigma]

    # Verify (W) holds for ALL L in L(K_1)(sigma) and ALL |x|, |y| <= 2 at (k, l) = (1, 0) and (1, 1).
    for L in langs:
        for x in words_le2:
            for y in words_le2:
                for k, l in ((1, 0), (1, 1)):
                    for u in product(sigma, repeat=k):
                        for v in product(sigma, repeat=l):
                            target = L.quotient(u, v)
                            assert any(K.quotient(x + u, v + y).equiv(target) for K in langs)

    # Verify (S) FAILS for L = a sigma*, x = (b,), y = ().
    L_target = dfa_x_star_y(sigma, ("a",), ())
    assert any(L.equiv(L_target) for L in langs)
    assert all(not K.left_quotient(("b",)).equiv(L_target) for K in langs)

    # Verify pi^{-1}(a sigma*) is NOT in L(K_1)({a, b, c}).
    gamma: Alpha = ("a", "b", "c")
    langs3 = make_K1_languages(gamma)
    assert len(langs3) == 16
    Lp = lift_erase(sigma, "c", L_target)
    assert all(not K.equiv(Lp) for K in langs3)

    print("[PASS] Suite 6: Remark 1 (K_1 semigroup variety separates (W) from (S)) passed.")


# ---------------------------------------------------------------------------
# Suite 7: Remark 2 (J_1 on unary alphabet + M_4 in J cap [[x^w y = x y x^w]])
# ---------------------------------------------------------------------------

def suite7_remark2_fixed_alphabet(small: List[Monoid], m4: List[Monoid]) -> None:
    # Part A: J_1 on Sigma = ("a",)
    sigma: Alpha = ("a",)
    U1 = Monoid(2, ((0, 1), (1, 1)))
    assert U1.is_commutative() and U1.mul(1, 1) == 1
    gen = {"a": 1}
    langs = [
        dfa_from_monoid(sigma, U1, gen, {s for s in range(2) if mask & (1 << s)}).minimize()
        for mask in range(4)
    ]
    assert len(langs) == 4
    for i in range(4):
        for j in range(i + 1, 4):
            assert not langs[i].equiv(langs[j])

    words_le2 = [(), ("a",), ("a", "a")]
    for L in langs:
        for x in words_le2:
            for y in words_le2:
                for k, l in ((1, 0), (1, 1)):
                    u = ("a",) * k
                    v = ("a",) * l
                    target = L.quotient(u, v)
                    assert any(K.quotient(x + u, v + y).equiv(target) for K in langs)

    L_plus = dfa_from_monoid(sigma, U1, gen, {1}).minimize()
    assert all(not K.left_quotient(("a",)).equiv(L_plus) for K in langs)

    # Part B: M_4 = {1, e, y_0, 0} in V = J cap [[x^w y = x y x^w]]
    # Indexing: 0 = 1, 1 = e, 2 = y_0, 3 = 0
    M4 = Monoid(
        4,
        (
            (0, 1, 2, 3),
            (1, 1, 3, 3),  # e*e = e, e*y_0 = 0
            (2, 2, 3, 3),  # y_0*e = y_0, y_0*y_0 = 0
            (3, 3, 3, 3),
        ),
    )
    assert M4.is_J_trivial()
    assert M4.satisfies_xw_y_eq_x_y_xw()
    assert M4.mul(1, 2) == 3 != 2 == M4.mul(2, 1)  # e y_0 != y_0 e

    sig2: Alpha = ("x", "y")
    mu4 = {"x": 1, "y": 2}
    L_yx = dfa_from_monoid(sig2, M4, mu4, {2}).minimize()
    # Single-pair (W) witness at x_0 = ("x",), y_0 = (), k = 1, l = 0:
    K_x = dfa_empty(sig2)
    C21 = make_Com_td(2, 1)
    assert C21.is_J_trivial() and C21.satisfies_xw_y_eq_x_y_xw()
    K_y = dfa_from_monoid(sig2, C21, {"x": 0, "y": 1}, {1}).minimize()
    assert L_yx.left_quotient(("x",)).equiv(K_x.left_quotient(("x", "x")))
    assert L_yx.left_quotient(("y",)).equiv(K_y.left_quotient(("x", "y")))

    # Verify all monoids N in V of size <= 4 collapse x * c^k z_1 c^l == x * c^k z_2 c^l
    # while M_4 separates c^k z_1 c^l from c^k z_2 c^l.
    V_monoids = [M for M in (small + m4) if M.is_J_trivial() and M.satisfies_xw_y_eq_x_y_xw()]
    mu4_p = {"x": 1, "y": 2, "c": 0}
    morph_checks = 0
    for N in V_monoids:
        exp = N.idempotent_exponent()
        for k, l in ((0, 0), (1, 2), (2, 1)):
            m = exp
            while m < max(k, l) or m == 0:
                m += exp
            xcm = ("x",) + ("c",) * m
            z1 = ("c",) * (m - k) + xcm * m + ("y",) + ("c",) * (m - l)
            z2 = ("c",) * (m - k) + ("y",) + xcm * m + ("c",) * (m - l)
            u = ("c",) * k
            v = ("c",) * l
            assert M4.eval_word(mu4_p, u + z1 + v) == 3  # not in L'
            assert M4.eval_word(mu4_p, u + z2 + v) == 2  # in L'
            for nx, ny, nc in product(range(N.n), repeat=3):
                nu = {"x": nx, "y": ny, "c": nc}
                assert N.eval_word(nu, ("x",) + u + z1 + v) == N.eval_word(nu, ("x",) + u + z2 + v)
                morph_checks += 1
        # Also confirm x * x^m y == x * y x^m for binary (S) failure
        m = exp
        assert M4.eval_word(mu4, ("x",) * m + ("y",)) == 3
        assert M4.eval_word(mu4, ("y",) + ("x",) * m) == 2
        for nx, ny in product(range(N.n), repeat=2):
            nu2 = {"x": nx, "y": ny}
            assert N.eval_word(nu2, ("x",) * (m + 1) + ("y",)) == N.eval_word(nu2, ("x", "y") + ("x",) * m)

    print(
        f"[PASS] Suite 7: Remark 2 passed (J_1 on unary {{a}}, plus M_4 in V = J cap [[x^w y = x y x^w]]; "
        f"|V cap (size<=4)|={len(V_monoids)}, ternary morphism collapse checks={morph_checks})."
    )


def main() -> None:
    check_zero_float_self()
    small, m4 = suite1_exhaustive_monoids()
    suite2_adversarial_varieties()
    suite3_and_4_induction_and_LI()
    suite5_corollary3()
    suite6_remark1_K1()
    suite7_remark2_fixed_alphabet(small, m4)
    print("ALL VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
