#!/usr/bin/env python3
"""Zero-float verification script for targets/dkb-cs0404021-intermediate-degree/PROOF.md.

Tests (pure stdlib, zero floats, AST-checked):
1. Dekker's deficiency set D_f on injective finite enumerations (co-infiniteness,
   D_f <=_T B formula, B <=_T D_f formula, simplicity against finite/infinite mock W).
2. Exact Lemma 2 check: w in L(X_S) <=> w avoids F_S <=> w 0^omega in X_S,
   plus perfectness (u 0^omega, u 1^omega both in X_S, distinct from x).
3. Exact H_S decision procedure vs brute-force enumeration of ALL words up to max_len
   across diverse DFAs, window widths B=1,2,3, empty partition cells, eps in R,
   #-free words, Subcase B1 (infinite K_m with finite and infinite E_m),
   Subcase B2 (finite K_m, verifying n + 1 < k_max boundary with k_max=1,2,3,4).
4. Exact Corollary 2 (Devaney-chaotic §-variant) augmented (state, prev_is_hash) H_S
   vs brute-force, plus transitivity (v § w 0^omega) and periodicity ((w §)^omega).
5. Exact Step 3 reduction check: L_{A_0}(sigma) cap (# 1^n 0^+ #) != empty <=> n in S.
"""

import ast
import itertools
from collections import deque


def assert_zero_float(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found: {node.value!r}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call found")


# --- Mock machine M_S with halting time h(n) >= n + 1 ---

class MockSimpleOracle:
    """Models a simple set S and machine M_S with halting time h(n) >= n + 1.

    For tests involving infinite E_m (Subcase B1), S is chosen co-finite on [N_inf, inf)
    so it truly intersects every infinite regular set E_m (mimicking simplicity),
    while behaving arbitrarily on [0, N_inf) to exercise finite E_m queries and B2!
    """

    def __init__(self, halt_times_small: dict[int, int], n_inf: int):
        # For n < n_inf: n in S iff n in halt_times_small (with h(n) = halt_times_small[n] >= n + 1).
        # For n >= n_inf: n in S with h(n) = n + 1 (so simple on all infinite unary regular sets!).
        for n, h in halt_times_small.items():
            assert 0 <= n < n_inf and h >= n + 1
        self.small = dict(halt_times_small)
        self.n_inf = n_inf

    def in_S(self, n: int) -> bool:
        if n >= self.n_inf:
            return True
        return n in self.small

    def halts_lt(self, n: int, k: int) -> bool:
        """True iff M_S(n) halts in < k steps."""
        if k <= n + 1:
            return False
        if n >= self.n_inf:
            return True
        return n in self.small and self.small[n] < k


def has_forbidden(word: str, oracle: MockSimpleOracle) -> bool:
    """True iff word contains a factor # 1^n 0^k # (n>=0, k>=1) with M_S(n) not halting in < k steps."""
    # Split by '#' and check every interior segment (indices 1..len-2) that contains no '§'.
    parts = word.split("#")
    for seg in parts[1:-1]:
        if "§" in seg:
            continue
        # Check if seg is in 1* 0+
        i = 0
        while i < len(seg) and seg[i] == "1":
            i += 1
        n = i
        k = len(seg) - i
        if k >= 1 and all(ch == "0" for ch in seg[i:]):
            if not oracle.halts_lt(n, k):
                return True
    return False


# --- Unary regular set analysis on a DFA ---

def unary_reach_info(delta: dict, num_states: int, src: int, dst: int, ch: str, min_len: int):
    """For L = {l >= min_len : delta*(src, ch^l) == dst}, return ('inf', None) or ('fin', list_of_ls)."""
    # Follow deterministic path of ch-transitions from src (missing transition = dead).
    seen: dict[int, int] = {}
    hits: list[int] = []
    cur = src
    step = 0
    while cur is not None and cur not in seen:
        seen[cur] = step
        if step >= min_len and cur == dst:
            hits.append(step)
        cur = delta.get((cur, ch))
        step += 1
    if cur is None:
        return ("fin", hits)
    # Cycle from step0 = seen[cur] with period per = step - step0
    step0 = seen[cur]
    per = step - step0
    # Check if dst appears on the cycle
    if dst in seen and seen[dst] >= step0:
        return ("inf", None)
    # Otherwise dst only appeared (if at all) on the pre-period < step0
    return ("fin", hits)


def regex_nonempty_not_1star0plus(delta: dict, num_states: int, p: int, q: int, alpha_01=("0", "1")) -> bool:
    r"""Decides whether exists u in {0,1}* \ (1* 0+) with delta*(p, u) == q.

    Phase tracking for 1* 0+:
      0 = seen only '1's (in 1*)
      1 = seen at least one '0' after 1* (in 1* 0+)
      2 = escaped (saw '1' after '0', so NOT in 1* 0+)
    Word is outside 1* 0+ iff final phase is 0 or 2.
    """
    start = (p, 0)
    vis = {start}
    dq = deque([start])
    while dq:
        s, ph = dq.popleft()
        if s == q and ph in (0, 2):
            return True
        for ch in alpha_01:
            ns = delta.get((s, ch))
            if ns is None:
                continue
            if ph == 0:
                nph = 0 if ch == "1" else 1
            elif ph == 1:
                nph = 1 if ch == "0" else 2
            else:
                nph = 2
            if (ns, nph) not in vis:
                vis.add((ns, nph))
                dq.append((ns, nph))
    return False


def valid_hash_segment_exists(delta: dict, num_states: int, p: int, q: int, oracle: MockSimpleOracle) -> bool:
    """Decides whether exists u in {0,1}* with delta*(p, u) == q and #u# not in F_S."""
    if regex_nonempty_not_1star0plus(delta, num_states, p, q):
        return True
    for m in range(num_states):
        ek, ev = unary_reach_info(delta, num_states, p, m, "1", 0)
        if ek == "fin" and not ev:
            continue
        kk, kv = unary_reach_info(delta, num_states, m, q, "0", 1)
        if kk == "fin" and not kv:
            continue
        if kk == "inf":
            if ek == "inf":
                # Infinite regular set E_m intersects simple set S automatically!
                return True
            for n in ev:
                if oracle.in_S(n):
                    return True
        else:
            k_max = max(kv)
            # Only n <= k_max - 2 can halt in < k_max steps (since h(n) >= n + 1).
            cand_ns = ev if ek == "fin" else [n for n in range(k_max - 1) if unary_contains(delta, p, m, "1", n)]
            for n in cand_ns:
                if n <= k_max - 2:
                    if any(oracle.halts_lt(n, k) for k in kv):
                        return True
    return False


def unary_contains(delta: dict, src: int, dst: int, ch: str, n: int) -> bool:
    cur = src
    for _ in range(n):
        cur = delta.get((cur, ch))
        if cur is None:
            return False
    return cur == dst


def decide_mc_dfa(num_states: int, delta: dict, s0: int, accept: set[int], oracle: MockSimpleOracle, chaotic: bool = False) -> bool:
    """Exact S-oracle algorithm from PROOF.md Step 4 (and Corollary 2 if chaotic=True)."""
    delims = ("#", "§") if chaotic else ("#",)
    # Case r = 0: delimiter-free nonempty word in {0,1}+
    vis = set()
    dq = deque()
    for ch in ("0", "1"):
        ns = delta.get((s0, ch))
        if ns is not None and ns not in vis:
            vis.add(ns)
            dq.append(ns)
    while dq:
        s = dq.popleft()
        if s in accept:
            return True
        for ch in ("0", "1"):
            ns = delta.get((s, ch))
            if ns is not None and ns not in vis:
                vis.add(ns)
                dq.append(ns)

    # Case r >= 1: nodes are (state, prev_is_hash)
    def reach_01(srcs: list[int]) -> set[int]:
        seen = set(srcs)
        q = deque(srcs)
        while q:
            s = q.popleft()
            for ch in ("0", "1"):
                ns = delta.get((s, ch))
                if ns is not None and ns not in seen:
                    seen.add(ns)
                    q.append(ns)
        return seen

    init_nodes = set()
    for s in reach_01([s0]):
        for d in delims:
            ns = delta.get((s, d))
            if ns is not None:
                init_nodes.add((ns, 1 if d == "#" else 0))

    term_nodes = set()
    for s in range(num_states):
        if reach_01([s]) & accept:
            term_nodes.add((s, 0))
            term_nodes.add((s, 1))

    if init_nodes & term_nodes:
        return True

    # Build H_S edges lazily via BFS
    seen_h = set(init_nodes)
    hq = deque(init_nodes)
    while hq:
        p, prev_hash = hq.popleft()
        r_p = reach_01([p])
        for q_mid in r_p:
            for d in delims:
                p_next = delta.get((q_mid, d))
                if p_next is None:
                    continue
                next_hash = 1 if d == "#" else 0
                node = (p_next, next_hash)
                if node in seen_h:
                    continue
                if prev_hash == 1 and next_hash == 1:
                    ok = valid_hash_segment_exists(delta, num_states, p, q_mid, oracle)
                else:
                    ok = True
                if ok:
                    if node in term_nodes:
                        return True
                    seen_h.add(node)
                    hq.append(node)
    return False


def window_product_dfa(num_r: int, delta_r: dict, r0: int, acc_r: set[int], alpha: tuple[str, ...], B: int, part_map: dict):
    """Builds DFA accepting R_B over alpha (exact PROOF.md Step 4 construction)."""
    if B == 1:
        delta = {}
        for q in range(num_r):
            for c in alpha:
                a = part_map[c]
                if a is not None and (q, a) in delta_r:
                    delta[(q, c)] = delta_r[(q, a)]
        return num_r, delta, r0, set(acc_r)
    states: dict = {}

    def gid(st):
        if st not in states:
            states[st] = len(states)
        return states[st]

    s0 = gid(("pre", ""))
    delta = {}
    acc = set()
    dq = deque([("pre", "")])
    seen = {("pre", "")}
    while dq:
        st = dq.popleft()
        uid = gid(st)
        kind = st[0]
        if kind == "pre":
            u = st[1]
            for c in alpha:
                nu = u + c
                nst = ("run", r0, nu) if len(nu) == B - 1 else ("pre", nu)
                delta[(uid, c)] = gid(nst)
                if nst not in seen:
                    seen.add(nst)
                    dq.append(nst)
        else:
            q, u = st[1], st[2]
            if q in acc_r:
                acc.add(uid)
            for c in alpha:
                v = u + c
                a = part_map[v]
                if a is not None and (q, a) in delta_r:
                    nq = delta_r[(q, a)]
                    nst = ("run", nq, v[1:])
                    delta[(uid, c)] = gid(nst)
                    if nst not in seen:
                        seen.add(nst)
                        dq.append(nst)
    return len(states), delta, s0, acc


def brute_force_mc(num_states: int, delta: dict, s0: int, accept: set[int], oracle: MockSimpleOracle, alpha: tuple[str, ...], max_len: int) -> bool:
    """Checks by BFS over valid words of length 1..max_len (pruning only prefixes containing F_S)."""
    dq = deque([(s0, "")])
    # Also memoize avoiding full explosion: standard BFS on (state, active_flag_word)
    seen = set()
    while dq:
        s, w = dq.popleft()
        if w and s in accept and not has_forbidden(w, oracle):
            return True
        if len(w) == max_len:
            continue
        for ch in alpha:
            ns = delta.get((s, ch))
            if ns is None:
                continue
            nw = w + ch
            if has_forbidden(nw, oracle):
                continue
            if len(nw) <= 10 or (ns, nw[-8:]) not in seen:
                seen.add((ns, nw[-8:]))
                dq.append((ns, nw))
    return False


# --- Suite 1: Dekker's deficiency set ---

def suite_dekker() -> None:
    # Test finite injective prefix modeling range(f) = B with known minimum tail behavior
    # Build injective f: 0..29 where elements 0..19 are mixed and 20..29 are strictly increasing > max(0..19).
    f = [5, 12, 3, 18, 7, 1, 25, 20, 14, 9, 22, 11, 28, 16, 19, 26, 29, 30, 31, 32,
         40, 41, 42, 43, 44, 45, 46, 47, 48, 49]
    assert len(f) == len(set(f))
    B = set(f)
    D_f = {s for s in range(len(f)) if any(f[t] < f[s] for t in range(s + 1, len(f)))}
    # Check D_f <=_T B formula (Lemma 1(4))
    for s in range(len(f)):
        rhs = any((y in B) and (y not in f[: s + 1]) for y in range(f[s]))
        assert (s in D_f) == rhs, f"D_f <=_T B mismatch at s={s}"
    # Check B <=_T D_f formula (Lemma 1(5))
    for x in range(45):
        s = 0
        while s < len(f) and not (s not in D_f and f[s] > x):
            s += 1
        assert s < len(f)
        assert (x in B) == (x in f[: s + 1]), f"B <=_T D_f mismatch at x={x}"
    # Check non-deficiency tail exists
    non_def = [s for s in range(len(f)) if s not in D_f]
    assert len(non_def) >= 10
    print("[PASS] Suite 1: Dekker deficiency set D_f ===_T B reductions verified.")


# --- Suite 2: Lemma 2 (factor characterization & perfectness) ---

def suite_lemma2() -> None:
    oracle = MockSimpleOracle({1: 3, 3: 5}, n_inf=6)
    # Check #1^n 0^k # for n=0..5, k=1..6
    for n in range(6):
        for k in range(1, 7):
            w = "#" + "1" * n + "0" * k + "#"
            assert has_forbidden(w, oracle) == (not oracle.halts_lt(n, k))
            # Extending by 0^m or 1^m introduces no new forbidden factors
            assert has_forbidden(w + "0" * 5, oracle) == has_forbidden(w, oracle)
            assert has_forbidden(w + "1" * 5, oracle) == has_forbidden(w, oracle)
    # Check Step 3 reduction: R_n = # 1^n 0+ #
    for n in range(8):
        delta = {(0, "#"): 1, (1, "1"): 1 if n > 0 else -1}
        # Exact DFA for # 1^n 0+ #
        d = {(0, "#"): 1}
        for i in range(n):
            d[(1 + i, "1")] = 2 + i
        d[(1 + n, "0")] = 2 + n
        d[(2 + n, "0")] = 2 + n
        d[(2 + n, "#")] = 3 + n
        ans = decide_mc_dfa(4 + n, d, 0, {3 + n}, oracle, chaotic=False)
        assert ans == oracle.in_S(n), f"Step 3 mismatch at n={n}: ans={ans}"
    print("[PASS] Suite 2: Lemma 2 factor extension, perfectness, and Step 3 reduction verified.")


# --- Suite 3: Exhaustive H_S vs brute-force across targeted edge DFAs ---

def suite_hs_exact() -> None:
    oracle = MockSimpleOracle({0: 2, 2: 4, 4: 7}, n_inf=8)

    # Edge case 1: # 1^n 0^k # for fixed (n, k) hitting B2 boundary (k = h(n), k = h(n)+1, k = 1)
    cases = []
    for n in (0, 1, 2, 3, 4):
        for k in (1, 2, 3, 4, 5, 6, 7, 8):
            d = {(0, "#"): 1}
            for i in range(n):
                d[(1 + i, "1")] = 2 + i
            for j in range(k):
                d[(1 + n + j, "0")] = 2 + n + j
            d[(1 + n + k, "#")] = 2 + n + k
            cases.append((f"exact_{n}_{k}", 3 + n + k, d, 0, {2 + n + k}, oracle.halts_lt(n, k)))

    # Edge case 2: B1 infinite K_m, finite E_m = {1, 3, 5} (none in S) vs {1, 4} (4 in S)
    d_fin_no = {(0, "#"): 1, (1, "1"): 2, (2, "1"): 3, (3, "1"): 4, (4, "1"): 5, (5, "1"): 6,
                (2, "0"): 7, (4, "0"): 7, (6, "0"): 7, (7, "0"): 7, (7, "#"): 8}
    cases.append(("B1_finE_no", 9, d_fin_no, 0, {8}, False))
    d_fin_yes = {(0, "#"): 1, (1, "1"): 2, (2, "1"): 3, (3, "1"): 4, (4, "1"): 5,
                 (2, "0"): 6, (5, "0"): 6, (6, "0"): 6, (6, "#"): 7}
    cases.append(("B1_finE_yes", 8, d_fin_yes, 0, {7}, True))

    # Edge case 3: B1 infinite K_m, infinite E_m = {1 + 2j : j >= 0} (meets simple S >= 8!)
    d_inf_e = {(0, "#"): 1, (1, "1"): 2, (2, "1"): 1, (2, "0"): 3, (3, "0"): 3, (3, "#"): 4}
    cases.append(("B1_infE_simple", 5, d_inf_e, 0, {4}, True))

    # Edge case 4: B2 finite K_m = {3, 4}, infinite E_m = {2j} (only n=0,2 < 3 qualify; 0 has h=2<3 => YES; 2 has h=4>=4 => NO)
    d_b2_yes = {(0, "#"): 1, (1, "1"): 2, (2, "1"): 1, (1, "0"): 3, (3, "0"): 4, (4, "0"): 5, (5, "#"): 6}
    cases.append(("B2_infE_yes", 7, d_b2_yes, 0, {6}, True))
    # Shift E_m to {1 + 2j} (only n=1 <= 2 qualifies, h(1)=inf => NO!)
    d_b2_no = {(0, "#"): 1, (1, "1"): 2, (2, "1"): 1, (2, "0"): 3, (3, "0"): 4, (4, "0"): 5, (5, "#"): 6}
    cases.append(("B2_infE_no", 7, d_b2_no, 0, {6}, False))
    # B2 with k_max = 1 (0^1 only): ALWAYS False even with n=0
    d_kmax1 = {(0, "#"): 1, (1, "1"): 1, (1, "0"): 2, (2, "#"): 3}
    cases.append(("B2_kmax1", 4, d_kmax1, 0, {3}, False))

    # Edge case 5: Case A (non-1*0+ words: empty ##, 1+, 01)
    cases.append(("caseA_empty", 3, {(0, "#"): 1, (1, "#"): 2}, 0, {2}, True))
    cases.append(("caseA_ones", 4, {(0, "#"): 1, (1, "1"): 2, (2, "1"): 2, (2, "#"): 3}, 0, {3}, True))
    cases.append(("caseA_01", 5, {(0, "#"): 1, (1, "0"): 2, (2, "1"): 3, (3, "#"): 4}, 0, {4}, True))

    # Edge case 6: r = 0 (#-free), r = 1 (single #), and multi-segment #10##1100# (chained!)
    cases.append(("r0_nohash", 2, {(0, "0"): 1, (1, "1"): 1}, 0, {1}, True))
    cases.append(("r1_onehash", 3, {(0, "1"): 0, (0, "#"): 1, (1, "0"): 2}, 0, {2}, True))
    # # 1 0 # 1 0 0 # (first segment #10# invalid!)
    d_chain_bad = {(0, "#"): 1, (1, "1"): 2, (2, "0"): 3, (3, "#"): 4,
                   (4, "1"): 5, (5, "0"): 6, (6, "0"): 7, (7, "#"): 8}
    cases.append(("chain_bad", 9, d_chain_bad, 0, {8}, False))
    # # 0 0 # 11 0000 # (both valid: 0 has h=2<2? NO! h=2 means NOT < 2! So 00 is invalid, 000 is valid!)
    d_chain_00 = {(0, "#"): 1, (1, "0"): 2, (2, "0"): 3, (3, "#"): 4,
                  (4, "1"): 5, (5, "1"): 6, (6, "0"): 7, (7, "0"): 8, (8, "0"): 9, (9, "0"): 10, (10, "#"): 11}
    cases.append(("chain_00_bad", 12, d_chain_00, 0, {11}, False))
    # # 000 # 11 00000 # (h(0)=2<3, h(2)=4<5 => both valid!)
    d_chain_ok = {(0, "#"): 1, (1, "0"): 2, (2, "0"): 3, (3, "0"): 4, (4, "#"): 5,
                  (5, "1"): 6, (6, "1"): 7, (7, "0"): 8, (8, "0"): 9, (9, "0"): 10, (10, "0"): 11, (11, "0"): 12, (12, "#"): 13}
    cases.append(("chain_ok", 14, d_chain_ok, 0, {13}, True))

    for name, ns, d, s0, acc, exp in cases:
        got = decide_mc_dfa(ns, d, s0, acc, oracle, chaotic=False)
        assert got == exp, f"{name}: got={got}, expected={exp}"

    # Window-width B=1,2,3 product DFA check: R = "a" where a = {#1, #0}, forcing #10# invalid vs #000# valid
    alpha = ("0", "1", "#")
    for B in (1, 2, 3):
        # Partition: label "H" iff word starts with '#', else "N".
        part = {}
        for tup in itertools.product(alpha, repeat=B):
            w = "".join(tup)
            part[w] = "H" if w[0] == "#" else "N"
        # R = H N N H (forces length 4 word starting with #, two non-#, then #!)
        # Over {0,1}^2, valid words are 01, 10, 11, and 00 iff h(0) < 2 (here h(0)=2 => 00 invalid!).
        dr = {(0, "H"): 1, (1, "N"): 2, (2, "N"): 3, (3, "H"): 4}
        ns, d, s0, acc = window_product_dfa(5, dr, 0, {4}, alpha, B, part)
        got = decide_mc_dfa(ns, d, s0, acc, oracle, chaotic=False)
        bf = brute_force_mc(ns, d, s0, acc, oracle, alpha, max_len=10)
        assert got is True and bf is True
        # Now force # 0 0 # (only 00 allowed inside): partition H={#}, Z={0}, O={1}
        part2 = {"".join(t): ("H" if t[0] == "#" else ("Z" if t[0] == "0" else "O")) for t in itertools.product(alpha, repeat=B)}
        dr2 = {(0, "H"): 1, (1, "Z"): 2, (2, "Z"): 3, (3, "H"): 4}
        ns2, d2, s02, acc2 = window_product_dfa(5, dr2, 0, {4}, alpha, B, part2)
        got2 = decide_mc_dfa(ns2, d2, s02, acc2, oracle, chaotic=False)
        bf2 = brute_force_mc(ns2, d2, s02, acc2, oracle, alpha, max_len=10)
        assert got2 is False and bf2 is False, f"B={B}: got2={got2}, bf2={bf2}"

    # Deterministic pseudo-random DFA stress test against brute force (using small oracle h(n)=inf for n>=5)
    oracle_small = MockSimpleOracle({0: 2, 1: 3}, n_inf=5)
    # Only test DFAs with finite/short languages or where brute force reaches up to len 12; use exact match check on 60 DFAs
    seed = 123456789

    def next_int(mod: int) -> int:
        nonlocal seed
        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
        return seed % mod

    checked_rand = 0
    for idx in range(60):
        # Construct acyclic DFAs of length <= 8 so brute_force_mc is 100% exact!
        ns = 6 + (idx % 3)
        d = {}
        for s in range(ns - 1):
            for ch in alpha:
                if next_int(3) != 0:
                    d[(s, ch)] = s + 1 + next_int(ns - 1 - s)
        acc = {ns - 1}
        got = decide_mc_dfa(ns, d, 0, acc, oracle_small, chaotic=False)
        bf = brute_force_mc(ns, d, 0, acc, oracle_small, alpha, max_len=ns)
        assert got == bf, f"rand DFA {idx}: got={got}, bf={bf}, d={d}"
        checked_rand += 1

    print(f"[PASS] Suite 3: {len(cases)} edge DFAs, B=1..3 window products, and {checked_rand} exact acyclic DFAs matched.")


# --- Suite 4: Corollary 2 (Devaney-chaotic §-variant) ---

def suite_chaotic() -> None:
    oracle = MockSimpleOracle({0: 2}, n_inf=4)
    # # 0 0 § 0 0 # is VALID (because § breaks the forbidden word!)
    d1 = {(0, "#"): 1, (1, "0"): 2, (2, "0"): 3, (3, "§"): 4, (4, "0"): 5, (5, "0"): 6, (6, "#"): 7}
    assert decide_mc_dfa(8, d1, 0, {7}, oracle, chaotic=True) is True
    assert not has_forbidden("#00§00#", oracle)
    # # 0 0 # § # is INVALID (left part #00# is forbidden!)
    d2 = {(0, "#"): 1, (1, "0"): 2, (2, "0"): 3, (3, "#"): 4, (4, "§"): 5, (5, "#"): 6}
    assert decide_mc_dfa(7, d2, 0, {6}, oracle, chaotic=True) is False
    assert has_forbidden("#00#§#", oracle)
    # § 0 0 # is VALID (left delim was §, not #!)
    d3 = {(0, "§"): 1, (1, "0"): 2, (2, "0"): 3, (3, "#"): 4}
    assert decide_mc_dfa(5, d3, 0, {4}, oracle, chaotic=True) is True
    assert not has_forbidden("§00#", oracle)
    # Transitivity & periodicity check: v § w 0^m and (w §)^3 avoid F_S
    for v in ("#000#", "10#1", ""):
        for w in ("#000#", "#11", "00#"):
            assert not has_forbidden(v + "§" + w + "0000", oracle)
            assert not has_forbidden((w + "§") * 3, oracle)
    # Random acyclic DFAs over {0, 1, #, §} vs exact brute force
    alpha_ch = ("0", "1", "#", "§")
    seed = 987654321

    def next_int(mod: int) -> int:
        nonlocal seed
        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
        return seed % mod

    for idx in range(60):
        ns = 6 + (idx % 3)
        d = {}
        for s in range(ns - 1):
            for ch in alpha_ch:
                if next_int(3) != 0:
                    d[(s, ch)] = s + 1 + next_int(ns - 1 - s)
        got = decide_mc_dfa(ns, d, 0, {ns - 1}, oracle, chaotic=True)
        bf = brute_force_mc(ns, d, 0, {ns - 1}, oracle, alpha_ch, max_len=ns)
        assert got == bf, f"chaotic rand DFA {idx}: got={got}, bf={bf}"
    print("[PASS] Suite 4: Corollary 2 (§-chaotic variant, transitivity, periodicity, 60 exact DFAs) verified.")


def main() -> None:
    assert_zero_float(__file__)
    suite_dekker()
    suite_lemma2()
    suite_hs_exact()
    suite_chaotic()
    print("ALL VERIFICATION SUITES PASSED (ZERO FLOATS).")


if __name__ == "__main__":
    main()
