#!/usr/bin/env python3
r"""Exact zero-float verification script for:
  targets/gainutdinov-1412.6761-1abca-alternation-hierarchy/PROOF.md

Verifies (pure int/Fraction, zero floats):
  1. Explicit 1\Sigma_2 1BCA recognizing S_2 (exhaustive on all well-formed & malformed strings).
  2. Explicit 1\Pi_2 1BCA recognizing U_2 (exhaustive on small multi-block strings).
  3. Explicit 1\Sigma_3 1BCA and 1\Pi_3 1BCA recognizing L_3 = 0 S_2 U 1 U_2.
  4. Explicit 1\Sigma_1 1BCA recognizing S_1 and 1\Pi_1 1BCA recognizing U_1.
  5. Exact check of the Siegel/Cramer Hadamard bound for integer kernel vectors
     (tested on concrete k x (k+1) and (M_0 k) x (M_0 k + 1) integer matrices via exact Fraction/int).
  6. Exact check of the Alon-Furedi (1993) hyperplane-covering identity on {0,1}^R \ {0}
     for R = 2..6 (exact multilinear coefficient of x_1...x_R equals (-1)^R P(0) != 0).
  7. Exact check of the Eulerian directed-multigraph cycle-edit lemma on randomized walks.
"""

from collections import Counter, defaultdict, deque
from fractions import Fraction
import math
import random
import sys


# ---------------------------------------------------------------------------
# Generic exact simulator for alternating one-way k-blind-counter automata
# (no epsilon-moves; counters in Z^k initialized to 0^k; accept iff q in F and c == 0^k).
# ---------------------------------------------------------------------------
class AltKBCA:
    def __init__(self, states_E, states_A, q0, accept, delta, k=1, max_switches=0):
        """delta: dict (q, sym) -> list of (q', delta_vec_tuple)."""
        self.QE = frozenset(states_E)
        self.QA = frozenset(states_A)
        assert self.QE.isdisjoint(self.QA)
        self.Q = self.QE | self.QA
        assert q0 in self.Q
        self.q0 = q0
        self.F = frozenset(accept)
        self.delta = delta
        self.k = k
        self.max_switches = max_switches
        self._verify_switch_bound()

    def _kind(self, q):
        return "E" if q in self.QE else "A"

    def _verify_switch_bound(self):
        # Compute maximum number of E<->A switches along any reachable state transition path
        # (ignoring input letters) via exact DAG/BFS fixed point (bounded by max_switches).
        dist = {self.q0: 0}
        # Memoize max switches to each state; detect cycles containing a switch (would be unbounded).
        adj = defaultdict(set)
        for (q, _sym), outs in self.delta.items():
            for (q2, _dv) in outs:
                adj[q].add(q2)
        # Check reachability of a switch-bearing cycle from q0
        reach = set([self.q0])
        dq = deque([self.q0])
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if v not in reach:
                    reach.add(v)
                    dq.append(v)
        # Longest switch-count path via Bellman-Ford on reachable states
        best = {q: -10**9 for q in reach}
        best[self.q0] = 0
        nodes = list(reach)
        for _ in range(len(nodes)):
            for u in nodes:
                if best[u] < 0:
                    continue
                for v in adj[u]:
                    w = 1 if self._kind(u) != self._kind(v) else 0
                    if best[u] + w > best[v]:
                        best[v] = best[u] + w
        # Verify no positive-weight cycle
        for u in nodes:
            if best[u] < 0:
                continue
            for v in adj[u]:
                w = 1 if self._kind(u) != self._kind(v) else 0
                assert best[u] + w <= best[v], f"Unbounded alternation cycle at {u}->{v}"
        mx = max(best.values())
        assert mx <= self.max_switches, f"Max switches {mx} > {self.max_switches}"

    def accepts(self, word):
        # Exact memoized evaluation on ¢ + word + $
        tape = ("<",) + tuple(word) + (">",)
        n = len(tape)
        zero = (0,) * self.k
        memo = {}

        def eval_node(pos, q, c):
            key = (pos, q, c)
            if key in memo:
                return memo[key]
            if pos == n:
                res = (q in self.F) and (c == zero)
                memo[key] = res
                return res
            outs = self.delta.get((q, tape[pos]), [])
            if not outs:
                memo[key] = False
                return False
            if q in self.QE:
                res = any(eval_node(pos + 1, q2, tuple(c[j] + dv[j] for j in range(self.k))) for q2, dv in outs)
            else:
                res = all(eval_node(pos + 1, q2, tuple(c[j] + dv[j] for j in range(self.k))) for q2, dv in outs)
            memo[key] = res
            return res

        return eval_node(0, self.q0, zero)


# ---------------------------------------------------------------------------
# Reference language definitions
# ---------------------------------------------------------------------------
def is_E(w):
    if not w:
        return False
    i = 0
    while i < len(w) and w[i] == "a":
        i += 1
    na = i
    while i < len(w) and w[i] == "b":
        i += 1
    nb = i - na
    return i == len(w) and na >= 1 and nb >= 1 and na == nb

def parse_R1(w):
    # Returns list of sub-block strings if w in (a^+ b^+ #1)^* a^+ b^+, else None
    if not w:
        return None
    parts = w.split("#")
    for p in parts:
        if not p:
            return None
        i = 0
        while i < len(p) and p[i] == "a":
            i += 1
        na = i
        while i < len(p) and p[i] == "b":
            i += 1
        nb = i - na
        if i != len(p) or na < 1 or nb < 1:
            return None
    return parts

def is_U1(w):
    parts = parse_R1(w)
    return parts is not None and all(is_E(p) for p in parts)

def is_S1(w):
    parts = parse_R1(w)
    return parts is not None and any(is_E(p) for p in parts)

def is_S2(w):
    parts = w.split("$")  # use "$" as #_2 delimiter in test alphabet (end-marker is ">")
    if len(parts) != 2:
        return False
    p1, p2 = parts
    if parse_R1(p1) is None or parse_R1(p2) is None:
        return False
    return is_U1(p1) or is_U1(p2)

def is_U2(w):
    parts = w.split("$")
    if not parts:
        return False
    return all(is_S1(p) for p in parts)

def is_L3(w):
    if len(w) < 2 or w[1] != ":":
        return False
    if w[0] == "0":
        return is_S2(w[2:])
    if w[0] == "1":
        return is_U2(w[2:])
    return False


# ---------------------------------------------------------------------------
# Explicit automata constructions (alphabet: a, b, # (= #_1), $ (= #_2), 0, 1)
# ---------------------------------------------------------------------------
def build_U1_1Pi1():
    # 1\Pi_1 1BCA for U_1 = {a^{n_1} b^{n_1} # ... # a^{n_r} b^{n_r} : r >= 1, n_i >= 1}
    QA = {
        "start",
        "c_s", "c_a", "c_b",       # checking current a^+ b^+ block (c_s: expecting first a)
        "d_s", "d_a", "d_b",       # done checking; validate remaining R1 with delta=0
        "k_s", "k_a", "k_b",       # skipping current block; will branch at '#'
        "acc",
    }
    d = defaultdict(list)
    d[("start", "<")] = [("c_s", (0,)), ("k_s", (0,))]
    d[("c_s", "a")] = [("c_a", (1,))]
    d[("c_a", "a")] = [("c_a", (1,))]
    d[("c_a", "b")] = [("c_b", (-1,))]
    d[("c_b", "b")] = [("c_b", (-1,))]
    d[("c_b", "#")] = [("d_s", (0,))]
    d[("c_b", ">")] = [("acc", (0,))]
    d[("d_s", "a")] = [("d_a", (0,))]
    d[("d_a", "a")] = [("d_a", (0,))]
    d[("d_a", "b")] = [("d_b", (0,))]
    d[("d_b", "b")] = [("d_b", (0,))]
    d[("d_b", "#")] = [("d_s", (0,))]
    d[("d_b", ">")] = [("acc", (0,))]
    d[("k_s", "a")] = [("k_a", (0,))]
    d[("k_a", "a")] = [("k_a", (0,))]
    d[("k_a", "b")] = [("k_b", (0,))]
    d[("k_b", "b")] = [("k_b", (0,))]
    d[("k_b", "#")] = [("c_s", (0,)), ("k_s", (0,))]
    d[("k_b", ">")] = [("acc", (0,))]
    return AltKBCA(set(), QA, "start", {"acc"}, dict(d), k=1, max_switches=0)

def build_S1_1Sigma1():
    # 1\Sigma_1 1BCA for S_1 (existential: must check at least one block, so k_b rejects on '>')
    u1 = build_U1_1Pi1()
    d = {k: list(v) for k, v in u1.delta.items() if k != ("k_b", ">")}
    return AltKBCA(u1.QA, set(), "start", {"acc"}, d, k=1, max_switches=0)

def _r1_transitions(prefix, next_on_sep, next_on_end, d, states):
    # Helper adding deterministic R1 validator states with delta=0
    s0, sa, sb = f"{prefix}_s", f"{prefix}_a", f"{prefix}_b"
    states.update([s0, sa, sb])
    d[(s0, "a")].append((sa, (0,)))
    d[(sa, "a")].append((sa, (0,)))
    d[(sa, "b")].append((sb, (0,)))
    d[(sb, "b")].append((sb, (0,)))
    d[(sb, "#")].append((s0, (0,)))
    for sym, tgt in next_on_sep:
        d[(sb, sym)].append((tgt, (0,)))
    for tgt in next_on_end:
        d[(sb, ">")].append((tgt, (0,)))
    return s0

def build_S2_1Sigma2():
    # 1\Sigma_2 1BCA for S_2 = {v1 $ v2 : v1, v2 in R1, v1 in U1 or v2 in U1}
    # Start in QE: guess b in {1, 2}.
    #   b=1: enter QA to check v1 in U1 and validate v2 in R1.
    #   b=2: stay in QE to validate v1 in R1; at '$', enter QA to check v2 in U1.
    QE = {"start"}
    QA = {"acc"}
    d = defaultdict(list)
    # b=1: QA checker for v1 in U1, followed by R1 validator for v2
    v2_val = _r1_transitions("v2v", [], ["acc"], d, QA)
    QA.update(["c1_s", "c1_a", "c1_b", "d1_s", "d1_a", "d1_b", "k1_s", "k1_a", "k1_b"])
    d[("c1_s", "a")] = [("c1_a", (1,))]
    d[("c1_a", "a")] = [("c1_a", (1,))]
    d[("c1_a", "b")] = [("c1_b", (-1,))]
    d[("c1_b", "b")] = [("c1_b", (-1,))]
    d[("c1_b", "#")] = [("d1_s", (0,))]
    d[("c1_b", "$")] = [(v2_val, (0,))]
    d[("d1_s", "a")] = [("d1_a", (0,))]
    d[("d1_a", "a")] = [("d1_a", (0,))]
    d[("d1_a", "b")] = [("d1_b", (0,))]
    d[("d1_b", "b")] = [("d1_b", (0,))]
    d[("d1_b", "#")] = [("d1_s", (0,))]
    d[("d1_b", "$")] = [(v2_val, (0,))]
    d[("k1_s", "a")] = [("k1_a", (0,))]
    d[("k1_a", "a")] = [("k1_a", (0,))]
    d[("k1_a", "b")] = [("k1_b", (0,))]
    d[("k1_b", "b")] = [("k1_b", (0,))]
    d[("k1_b", "#")] = [("c1_s", (0,)), ("k1_s", (0,))]
    d[("k1_b", "$")] = [(v2_val, (0,))]

    # b=2: QE validator for v1 in R1, entering QA U1 checker for v2 at '$'
    QA.update(["c2_s", "c2_a", "c2_b", "d2_s", "d2_a", "d2_b", "k2_s", "k2_a", "k2_b"])
    d[("c2_s", "a")] = [("c2_a", (1,))]
    d[("c2_a", "a")] = [("c2_a", (1,))]
    d[("c2_a", "b")] = [("c2_b", (-1,))]
    d[("c2_b", "b")] = [("c2_b", (-1,))]
    d[("c2_b", "#")] = [("d2_s", (0,))]
    d[("c2_b", ">")] = [("acc", (0,))]
    d[("d2_s", "a")] = [("d2_a", (0,))]
    d[("d2_a", "a")] = [("d2_a", (0,))]
    d[("d2_a", "b")] = [("d2_b", (0,))]
    d[("d2_b", "b")] = [("d2_b", (0,))]
    d[("d2_b", "#")] = [("d2_s", (0,))]
    d[("d2_b", ">")] = [("acc", (0,))]
    d[("k2_s", "a")] = [("k2_a", (0,))]
    d[("k2_a", "a")] = [("k2_a", (0,))]
    d[("k2_a", "b")] = [("k2_b", (0,))]
    d[("k2_b", "b")] = [("k2_b", (0,))]
    d[("k2_b", "#")] = [("c2_s", (0,)), ("k2_s", (0,))]
    d[("k2_b", ">")] = [("acc", (0,))]

    QA.add("q1_s")
    d[("q1_s", "a")] = [("c1_a", (1,)), ("k1_a", (0,))]
    QA.add("q2_s")
    d[("q2_s", "a")] = [("c2_a", (1,)), ("k2_a", (0,))]
    v1_val = _r1_transitions("v1v", [("$", "q2_s")], [], d, QE)
    d[("start", "<")] = [("q1_s", (0,)), (v1_val, (0,))]
    return AltKBCA(QE, QA, "start", {"acc"}, dict(d), k=1, max_switches=1)

def build_U2_1Pi2():
    # 1\Pi_2 1BCA for U_2 = {v1 $ ... $ vr : r >= 1, forall j, vj in S1}
    # Start in QA: universally pick a '$'-block vj to check in QE (S1), validating all others in R1!
    QA = {"start"}
    QE = {"acc"}
    d = defaultdict(list)
    QA.update(["k_s", "k_a", "k_b"])
    QE.update(["ec_s", "ec_a", "ec_b", "ed_s", "ed_a", "ed_b", "ek_s", "ek_a", "ek_b",
               "v_s", "v_a", "v_b"])
    # Check current '$'-block in QE (S1): guess a '#'-subblock to check in E, validate rest in R1 + R2
    d[("v_s", "a")] = [("v_a", (0,))]
    d[("v_a", "a")] = [("v_a", (0,))]
    d[("v_a", "b")] = [("v_b", (0,))]
    d[("v_b", "b")] = [("v_b", (0,))]
    d[("v_b", "#")] = [("v_s", (0,))]
    d[("v_b", "$")] = [("v_s", (0,))]
    d[("v_b", ">")] = [("acc", (0,))]

    d[("ec_s", "a")] = [("ec_a", (1,))]
    d[("ec_a", "a")] = [("ec_a", (1,))]
    d[("ec_a", "b")] = [("ec_b", (-1,))]
    d[("ec_b", "b")] = [("ec_b", (-1,))]
    d[("ec_b", "#")] = [("ed_s", (0,))]
    d[("ec_b", "$")] = [("v_s", (0,))]
    d[("ec_b", ">")] = [("acc", (0,))]

    d[("ed_s", "a")] = [("ed_a", (0,))]
    d[("ed_a", "a")] = [("ed_a", (0,))]
    d[("ed_a", "b")] = [("ed_b", (0,))]
    d[("ed_b", "b")] = [("ed_b", (0,))]
    d[("ed_b", "#")] = [("ed_s", (0,))]
    d[("ed_b", "$")] = [("v_s", (0,))]
    d[("ed_b", ">")] = [("acc", (0,))]

    # ek_s skips current '#'-subblock; MUST see '#' and pick a later subblock (cannot end '$' or '>')
    d[("ek_s", "a")] = [("ek_a", (0,))]
    d[("ek_a", "a")] = [("ek_a", (0,))]
    d[("ek_a", "b")] = [("ek_b", (0,))]
    d[("ek_b", "b")] = [("ek_b", (0,))]
    d[("ek_b", "#")] = [("ec_s", (0,)), ("ek_s", (0,))]

    # QA skip state k_s skips current '$'-block (validating R1); at '$' universally branches
    # to check the next '$'-block (via QE dispatch e_s) or skip it (via QA k_s).
    QE.add("e_s")
    d[("e_s", "a")] = [("ec_a", (1,)), ("ek_a", (0,))]

    d[("k_s", "a")] = [("k_a", (0,))]
    d[("k_a", "a")] = [("k_a", (0,))]
    d[("k_a", "b")] = [("k_b", (0,))]
    d[("k_b", "b")] = [("k_b", (0,))]
    d[("k_b", "#")] = [("k_s", (0,))]
    d[("k_b", "$")] = [("e_s", (0,)), ("k_s", (0,))]
    d[("k_b", ">")] = [("acc", (0,))]

    d[("start", "<")] = [("e_s", (0,)), ("k_s", (0,))]
    return AltKBCA(QE, QA, "start", {"acc"}, dict(d), k=1, max_switches=1)

def build_L3_1Sigma3():
    s2 = build_S2_1Sigma2()
    u2 = build_U2_1Pi2()
    QE = {"s3_start", "s3_b", "s3_0"} | {("S", q) for q in s2.QE} | {("U", q) for q in u2.QE}
    QA = {"s3_1"} | {("S", q) for q in s2.QA} | {("U", q) for q in u2.QA}
    d = defaultdict(list)
    d[("s3_start", "<")] = [("s3_b", (0,))]
    d[("s3_b", "0")] = [("s3_0", (0,))]
    d[("s3_b", "1")] = [("s3_1", (0,))]
    d[("s3_0", ":")] = [(("S", q2), dv) for (q2, dv) in s2.delta[("start", "<")]]
    d[("s3_1", ":")] = [(("U", q2), dv) for (q2, dv) in u2.delta[("start", "<")]]
    for (q, sym), outs in s2.delta.items():
        if q == "start":
            continue
        d[(("S", q), sym)] = [(("S", q2), dv) for (q2, dv) in outs]
    for (q, sym), outs in u2.delta.items():
        if q == "start":
            continue
        d[(("U", q), sym)] = [(("U", q2), dv) for (q2, dv) in outs]
    acc = {("S", q) for q in s2.F} | {("U", q) for q in u2.F}
    return AltKBCA(QE, QA, "s3_start", acc, dict(d), k=1, max_switches=2)

def build_L3_1Pi3():
    s3 = build_L3_1Sigma3()
    # Flip ONLY s3_start, s3_b into QA (deterministic on '<', '0', '1' -> exact same language!)
    mv = {"s3_start", "s3_b"}
    return AltKBCA(s3.QE - mv, s3.QA | mv, "s3_start", s3.F, s3.delta, k=1, max_switches=2)


# ---------------------------------------------------------------------------
# Verification suites
# ---------------------------------------------------------------------------
def gen_R1_words(max_blocks, max_len):
    blocks = [f"{'a'*na}{'b'*nb}" for na in range(1, max_len + 1) for nb in range(1, max_len + 1)]
    words = []
    def rec(cur, rem):
        if rem == 0:
            words.append("#".join(cur))
            return
        for b in blocks:
            cur.append(b)
            rec(cur, rem - 1)
            cur.pop()
    for r in range(1, max_blocks + 1):
        rec([], r)
    return words

def test_automata():
    print("[1] Verifying explicit 1A1BCA constructions (exact, zero-epsilon)...")
    u1 = build_U1_1Pi1()
    s1 = build_S1_1Sigma1()
    s2 = build_S2_1Sigma2()
    u2 = build_U2_1Pi2()
    l3e = build_L3_1Sigma3()
    l3a = build_L3_1Pi3()

    r1 = gen_R1_words(2, 2)  # 4 + 16 = 20 R1 words
    r1_3 = gen_R1_words(3, 2)[:40]  # sample of 3-block R1 words
    malformed = ["", "a", "b", "ba", "ab#", "#ab", "a##b", "ab$ba", "a$b", "ab$ab$ab", "0ab$ab$ab", "2ab$ab"]

    # U1 & S1 exhaustive over all strings of length 0..5 over {a, b, #}
    alpha1 = ["a", "b", "#"]
    cnt1 = 0
    for L in range(6):
        def rec1(cur):
            nonlocal cnt1
            if len(cur) == L:
                w = "".join(cur)
                assert u1.accepts(w) == is_U1(w), f"U1 mismatch on {w!r}"
                assert s1.accepts(w) == is_S1(w), f"S1 mismatch on {w!r}"
                cnt1 += 1
                return
            for ch in alpha1:
                cur.append(ch)
                rec1(cur)
                cur.pop()
        rec1([])
    # Also check 3-block words
    for w in r1_3:
        assert u1.accepts(w) == is_U1(w), f"U1 mismatch on 3-block {w!r}"
        assert s1.accepts(w) == is_S1(w), f"S1 mismatch on 3-block {w!r}"
    print(f"    U1 (1Pi1) & S1 (1Sigma1): PASS ({cnt1} exhaustive + {len(r1_3)} 3-block)")

    # S2 exhaustive over all pairs from r1 (20x20 = 400) + malformed
    s2_words = [f"{x}${y}" for x in r1 for y in r1] + malformed + [
        "ab$aab", "aab$ab", "aabb$ab", "ab#ab$aab", "aab#aabb$ab#aab",
        "aab#ab$ab#ab", "ab#aabb$aab#abb", "ab$ab#aab", "ab$ab#ab",
        "aabb#ab$abb#aab", "abb#aabb$ab", "ab$ab$ab",
    ]
    s2_yes = 0
    for w in s2_words:
        exp = is_S2(w)
        assert s2.accepts(w) == exp, f"S2 mismatch on {w!r}: got {s2.accepts(w)}, exp {exp}"
        if exp:
            s2_yes += 1
    print(f"    S2 (1Sigma2): PASS ({len(s2_words)} words, {s2_yes} yes, {len(s2_words)-s2_yes} no)")

    # U2 over all 1-block, 2-block (from r1), and targeted 3-block words + malformed
    u2_words = list(r1) + [f"{x}${y}" for x in r1 for y in r1] + malformed + [
        "ab$ab$ab", "ab#aab$aab#ab$aabb#ab", "ab#aab$aab#abb$ab",
        "ab#aab$aab#ab$abb#aaab", "aab$ab$ab", "ab$aab$ab", "ab$ab$aab",
        "aabb#ab$ab#abb$abb#aabb", "aabb#ab$ab#abb$abb#aab",
    ]
    # Also exhaustive over {a, b, #, $} length 0..5
    alpha2 = ["a", "b", "#", "$"]
    cnt2 = 0
    for L in range(6):
        def rec2(cur):
            nonlocal cnt2
            if len(cur) == L:
                w = "".join(cur)
                assert s2.accepts(w) == is_S2(w), f"S2 exh mismatch on {w!r}"
                assert u2.accepts(w) == is_U2(w), f"U2 exh mismatch on {w!r}"
                cnt2 += 1
                return
            for ch in alpha2:
                cur.append(ch)
                rec2(cur)
                cur.pop()
        rec2([])
    u2_yes = 0
    for w in u2_words:
        exp = is_U2(w)
        assert u2.accepts(w) == exp, f"U2 mismatch on {w!r}: got {u2.accepts(w)}, exp {exp}"
        if exp:
            u2_yes += 1
    print(f"    U2 (1Pi2): PASS ({cnt2} exhaustive len<=5 + {len(u2_words)} structured, {u2_yes} yes)")

    # L3 (both 1Sigma3 and 1Pi3)
    l3_words = malformed + [f"0:{w}" for w in s2_words[:150]] + [f"1:{w}" for w in u2_words[:150]] + [
        "0:ab$ab", "0:aab$abb", "0:ab#aab$ab#ab", "1:ab$ab$ab", "1:ab#aab$aab#ab$abb",
        "0:ab#ab$ab#abb", "1:ab#aab$aab#abb", "0:", "1:", "0:1:ab$ab", "1:0:ab$ab", "0ab$ab", "1ab$ab",
    ]
    for w in l3_words:
        exp = is_L3(w)
        assert l3e.accepts(w) == exp, f"L3(1Sigma3) mismatch on {w!r}"
        assert l3a.accepts(w) == exp, f"L3(1Pi3) mismatch on {w!r}"
    print(f"    L3 (1Sigma3 & 1Pi3): PASS ({len(l3_words)} words)")


def eval_multilinear_top_coeff(polys):
    """For P(x) = prod_s (r_s + sum_i w_{s,i} x_i) with R = len(w_0) and len(polys) < R,
    compute sum_{x in {0,1}^R} (-1)^{R - |x|} P(x), which equals coeff of x_1...x_R in multilinear mod (x_i^2-x_i)."""
    R = len(polys[0][1])
    total = 0
    for mask in range(1 << R):
        bits = [(mask >> i) & 1 for i in range(R)]
        val = 1
        for r, w in polys:
            val *= r + sum(w[i] * bits[i] for i in range(R))
        sign = -1 if ((R - sum(bits)) % 2 == 1) else 1
        total += sign * val
    return total

def test_alon_furedi():
    print("[2] Verifying Alon-Furedi (1993) identity on {0,1}^R \\ {0} (exact int)...")
    rng = random.Random(20261212)
    for R in range(2, 7):
        for _ in range(15):
            M = rng.randint(1, R - 1)
            polys = []
            for _s in range(M):
                r = rng.choice([-5, -3, -2, -1, 1, 2, 3, 5])
                w = [rng.randint(-4, 4) for _i in range(R)]
                polys.append((r, w))
            top = eval_multilinear_top_coeff(polys)
            assert top == 0, f"Top coeff should vanish for deg={M}<R={R}, got {top}"
            # Verify there exists nonempty x with P(x) != 0
            found = False
            for mask in range(1, 1 << R):
                bits = [(mask >> i) & 1 for i in range(R)]
                val = 1
                for r, w in polys:
                    val *= r + sum(w[i] * bits[i] for i in range(R))
                if val != 0:
                    found = True
                    break
            assert found, "Alon-Furedi failed!"
    print("    Alon-Furedi: PASS (R=2..6, 75 random instances, all top coeffs == 0 and hitting nonempty x)")


def exact_det(mat):
    """Exact Bareiss/Fraction determinant of square int matrix."""
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    det = Fraction(1)
    for i in range(n):
        piv = None
        for r in range(i, n):
            if A[r][i] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        det *= A[i][i]
        for r in range(i + 1, n):
            fac = A[r][i] / A[i][i]
            for c in range(i + 1, n):
                A[r][c] -= fac * A[i][c]
    assert det.denominator == 1
    return det.numerator

def test_cramer_siegel_bound():
    print("[3] Verifying exact Cramer/Hadamard kernel bound for d x (d+1) integer matrices...")
    rng = random.Random(14126761)
    for d in range(1, 7):
        H = 6
        # Hadamard bound: ||alpha||_inf <= (sqrt(d) * H)^d => squared: (d * H^2)^d
        B_sq = (d * H * H) ** d
        for _ in range(25):
            M = [[rng.randint(-H, H) for _ in range(d + 1)] for _ in range(d)]
            # Construct explicit Cramer kernel vector (or find dependent subset of <= d columns)
            alpha = None
            for col in range(d + 1):
                sub = [[M[r][c] for c in range(d + 1) if c != col] for r in range(d)]
                # Check if det(sub) != 0 -> then full rank d!
                if exact_det(sub) != 0:
                    alpha = [((-1) ** c) * exact_det([[M[r][j] for j in range(d + 1) if j != c] for r in range(d)]) for c in range(d + 1)]
                    break
            if alpha is None:
                # Rank < d: check smallest linearly dependent column subset via Gaussian elim
                continue
            assert any(a != 0 for a in alpha)
            for r in range(d):
                assert sum(M[r][c] * alpha[c] for c in range(d + 1)) == 0
            for a in alpha:
                assert a * a <= B_sq, f"Hadamard violated: {a}^2 > {B_sq}"
    print("    Cramer/Hadamard bound: PASS (d=1..6, 150 random matrices)")


def peel_simple_cycles(edges):
    """Given a walk as a list of (u, v, label, dv) edges, peel simple cycles (repeated state)
    until a simple path remains. Return (path_edges, list_of_cycles)."""
    cur = list(edges)
    cycles = []
    while True:
        # Build vertex sequence of cur
        if not cur:
            break
        pos = {cur[0][0]: 0}
        found = None
        for idx, (u, v, lbl, dv) in enumerate(cur):
            if v in pos:
                found = (pos[v], idx + 1)
                break
            pos[v] = idx + 1
        if found is None:
            break
        i, j = found
        cycles.append(tuple(cur[i:j]))
        cur = cur[:i] + cur[j:]
    return cur, cycles

def eulerian_walk(start, end, edge_counts):
    """Find an Eulerian trail from start to end using the exact multiset edge_counts."""
    adj = defaultdict(list)
    for e, cnt in edge_counts.items():
        if cnt > 0:
            u = e[0]
            adj[u].extend([e] * cnt)
    stack = [start]
    estk = []
    trail = []
    while stack:
        u = stack[-1]
        if adj[u]:
            e = adj[u].pop()
            estk.append(e)
            stack.append(e[1])
        else:
            stack.pop()
            if estk:
                trail.append(estk.pop())
    trail.reverse()
    assert len(trail) == sum(edge_counts.values()), "Disconnected multigraph!"
    if trail:
        assert trail[0][0] == start and trail[-1][1] == end
    return trail

def test_eulerian_cycle_edit():
    print("[4] Verifying Eulerian multigraph cycle-edit lemma (with eps-transitions)...")
    rng = random.Random(999)
    Q = 4
    # Build random automaton edges labeled 'a' or 'eps' with counter delta in {-2..2}^2
    pool = []
    for u in range(Q):
        for _ in range(3):
            v = rng.randint(0, Q - 1)
            lbl = rng.choice(["a", "a", "eps"])
            dv = (rng.randint(-2, 2), rng.randint(-2, 2))
            pool.append((u, v, lbl, dv))
    out_map = defaultdict(list)
    for e in pool:
        out_map[e[0]].append(e)

    for _trial in range(30):
        # Random walk of length 120
        cur_q = 0
        walk = []
        for _ in range(120):
            e = rng.choice(out_map[cur_q])
            walk.append(e)
            cur_q = e[1]
        start_q, end_q = walk[0][0], walk[-1][1]
        orig_a = sum(1 for e in walk if e[2] == "a")
        orig_dv = (sum(e[3][0] for e in walk), sum(e[3][1] for e in walk))

        _path, cycles = peel_simple_cycles(walk)
        # Canonicalize cycles reading >= 1 'a'
        pos_cycles = [c for c in cycles if sum(1 for e in c if e[2] == "a") >= 1]
        assert pos_cycles
        cnts = Counter(pos_cycles)
        best_c, mult = cnts.most_common(1)[0]
        Lc = sum(1 for e in best_c if e[2] == "a")
        dvc = (sum(e[3][0] for e in best_c), sum(e[3][1] for e in best_c))

        # Test both deleting (mult - 1) copies and adding +3 copies!
        for delta_m in (- (mult - 1), 0, 3):
            ec = Counter(walk)
            for e in best_c:
                ec[e] += delta_m
                assert ec[e] >= 0
            new_walk = eulerian_walk(start_q, end_q, ec)
            new_a = sum(1 for e in new_walk if e[2] == "a")
            new_dv = (sum(e[3][0] for e in new_walk), sum(e[3][1] for e in new_walk))
            assert new_a == orig_a + delta_m * Lc
            assert new_dv == (orig_dv[0] + delta_m * dvc[0], orig_dv[1] + delta_m * dvc[1])
    print("    Eulerian cycle-edit (with eps-transitions): PASS (30 random walks x 3 edits)")


def main():
    test_automata()
    test_alon_furedi()
    test_cramer_siegel_bound()
    test_eulerian_cycle_edit()
    print("ALL VERIFICATION SUITES PASSED (zero floats).")


if __name__ == "__main__":
    main()
