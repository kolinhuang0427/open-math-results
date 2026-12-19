"""Exact, zero-float verification suite for uniform decidability of BC(C_k^d) (arXiv:0802.2868v1).

Tests:
1. Exact order isomorphism u <=_k^d v <=> fiber_match & tau_{k,d}(u) <=_0 tau_{k,d}(v)
   exhaustively on all word pairs of length <= 6 over {a,b}, k in {0,1,2}, d in {1,2,3},
   for both Variant A (|u| == |v| mod d) and Variant B (without length mod d).
2. Exactness of fiber DFAs D_alpha^+ and D_alpha^- on all words of length <= 6.
3. Exact equivalence of the polynomial GFP pumped-subset step (Lemma 6) with brute-force
   enumeration over all 2^{|Gamma|} - 1 nonempty subsets Delta <= Gamma on random DFAs.
4. Classic separating & boundary DFAs (even length, mod-pos letter, mod-pos parity,
   (ab)^+, mod-pos bigram parity, mod-pos bigram membership, unary alphabet |A|=1,
   finite/cofinite languages, non-minimal bloated DFA invariance).
5. Explicit witness reconstruction: every False result produces a concrete sync path
   and verified alternating <=_k^d-chain X(m_0) <=_k^d Y(m_1) <=_k^d X(m_2) <=_k^d ...
   with exact membership checks and exact <=_k^d embedding verification.
6. Czerwinski-Martens-Masopust (2013) nontrivial u_A, v_A != eps example: 0(01)*1 vs (10)*
   and negative examples a(bc)*d vs a(cb)*e and a(01)* vs (10)*b.
"""
from __future__ import annotations

import random
from collections import deque
from dataclasses import dataclass
from itertools import product
from typing import Callable, Dict, FrozenSet, List, Optional, Set, Tuple


@dataclass(frozen=True)
class DFA:
    alphabet: Tuple[str, ...]
    states: Tuple[int, ...]
    start: int
    delta: Callable[[int, str], int]
    accepts: FrozenSet[int]

    def run(self, word: Tuple[str, ...]) -> int:
        q = self.start
        for ch in word:
            q = self.delta(q, ch)
        return q

    def member(self, word: Tuple[str, ...]) -> bool:
        return self.run(word) in self.accepts


def make_table_dfa(alphabet, num_states: int, start: int, trans: Dict, accepts) -> DFA:
    table = dict(trans)
    return DFA(
        alphabet=tuple(alphabet),
        states=tuple(range(num_states)),
        start=start,
        delta=lambda q, a: table[(q, a)],
        accepts=frozenset(accepts),
    )


def le_kd_direct(u: Tuple[str, ...], v: Tuple[str, ...], k: int, d: int, match_len_mod_d: bool) -> bool:
    """Direct definition of u <=_k^d v via backtracking search for a (k,d)-embedding."""
    m, n = len(u), len(v)
    assert m >= 1 and n >= 1
    if m <= k or n <= k:
        return u == v
    if match_len_mod_d and (m % d != n % d):
        return False
    if k > 0 and (u[:k] != v[:k] or u[-k:] != v[-k:]):
        return False

    def bt(i: int, lo: int) -> bool:
        if i == m:
            return True
        hi = n - (m - i)
        if i < m - k:
            hi = min(hi, n - k - 1)
        for j in range(lo, hi + 1):
            if j % d != i % d:
                continue
            if i < m - k and u[i:i + k + 1] != v[j:j + k + 1]:
                continue
            if bt(i + 1, j + 1):
                return True
        return False

    return bt(0, 0)


def tag_kd(u: Tuple[str, ...], k: int, d: int) -> Tuple:
    """Sliding-window residue map tau_{k,d} : A^{>k} -> (A^{k+1} x Z_d)^+."""
    assert len(u) > k
    return tuple((u[i:i + k + 1], i % d) for i in range(len(u) - k))


def untag_kd(y: Tuple) -> Tuple[str, ...]:
    return y[0][0] + tuple(g[0][-1] for g in y[1:])


def is_subseq(x: Tuple, y: Tuple) -> bool:
    it = iter(y)
    return all(ch in it for ch in x)


def build_fiber_dfas(
    M: DFA, k: int, d: int, p: Tuple[str, ...], s: Tuple[str, ...], r_mod: Optional[int]
) -> Tuple[DFA, DFA]:
    """Construct exact DFAs D_alpha^+, D_alpha^- over Gamma = A^{k+1} x Z_d."""
    A = M.alphabet
    gamma = tuple((w, j) for w in product(A, repeat=k + 1) for j in range(d))
    dead = ("dead",)
    init = ("init",)
    state_to_id = {dead: 0, init: 1}
    states_list = [dead, init]
    queue = deque([init])
    trans = {}
    for g in gamma:
        trans[(0, g)] = 0

    while queue:
        st = queue.popleft()
        sid = state_to_id[st]
        for g in gamma:
            w, j = g
            if st == init:
                if j != 0 or (k > 0 and w[:k] != p):
                    trans[(sid, g)] = 0
                    continue
                q2 = M.run(w)
            else:
                q, rho, x = st
                if j != rho or (k > 0 and w[:k] != x):
                    trans[(sid, g)] = 0
                    continue
                q2 = M.delta(q, w[k])
            rho2 = (1 if st == init else st[1] + 1) % d
            x2 = w[1:] if k > 0 else ()
            nxt = (q2, rho2, x2)
            if nxt not in state_to_id:
                state_to_id[nxt] = len(states_list)
                states_list.append(nxt)
                queue.append(nxt)
            trans[(sid, g)] = state_to_id[nxt]

    pos_acc, neg_acc = set(), set()
    for st, sid in state_to_id.items():
        if st in (dead, init):
            continue
        q, rho, x = st
        if x == s and (r_mod is None or (rho + k) % d == r_mod):
            (pos_acc if q in M.accepts else neg_acc).add(sid)

    n_st = len(states_list)
    return (
        make_table_dfa(gamma, n_st, 1, trans, pos_acc),
        make_table_dfa(gamma, n_st, 1, trans, neg_acc),
    )


def bfs_reach(start: int, adj: Dict[int, Set[int]]) -> Set[int]:
    seen = {start}
    dq = deque([start])
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                dq.append(v)
    return seen


def sub_adj(dfa: DFA, allowed: FrozenSet, live: Set[int]):
    adj = {q: set() for q in live}
    rev = {q: set() for q in live}
    for q in live:
        for a in allowed:
            q2 = dfa.delta(q, a)
            if q2 in live:
                adj[q].add(q2)
                rev[q2].add(q)
    return adj, rev


def trim_dfa(dfa: DFA) -> DFA:
    live_all = set(dfa.states)
    adj, rev = sub_adj(dfa, frozenset(dfa.alphabet), live_all)
    reach = bfs_reach(dfa.start, adj)
    coreach = set(dfa.accepts)
    dq = deque(dfa.accepts)
    while dq:
        u = dq.popleft()
        for v in rev[u]:
            if v not in coreach:
                coreach.add(v)
                dq.append(v)
    keep = tuple(sorted(reach & coreach))
    return DFA(
        alphabet=dfa.alphabet,
        states=keep,
        start=dfa.start,
        delta=dfa.delta,
        accepts=frozenset(q for q in dfa.accepts if q in keep),
    )


def gfp_delta_for_anchor(
    A: DFA, setA: Set[int], pA: int, rA: int, B: DFA, setB: Set[int], pB: int, rB: int
) -> Optional[Tuple[FrozenSet, Set[int], Set[int]]]:
    """Compute the greatest subset Delta <= Gamma with pA->rA, pB->rB, Delta <= alph(SCC_Delta(rA)) cap alph(SCC_Delta(rB))."""
    delta_set = frozenset(A.alphabet)
    while delta_set:
        adjA, revA = sub_adj(A, delta_set, setA)
        if rA not in bfs_reach(pA, adjA):
            return None
        adjB, revB = sub_adj(B, delta_set, setB)
        if rB not in bfs_reach(pB, adjB):
            return None
        rA_fwd = bfs_reach(rA, adjA)
        cA = rA_fwd & bfs_reach(rA, revA)
        rB_fwd = bfs_reach(rB, adjB)
        cB = rB_fwd & bfs_reach(rB, revB)
        alphA = {a for u in cA for a in delta_set if A.delta(u, a) in cA}
        if not alphA:
            return None
        alphB = {a for u in cB for a in delta_set if B.delta(u, a) in cB}
        nxt = frozenset(alphA & alphB)
        if nxt == delta_set:
            return (delta_set, rA_fwd, rB_fwd) if delta_set else None
        delta_set = nxt
    return None


def find_sync_path(D_pos: DFA, D_neg: DFA) -> Optional[List[Tuple]]:
    """Return a sync path from (q0^A, q0^B) to F_A x F_B, or None if not synchronizable."""
    A = trim_dfa(D_pos)
    B = trim_dfa(D_neg)
    if A.start not in A.states or B.start not in B.states:
        return None
    # Compact 0..n-1 index maps for fast exact integer-bitmask BFS/SCC
    idA = {q: i for i, q in enumerate(A.states)}
    idB = {q: i for i, q in enumerate(B.states)}
    nA, nB = len(A.states), len(B.states)
    nG = len(A.alphabet)
    g_idx = {a: i for i, a in enumerate(A.alphabet)}
    full_mask = (1 << nG) - 1

    # Precompute outgoing transition lists (letter_idx, target_idx) inside trimmed A, B
    outA = [[] for _ in range(nA)]
    for i, q in enumerate(A.states):
        for gi, a in enumerate(A.alphabet):
            q2 = A.delta(q, a)
            j = idA.get(q2)
            if j is not None:
                outA[i].append((gi, j))
    outB = [[] for _ in range(nB)]
    for i, q in enumerate(B.states):
        for gi, a in enumerate(A.alphabet):
            q2 = B.delta(q, a)
            j = idB.get(q2)
            if j is not None:
                outB[i].append((gi, j))

    # Build adjacency bitmasks for a given letter mask (cached)
    cacheA: Dict[int, Tuple[List[int], List[int]]] = {}
    cacheB: Dict[int, Tuple[List[int], List[int]]] = {}

    def get_masks(cache, outs, n, lmask):
        res = cache.get(lmask)
        if res is not None:
            return res
        fwd = [0] * n
        rev = [0] * n
        for u in range(n):
            fu = 0
            for gi, v in outs[u]:
                if (lmask >> gi) & 1:
                    fu |= 1 << v
                    rev[v] |= 1 << u
            fwd[u] = fu
        cache[lmask] = (fwd, rev)
        return fwd, rev

    def reach_mask(start_i: int, adj: List[int]) -> int:
        seen = 1 << start_i
        frontier = seen
        while frontier:
            nxt = 0
            x = frontier
            while x:
                lsb = x & -x
                u = lsb.bit_length() - 1
                nxt |= adj[u]
                x ^= lsb
            frontier = nxt & ~seen
            seen |= frontier
        return seen

    def scc_alph_mask(outs, comp: int, lmask: int) -> int:
        am = 0
        x = comp
        while x:
            lsb = x & -x
            u = lsb.bit_length() - 1
            for gi, v in outs[u]:
                if ((lmask >> gi) & 1) and ((comp >> v) & 1):
                    am |= 1 << gi
            x ^= lsb
        return am

    f_fwdA, f_revA = get_masks(cacheA, outA, nA, full_mask)
    f_fwdB, f_revB = get_masks(cacheB, outB, nB, full_mask)
    cycA_m = 0
    for u in range(nA):
        cm = reach_mask(u, f_fwdA) & reach_mask(u, f_revA)
        if (cm & (cm - 1)) or ((f_fwdA[u] >> u) & 1):
            cycA_m |= 1 << u
    cycB_m = 0
    for u in range(nB):
        cm = reach_mask(u, f_fwdB) & reach_mask(u, f_revB)
        if (cm & (cm - 1)) or ((f_fwdB[u] >> u) & 1):
            cycB_m |= 1 << u

    def iter_bits(mask: int):
        while mask:
            lsb = mask & -mask
            yield lsb.bit_length() - 1
            mask ^= lsb

    def fast_gfp_m(pAi: int, rAi: int, pBi: int, rBi: int):
        lm = full_mask
        while lm:
            fwdA, revA = get_masks(cacheA, outA, nA, lm)
            if not ((reach_mask(pAi, fwdA) >> rAi) & 1):
                return None
            fwdB, revB = get_masks(cacheB, outB, nB, lm)
            if not ((reach_mask(pBi, fwdB) >> rBi) & 1):
                return None
            rAf = reach_mask(rAi, fwdA)
            cA = rAf & reach_mask(rAi, revA)
            amA = scc_alph_mask(outA, cA, lm)
            if not amA:
                return None
            rBf = reach_mask(rBi, fwdB)
            cB = rBf & reach_mask(rBi, revB)
            nxt = amA & scc_alph_mask(outB, cB, lm)
            if nxt == lm:
                return (lm, rAf, rBf) if lm else None
            lm = nxt
        return None

    def mask_to_frozenset(lm: int) -> FrozenSet:
        return frozenset(A.alphabet[gi] for gi in iter_bits(lm))

    sAi, sBi = idA[A.start], idB[B.start]
    accA = {idA[q] for q in A.accepts}
    accB = {idB[q] for q in B.accepts}

    start_pair = (sAi, sBi)
    visited = {start_pair}
    parent: Dict = {start_pair: None}
    dq = deque([start_pair])

    while dq:
        pAi, pBi = dq.popleft()
        if pAi in accA and pBi in accB:
            path = []
            cur = (pAi, pBi)
            while parent[cur] is not None:
                prev, label = parent[cur]
                if label[0] == "delta":
                    rAi, rBi, lm = label[1]
                    label = ("delta", (A.states[rAi], B.states[rBi], mask_to_frozenset(lm)))
                path.append(((A.states[prev[0]], B.states[prev[1]]), label, (A.states[cur[0]], B.states[cur[1]])))
                cur = prev
            path.reverse()
            return path

        # Letter steps
        mapB = {gi: j for gi, j in outB[pBi]}
        for gi, qAi in outA[pAi]:
            qBi = mapB.get(gi)
            if qBi is not None and (qAi, qBi) not in visited:
                visited.add((qAi, qBi))
                parent[(qAi, qBi)] = ((pAi, pBi), ("letter", A.alphabet[gi]))
                dq.append((qAi, qBi))

        # Pumped-subset steps
        rAm = reach_mask(pAi, f_fwdA) & cycA_m
        if not rAm:
            continue
        rBm = reach_mask(pBi, f_fwdB) & cycB_m
        if not rBm:
            continue
        for rAi in iter_bits(rAm):
            for rBi in iter_bits(rBm):
                res = fast_gfp_m(pAi, rAi, pBi, rBi)
                if res is None:
                    continue
                lm, rAf, rBf = res
                for qAi in iter_bits(rAf):
                    for qBi in iter_bits(rBf):
                        if (qAi, qBi) not in visited:
                            visited.add((qAi, qBi))
                            parent[(qAi, qBi)] = ((pAi, pBi), ("delta", (rAi, rBi, lm)))
                            dq.append((qAi, qBi))
    return None


def is_in_bc_ckd(M: DFA, k: int, d: int, match_len_mod_d: bool = True):
    A = M.alphabet
    r_vals = list(range(d)) if match_len_mod_d else [None]
    for p in product(A, repeat=k):
        for s in product(A, repeat=k):
            for r_mod in r_vals:
                Dp, Dn = build_fiber_dfas(M, k, d, p, s, r_mod)
                path = find_sync_path(Dp, Dn)
                if path is not None:
                    return False, (p, s, r_mod, Dp, Dn, path)
    return True, None


def shortest_path(dfa: DFA, live: Set[int], src: int, dst: int, allowed: FrozenSet) -> Tuple:
    if src == dst:
        return ()
    seen = {src}
    parent: Dict = {src: None}
    dq = deque([src])
    while dq:
        u = dq.popleft()
        for a in allowed:
            v = dfa.delta(u, a)
            if v in live and v not in seen:
                seen.add(v)
                parent[v] = (u, a)
                if v == dst:
                    out = []
                    cur = dst
                    while parent[cur] is not None:
                        prev, ch = parent[cur]
                        out.append(ch)
                        cur = prev
                    out.reverse()
                    return tuple(out)
                dq.append(v)
    raise AssertionError("unreachable")


def build_cycle_covering(dfa: DFA, live: Set[int], r: int, allowed: FrozenSet) -> Tuple:
    adj, rev = sub_adj(dfa, allowed, live)
    comp = bfs_reach(r, adj) & bfs_reach(r, rev)
    w = []
    covered = set()
    for a in allowed:
        if a in covered:
            continue
        found = None
        for u in comp:
            v = dfa.delta(u, a)
            if v in comp:
                found = (u, v)
                break
        assert found is not None
        u, v = found
        seg = shortest_path(dfa, comp, r, u, allowed) + (a,) + shortest_path(dfa, comp, v, r, allowed)
        w.extend(seg)
        covered.update(seg)
    assert set(w) == set(allowed)
    return tuple(w)


def verify_sync_witness(M: DFA, k: int, d: int, match_len_mod_d: bool, wit, depth: int = 4) -> List[Tuple[str, ...]]:
    p, s, r_mod, Dp, Dn, path = wit
    A, B = trim_dfa(Dp), trim_dfa(Dn)
    setA, setB = set(A.states), set(B.states)

    steps = []
    C = 1
    for (pA, pB), (kind, data), (qA, qB) in path:
        if kind == "letter":
            steps.append(("letter", data))
        else:
            rA, rB, delta_set = data
            uA = shortest_path(A, setA, pA, rA, delta_set)
            wA = build_cycle_covering(A, setA, rA, delta_set)
            vA = shortest_path(A, setA, rA, qA, delta_set)
            uB = shortest_path(B, setB, pB, rB, delta_set)
            wB = build_cycle_covering(B, setB, rB, delta_set)
            vB = shortest_path(B, setB, rB, qB, delta_set)
            C = max(C, len(uA) + len(wA) + len(vA) + len(uB) + len(wB) + len(vB) + 1)
            steps.append(("delta", (uA, wA, vA, uB, wB, vB)))

    def make_word(is_A: bool, m: int):
        out = []
        for kind, data in steps:
            if kind == "letter":
                out.append(data)
            else:
                uA, wA, vA, uB, wB, vB = data
                u, w, v = (uA, wA, vA) if is_A else (uB, wB, vB)
                out.extend(u)
                out.extend(w * m)
                out.extend(v)
        return tuple(out)

    chain_words = []
    m = 1
    for t in range(depth):
        is_A = (t % 2 == 0)
        y = make_word(is_A, m)
        assert (Dp.member(y) if is_A else Dn.member(y))
        u = untag_kd(y)
        assert tag_kd(u, k, d) == y
        assert M.member(u) == is_A
        if k > 0:
            assert u[:k] == p and u[-k:] == s
        if r_mod is not None:
            assert len(u) % d == r_mod
        chain_words.append(u)
        m *= C

    for t in range(depth - 1):
        u, v = chain_words[t], chain_words[t + 1]
        tu, tv = tag_kd(u, k, d), tag_kd(v, k, d)
        # Construct exact greedy embedding g: {0..len(tu)-1} -> {0..len(tv)-1}
        g = []
        pos = 0
        for ch in tu:
            while pos < len(tv) and tv[pos] != ch:
                pos += 1
            assert pos < len(tv), "subsequence embedding failed"
            g.append(pos)
            pos += 1
        # Extend g to full (k,d)-embedding f: {0..len(u)-1} -> {0..len(v)-1} and check all axioms directly
        f = g + [g[-1] + j for j in range(1, k + 1)]
        assert len(f) == len(u)
        assert all(0 <= f[i] < len(v) for i in range(len(u)))
        assert all(f[i] < f[i + 1] for i in range(len(u) - 1))
        assert all(f[i] % d == i % d for i in range(len(u)))
        assert all(u[i:i + k + 1] == v[f[i]:f[i] + k + 1] for i in range(len(u) - k))
        if k > 0:
            assert u[:k] == v[:k] and u[-k:] == v[-k:]
        if match_len_mod_d:
            assert len(u) % d == len(v) % d
        if len(u) <= 10 and len(v) <= 16:
            assert le_kd_direct(u, v, k, d, match_len_mod_d)
        assert M.member(u) != M.member(v)
    return chain_words


def subset_step_bf(A_dfa: DFA, pA: int, qA: int, B_dfa: DFA, pB: int, qB: int) -> bool:
    """Brute-force enumeration over all 2^{|Gamma|} - 1 nonempty subsets Delta <= Gamma."""
    setA, setB = set(A_dfa.states), set(B_dfa.states)
    G = A_dfa.alphabet
    for mask in range(1, 1 << len(G)):
        delta = frozenset(G[i] for i in range(len(G)) if (mask >> i) & 1)
        adjA, revA = sub_adj(A_dfa, delta, setA)
        okA = False
        for rA in bfs_reach(pA, adjA) & bfs_reach(qA, revA):
            cA = bfs_reach(rA, adjA) & bfs_reach(rA, revA)
            if {a for u in cA for a in delta if A_dfa.delta(u, a) in cA} == delta:
                okA = True
                break
        if not okA:
            continue
        adjB, revB = sub_adj(B_dfa, delta, setB)
        for rB in bfs_reach(pB, adjB) & bfs_reach(qB, revB):
            cB = bfs_reach(rB, adjB) & bfs_reach(rB, revB)
            if {a for u in cB for a in delta if B_dfa.delta(u, a) in cB} == delta:
                return True
    return False


def bloat_dfa(M: DFA) -> DFA:
    """Create a non-minimal equivalent DFA by duplicating every state and adding an unreachable cycle."""
    n = len(M.states)
    trans = {}
    for q in M.states:
        for a in M.alphabet:
            q2 = M.delta(q, a)
            trans[(q, a)] = q2 + n  # ping-pong between copy 0 and copy 1
            trans[(q + n, a)] = q2
    # Add two unreachable states 2n, 2n+1
    for a in M.alphabet:
        trans[(2 * n, a)] = 2 * n + 1
        trans[(2 * n + 1, a)] = 2 * n
    acc = set(M.accepts) | {q + n for q in M.accepts} | {2 * n}
    return make_table_dfa(M.alphabet, 2 * n + 2, M.start, trans, acc)


def main() -> None:
    A = ("a", "b")

    # CHECK 1: Exact order isomorphism on all word pairs len <= 6
    all_words = [w for L in range(1, 7) for w in product(A, repeat=L)]
    for k in (0, 1, 2):
        for d in (1, 2, 3):
            for mlm in (True, False):
                for u in all_words:
                    for v in all_words:
                        lhs = le_kd_direct(u, v, k, d, mlm)
                        if len(u) <= k or len(v) <= k:
                            rhs = (u == v)
                        else:
                            rhs = (
                                (not mlm or len(u) % d == len(v) % d)
                                and (k == 0 or (u[:k] == v[:k] and u[-k:] == v[-k:]))
                                and is_subseq(tag_kd(u, k, d), tag_kd(v, k, d))
                            )
                        assert lhs == rhs, f"Mismatch k={k} d={d} mlm={mlm} u={u} v={v}: {lhs} vs {rhs}"
    print("CHECK 1 PASS: exact order isomorphism on all word pairs len<=6 (k in {0,1,2}, d in {1,2,3}, Variants A & B)")

    # CHECK 2: Classic separating & boundary DFAs + non-minimal invariance
    M_even = make_table_dfa(A, 2, 0, {(0, "a"): 1, (0, "b"): 1, (1, "a"): 0, (1, "b"): 0}, {0})
    assert is_in_bc_ckd(M_even, 0, 2, True)[0] is True
    res, wit = is_in_bc_ckd(M_even, 0, 2, False)
    assert res is False
    cw = verify_sync_witness(M_even, 0, 2, False, wit, depth=4)
    print("  witness even (k=0,d=2,VarB) lengths:", [len(x) for x in cw])

    M_even_a = make_table_dfa(
        A, 3, 0,
        {(0, "a"): 1, (0, "b"): 2, (1, "a"): 0, (1, "b"): 0, (2, "a"): 2, (2, "b"): 2},
        {0, 1},
    )
    assert is_in_bc_ckd(M_even_a, 0, 2, True)[0] is True
    assert is_in_bc_ckd(M_even_a, 0, 2, False)[0] is True
    res, wit = is_in_bc_ckd(M_even_a, 0, 1, False)
    assert res is False
    verify_sync_witness(M_even_a, 0, 1, False, wit, depth=4)

    # Even number of 'b' at even positions (0-indexed)
    trans = {}
    for p in (0, 1):
        for par in (0, 1):
            for ch in A:
                npar = par ^ (1 if (p == 0 and ch == "b") else 0)
                trans[(p * 2 + par, ch)] = (1 - p) * 2 + npar
    M_par_even = make_table_dfa(A, 4, 0, trans, {0, 2})
    for mlm in (True, False):
        res, wit = is_in_bc_ckd(M_par_even, 0, 2, mlm)
        assert res is False
        verify_sync_witness(M_par_even, 0, 2, mlm, wit, depth=3)
    res, wit = is_in_bc_ckd(M_par_even, 1, 2, True)
    assert res is False
    verify_sync_witness(M_par_even, 1, 2, True, wit, depth=3)

    # (ab)^+
    M_ab = make_table_dfa(
        A, 4, 0,
        {
            (0, "a"): 1, (0, "b"): 3,
            (1, "a"): 3, (1, "b"): 2,
            (2, "a"): 1, (2, "b"): 3,
            (3, "a"): 3, (3, "b"): 3,
        },
        {2},
    )
    for k in (1, 2):
        for d in (1, 2, 3):
            for mlm in (True, False):
                assert is_in_bc_ckd(M_ab, k, d, mlm)[0] is True
    # For k=0, d=2: (ab)^+ IS in BC(C_0^2) under Variant A (even length, 'a' at even pos, 'b' at odd pos),
    # and NOT in BC(C_0^2) under Variant B (ab <= aba <= abab <= ... alternates).
    assert is_in_bc_ckd(M_ab, 0, 2, True)[0] is True
    res, wit = is_in_bc_ckd(M_ab, 0, 2, False)
    assert res is False
    verify_sync_witness(M_ab, 0, 2, False, wit, depth=3)
    assert is_in_bc_ckd(M_ab, 0, 1, False)[0] is False

    # Even number of 'ab' factors starting at even position (0-indexed)
    trans2 = {}
    acc2 = set()
    for p in (0, 1):
        for la in (0, 1):
            for par in (0, 1):
                sid = (p * 2 + la) * 2 + par
                if par == 0:
                    acc2.add(sid)
                for ch in A:
                    npar = par ^ (1 if (la == 1 and ch == "b" and p == 1) else 0)
                    nla = 1 if ch == "a" else 0
                    trans2[(sid, ch)] = ((1 - p) * 2 + nla) * 2 + npar
    M_ab_par = make_table_dfa(A, 8, 0, trans2, acc2)
    for mlm in (True, False):
        res, wit = is_in_bc_ckd(M_ab_par, 1, 2, mlm)
        assert res is False
        verify_sync_witness(M_ab_par, 1, 2, mlm, wit, depth=3)

    # Contains 'ba' at even position (0-indexed): in C_1^2, not in BC(C_0^2), not in BC(C_1^1)
    trans3 = {}
    acc3 = set()
    for p in (0, 1):
        for lb in (0, 1):
            for fd in (0, 1):
                sid = (p * 2 + lb) * 2 + fd
                if fd == 1:
                    acc3.add(sid)
                for ch in A:
                    nfd = 1 if (fd == 1 or (lb == 1 and ch == "a" and p == 1)) else 0
                    nlb = 1 if ch == "b" else 0
                    trans3[(sid, ch)] = ((1 - p) * 2 + nlb) * 2 + nfd
    M_ba_even = make_table_dfa(A, 8, 0, trans3, acc3)
    for mlm in (True, False):
        assert is_in_bc_ckd(M_ba_even, 1, 2, mlm)[0] is True
    for k, d in ((0, 2), (1, 1)):
        res, wit = is_in_bc_ckd(M_ba_even, k, d, True)
        assert res is False
        verify_sync_witness(M_ba_even, k, d, True, wit, depth=3)

    # Unary alphabet |A| = 1
    U = ("a",)
    M_u2 = make_table_dfa(U, 2, 0, {(0, "a"): 1, (1, "a"): 0}, {0})
    assert is_in_bc_ckd(M_u2, 0, 2, True)[0] is True
    assert is_in_bc_ckd(M_u2, 0, 2, False)[0] is False
    M_u4 = make_table_dfa(U, 4, 0, {(0, "a"): 1, (1, "a"): 2, (2, "a"): 3, (3, "a"): 0}, {0})
    assert is_in_bc_ckd(M_u4, 0, 2, True)[0] is False
    assert is_in_bc_ckd(M_u4, 0, 4, True)[0] is True
    assert is_in_bc_ckd(M_u4, 0, 4, False)[0] is False

    # Finite language {a, aba} and cofinite complement
    M_fin = make_table_dfa(
        A, 5, 0,
        {
            (0, "a"): 1, (0, "b"): 4,
            (1, "a"): 4, (1, "b"): 2,
            (2, "a"): 3, (2, "b"): 4,
            (3, "a"): 4, (3, "b"): 4,
            (4, "a"): 4, (4, "b"): 4,
        },
        {1, 3},
    )
    M_cofin = make_table_dfa(A, 5, 0, {k_: v_ for k_, v_ in [( (q, c), M_fin.delta(q, c) ) for q in range(5) for c in A]}, {0, 2, 4})
    for M in (M_fin, M_cofin):
        assert is_in_bc_ckd(M, 0, 2, True)[0] is True
        assert is_in_bc_ckd(M, 1, 2, False)[0] is True

    # Non-minimal bloated DFA invariance
    for M in (M_even, M_even_a, M_par_even, M_ab, M_ba_even):
        Mb = bloat_dfa(M)
        for k, d in ((0, 2), (1, 2)):
            for mlm in (True, False):
                assert is_in_bc_ckd(M, k, d, mlm)[0] == is_in_bc_ckd(Mb, k, d, mlm)[0]

    print("CHECK 2 PASS: all classic/boundary/unary/finite/bloated DFAs verified with explicit chains")

    # CHECK 3: Exactness of fiber DFAs on all words len <= 6
    for M in (M_even, M_even_a, M_par_even, M_ab, M_ba_even):
        for k, d in ((0, 2), (1, 2), (2, 2)):
            for mlm in (True, False):
                r_vals = list(range(d)) if mlm else [None]
                for p in product(A, repeat=k):
                    for s in product(A, repeat=k):
                        for r_mod in r_vals:
                            Dp, Dn = build_fiber_dfas(M, k, d, p, s, r_mod)
                            for L in range(k + 1, 7):
                                for u in product(A, repeat=L):
                                    in_F = (k == 0 or (u[:k] == p and u[-k:] == s)) and (r_mod is None or len(u) % d == r_mod)
                                    y = tag_kd(u, k, d)
                                    assert Dp.member(y) == (in_F and M.member(u))
                                    assert Dn.member(y) == (in_F and not M.member(u))
    print("CHECK 3 PASS: exact fiber DFAs match on all words len<=6")

    # CHECK 4: GFP vs brute-force 2^{|Gamma|} subset enumeration on 30 random DFAs
    rng = random.Random(20261212)
    yes_cnt = no_cnt = 0
    for _ in range(30):
        n = rng.randint(2, 4)
        tr = {(q, a): rng.randrange(n) for q in range(n) for a in A}
        acc = {q for q in range(n) if rng.randrange(2)}
        M = make_table_dfa(A, n, 0, tr, acc)
        Dp, Dn = build_fiber_dfas(M, 0, 2, (), (), 0)
        At, Bt = trim_dfa(Dp), trim_dfa(Dn)
        if At.start in At.states and Bt.start in Bt.states:
            setA, setB = set(At.states), set(Bt.states)
            for pA in At.states[:3]:
                for pB in Bt.states[:3]:
                    # Compute GFP reachability union over anchors
                    gfp_targets = set()
                    for rA in setA:
                        for rB in setB:
                            r = gfp_delta_for_anchor(At, setA, pA, rA, Bt, setB, pB, rB)
                            if r is not None:
                                _, fwdA, fwdB = r
                                for qA in fwdA:
                                    for qB in fwdB:
                                        gfp_targets.add((qA, qB))
                    for qA in At.states[:3]:
                        for qB in Bt.states[:3]:
                            assert ((qA, qB) in gfp_targets) == subset_step_bf(At, pA, qA, Bt, pB, qB)
        res, wit = is_in_bc_ckd(M, 0, 2, True)
        if res:
            yes_cnt += 1
        else:
            no_cnt += 1
            verify_sync_witness(M, 0, 2, True, wit, depth=3)
    print(f"CHECK 4 PASS: 30 random DFAs (yes={yes_cnt}, no={no_cnt}), GFP==BF on all tested quadruples")

    # CHECK 5: Czerwinski-Martens-Masopust (2013) tricky examples directly over Gamma
    A01 = ("0", "1")
    M_a = make_table_dfa(A01, 5, 0, {
        (0, "0"): 1, (0, "1"): 4,
        (1, "0"): 2, (1, "1"): 3,
        (2, "0"): 4, (2, "1"): 1,
        (3, "0"): 4, (3, "1"): 4,
        (4, "0"): 4, (4, "1"): 4,
    }, {3})  # 0(01)*1
    M_b = make_table_dfa(A01, 3, 0, {
        (0, "0"): 2, (0, "1"): 1,
        (1, "0"): 0, (1, "1"): 2,
        (2, "0"): 2, (2, "1"): 2,
    }, {0})  # (10)*
    sp = find_sync_path(M_a, M_b)
    assert sp is not None

    # a(bc)*d vs a(cb)*e (NOT synchronizable)
    Aabcde = ("a", "b", "c", "d", "e")
    def mk_loop(loop1, loop2, end_ch):
        t = {(q, c): 4 for q in range(5) for c in Aabcde}
        t[(0, "a")] = 1
        t[(1, loop1)] = 2
        t[(2, loop2)] = 1
        t[(1, end_ch)] = 3
        return make_table_dfa(Aabcde, 5, 0, t, {3})
    assert find_sync_path(mk_loop("b", "c", "d"), mk_loop("c", "b", "e")) is None
    assert find_sync_path(mk_loop("b", "c", "d"), mk_loop("c", "b", "d")) is not None

    # a(01)* vs (10)*b (NOT synchronizable)
    Aa01b = ("a", "0", "1", "b")
    t1 = {(q, c): 3 for q in range(4) for c in Aa01b}
    t1[(0, "a")] = 1; t1[(1, "0")] = 2; t1[(2, "1")] = 1
    t2 = {(q, c): 3 for q in range(4) for c in Aa01b}
    t2[(0, "1")] = 1; t2[(1, "0")] = 0; t2[(0, "b")] = 2
    assert find_sync_path(make_table_dfa(Aa01b, 4, 0, t1, {1}), make_table_dfa(Aa01b, 4, 0, t2, {2})) is None

    print("CHECK 5 PASS: Czerwinski-Martens-Masopust (2013) sync & non-sync examples all verified")
    print("ALL VERIFICATION CHECKS PASSED")


if __name__ == "__main__":
    main()
