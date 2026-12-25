#!/usr/bin/env python3
"""Exact zero-float verification harness for kontinen-1009.2893 (SOM(mon-Q*_Mon) = REG).

Checks:
1. Lemma 1 (Finite-Monoid Representation): builds the transformation monoid M = Q_L^{Q_L}
   for non-commutative, non-symmetric, neutral-letter-free regular languages L_1 and L_2,
   verifies associativity/identity, and checks y in L <=> h(y) in S on all words len 0..6.
2. Lemma 2 (One-Variable Elimination) with exact Moore minimization: verifies the
   left-to-right DFA B' matches brute-force lexicographic Definition 2.4(2) products for:
   - k=1 over non-commutative M (all words len 0..5),
   - k=2 iterated twice (all words len 0..3, up to 64 assignments),
   - k=3 iterated three times (all words len 0..2, up to 64 assignments).
3. End-to-end nested SOM(mon-Q*_REG) sentence:
     psi(w) = Q*_{L_1} (X_1, X_2) [ Q*_{L_2} Y [ theta(w, X_1, X_2, Y) ] ]
   compiles to a single left-to-right DFA matching brute-force Definition 2.4(2)
   semantics on all binary words len 0..3 (and takes BOTH True and False values!).
4. Sensitivity check: verifies an explicit instance where ordering (2) (Q*_L) and
   ordering (1) (Q^1_L) yield DIFFERENT truth values.
5. Groupoid obstruction check: explicit 3-element non-associative groupoid where
   the associative block-split product fails.
6. AST purity: zero float literals, zero 'float' identifiers, zero Div (/).
"""

from __future__ import annotations

import ast
import pathlib
from itertools import product
from typing import Callable, Dict, List, Set, Tuple


class DFA:
    """Complete deterministic finite automaton on states 0..num_states-1."""

    def __init__(
        self,
        num_states: int,
        alphabet: Tuple,
        delta: Dict[Tuple[int, object], int],
        start: int,
        accept: Set[int],
    ) -> None:
        self.num_states = num_states
        self.alphabet = alphabet
        self.delta = delta
        self.start = start
        self.accept = accept

    def run(self, word: Tuple) -> int:
        q = self.start
        for ch in word:
            q = self.delta[(q, ch)]
        return q

    def accepts(self, word: Tuple) -> bool:
        return self.run(word) in self.accept


class Monoid:
    """Finite monoid on elements 0..size-1 with identity 0."""

    def __init__(self, size: int, mul: List[List[int]], identity: int = 0) -> None:
        self.size = size
        self.mul = mul
        self.identity = identity
        # Verify identity and associativity exhaustively
        for a in range(size):
            assert mul[identity][a] == a
            assert mul[a][identity] == a
            for b in range(size):
                for c in range(size):
                    assert mul[mul[a][b]][c] == mul[a][mul[b][c]]

    def prod(self, elems: List[int]) -> int:
        acc = self.identity
        for e in elems:
            acc = self.mul[acc][e]
        return acc


class MooreMachine:
    """Complete M-output DFA on states 0..num_states-1 with output in 0..M.size-1."""

    def __init__(
        self,
        num_states: int,
        alphabet: Tuple,
        delta: Dict[Tuple[int, object], int],
        start: int,
        output: List[int],
    ) -> None:
        self.num_states = num_states
        self.alphabet = alphabet
        self.delta = delta
        self.start = start
        self.output = output

    def eval(self, word: Tuple) -> int:
        q = self.start
        for ch in word:
            q = self.delta[(q, ch)]
        return self.output[q]

    def minimize(self) -> "MooreMachine":
        """Exact reachable + Moore partition refinement minimization."""
        # 1. Reachable states
        reach_order: List[int] = [self.start]
        seen = {self.start}
        idx = 0
        while idx < len(reach_order):
            q = reach_order[idx]
            idx += 1
            for a in self.alphabet:
                nxt = self.delta[(q, a)]
                if nxt not in seen:
                    seen.add(nxt)
                    reach_order.append(nxt)
        # 2. Initial partition by output value
        cls: Dict[int, int] = {}
        out_to_id: Dict[int, int] = {}
        for q in reach_order:
            o = self.output[q]
            if o not in out_to_id:
                out_to_id[o] = len(out_to_id)
            cls[q] = out_to_id[o]
        # 3. Refine until fixed point
        num_cls = len(out_to_id)
        while True:
            sig_to_id: Dict[Tuple[int, ...], int] = {}
            new_cls: Dict[int, int] = {}
            for q in reach_order:
                sig = (cls[q],) + tuple(cls[self.delta[(q, a)]] for a in self.alphabet)
                if sig not in sig_to_id:
                    sig_to_id[sig] = len(sig_to_id)
                new_cls[q] = sig_to_id[sig]
            if len(sig_to_id) == num_cls:
                break
            cls = new_cls
            num_cls = len(sig_to_id)
        # 4. Build minimized machine
        new_delta: Dict[Tuple[int, object], int] = {}
        new_output = [0] * num_cls
        for q in reach_order:
            c = cls[q]
            new_output[c] = self.output[q]
            for a in self.alphabet:
                new_delta[(c, a)] = cls[self.delta[(q, a)]]
        return MooreMachine(num_cls, self.alphabet, new_delta, cls[self.start], new_output)


def transformation_monoid(dfa: DFA) -> Tuple[Monoid, Dict[object, int], Set[int]]:
    """Build the generated transformation monoid of dfa (exact Lemma 1)."""
    n_q = dfa.num_states
    id_fn = tuple(range(n_q))
    gen_fns: Dict[object, Tuple[int, ...]] = {
        a: tuple(dfa.delta[(q, a)] for q in range(n_q)) for a in dfa.alphabet
    }

    def comp(f: Tuple[int, ...], g: Tuple[int, ...]) -> Tuple[int, ...]:
        # (f * g)(q) = g(f(q))
        return tuple(g[f[q]] for q in range(n_q))

    elems: List[Tuple[int, ...]] = [id_fn]
    idx_of: Dict[Tuple[int, ...], int] = {id_fn: 0}
    queue_i = 0
    while queue_i < len(elems):
        f = elems[queue_i]
        queue_i += 1
        for a in dfa.alphabet:
            nxt = comp(f, gen_fns[a])
            if nxt not in idx_of:
                idx_of[nxt] = len(elems)
                elems.append(nxt)
    # Closure under multiplication
    while True:
        added = False
        cur = list(elems)
        for f in cur:
            for g in cur:
                fg = comp(f, g)
                if fg not in idx_of:
                    idx_of[fg] = len(elems)
                    elems.append(fg)
                    added = True
        if not added:
            break
    sz = len(elems)
    mul = [[idx_of[comp(elems[i], elems[j])] for j in range(sz)] for i in range(sz)]
    h = {a: idx_of[gen_fns[a]] for a in dfa.alphabet}
    accept_s = {i for i, f in enumerate(elems) if f[dfa.start] in dfa.accept}
    return Monoid(sz, mul, identity=0), h, accept_s


def eliminate_one_variable(
    machine: MooreMachine,
    base_alphabet: Tuple,
    monoid: Monoid,
) -> MooreMachine:
    """Exact Lemma 2 construction (restricted to reachable states of (M^R)^{M^R}, then minimized).

    Expects machine.alphabet entries to be pairs (a, bit) with a in base_alphabet, bit in (0, 1).
    """
    R = machine.num_states
    mul = monoid.mul
    nu = tuple(machine.output)
    r0 = machine.start

    # Compute Phi_a as a function from f in M^R (tuple of len R) to f' in M^R (tuple of len R).
    # Only generate the reachable domain of functions f in M^R starting from {nu},
    # and store states Psi as functions on the reachable closure of M^R!
    # Wait: even better, compute the exact full composition Psi_u = Phi_{a_0} o ... o Phi_{a_{n-1}}
    # lazily by memoizing Phi_a on demand as a map on a growing finite set of f in M^R!
    # For complete exactness with Lemma 2, check that the reachable functions from nu under Phi_a
    # form a finite closed subset F_dom subseteq M^R; then (F_dom)^{F_dom} is strictly identical
    # on all words u in base_alphabet* to restricting (M^R)^{M^R} to F_dom!
    def apply_phi(a: object, f: Tuple[int, ...]) -> Tuple[int, ...]:
        return tuple(
            mul[f[machine.delta[(r, (a, 0))]]][f[machine.delta[(r, (a, 1))]]]
            for r in range(R)
        )

    # 1. Close F_dom subseteq M^R under all Phi_a starting from {nu}
    f_list: List[Tuple[int, ...]] = [nu]
    f_idx: Dict[Tuple[int, ...], int] = {nu: 0}
    qi = 0
    while qi < len(f_list):
        f = f_list[qi]
        qi += 1
        for a in base_alphabet:
            fp = apply_phi(a, f)
            if fp not in f_idx:
                f_idx[fp] = len(f_list)
                f_list.append(fp)
    # Build Phi_a lookup tables on F_dom (guaranteed closed!)
    phi_tab: Dict[object, Tuple[int, ...]] = {
        a: tuple(f_idx[apply_phi(a, f)] for f in f_list) for a in base_alphabet
    }
    # 2. BFS over reachable states Psi : F_dom -> F_dom, starting at id, delta'(Psi, a) = Psi o Phi_a
    id_psi = tuple(range(len(f_list)))
    psi_list: List[Tuple[int, ...]] = [id_psi]
    psi_idx: Dict[Tuple[int, ...], int] = {id_psi: 0}
    new_delta: Dict[Tuple[int, object], int] = {}
    pi = 0
    while pi < len(psi_list):
        psi = psi_list[pi]
        for a in base_alphabet:
            pa = phi_tab[a]
            # (psi o pa)(i) = psi[pa[i]]
            nxt_psi = tuple(psi[pa[i]] for i in range(len(f_list)))
            if nxt_psi not in psi_idx:
                psi_idx[nxt_psi] = len(psi_list)
                psi_list.append(nxt_psi)
            new_delta[(pi, a)] = psi_idx[nxt_psi]
        pi += 1
    # Output nu'(Psi) = (Psi(nu))(r0); recall nu has index 0 in f_list
    new_output = [f_list[psi[0]][r0] for psi in psi_list]
    return MooreMachine(len(psi_list), base_alphabet, new_delta, 0, new_output).minimize()


def make_noncomm_dfa_1() -> DFA:
    """Regular language L_1 over (0, 1): contains factor '01' and ends in '1' (no neutral letter, non-symmetric)."""
    # States: 0=start/last!=0,no '01'; 1=last==0,no '01'; 2=seen '01',last==0; 3=seen '01',last==1 (accept)
    delta = {
        (0, 0): 1, (0, 1): 0,
        (1, 0): 1, (1, 1): 3,
        (2, 0): 2, (2, 1): 3,
        (3, 0): 2, (3, 1): 3,
    }
    return DFA(4, (0, 1), delta, start=0, accept={3})


def make_noncomm_dfa_2() -> DFA:
    """Regular language L_2 over (0, 1): odd # of '1's after the last '0' (actually parity of trailing 1s)."""
    # Wait: make it clearly order-sensitive AND not a group word problem:
    # L_2 = {y in {0,1}* : y contains '00' before any '1' OR ends with '10'}? Simpler:
    # 3-state non-commutative non-symmetric DFA:
    # 0 ->(0) 1, 0 ->(1) 0; 1 ->(0) 1, 1 ->(1) 2; 2 ->(0) 0, 2 ->(1) 2; accept={2}
    # (tracks mod-3-like cycle reset on '0', clearly non-commutative and no neutral letter!)
    delta = {
        (0, 0): 1, (0, 1): 0,
        (1, 0): 1, (1, 1): 2,
        (2, 0): 0, (2, 1): 2,
    }
    return DFA(3, (0, 1), delta, start=0, accept={2})


def make_noncomm_dfa_small() -> DFA:
    """Compact 2-state non-commutative DFA (L_s = {y in {0,1}* : y ends with '1'})."""
    delta = {(0, 0): 0, (0, 1): 1, (1, 0): 0, (1, 1): 1}
    return DFA(2, (0, 1), delta, start=0, accept={1})


def check_1_monoid_representation() -> None:
    """Verify Lemma 1 on L_1 (4 states), L_2 (3 states), and L_s (2 states)."""
    for name, dfa in [("L_1", make_noncomm_dfa_1()), ("L_2", make_noncomm_dfa_2()), ("L_s", make_noncomm_dfa_small())]:
        mon, h, acc_s = transformation_monoid(dfa)
        # Check non-commutativity
        assert mon.mul[h[0]][h[1]] != mon.mul[h[1]][h[0]], f"{name} monoid unexpectedly commutative"
        # Check exactness on all words len 0..6
        count = 0
        for ln in range(7):
            for w in product((0, 1), repeat=ln):
                val = mon.prod([h[c] for c in w])
                assert (val in acc_s) == dfa.accepts(w)
                count += 1
        # Check no neutral letter in L_1, L_2, L_s (for each letter a, some u, v distinguish uv from uav)
        for a in dfa.alphabet:
            found = False
            for lu in range(3):
                for lv in range(3):
                    for u in product(dfa.alphabet, repeat=lu):
                        for v in product(dfa.alphabet, repeat=lv):
                            if dfa.accepts(u + v) != dfa.accepts(u + (a,) + v):
                                found = True
                                break
                        if found:
                            break
                    if found:
                        break
                if found:
                    break
            assert found, f"Letter {a} is neutral in {name}"
        print(f"[PASS] Check 1 ({name}): |M|={mon.size}, non-commutative, verified on {count} words (len 0..6)")


def check_2_one_variable_elimination() -> None:
    """Verify Lemma 2 for k=1 (len 0..5), k=2 (len 0..3), and k=3 (len 0..2)."""
    # Use compact non-commutative monoid from L_s (|M|=3: id, const0, const1)
    # AND a second non-commutative non-aperiodic monoid (|M|=4 or L_2)
    dfa_s = make_noncomm_dfa_small()
    mon_s, h_s, acc_s = transformation_monoid(dfa_s)
    # Also use the 3-state reset monoid of L_2 (Wait: check |M| of L_2)
    dfa_2 = make_noncomm_dfa_2()
    mon_2, h_2, acc_2 = transformation_monoid(dfa_2)

    # Test k=1 with mon_2 (larger non-commutative monoid) and 2-state base predicate phi(w, X)
    # phi(w, X): there is a position i where w[i] == 'a' and X[i] == 1, followed by w[j] == 'b' and X[j] == 0
    base_alpha = ("a", "b")
    alpha_1 = tuple((a, x) for a in base_alpha for x in (0, 1))
    d1: Dict[Tuple[int, object], int] = {}
    for q in (0, 1, 2):
        for a, x in alpha_1:
            if q == 0:
                d1[(q, (a, x))] = 1 if (a == "a" and x == 1) else 0
            elif q == 1:
                d1[(q, (a, x))] = 2 if (a == "b" and x == 0) else 1
            else:
                d1[(q, (a, x))] = 2
    out1 = [h_2[0], h_2[0], h_2[1]]
    m1_in = MooreMachine(3, alpha_1, d1, 0, out1)
    m1_out = eliminate_one_variable(m1_in, base_alpha, mon_2)
    checked_k1 = 0
    for n in range(6):
        for w in product(base_alpha, repeat=n):
            elems = [m1_in.eval(tuple(zip(w, x))) for x in product((0, 1), repeat=n)]
            assert m1_out.eval(w) == mon_2.prod(elems)
            checked_k1 += 1

    # Test k=2 iterated twice with mon_s (|M|=3, non-commutative, order-sensitive!)
    # Predicate phi(w, X_1, X_2): "X_1 < X_2 in lex order AND exists i with w[i]=='a' and X_1[i]==1"
    # This genuinely COMPARES X_1 and X_2 AND inspects w!
    alpha_2 = tuple(((a, x1), x2) for a in base_alpha for x1 in (0, 1) for x2 in (0, 1))
    # States: (lex_cmp in {0=eq, 1=lt, 2=gt}, seen_a_in_x1 in {0, 1}) -> 6 states
    def enc2(lc: int, sa: int) -> int:
        return lc * 2 + sa

    d2: Dict[Tuple[int, object], int] = {}
    out2 = [0] * 6
    for lc in (0, 1, 2):
        for sa in (0, 1):
            st = enc2(lc, sa)
            out2[st] = h_s[1] if (lc == 1 and sa == 1) else h_s[0]
            for (a, x1), x2 in alpha_2:
                nlc = lc
                if lc == 0:
                    if x1 < x2:
                        nlc = 1
                    elif x1 > x2:
                        nlc = 2
                nsa = 1 if (sa == 1 or (a == "a" and x1 == 1)) else 0
                d2[(st, ((a, x1), x2))] = enc2(nlc, nsa)
    m2_in = MooreMachine(6, alpha_2, d2, enc2(0, 0), out2).minimize()
    m2_mid = eliminate_one_variable(m2_in, tuple((a, x1) for a in base_alpha for x1 in (0, 1)), mon_s)
    m2_out = eliminate_one_variable(m2_mid, base_alpha, mon_s)
    checked_k2 = 0
    for n in range(4):
        for w in product(base_alpha, repeat=n):
            elems = []
            # Exact Definition 2.4(2) ordering: X_1 outermost lex, X_2 innermost lex!
            for x1 in product((0, 1), repeat=n):
                for x2 in product((0, 1), repeat=n):
                    inp = tuple(zip(zip(w, x1), x2))
                    elems.append(m2_in.eval(inp))
            assert m2_out.eval(w) == mon_s.prod(elems)
            checked_k2 += 1

    # Test k=2 with a GROUP monoid S_3 (order 6, non-commutative, non-aperiodic, NO absorbing elements!)
    # Use a simple 2-state predicate over unary alphabet ('a',) so state count stays tiny!
    # Build S_3 explicitly as permutations of (0, 1, 2)
    perms = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]
    p_idx = {p: i for i, p in enumerate(perms)}
    s3_mul = [[p_idx[tuple(p2[p1[k]] for k in range(3))] for p2 in perms] for p1 in perms]
    s3 = Monoid(6, s3_mul, identity=0)
    # Use cyclic Z_3 (non-aperiodic) + bit-reset? Actually S_3 has |M|^|R| too big for 4 states;
    # test k=3 with mon_s (|M|=3) and 2-state predicate:
    # phi(w, X_1, X_2, X_3): "exists i with w[i]=='a' and X_1[i]==1 and X_2[i]==0 and X_3[i]==1"
    alpha_1b = tuple((a, x1) for a in base_alpha for x1 in (0, 1))
    alpha_2b = tuple((t, x2) for t in alpha_1b for x2 in (0, 1))
    alpha_3b = tuple((t, x3) for t in alpha_2b for x3 in (0, 1))
    d3: Dict[Tuple[int, object], int] = {}
    for q in (0, 1):
        for ((a, x1), x2), x3 in alpha_3b:
            hit = (a == "a" and x1 == 1 and x2 == 0 and x3 == 1)
            d3[(q, (((a, x1), x2), x3))] = 1 if (q == 1 or hit) else 0
    m3_in = MooreMachine(2, alpha_3b, d3, 0, [h_s[0], h_s[1]])
    m3_2 = eliminate_one_variable(m3_in, alpha_2b, mon_s)
    m3_1 = eliminate_one_variable(m3_2, alpha_1b, mon_s)
    m3_0 = eliminate_one_variable(m3_1, base_alpha, mon_s)
    checked_k3 = 0
    for n in range(3):
        for w in product(base_alpha, repeat=n):
            elems = []
            for x1 in product((0, 1), repeat=n):
                for x2 in product((0, 1), repeat=n):
                    for x3 in product((0, 1), repeat=n):
                        inp = tuple((((w[i], x1[i]), x2[i]), x3[i]) for i in range(n))
                        elems.append(m3_in.eval(inp))
            assert m3_0.eval(w) == mon_s.prod(elems)
            checked_k3 += 1

    # Also test k=1 with S_3 (non-aperiodic non-commutative group!) on 2-state predicate
    # phi(w, X): "exists i with w[i]=='a' and X[i]==1" -> emits (0 1) if true, (0 1 2) if false
    ds3: Dict[Tuple[int, object], int] = {}
    for q in (0, 1):
        for a, x in alpha_1:
            ds3[(q, (a, x))] = 1 if (q == 1 or (a == "a" and x == 1)) else 0
    ms3_in = MooreMachine(2, alpha_1, ds3, 0, [p_idx[(1, 2, 0)], p_idx[(0, 2, 1)]])
    ms3_out = eliminate_one_variable(ms3_in, base_alpha, s3)
    checked_s3 = 0
    for n in range(6):
        for w in product(base_alpha, repeat=n):
            elems = [ms3_in.eval(tuple(zip(w, x))) for x in product((0, 1), repeat=n)]
            assert ms3_out.eval(w) == s3.prod(elems)
            checked_s3 += 1

    print(
        f"[PASS] Check 2: Lemma 2 exact match vs brute force — "
        f"k=1/L_2 (|M|={mon_2.size}, {checked_k1} words, states={m1_out.num_states}), "
        f"k=1/S_3 (|M|=6, {checked_s3} words, states={ms3_out.num_states}), "
        f"k=2/L_s ({checked_k2} words, states={m2_mid.num_states}->{m2_out.num_states}), "
        f"k=3/L_s ({checked_k3} words, states={m3_2.num_states}->{m3_1.num_states}->{m3_0.num_states})"
    )


def check_3_nested_som_qstar() -> None:
    """Verify a genuinely nested sentence Q*_{L_1}(X_1,X_2)[Q*_{L_2} Y[theta]] with both True and False."""
    base_alpha = ("a", "b")
    dfa_1 = make_noncomm_dfa_1()
    dfa_2 = make_noncomm_dfa_small()
    mon_1, h_1, acc_1 = transformation_monoid(dfa_1)
    mon_2, h_2, acc_2 = transformation_monoid(dfa_2)

    # Inner formula theta(w, X_1, X_2, Y): "Y is nonempty and for all i in Y, w[i]=='a' and X_1[i]==X_2[i]"
    # (uses w, X_1, X_2, Y all together!)
    a1 = tuple((a, x1) for a in base_alpha for x1 in (0, 1))
    a2 = tuple((t, x2) for t in a1 for x2 in (0, 1))
    a3 = tuple((t, y) for t in a2 for y in (0, 1))
    # states: 0=empty Y so far (ok), 1=nonempty Y and all ok, 2=bad (violated)
    dt: Dict[Tuple[int, object], int] = {}
    for q in (0, 1, 2):
        for ((a, x1), x2), y in a3:
            if q == 2:
                nq = 2
            elif y == 0:
                nq = q
            else:
                nq = 1 if (a == "a" and x1 == x2) else 2
            dt[(q, (((a, x1), x2), y))] = nq
    m_inner = MooreMachine(3, a3, dt, 0, [h_2[0], h_2[1], h_2[0]]).minimize()
    # Eliminate Y via Q*_{L_2}
    m_mid = eliminate_one_variable(m_inner, a2, mon_2)
    # Convert output in mon_2 to accept/reject for L_2, then encode as mon_1 input h_1[1]/h_1[0]
    m_outer_in = MooreMachine(
        m_mid.num_states,
        a2,
        m_mid.delta,
        m_mid.start,
        [h_1[1] if o in acc_2 else h_1[0] for o in m_mid.output],
    ).minimize()
    # Eliminate X_2, then X_1 via Q*_{L_1}
    m_after_x2 = eliminate_one_variable(m_outer_in, a1, mon_1)
    m_final = eliminate_one_variable(m_after_x2, base_alpha, mon_1)

    trues = 0
    falses = 0
    for n in range(4):
        for w in product(base_alpha, repeat=n):
            dfa_val = m_final.eval(w) in acc_1
            # Independent brute-force evaluation of nested Q*_{L_1}(X_1,X_2)[Q*_{L_2} Y[theta]]
            outer_bits: List[int] = []
            for x1 in product((0, 1), repeat=n):
                for x2 in product((0, 1), repeat=n):
                    inner_bits: List[int] = []
                    for y in product((0, 1), repeat=n):
                        ys = [i for i in range(n) if y[i] == 1]
                        ok = bool(ys) and all(w[i] == "a" and x1[i] == x2[i] for i in ys)
                        inner_bits.append(1 if ok else 0)
                    outer_bits.append(1 if dfa_2.accepts(tuple(inner_bits)) else 0)
            brute_val = dfa_1.accepts(tuple(outer_bits))
            assert dfa_val == brute_val, f"Mismatch at w={w}: dfa={dfa_val}, brute={brute_val}"
            if dfa_val:
                trues += 1
            else:
                falses += 1
    assert trues > 0 and falses > 0
    print(f"[PASS] Check 3: nested SOM(mon-Q*_REG) verified on {trues + falses} words (len 0..3): {trues} True, {falses} False, final DFA states={m_final.num_states}")


def check_4_qstar_vs_q1_distinction() -> None:
    """Confirm ordering (2) (Q*_L) and ordering (1) (Q^1_L) genuinely differ on a concrete instance."""
    # Take n=2, k=2, L = L_1 (contains '01' and ends in '1'), predicate phi(X_1, X_2):
    # emit 1 iff X_1 = (0, 1) and X_2 = (1, 0), else 0? Wait, that's a single 1 in both orderings!
    # Instead emit 1 iff (X_1 == (0,0) and X_2 == (1,0)) OR (X_1 == (0,1) and X_2 == (0,0)),
    # Wait: use L_dist = {w in {0,1}* : first '1' occurs before first '2'}.
    # Over alphabet (0, 1, 2), at n=2, k=2:
    # - A = (X_1=(0,0), X_2=(1,0)): ord2 code '0010' (idx 2), ord1 code '0100' (idx 4)
    # - B = (X_1=(0,1), X_2=(0,0)): ord2 code '0100' (idx 4), ord1 code '0010' (idx 2)
    # So A < B in ordering (2) (Q*_L), while B < A in ordering (1) (Q^1_L)!
    def ord2_code(x1: Tuple[int, ...], x2: Tuple[int, ...]) -> Tuple[int, ...]:
        return x1 + x2

    def ord1_code(x1: Tuple[int, ...], x2: Tuple[int, ...]) -> Tuple[int, ...]:
        return tuple(v for pair in zip(x1, x2) for v in pair)

    def emit(x1: Tuple[int, ...], x2: Tuple[int, ...]) -> int:
        if x1 == (0, 0) and x2 == (1, 0):
            return 1
        if x1 == (0, 1) and x2 == (0, 0):
            return 2
        return 0

    def in_l(word: List[int]) -> bool:
        return word.index(1) < word.index(2)

    pairs = [(x1, x2) for x1 in product((0, 1), repeat=2) for x2 in product((0, 1), repeat=2)]
    w_qstar = [emit(x1, x2) for x1, x2 in sorted(pairs, key=lambda p: ord2_code(p[0], p[1]))]
    w_q1 = [emit(x1, x2) for x1, x2 in sorted(pairs, key=lambda p: ord1_code(p[0], p[1]))]
    assert in_l(w_qstar) is True
    assert in_l(w_q1) is False
    print("[PASS] Check 4: explicit n=2, k=2 witness distinguishes Q*_L (True) from Q^1_L (False)")


def check_5_groupoid_obstruction() -> None:
    """Verify associativity fails for a 3-element groupoid with identity 0."""
    # 0 is identity; 1*2 = 2, 2*1 = 1, 1*1 = 2, 2*2 = 1 (rock-paper-like non-associative magma)
    g = [
        [0, 1, 2],
        [1, 2, 2],
        [2, 1, 1],
    ]
    # Check identity
    for x in range(3):
        assert g[0][x] == x and g[x][0] == x
    # Verify non-associativity: (1*1)*2 = 2*2 = 1 != 1*(1*2) = 1*2 = 2
    assert g[g[1][1]][2] == 1
    assert g[1][g[1][2]] == 2
    assert g[g[1][1]][2] != g[1][g[1][2]]
    print("[PASS] Check 5: explicit 3-element non-associative groupoid breaks block-product factorization")


def check_6_ast_purity() -> None:
    """Verify zero float literals, zero 'float' identifiers, and zero Div (/) in this file."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Identifier 'float' found at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/' found at line {node.lineno}")
    print("[PASS] Check 6: AST purity verified (0 float literals, 0 'float' identifiers, 0 '/' divisions)")


if __name__ == "__main__":
    check_1_monoid_representation()
    check_2_one_variable_elimination()
    check_3_nested_som_qstar()
    check_4_qstar_vs_q1_distinction()
    check_5_groupoid_obstruction()
    check_6_ast_purity()
    print("ALL CHECKS PASSED")
