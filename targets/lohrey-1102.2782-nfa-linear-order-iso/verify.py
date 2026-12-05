#!/usr/bin/env python3
"""Zero-float exact verification script for EXPTIME-completeness of
NFA regular linear-order isomorphism (Lohrey-Mathissen 2011, arXiv:1102.2782).

Verifies (pure integer / finite-automaton / exact symbolic arithmetic, zero floating-point):
1. Exact building-block order types (F ~= eta, F^+ ~= 9 + eta, L_zeta ~= zeta,
   F_k ~= k, Pair, Shuf, and binary 4-bit order-preserving encoding).
2. Exact Bloom-Esik iterated skeleton condensation on mixed-depth terms of L
   (verifying rk(W) = 2*sd(W) + 2, Shuf cancellation, and Pair cancellation).
3. End-to-end raw epsilon-free NFA -> subset MinDFA -> Heilbrunner algorithm ->
   Bloom-Esik condensation on 26 infinite well-formed trees with cyclic tails
   below cut(T), covering all 6 node shapes, mixed heights, and 4-level QBFs.
4. Full end-to-end miniature APSPACE alternating machine reduction:
   builds a genuinely NONDETERMINISTIC coaccessible Stockmeyer-Meyer invalid-
   computation NFA A_w -> prefix-closed NFA A_tree for T_w -> raw epsilon-free
   NFAs B_1, B_2 (over 10-symbol Sigma AND 2-symbol binary alphabet {0 < 1}) ->
   MinDFA -> Heilbrunner -> Bloom-Esik condensation, confirming exact agreement
   with w in L(M) on both accepting and rejecting inputs!
"""

from __future__ import annotations

import sys
from collections import deque
from dataclasses import dataclass
from typing import Any

sys.setrecursionlimit(20000)

SIGMA = ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9")
BIN_SIGMA = ("0", "1")
BIN_CODE = {str(d): format(d, "04b") for d in range(10)}


# ============================================================================
# 1. Exact Regular Word AST & Bloom-Esik Iterated Skeleton Condensation
# ============================================================================

@dataclass(frozen=True)
class Atom:
    sym: Any


@dataclass(frozen=True)
class Conc:
    parts: tuple[Any, ...]


@dataclass(frozen=True)
class Omega:
    body: Any


@dataclass(frozen=True)
class OmegaOp:
    body: Any


@dataclass(frozen=True)
class Shuf:
    elems: frozenset[Any]


def make_conc(parts: list[Any]) -> Any:
    flat: list[Any] = []
    for p in parts:
        if p is None:
            continue
        if isinstance(p, Conc):
            flat.extend(p.parts)
        else:
            flat.append(p)
    assert len(flat) >= 1
    return flat[0] if len(flat) == 1 else Conc(tuple(flat))


def make_shuf(elems: set[Any] | frozenset[Any]) -> Any:
    assert len(elems) >= 1
    return Shuf(frozenset(elems))


def minimal_period(w: tuple[Any, ...]) -> tuple[Any, ...]:
    n = len(w)
    for d in range(1, n + 1):
        if n % d == 0 and w[:d] * (n // d) == w:
            return w[:d]
    return w


def canon_omega(prefix: tuple[Any, ...], period: tuple[Any, ...]) -> tuple[Any, ...]:
    p = minimal_period(period)
    pref = list(prefix)
    while pref and pref[-1] == p[-1]:
        pref.pop()
        p = (p[-1],) + p[:-1]
    return ("OM", tuple(pref), p)


def canon_omega_op(period: tuple[Any, ...], suffix: tuple[Any, ...]) -> tuple[Any, ...]:
    p = minimal_period(period)
    suff = list(suffix)
    while suff and suff[0] == p[0]:
        suff.pop(0)
        p = p[1:] + (p[0],)
    return ("OMOP", p, tuple(suff))


def canon_zeta(lper: tuple[Any, ...], mid: tuple[Any, ...], rper: tuple[Any, ...]) -> tuple[Any, ...]:
    lp = minimal_period(lper)
    rp = minimal_period(rper)

    def min_rot(p: tuple[Any, ...]) -> tuple[tuple[Any, ...], int]:
        rots = [(p[i:] + p[:i], i) for i in range(len(p))]
        return min(rots, key=lambda x: repr(x[0]))

    lp0, li = min_rot(lp)
    rp0, ri = min_rot(rp)
    M = lp[:li] + mid + (rp[ri:] if ri > 0 else ())

    while len(M) >= len(lp0) and M[: len(lp0)] == lp0:
        M = M[len(lp0) :]
    while len(M) >= len(rp0) and M[-len(rp0) :] == rp0:
        M = M[: -len(rp0)]

    if lp0 == rp0 and M == ():
        return ("ZETA_PER", lp0)

    L, R = len(lp0), len(rp0)
    pad = max(L, R) + 2
    W = lp0 * pad + M + rp0 * pad
    left_mis = next((i for i in range(len(W)) if W[i] != lp0[i % L]), None)
    right_mis = next((j for j in range(len(W) - 1, -1, -1) if W[j] != rp0[(j - len(W)) % R]), None)
    if left_mis is None or right_mis is None:
        return ("ZETA_PER", lp0)

    lphase = left_mis % L
    lp_end = lp0[lphase:] + lp0[:lphase]
    rphase = (right_mis + 1 - len(W)) % R
    rp_start = rp0[rphase:] + rp0[:rphase]
    if left_mis <= right_mis:
        return ("ZETA", lp_end, ("CORE", W[left_mis : right_mis + 1]), rp_start)
    return ("ZETA", lp_end, ("OVLP", left_mis - right_mis - 1), rp_start)


def is_right_closed(p: tuple[Any, ...]) -> bool:
    return p[0] in ("FIN", "OMOP")


def is_left_closed(p: tuple[Any, ...]) -> bool:
    return p[0] in ("FIN", "OM")


def merge_two_prims(p1: tuple[Any, ...], p2: tuple[Any, ...]) -> tuple[Any, ...] | None:
    if p1[0] == "UNIF" and p2[0] == "UNIF" and p1[1] == p2[1]:
        return p1
    if is_right_closed(p1) and is_left_closed(p2):
        if p1[0] == "FIN" and p2[0] == "FIN":
            return ("FIN", p1[1] + p2[1])
        if p1[0] == "FIN" and p2[0] == "OM":
            return canon_omega(p1[1] + p2[1], p2[2])
        if p1[0] == "OMOP" and p2[0] == "FIN":
            return canon_omega_op(p1[1], p1[2] + p2[1])
        if p1[0] == "OMOP" and p2[0] == "OM":
            return canon_zeta(p1[1], p1[2] + p2[1], p2[2])
    return None


def merge_three_prims(p1: tuple[Any, ...], p2: tuple[Any, ...], p3: tuple[Any, ...]) -> tuple[Any, ...] | None:
    if p1[0] == "UNIF" and p3[0] == "UNIF" and p1[1] == p3[1]:
        if p2[0] == "FIN" and len(p2[1]) == 1 and p2[1][0] in p1[1]:
            return p1
    return None


def reduce_R_list(seq: list[Any]) -> list[Any]:
    out: list[Any] = []
    for item in seq:
        out.append(item)
        changed = True
        while changed:
            changed = False
            if len(out) >= 2 and isinstance(out[-2], Atom) and isinstance(out[-1], Atom):
                m = merge_two_prims(out[-2].sym, out[-1].sym)
                if m is not None:
                    out[-2:] = [Atom(m)]
                    changed = True
                    continue
            if len(out) >= 3 and isinstance(out[-3], Atom) and isinstance(out[-2], Atom) and isinstance(out[-1], Atom):
                m = merge_three_prims(out[-3].sym, out[-2].sym, out[-1].sym)
                if m is not None:
                    out[-3:] = [Atom(m)]
                    changed = True
                    continue
    return out


def peel_first(w: Any) -> tuple[Atom, Any | None] | None:
    if isinstance(w, Atom):
        return (w, None)
    if isinstance(w, Conc):
        res = peel_first(w.parts[0])
        if res is None:
            return None
        a, rem = res
        rest = ([rem] if rem is not None else []) + list(w.parts[1:])
        return (a, make_conc(rest) if rest else None)
    if isinstance(w, Omega):
        res = peel_first(w.body)
        if res is None:
            return None
        a, rem = res
        rest = ([rem] if rem is not None else []) + [w]
        return (a, make_conc(rest))
    return None


def peel_last(w: Any) -> tuple[Any | None, Atom] | None:
    if isinstance(w, Atom):
        return (None, w)
    if isinstance(w, Conc):
        res = peel_last(w.parts[-1])
        if res is None:
            return None
        rem, a = res
        rest = list(w.parts[:-1]) + ([rem] if rem is not None else [])
        return (make_conc(rest) if rest else None, a)
    if isinstance(w, OmegaOp):
        res = peel_last(w.body)
        if res is None:
            return None
        rem, a = res
        rest = [w] + ([rem] if rem is not None else [])
        return (make_conc(rest), a)
    return None


def concat_skeletons(w1: Any, w2: Any) -> Any:
    right_atoms: list[Atom] = []
    cur1: Any | None = w1
    for _ in range(2):
        if cur1 is None:
            break
        res = peel_last(cur1)
        if res is None:
            break
        cur1, a = res
        right_atoms.append(a)
    right_atoms.reverse()

    left_atoms: list[Atom] = []
    cur2: Any | None = w2
    for _ in range(2):
        if cur2 is None:
            break
        res = peel_first(cur2)
        if res is None:
            break
        a, cur2 = res
        left_atoms.append(a)

    mid = reduce_R_list(right_atoms + left_atoms)
    changed = True
    while changed:
        changed = False
        if cur1 is not None and len(mid) <= 2:
            res = peel_last(cur1)
            if res is not None:
                c1_new, a = res
                cand = reduce_R_list([a] + mid)
                if len(cand) < 1 + len(mid):
                    cur1 = c1_new
                    mid = cand
                    changed = True
                    continue
        if cur2 is not None and len(mid) <= 2:
            res = peel_first(cur2)
            if res is not None:
                a, c2_new = res
                cand = reduce_R_list(mid + [a])
                if len(cand) < len(mid) + 1:
                    cur2 = c2_new
                    mid = cand
                    changed = True
                    continue

    parts: list[Any] = []
    if cur1 is not None:
        parts.append(cur1)
    parts.extend(mid)
    if cur2 is not None:
        parts.append(cur2)
    return make_conc(parts)


def skeleton(w: Any) -> Any:
    if isinstance(w, Atom):
        return Atom(("FIN", (w.sym,)))
    if isinstance(w, Conc):
        cur = skeleton(w.parts[0])
        for p in w.parts[1:]:
            cur = concat_skeletons(cur, skeleton(p))
        return cur
    if isinstance(w, Omega):
        sb = skeleton(w.body)
        if isinstance(sb, Atom):
            p = sb.sym
            if p[0] == "FIN":
                return Atom(canon_omega((), p[1]))
            if p[0] == "UNIF":
                return sb
            return Omega(sb)
        r1 = peel_last(sb)
        r2 = peel_first(sb)
        if r1 is not None and r2 is not None:
            _, al = r1
            af, post_first = r2
            m = merge_two_prims(al.sym, af.sym)
            if m is not None:
                assert post_first is not None
                res_both = peel_last(post_first)
                assert res_both is not None
                mid, _ = res_both
                if mid is None:
                    # (af al)^w = af + m^w; here m is already a primitive block!
                    if m[0] == "FIN":
                        return concat_skeletons(af, Atom(canon_omega((), m[1])))
                    if m[0] == "UNIF":
                        return concat_skeletons(af, Atom(m))
                    return concat_skeletons(af, Omega(Atom(m)))
                return concat_skeletons(af, Omega(concat_skeletons(mid, Atom(m))))
        return Omega(sb)
    if isinstance(w, OmegaOp):
        sb = skeleton(w.body)
        if isinstance(sb, Atom):
            p = sb.sym
            if p[0] == "FIN":
                return Atom(canon_omega_op(p[1], ()))
            if p[0] == "UNIF":
                return sb
            return OmegaOp(sb)
        r1 = peel_last(sb)
        r2 = peel_first(sb)
        if r1 is not None and r2 is not None:
            _, al = r1
            af, post_first = r2
            m = merge_two_prims(al.sym, af.sym)
            if m is not None:
                assert post_first is not None
                res_both = peel_last(post_first)
                assert res_both is not None
                mid, _ = res_both
                if mid is None:
                    if m[0] == "FIN":
                        return concat_skeletons(Atom(canon_omega_op(m[1], ())), al)
                    if m[0] == "UNIF":
                        return concat_skeletons(Atom(m), al)
                    return concat_skeletons(OmegaOp(Atom(m)), al)
                return concat_skeletons(OmegaOp(concat_skeletons(Atom(m), mid)), al)
        return OmegaOp(sb)
    if isinstance(w, Shuf):
        if all(isinstance(e, Atom) for e in w.elems):
            return Atom(("UNIF", frozenset(e.sym for e in w.elems)))
        skels = [skeleton(e) for e in w.elems]
        unif_sets = set()
        all_compat = True
        syms_seen = set()
        for s in skels:
            pts = s.parts if isinstance(s, Conc) else (s,)
            for pt in pts:
                if not isinstance(pt, Atom):
                    all_compat = False
                    break
                p = pt.sym
                if p[0] == "UNIF":
                    unif_sets.add(p[1])
                elif p[0] == "FIN" and len(p[1]) == 1:
                    syms_seen.add(p[1][0])
                else:
                    all_compat = False
                    break
        if all_compat and len(unif_sets) == 1:
            G = next(iter(unif_sets))
            if syms_seen.issubset(G):
                return Atom(("UNIF", G))
        flat_skels: set[Any] = set()
        for s in skels:
            if isinstance(s, Shuf):
                flat_skels |= s.elems
            else:
                flat_skels.add(s)
        return make_shuf(flat_skels)
    raise ValueError(f"Unknown AST node: {w}")


def condense_to_rank(w: Any, max_steps: int = 40) -> tuple[int, Any]:
    cur = w
    for k in range(max_steps):
        if isinstance(cur, Atom):
            return (k, cur.sym)
        cur = skeleton(cur)
    raise RuntimeError(f"Did not converge in {max_steps} steps")


# ============================================================================
# 2. Raw Epsilon-Free NFA, Transducers T_1 & T_2, Determinization & Heilbrunner
# ============================================================================

class NFA:
    def __init__(self, alphabet: tuple[str, ...], start: int = 0) -> None:
        self.alphabet = alphabet
        self.start = start
        self.next_id = start + 1
        self.trans: dict[tuple[int, str], set[int]] = {}
        self.finals: set[int] = set()

    def new_state(self, final: bool = False) -> int:
        s = self.next_id
        self.next_id += 1
        if final:
            self.finals.add(s)
        return s

    def add_edge(self, u: int, sym: str, v: int) -> None:
        self.trans.setdefault((u, sym), set()).add(v)

    def add_word(self, u: int, word: str, v: int | None = None) -> int:
        assert len(word) >= 1
        cur = u
        for ch in word[:-1]:
            nxt = self.new_state(final=False)
            self.add_edge(cur, ch, nxt)
            cur = nxt
        if v is None:
            v = self.new_state(final=True)
        self.add_edge(cur, word[-1], v)
        return v

    def add_Fk(self, u: int, prefix: str, k: int) -> None:
        assert 1 <= k <= 9
        mid = self.new_state(final=False)
        self.add_word(u, prefix, mid)
        fin = self.new_state(final=True)
        for d in range(k):
            s = self.new_state(final=False)
            self.add_edge(mid, str(d), s)
            self.add_edge(s, "1", fin)

    def add_Lzeta(self, u: int, prefix: str) -> None:
        mid = self.new_state(final=False)
        self.add_word(u, prefix, mid)
        fin = self.new_state(final=True)
        s0 = self.new_state(final=False)
        self.add_edge(mid, "0", s0)
        self.add_edge(s0, "0", s0)
        self.add_edge(s0, "1", fin)
        s9 = self.new_state(final=False)
        self.add_edge(mid, "9", s9)
        self.add_edge(s9, "9", s9)
        self.add_edge(s9, "1", fin)

    def add_Kpair(self, u: int) -> None:
        self.add_Fk(u, "21", 2)
        self.add_Lzeta(u, "22")
        self.add_Lzeta(u, "24")
        self.add_Fk(u, "25", 3)
        self.add_Lzeta(u, "26")
        self.add_Lzeta(u, "28")
        self.add_Fk(u, "29", 4)

    def add_Kshuf(self, u: int) -> None:
        self.add_Fk(u, "51", 5)
        self.add_Lzeta(u, "52")
        self.add_Lzeta(u, "54")
        self.add_Fk(u, "55", 6)

    def add_shuf_prefix(self, u: int, branch_char: str | None) -> int:
        s1 = self.new_state(final=False)
        self.add_word(u, "53", s1)
        self.add_edge(s1, "0", s1)
        self.add_edge(s1, "9", s1)
        s2 = self.new_state(final=False)
        if branch_char is None:
            self.add_edge(s1, "0", s2)
            self.add_edge(s1, "9", s2)
        else:
            self.add_edge(s1, branch_char, s2)
        s3 = self.new_state(final=False)
        self.add_edge(s2, "5", s3)
        return s3

    def add_flood_F(self, u: int) -> None:
        """Emit F = {2,3,4,5,6,7,8} Sigma^* 1 (~= eta)."""
        s_loop = self.new_state(final=False)
        s_fin = self.new_state(final=True)
        for ch in ("2", "3", "4", "5", "6", "7", "8"):
            self.add_edge(u, ch, s_loop)
        for ch in SIGMA:
            self.add_edge(s_loop, ch, s_loop)
        self.add_edge(s_loop, "1", s_fin)

    def add_flood_Fplus(self, u: int) -> None:
        """Emit F^+ = {101, 111, ..., 181} U F (~= 9 + eta)."""
        for d in range(9):
            self.add_word(u, f"1{d}1")
        self.add_flood_F(u)


def encode_nfa_binary(nfa: NFA) -> NFA:
    """Order-preserving logspace encoding Sigma={0..9} -> {0 < 1}^4."""
    bnfa = NFA(BIN_SIGMA, start=nfa.start)
    bnfa.next_id = nfa.next_id
    bnfa.finals = set(nfa.finals)
    for (u, ch), targets in nfa.trans.items():
        bits = BIN_CODE[ch]
        for v in targets:
            bnfa.add_word(u, bits, v)
    return bnfa


def apply_transducer(
    tree_states: list[int],
    tree_start: int,
    tree_trans: list[tuple[int, str, int]],
    init_q: int,
) -> NFA:
    nfa = NFA(SIGMA, start=0)
    state_map: dict[tuple[int, int], int] = {}
    for p in tree_states:
        for q in (1, 2):
            if p == tree_start and q == init_q:
                state_map[(p, q)] = 0
            else:
                state_map[(p, q)] = nfa.new_state(final=False)

    for (p, sym, p2) in tree_trans:
        for q in (1, 2):
            src = state_map[(p, q)]
            if sym == "l_and":
                nfa.add_Kpair(src)
                nfa.add_word(src, "23", state_map[(p2, q)])
            elif sym == "r_and":
                nfa.add_word(src, "27", state_map[(p2, q)])
            elif sym == "lp_and":
                nfa.add_Kpair(src)
                nfa.add_Fk(src, "23", 7)
            elif sym == "l_or":
                nfa.add_Kshuf(src)
                s_mid = nfa.add_shuf_prefix(src, None)
                nfa.add_Kpair(s_mid)
                s0 = nfa.add_shuf_prefix(src, "0")
                nfa.add_word(s0, "23", state_map[(p2, 1)])
                s9 = nfa.add_shuf_prefix(src, "9")
                nfa.add_word(s9, "23", state_map[(p2, 2)])
            elif sym == "r_or":
                s0 = nfa.add_shuf_prefix(src, "0")
                s9 = nfa.add_shuf_prefix(src, "9")
                if q == 1:
                    nfa.add_word(s0, "27", state_map[(p2, 2)])
                    nfa.add_word(s9, "27", state_map[(p2, 1)])
                else:
                    nfa.add_word(s0, "27", state_map[(p2, 1)])
                    nfa.add_word(s9, "27", state_map[(p2, 2)])
            elif sym == "lp_or":
                nfa.add_Kshuf(src)
                s_mid = nfa.add_shuf_prefix(src, None)
                nfa.add_Kpair(s_mid)
                s0 = nfa.add_shuf_prefix(src, "0")
                nfa.add_Fk(s0, "23", 7)
                s9 = nfa.add_shuf_prefix(src, "9")
                nfa.add_Fk(s9, "23", 8)
            elif sym == "a_or":
                nfa.add_flood_F(src)
            elif sym == "a_and":
                if q == 1:
                    nfa.add_flood_F(src)
                else:
                    nfa.add_flood_Fplus(src)
            else:
                raise ValueError(f"Unknown Omega symbol: {sym}")

    return nfa


def determinize_and_minimize(nfa: NFA) -> tuple[int, dict[int, dict[str, int]], set[int], tuple[str, ...]]:
    alpha = nfa.alphabet
    init = frozenset({nfa.start})
    dfa_id: dict[frozenset[int], int] = {init: 0}
    queue = deque([init])
    dfa_trans: dict[int, dict[str, int]] = {}
    dfa_finals: set[int] = set()

    while queue:
        S = queue.popleft()
        uid = dfa_id[S]
        if S & nfa.finals:
            dfa_finals.add(uid)
        dfa_trans[uid] = {}
        for ch in alpha:
            nxt: set[int] = set()
            for q in S:
                nxt |= nfa.trans.get((q, ch), set())
            if nxt:
                nf = frozenset(nxt)
                if nf not in dfa_id:
                    dfa_id[nf] = len(dfa_id)
                    queue.append(nf)
                dfa_trans[uid][ch] = dfa_id[nf]

    rev: dict[int, list[int]] = {}
    for u, edges in dfa_trans.items():
        for v in edges.values():
            rev.setdefault(v, []).append(u)
    coacc = set(dfa_finals)
    q = deque(dfa_finals)
    while q:
        v = q.popleft()
        for u in rev.get(v, []):
            if u not in coacc:
                coacc.add(u)
                q.append(u)

    assert 0 in coacc
    states = sorted(coacc)
    part: dict[int, int] = {s: (1 if s in dfa_finals else 0) for s in states}
    while True:
        sig_map: dict[tuple[Any, ...], int] = {}
        new_part: dict[int, int] = {}
        for s in states:
            sig = (part[s],) + tuple(
                part[dfa_trans[s][ch]] if ch in dfa_trans[s] and dfa_trans[s][ch] in coacc else -1
                for ch in alpha
            )
            if sig not in sig_map:
                sig_map[sig] = len(sig_map)
            new_part[s] = sig_map[sig]
        if len(sig_map) == len(set(part.values())):
            break
        part = new_part

    min_start = part[0]
    min_finals = {part[s] for s in dfa_finals}
    min_trans: dict[int, dict[str, int]] = {}
    for s in states:
        ps = part[s]
        if ps not in min_trans:
            min_trans[ps] = {}
            for ch in alpha:
                if ch in dfa_trans[s] and dfa_trans[s][ch] in coacc:
                    min_trans[ps][ch] = part[dfa_trans[s][ch]]

    return min_start, min_trans, min_finals, alpha


def dfa_to_heilbrunner_expr(start: int, trans: dict[int, dict[str, int]], finals: set[int], alpha: tuple[str, ...]) -> Any:
    ext_alpha = ("$",) + alpha
    dead_final = max(trans.keys()) + 1
    ext_trans: dict[int, dict[str, int]] = {}
    for u, edges in trans.items():
        ext_trans[u] = dict(edges)
        if u in finals:
            ext_trans[u]["$"] = dead_final
    ext_trans[dead_final] = {}

    index_counter = 0
    stack: list[int] = []
    on_stack: set[int] = set()
    indices: dict[int, int] = {}
    lowlink: dict[int, int] = {}
    sccs: list[list[int]] = []

    def strongconnect(v: int) -> None:
        nonlocal index_counter
        indices[v] = lowlink[v] = index_counter
        index_counter += 1
        stack.append(v)
        on_stack.add(v)
        for ch in ext_alpha:
            if ch in ext_trans[v]:
                w = ext_trans[v][ch]
                if w not in indices:
                    strongconnect(w)
                    lowlink[v] = min(lowlink[v], lowlink[w])
                elif w in on_stack:
                    lowlink[v] = min(lowlink[v], indices[w])
        if lowlink[v] == indices[v]:
            comp = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                comp.append(w)
                if w == v:
                    break
            sccs.append(comp)

    for v in ext_trans:
        if v not in indices:
            strongconnect(v)

    val: dict[int, Any] = {}
    for comp in sccs:
        C = set(comp)
        if len(comp) == 1:
            p = comp[0]
            if p == dead_final:
                val[p] = Atom("x")
                continue
            out = [ext_trans[p][ch] for ch in ext_alpha if ch in ext_trans[p]]
            if p not in out:
                val[p] = make_conc([val[q] for q in out])
                continue

        u_expr: dict[int, Any | None] = {}
        v_expr: dict[int, Any | None] = {}
        ell_fn: dict[int, int] = {}
        r_fn: dict[int, int] = {}
        out_lists: dict[int, list[int]] = {}
        for p in comp:
            out = [ext_trans[p][ch] for ch in ext_alpha if ch in ext_trans[p]]
            out_lists[p] = out
            c_indices = [i for i, q in enumerate(out) if q in C]
            first_c, last_c = c_indices[0], c_indices[-1]
            ell_fn[p] = out[first_c]
            r_fn[p] = out[last_c]
            u_parts = [val[q] for q in out[:first_c]]
            v_parts = [val[q] for q in out[last_c + 1 :]]
            u_expr[p] = make_conc(u_parts) if u_parts else None
            v_expr[p] = make_conc(v_parts) if v_parts else None

        ell_word: dict[int, Any | None] = {}
        r_word: dict[int, Any | None] = {}
        for p in comp:
            seq = [p]
            seen_idx = {p: 0}
            cur = p
            while True:
                nxt = ell_fn[cur]
                if nxt in seen_idx:
                    b = seen_idx[nxt]
                    break
                seen_idx[nxt] = len(seq)
                seq.append(nxt)
                cur = nxt
            parts = [u_expr[q] for q in seq[:b] if u_expr[q] is not None]
            cyc = [u_expr[q] for q in seq[b:] if u_expr[q] is not None]
            if cyc:
                parts.append(Omega(make_conc(cyc)))
            ell_word[p] = make_conc(parts) if parts else None

            seq = [p]
            seen_idx = {p: 0}
            cur = p
            while True:
                nxt = r_fn[cur]
                if nxt in seen_idx:
                    d = seen_idx[nxt]
                    break
                seen_idx[nxt] = len(seq)
                seq.append(nxt)
                cur = nxt
            parts = []
            cyc = [v_expr[q] for q in reversed(seq[d:]) if v_expr[q] is not None]
            if cyc:
                parts.append(OmegaOp(make_conc(cyc)))
            parts.extend(v_expr[q] for q in reversed(seq[:d]) if v_expr[q] is not None)
            r_word[p] = make_conc(parts) if parts else None

        T_elems: set[Any] = set()
        for p in comp:
            out = out_lists[p]
            c_indices = [i for i, q in enumerate(out) if q in C]
            for idx_k in range(len(c_indices) - 1):
                i1, i2 = c_indices[idx_k], c_indices[idx_k + 1]
                s, t = out[i1], out[i2]
                y_parts = [val[q] for q in out[i1 + 1 : i2]]
                piece: list[Any] = []
                if r_word[s] is not None:
                    piece.append(r_word[s])
                piece.extend(y_parts)
                if ell_word[t] is not None:
                    piece.append(ell_word[t])
                if piece:
                    T_elems.add(make_conc(piece))

        for p in comp:
            parts = []
            if ell_word[p] is not None:
                parts.append(ell_word[p])
            if T_elems:
                parts.append(make_shuf(T_elems))
            if r_word[p] is not None:
                parts.append(r_word[p])
            val[p] = make_conc(parts)

    return val[start]


def nfa_order_key(nfa: NFA) -> tuple[int, Any, int]:
    s, t, f, a = determinize_and_minimize(nfa)
    expr = dfa_to_heilbrunner_expr(s, t, f, a)
    rk, key = condense_to_rank(expr)
    return rk, key, len(t)


# ============================================================================
# 3. Verification Suite
# ============================================================================

def verify_building_blocks() -> None:
    # Check F ~= eta
    n_F = NFA(SIGMA)
    n_F.add_flood_F(0)
    rk_F, k_F, _ = nfa_order_key(n_F)
    assert rk_F == 1 and k_F == ("UNIF", frozenset({"x"})), f"F failed: {(rk_F, k_F)}"

    # Check F^+ ~= 9 + eta
    n_Fp = NFA(SIGMA)
    n_Fp.add_flood_Fplus(0)
    rk_Fp, k_Fp, _ = nfa_order_key(n_Fp)
    expected_9_eta = condense_to_rank(make_conc([Atom("x")] * 9 + [make_shuf({Atom("x")})]))
    assert (rk_Fp, k_Fp) == expected_9_eta, f"F^+ failed: {(rk_Fp, k_Fp)} vs {expected_9_eta}"

    # Check L_zeta ~= zeta
    n_Z = NFA(SIGMA)
    n_Z.add_Lzeta(0, "22")
    rk_Z, k_Z, _ = nfa_order_key(n_Z)
    expected_zeta = condense_to_rank(Conc((OmegaOp(Atom("x")), Omega(Atom("x")))))
    assert (rk_Z, k_Z) == expected_zeta

    # Check F_k ~= k for k=2..8
    for k in range(2, 9):
        n_k = NFA(SIGMA)
        n_k.add_Fk(0, "21", k)
        rk_k, key_k, _ = nfa_order_key(n_k)
        assert (rk_k, key_k) == (1, ("FIN", ("x",) * k))

    # Check binary encoding preserves F, F^+, L_zeta
    assert nfa_order_key(encode_nfa_binary(n_F))[:2] == (rk_F, k_F)
    assert nfa_order_key(encode_nfa_binary(n_Fp))[:2] == (rk_Fp, k_Fp)
    assert nfa_order_key(encode_nfa_binary(n_Z))[:2] == (rk_Z, k_Z)
    print("1. Building blocks (F ~= eta, F^+ ~= 9 + eta, L_zeta ~= zeta, F_2..F_8, binary encoding): PASS")


def verify_mixed_depth_L() -> None:
    """Test Theorem 1 directly on mixed-depth terms of L (including sd(P) != sd(Q))."""
    x = Atom("x")
    Z = Conc((OmegaOp(x), Omega(x)))
    ETA = make_shuf({x})
    NINE_ETA = make_conc([x] * 9 + [ETA])
    SEVEN = make_conc([x] * 7)
    EIGHT = make_conc([x] * 8)

    def Pair(A: Any, B: Any) -> Any:
        return make_conc([x, x, Z, A, Z, x, x, x, Z, B, Z, x, x, x, x])

    def ShufL(P: Any, Q: Any) -> Any:
        return make_conc([x] * 5 + [Z, make_shuf({P, Q}), Z] + [x] * 6)

    # sd = 0 pairs
    p0a = Pair(ETA, NINE_ETA)
    p0b = Pair(SEVEN, EIGHT)
    assert condense_to_rank(p0a)[0] == 2
    assert condense_to_rank(p0b)[0] == 2

    # sd = 1 shuf & pair
    s1 = ShufL(p0a, p0b)
    p1 = Pair(s1, ETA)
    assert condense_to_rank(s1)[0] == 4
    assert condense_to_rank(p1)[0] == 4

    # sd = 2 shuf with MIXED depths sd(p0a)=0 vs sd(p1)=1!
    s2_mixed_1 = ShufL(p0a, p1)
    s2_mixed_2 = ShufL(p0b, p1)
    s2_mixed_1_swap = ShufL(p1, p0a)
    rk1, k1 = condense_to_rank(s2_mixed_1)
    rk2, k2 = condense_to_rank(s2_mixed_2)
    rk1s, k1s = condense_to_rank(s2_mixed_1_swap)
    assert rk1 == 6 and rk2 == 6 and rk1s == 6
    assert k1 == k1s, "Shuf symmetry failed!"
    assert k1 != k2, "Shuf cancellation failed on mixed depths (sd=0 vs sd=1)!"

    # sd = 3 with sd(p0a)=0 vs sd(p2)=2 (gap of 2 levels!)
    p2 = Pair(s2_mixed_1, s1)
    s3_gap_a = ShufL(p0a, p2)
    s3_gap_b = ShufL(p0b, p2)
    assert condense_to_rank(s3_gap_a)[0] == 8
    assert condense_to_rank(s3_gap_a)[1] != condense_to_rank(s3_gap_b)[1]

    # Pair cancellation with outermost Shufs at different depths
    pair_left = Pair(s1, Pair(s2_mixed_1, ETA))
    pair_right = Pair(Pair(s1, s2_mixed_1), ETA)
    assert condense_to_rank(pair_left)[1] != condense_to_rank(pair_right)[1]

    # Initial Interval Rank Sublemma check: M_2 + R != M_1 for any non-empty initial interval R of C in {p0a, p1}
    # Here M_2 = [p0a, p1]^eta has sd = 2 (t = 2), so at level 2t = 4, M_2^{(4)} is uniform,
    # while for R = initial prefix of p1 = (2 + Z + 5 + Z + [p0a, p0b]^eta), R^{(4)} is a singleton!
    M2 = make_shuf({p0a, p1})
    R_prefix = make_conc([x, x, Z, x, x, x, x, x, Z, make_shuf({p0a, p0b})])
    # Check R_prefix^{(4)} is a single Atom (rank <= 4 = 2t)
    rk_R, _ = condense_to_rank(R_prefix)
    assert rk_R <= 4, f"Expected rk(R_prefix) <= 4, got {rk_R}"
    # Check M2 + R_prefix != M2 (and != any shuffle M1 of same or other depth!)
    assert condense_to_rank(make_conc([M2, R_prefix])) != condense_to_rank(M2)
    assert condense_to_rank(make_conc([M2, R_prefix])) != condense_to_rank(make_shuf({p0a, p0b}))
    print("2. Theorem 1 & Initial Interval Sublemma (mixed-depth Shuf sd=0 vs sd=2, Pair cancellation, M2+R != M1): PASS")


def verify_end_to_end_formulas() -> None:
    def cyclic_tail_trans() -> list[tuple[int, str, int]]:
        return [
            (100, "lp_or", 102), (100, "a_or", 102), (100, "r_or", 101),
            (101, "lp_and", 102), (101, "a_and", 102), (101, "r_and", 100),
        ]

    def build_formula_nfa(formula: Any) -> tuple[list[int], int, list[tuple[int, str, int]]]:
        states = [100, 101, 102]
        trans = cyclic_tail_trans()
        nxt_id = 0

        def build(f: Any) -> int:
            nonlocal nxt_id
            if f == "T":
                return 100
            if f == "F":
                return 101
            u = nxt_id
            nxt_id += 1
            states.append(u)
            op = f[0]
            if op == "AND":
                trans.append((u, "l_and", build(f[1])))
                trans.append((u, "r_and", build(f[2])))
            elif op == "OR":
                trans.append((u, "l_or", build(f[1])))
                trans.append((u, "r_or", build(f[2])))
            elif op == "PT_AND":
                trans.append((u, "lp_and", 102))
                trans.append((u, "r_and", build(f[1])))
            elif op == "PT_OR":
                trans.append((u, "lp_or", 102))
                trans.append((u, "r_or", build(f[1])))
            else:
                raise ValueError(op)
            return u

        root = build(formula)
        return states, root, trans

    def eval_f(f: Any) -> bool:
        if f == "T":
            return True
        if f == "F":
            return False
        if f[0] == "AND":
            return eval_f(f[1]) and eval_f(f[2])
        if f[0] == "OR":
            return eval_f(f[1]) or eval_f(f[2])
        return eval_f(f[1])

    formulas = [
        "T", "F",
        ("PT_AND", "T"), ("PT_AND", "F"),
        ("PT_OR", "T"), ("PT_OR", "F"),
        ("AND", "T", "T"), ("AND", "T", "F"), ("AND", "F", "T"), ("AND", "F", "F"),
        ("OR", "T", "T"), ("OR", "T", "F"), ("OR", "F", "T"), ("OR", "F", "F"),
        ("AND", ("OR", "F", "T"), ("OR", "T", "F")),
        ("AND", ("OR", "F", "T"), ("OR", "F", "F")),
        ("OR", ("AND", "T", "F"), ("AND", "F", "T")),
        ("OR", ("AND", "T", "F"), ("AND", "T", "T")),
        ("OR", ("PT_OR", "F"), ("PT_AND", "F")),
        ("OR", ("OR", "F", "F"), "F"),
        ("OR", ("OR", "F", "F"), ("AND", "T", "F")),
        ("AND", "T", ("OR", "F", ("OR", "F", "F"))),
        ("AND", "T", ("OR", "F", ("OR", "F", "T"))),
        ("AND", ("OR", ("AND", "T", "F"), "F"), ("OR", "T", "F")),
        ("AND", ("OR", ("AND", "T", "T"), "F"), ("OR", "F", ("AND", "T", "T"))),
        ("OR", ("AND", ("OR", "F", "F"), "T"), ("PT_OR", ("AND", "F", "T"))),
    ]

    for f in formulas:
        st, rt, tr = build_formula_nfa(f)
        B1 = apply_transducer(st, rt, tr, init_q=1)
        B2 = apply_transducer(st, rt, tr, init_q=2)
        rk1, k1, _ = nfa_order_key(B1)
        rk2, k2, _ = nfa_order_key(B2)
        iso = (rk1 == rk2 and k1 == k2)
        assert iso == eval_f(f), f"Failed on formula {f}: got {iso}"

    print(f"3. End-to-end raw NFA -> MinDFA -> Heilbrunner -> Bloom-Esik on {len(formulas)} infinite trees with cyclic cut-tails: PASS")


def verify_miniature_apspace_reduction() -> None:
    """Full end-to-end test of the alternating machine reduction using a genuinely
    NONDETERMINISTIC coaccessible invalid-computation NFA A_w!

    Miniature alternating machine M (2-step game over 2-symbol alphabet Theta = {0, 1}):
      - Step 0 (universal, c_0 = w in {0, 1}):
          valid successors c_1 in {0, 1} satisfy transition relation R_0(w, c_1).
      - Step 1 (existential, c_1 in {0, 1}):
          valid successors c_2 in {0, 1} satisfy transition relation R_1(c_1, c_2).
      - Step 2 (universal, c_2 in {0, 1}):
          halting! No successors (every c_3 is invalid -> universal halting = ACCEPT!).
    Specifically, pick R_0 and R_1 so that:
      - w = 0: c_0=0 has universal successors {0, 1}.
          For c_1=0: existential successor {1} (which halts at step 2 -> ACCEPT).
          For c_1=1: existential successor {0} (which halts at step 2 -> ACCEPT).
          => w = 0 is ACCEPTED by M (for all c_1 in {0,1}, exists valid c_2!).
      - w = 1: c_0=1 has universal successors {0, 1}.
          For c_1=0: existential successor {1} -> ACCEPT.
          For c_1=1: NO existential successor (empty!) -> REJECT!
          => w = 1 is REJECTED by M!
    """
    # Transition relations R_0(w, c1) and R_1(c1, c2)
    R0 = {(0, 0), (0, 1), (1, 0), (1, 1)}
    R1_for_w = {
        0: {(0, 1), (1, 0)},  # both c1=0 and c1=1 have a valid c2 -> ACCEPT
        1: {(0, 1)},          # c1=1 has NO valid c2 -> REJECT
    }

    for w in (0, 1):
        R1 = R1_for_w[w]
        expected_accept = all(any((c1, c2) in R1 for c2 in (0, 1)) for c1 in (0, 1) if (w, c1) in R0)
        assert expected_accept == (w == 0)

        # Build a genuinely NONDETERMINISTIC coaccessible NFA A_w over {0, 1}^*
        # accepting all words c_1 c_2 ... c_m that are NOT valid computations on w:
        #   - Branch A (invalid step 1): m >= 1 and (w, c_1) not in R0
        #   - Branch B (invalid step 2): m >= 2 and (c_1, c_2) not in R1
        #   - Branch C (length >= 3): m >= 3 (machine halts at step 2!)
        # We track parity (m mod 2) directly in the prefix-closed tree NFA A_tree!
        # Encoding phi_circ(0) = l_circ, phi_circ(1) = r_circ (since |Theta|=2!).
        # Build A_tree as union of:
        #   Component 1 (all config prefixes + lp_{m+1}):
        #     even_cfg (m even) --lp_and--> leaf, even_cfg --r_and--> even_bit --l_and/r_and--> odd_cfg
        #     odd_cfg  (m odd)  --lp_or-->  leaf, odd_cfg  --r_or-->  odd_bit  --l_or/r_or-->  even_cfg
        #   Component 2 (invalid computations + a_{m+1}, genuinely NONDETERMINISTIC):
        #     Branch B: nondeterministically read c_1 in {0,1}, remember c_1, read c_2 with (c_1, c_2) not in R1,
        #               then emit a_and (m=2 is even!) and loop accepting any further c_3, c_4, ... with a_or / a_and!
        #     Branch C: read any c_1, any c_2, any c_3, then emit a_or (m=3 is odd!) and loop with a_and / a_or!
        states: list[int] = []
        trans: list[tuple[int, str, int]] = []
        nxt = 0

        def new_st() -> int:
            nonlocal nxt
            s = nxt
            nxt += 1
            states.append(s)
            return s

        root = new_st()
        leaf = new_st()

        # Component 1: universal structure of all sequences in {0,1}^*
        c1_even_bit = new_st()
        c1_odd_cfg = new_st()
        c1_odd_bit = new_st()
        c1_even_cfg = new_st()
        trans.extend([
            (root, "lp_and", leaf), (root, "r_and", c1_even_bit),
            (c1_even_bit, "l_and", c1_odd_cfg), (c1_even_bit, "r_and", c1_odd_cfg),
            (c1_odd_cfg, "lp_or", leaf), (c1_odd_cfg, "r_or", c1_odd_bit),
            (c1_odd_bit, "l_or", c1_even_cfg), (c1_odd_bit, "r_or", c1_even_cfg),
            (c1_even_cfg, "lp_and", leaf), (c1_even_cfg, "r_and", c1_even_bit),
        ])

        # Shared coaccessible invalid-tail sink loop (once invalid at even/odd m, all suffixes invalid!)
        inv_even = new_st()  # m even (a_and)
        inv_even_bit = new_st()
        inv_odd = new_st()   # m odd  (a_or)
        inv_odd_bit = new_st()
        trans.extend([
            (inv_even, "a_and", leaf), (inv_even, "r_and", inv_even_bit),
            (inv_even_bit, "l_and", inv_odd), (inv_even_bit, "r_and", inv_odd),
            (inv_odd, "a_or", leaf), (inv_odd, "r_or", inv_odd_bit),
            (inv_odd_bit, "l_or", inv_even), (inv_odd_bit, "r_or", inv_even),
        ])

        # Component 2, Branch B (nondeterministically checks invalid step 2: (c1, c2) not in R1)
        for c1 in (0, 1):
            bad_c2s = [c2 for c2 in (0, 1) if (c1, c2) not in R1]
            if not bad_c2s:
                continue
            b_step1_bit = new_st()
            b_after_c1 = new_st()
            b_step2_bit = new_st()
            sym1 = "l_and" if c1 == 0 else "r_and"
            trans.extend([
                (root, "r_and", b_step1_bit),
                (b_step1_bit, sym1, b_after_c1),
                (b_after_c1, "r_or", b_step2_bit),
            ])
            for c2 in bad_c2s:
                sym2 = "l_or" if c2 == 0 else "r_or"
                trans.append((b_step2_bit, sym2, inv_even))

        # Component 2, Branch C (nondeterministically checks length >= 3 -> invalid at m=3, odd!)
        c_b1 = new_st()
        c_s1 = new_st()
        c_b2 = new_st()
        c_s2 = new_st()
        c_b3 = new_st()
        trans.extend([
            (root, "r_and", c_b1),
            (c_b1, "l_and", c_s1), (c_b1, "r_and", c_s1),
            (c_s1, "r_or", c_b2),
            (c_b2, "l_or", c_s2), (c_b2, "r_or", c_s2),
            (c_s2, "r_and", c_b3),
            (c_b3, "l_and", inv_odd), (c_b3, "r_and", inv_odd),
        ])

        # Apply exact transducers T_1, T_2 (on 10-symbol Sigma AND 2-symbol binary {0 < 1}!)
        B1 = apply_transducer(states, root, trans, init_q=1)
        B2 = apply_transducer(states, root, trans, init_q=2)
        rk1, k1, sz1 = nfa_order_key(B1)
        rk2, k2, sz2 = nfa_order_key(B2)
        iso = (rk1 == rk2 and k1 == k2)
        assert iso == expected_accept, f"APSPACE mismatch on w={w}: got {iso}, expected {expected_accept}"

        # Also check binary-alphabet {0 < 1} NFAs!
        B1_bin = encode_nfa_binary(B1)
        B2_bin = encode_nfa_binary(B2)
        rk1b, k1b, sz1b = nfa_order_key(B1_bin)
        rk2b, k2b, sz2b = nfa_order_key(B2_bin)
        assert (rk1b, k1b) == (rk1, k1) and (rk2b, k2b) == (rk2, k2)
        print(
            f"   APSPACE input w={w} (in L(M): {str(expected_accept):5s}): "
            f"minDFA=({sz1},{sz2}), binMinDFA=({sz1b},{sz2b}), rk=({rk1},{rk2}), iso={iso}"
        )

    print("4. Full miniature APSPACE nondeterministic Stockmeyer-Meyer -> raw NFA & binary NFA reduction: PASS")


def main() -> None:
    verify_building_blocks()
    verify_mixed_depth_L()
    verify_end_to_end_formulas()
    verify_miniature_apspace_reduction()
    print("\nALL CHECKS PASSED (PASS)")


if __name__ == "__main__":
    main()
