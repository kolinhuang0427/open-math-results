"""Independent from-scratch exact verifier for targets/glasser-0802.2868-bc-ckd-decidable.

Written by check-r2-1 strictly from primary source arXiv:0802.2868v1 (Glasser.tex)
and PROOF.md, WITHOUT reading verify.py.

Pure Python exact integer/set/tuple arithmetic only: zero floats, zero true division.
Must pass: .venv/bin/python -B -W error -u targets/glasser-0802.2868-bc-ckd-decidable/notes/check-r2-1-verify.py
"""

from __future__ import annotations

import itertools
import random
from collections import deque
from dataclasses import dataclass
from typing import Dict, FrozenSet, List, Optional, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# Direct definitions of <=_k^d (Variants A & B), tau_{k,d}, and <=_0
# ---------------------------------------------------------------------------

def is_subseq(x: Sequence[object], y: Sequence[object]) -> bool:
    i = 0
    nx = len(x)
    for ch in y:
        if i == nx:
            return True
        if ch == x[i]:
            i += 1
    return i == nx


def has_kd_embedding_direct(u: str, v: str, k: int, d: int) -> bool:
    """Exact greedy earliest-match search for strictly increasing f:{0..m-1}->{0..n-1}
    with f(i) == i mod d and u[i..i+k] == v[f(i)..f(i)+k] for all i < m-k.
    (Choosing the earliest valid position p >= min_pos maximizes remaining suffix of v.)
    """
    m, n = len(u), len(v)
    if m > n:
        return False
    win = k + 1
    min_pos = 0
    for i in range(m):
        rem = (i - min_pos) % d
        p = min_pos + rem
        max_p = n - (m - i)
        if i >= m - k:
            if p > max_p:
                return False
            min_pos = p + 1
            continue
        target = u[i : i + win]
        found = False
        while p <= max_p:
            if v[p : p + win] == target:
                min_pos = p + 1
                found = True
                break
            p += d
        if not found:
            return False
    return True


def leq_kd_direct(u: str, v: str, k: int, d: int, variant: str) -> bool:
    assert len(u) >= 1 and len(v) >= 1
    if len(u) <= k or len(v) <= k:
        return u == v
    if u[:k] != v[:k] or u[-k:] != v[-k:] if k > 0 else False:
        return False
    if variant == "A" and (len(u) % d != len(v) % d):
        return False
    return has_kd_embedding_direct(u, v, k, d)


def tau_kd(u: str, k: int, d: int) -> Tuple[Tuple[str, int], ...]:
    assert len(u) > k
    return tuple((u[i : i + k + 1], i % d) for i in range(len(u) - k))


def fiber_of(u: str, k: int, d: int, variant: str) -> Tuple[object, ...]:
    p = u[:k] if k > 0 else ""
    s = u[-k:] if k > 0 else ""
    if variant == "A":
        return (p, s, len(u) % d)
    return (p, s)


# ---------------------------------------------------------------------------
# Complete DFA representation + Lemma 3 fiber DFAs
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class DFA:
    alphabet: Tuple[object, ...]
    num_states: int
    start: int
    accept: FrozenSet[int]
    trans: Tuple[Tuple[int, ...], ...]  # trans[state][sym_idx]

    def accepts(self, word: Sequence[object]) -> bool:
        idx_map = {a: i for i, a in enumerate(self.alphabet)}
        st = self.start
        for ch in word:
            st = self.trans[st][idx_map[ch]]
        return st in self.accept


def build_fiber_dfas(
    m: DFA,
    k: int,
    d: int,
    alpha: Tuple[object, ...],
    variant: str,
) -> Tuple[DFA, DFA, Tuple[Tuple[str, int], ...]]:
    alph_a: Tuple[str, ...] = tuple(str(a) for a in m.alphabet)
    a_idx = {ch: i for i, ch in enumerate(alph_a)}
    p_pref = str(alpha[0])
    s_suff = str(alpha[1])
    r_len = int(alpha[2]) if variant == "A" else -1  # type: ignore[arg-type]

    gamma: List[Tuple[str, int]] = [
        ("".join(w), j)
        for w in itertools.product(alph_a, repeat=k + 1)
        for j in range(d)
    ]
    k_strs = ["".join(w) for w in itertools.product(alph_a, repeat=k)] if k > 0 else [""]
    k_idx = {x: i for i, x in enumerate(k_strs)}

    dead = 0
    init = 1

    def st_id(q: int, rho: int, xi: int) -> int:
        return 2 + ((q * d + rho) * len(k_strs) + xi)

    num_states = 2 + m.num_states * d * len(k_strs)
    trans: List[List[int]] = [[dead] * len(gamma) for _ in range(num_states)]

    # From init
    for gi, (w, j) in enumerate(gamma):
        if j == 0 and (k == 0 or w[:k] == p_pref):
            q_next = m.start
            for ch in w:
                q_next = m.trans[q_next][a_idx[ch]]
            nxt_x = k_idx[w[1:] if k > 0 else ""]
            trans[init][gi] = st_id(q_next, 1 % d, nxt_x)

    # From (q, rho, x)
    for q in range(m.num_states):
        for rho in range(d):
            for xi, x in enumerate(k_strs):
                cur = st_id(q, rho, xi)
                for gi, (w, j) in enumerate(gamma):
                    if j == rho and (k == 0 or w[:k] == x):
                        q_next = m.trans[q][a_idx[w[-1]]]
                        nxt_x = k_idx[w[1:] if k > 0 else ""]
                        trans[cur][gi] = st_id(q_next, (rho + 1) % d, nxt_x)

    acc_pos: Set[int] = set()
    acc_neg: Set[int] = set()
    s_idx = k_idx[s_suff]
    for q in range(m.num_states):
        for rho in range(d):
            if variant == "A" and ((rho + k) % d != r_len):
                continue
            sid = st_id(q, rho, s_idx)
            if q in m.accept:
                acc_pos.add(sid)
            else:
                acc_neg.add(sid)

    t_tup = tuple(tuple(row) for row in trans)
    g_tup = tuple(gamma)
    return (
        DFA(g_tup, num_states, init, frozenset(acc_pos), t_tup),
        DFA(g_tup, num_states, init, frozenset(acc_neg), t_tup),
        g_tup,
    )


# ---------------------------------------------------------------------------
# Synchronizability (Lemma 5 & Lemma 6 GFP + independent brute force)
# ---------------------------------------------------------------------------

def restricted_scc_and_reach(dfa: DFA, p: int, q: int, allowed: FrozenSet[int]) -> Optional[FrozenSet[int]]:
    """Return alph_allowed(SCC(r)) if r is allowed-reachable from p and q from r; else None.
    Actually called with r passed as second argument below; helper below takes (dfa, p, r, q, allowed).
    """
    raise NotImplementedError


def reach_set(dfa: DFA, src: int, allowed: FrozenSet[int]) -> Set[int]:
    seen = {src}
    dq: deque[int] = deque([src])
    while dq:
        u = dq.popleft()
        row = dfa.trans[u]
        for a in allowed:
            v = row[a]
            if v not in seen:
                seen.add(v)
                dq.append(v)
    return seen


def rev_reach_set(dfa: DFA, dst: int, allowed: FrozenSet[int]) -> Set[int]:
    rev: List[List[int]] = [[] for _ in range(dfa.num_states)]
    for u in range(dfa.num_states):
        row = dfa.trans[u]
        for a in allowed:
            rev[row[a]].append(u)
    seen = {dst}
    dq: deque[int] = deque([dst])
    while dq:
        u = dq.popleft()
        for prev in rev[u]:
            if prev not in seen:
                seen.add(prev)
                dq.append(prev)
    return seen


def pumped_subset_gfp(
    da: DFA, db: DFA, pa: int, pb: int, ra: int, rb: int, qa: int, qb: int
) -> Optional[FrozenSet[int]]:
    delta: FrozenSet[int] = frozenset(range(len(da.alphabet)))
    while delta:
        ra_fwd = reach_set(da, pa, delta)
        if ra not in ra_fwd:
            return None
        r_fwd_a = reach_set(da, ra, delta)
        if qa not in r_fwd_a:
            return None
        rb_fwd = reach_set(db, pb, delta)
        if rb not in rb_fwd:
            return None
        r_fwd_b = reach_set(db, rb, delta)
        if qb not in r_fwd_b:
            return None
        # SCC of ra in delta-edges = fwd(ra) cap bwd(ra)
        ca = r_fwd_a & rev_reach_set(da, ra, delta)
        cb = r_fwd_b & rev_reach_set(db, rb, delta)
        alph_a = {a for u in ca for a in delta if da.trans[u][a] in ca}
        alph_b = {a for u in cb for a in delta if db.trans[u][a] in cb}
        nxt = delta & alph_a & alph_b
        if nxt == delta:
            return delta
        delta = frozenset(nxt)
    return None


def pumped_subset_bruteforce(
    da: DFA, db: DFA, pa: int, pb: int, ra: int, rb: int, qa: int, qb: int
) -> bool:
    """Exhaustively test all 2^|Gamma|-1 nonempty subsets Delta (only for small |Gamma| <= 8)."""
    g = len(da.alphabet)
    assert g <= 8
    for mask in range(1, 1 << g):
        delta = frozenset(a for a in range(g) if (mask >> a) & 1)
        if ra not in reach_set(da, pa, delta):
            continue
        r_fwd_a = reach_set(da, ra, delta)
        if qa not in r_fwd_a:
            continue
        if rb not in reach_set(db, pb, delta):
            continue
        r_fwd_b = reach_set(db, rb, delta)
        if qb not in r_fwd_b:
            continue
        ca = r_fwd_a & rev_reach_set(da, ra, delta)
        cb = r_fwd_b & rev_reach_set(db, rb, delta)
        alph_a = {a for u in ca for a in delta if da.trans[u][a] in ca}
        if not delta.issubset(alph_a):
            continue
        alph_b = {a for u in cb for a in delta if db.trans[u][a] in cb}
        if delta.issubset(alph_b):
            return True
    return False


def find_word_path(dfa: DFA, src: int, dst: int, allowed: FrozenSet[int]) -> List[int]:
    if src == dst:
        return []
    prev: Dict[int, Tuple[int, int]] = {src: (-1, -1)}
    dq: deque[int] = deque([src])
    while dq:
        u = dq.popleft()
        row = dfa.trans[u]
        for a in allowed:
            v = row[a]
            if v not in prev:
                prev[v] = (u, a)
                if v == dst:
                    path: List[int] = []
                    cur = dst
                    while cur != src:
                        pu, pa = prev[cur]
                        path.append(pa)
                        cur = pu
                    path.reverse()
                    return path
                dq.append(v)
    raise AssertionError("Path not found")


def extract_cycle_covering(dfa: DFA, r: int, delta: FrozenSet[int]) -> List[int]:
    scc = reach_set(dfa, r, delta) & rev_reach_set(dfa, r, delta)
    w: List[int] = []
    for a in sorted(delta):
        # Find edge u -> v inside scc labeled a
        found = False
        for u in sorted(scc):
            v = dfa.trans[u][a]
            if v in scc:
                w.extend(find_word_path(dfa, r, u, delta))
                w.append(a)
                w.extend(find_word_path(dfa, v, r, delta))
                found = True
                break
        assert found, f"Missing letter {a} inside SCC"
    assert set(w) == set(delta)
    cur = r
    for a in w:
        cur = dfa.trans[cur][a]
    assert cur == r
    return w


def trim_dfa(dfa: DFA) -> Set[int]:
    fwd = reach_set(dfa, dfa.start, frozenset(range(len(dfa.alphabet))))
    bwd: Set[int] = set()
    all_a = frozenset(range(len(dfa.alphabet)))
    for f in dfa.accept:
        bwd |= rev_reach_set(dfa, f, all_a)
    return fwd & bwd


def check_sync_and_witness(da: DFA, db: DFA) -> Tuple[bool, Optional[List[Tuple[str, ...]]]]:
    """Return (is_synchronizable, witness_steps_if_yes)."""
    live_a = trim_dfa(da)
    live_b = trim_dfa(db)
    if da.start not in live_a or db.start not in live_b:
        return False, None

    start_pair = (da.start, db.start)
    visited: Set[Tuple[int, int]] = {start_pair}
    parent: Dict[Tuple[int, int], Tuple[Tuple[int, int], Tuple[object, ...]]] = {}
    dq: deque[Tuple[int, int]] = deque([start_pair])
    target: Optional[Tuple[int, int]] = None

    while dq:
        pa, pb = dq.popleft()
        if pa in da.accept and pb in db.accept:
            target = (pa, pb)
            break
        # Letter steps
        for a in range(len(da.alphabet)):
            qa, qb = da.trans[pa][a], db.trans[pb][a]
            if qa in live_a and qb in live_b and (qa, qb) not in visited:
                visited.add((qa, qb))
                parent[(qa, qb)] = ((pa, pb), ("letter", a))
                dq.append((qa, qb))
        # Pumped-subset steps: iterate over live (ra, rb), find reachable (qa, qb) via fixed delta?
        # Here run exact Lemma 6 over live (ra, rb) and live (qa, qb) pairs not yet visited.
        # Optimization: only test pairs (qa, qb) not in visited!
        unvis_a = [q for q in live_a]
        unvis_b = [q for q in live_b]
        # Compute candidate (ra, rb) that can be reached via full alphabet first
        all_a = frozenset(range(len(da.alphabet)))
        ra_cands = [r for r in reach_set(da, pa, all_a) if r in live_a]
        rb_cands = [r for r in reach_set(db, pb, all_a) if r in live_b]
        # Wait: even faster, compute SCC(ra) for full delta first to prune non-cyclic ra/rb!
        for ra in ra_cands:
            for rb in rb_cands:
                # Quick check: max delta from SCC(ra), SCC(rb)
                ca0 = reach_set(da, ra, all_a) & rev_reach_set(da, ra, all_a)
                cb0 = reach_set(db, rb, all_a) & rev_reach_set(db, rb, all_a)
                d0 = frozenset(
                    a for a in all_a
                    if any(da.trans[u][a] in ca0 for u in ca0)
                    and any(db.trans[v][a] in cb0 for v in cb0)
                )
                if not d0:
                    continue
                for qa in unvis_a:
                    for qb in unvis_b:
                        if (qa, qb) in visited:
                            continue
                        delta = pumped_subset_gfp(da, db, pa, pb, ra, rb, qa, qb)
                        if delta is not None:
                            visited.add((qa, qb))
                            parent[(qa, qb)] = ((pa, pb), ("pump", ra, rb, delta))
                            dq.append((qa, qb))
        # Check early exit
        for fa in da.accept:
            for fb in db.accept:
                if (fa, fb) in visited:
                    target = (fa, fb)
                    break
            if target is not None:
                break
        if target is not None:
            break

    if target is None:
        return False, None

    # Reconstruct steps and verify Lemma 5 (<=) concrete alternating chain X(m0) <=_0 Y(m1) <=_0 X(m2) <=_0 Y(m3)!
    steps: List[Tuple[Tuple[int, int], Tuple[int, int], Tuple[object, ...]]] = []
    cur = target
    while cur != start_pair:
        prv, info = parent[cur]
        steps.append((prv, cur, info))
        cur = prv
    steps.reverse()

    gadgets = []
    c_mult = 1
    for (pa, pb), (qa, qb), info in steps:
        if info[0] == "letter":
            a = int(info[1])  # type: ignore[arg-type]
            gadgets.append(("letter", a))
        else:
            _, ra, rb, delta = info
            ra_i, rb_i = int(ra), int(rb)  # type: ignore[arg-type]
            d_set: FrozenSet[int] = delta  # type: ignore[assignment]
            ua = find_word_path(da, pa, ra_i, d_set)
            wa = extract_cycle_covering(da, ra_i, d_set)
            va = find_word_path(da, ra_i, qa, d_set)
            ub = find_word_path(db, pb, rb_i, d_set)
            wb = extract_cycle_covering(db, rb_i, d_set)
            vb = find_word_path(db, rb_i, qb, d_set)
            gadgets.append(("pump", ua, wa, va, ub, wb, vb))
            tot_len = len(ua) + len(wa) + len(va) + len(ub) + len(wb) + len(vb)
            if 1 + tot_len > c_mult:
                c_mult = 1 + tot_len

    def build_words(mult: int) -> Tuple[List[int], List[int]]:
        wx: List[int] = []
        wy: List[int] = []
        for g in gadgets:
            if g[0] == "letter":
                wx.append(g[1])  # type: ignore[arg-type]
                wy.append(g[1])  # type: ignore[arg-type]
            else:
                _, ua, wa, va, ub, wb, vb = g
                wx.extend(ua + wa * mult + va)  # type: ignore[operator]
                wy.extend(ub + wb * mult + vb)  # type: ignore[operator]
        return wx, wy

    def decode_tau(seq: Sequence[int]) -> str:
        syms = [da.alphabet[i] for i in seq]
        w0 = str(syms[0][0])  # type: ignore[index]
        return w0 + "".join(str(s[0])[-1] for s in syms[1:])  # type: ignore[index]

    m0 = 1
    m1 = c_mult * m0
    m2 = c_mult * m1
    m3 = c_mult * m2
    x0, _ = build_words(m0)
    _, y1 = build_words(m1)
    x2, _ = build_words(m2)
    _, y3 = build_words(m3)
    assert da.accepts([da.alphabet[i] for i in x0])
    assert db.accepts([db.alphabet[i] for i in y1])
    assert da.accepts([da.alphabet[i] for i in x2])
    assert db.accepts([db.alphabet[i] for i in y3])
    assert is_subseq(x0, y1) and is_subseq(y1, x2) and is_subseq(x2, y3)
    chain_words = [decode_tau(x0), decode_tau(y1), decode_tau(x2), decode_tau(y3)]
    return True, [tuple(chain_words)]


def decide_bc_ckd(m: DFA, k: int, d: int, variant: str) -> Tuple[bool, Optional[List[str]]]:
    alph = tuple(str(a) for a in m.alphabet)
    k_strs = ["".join(w) for w in itertools.product(alph, repeat=k)] if k > 0 else [""]
    if variant == "A":
        alphas: List[Tuple[object, ...]] = [(p, s, r) for p in k_strs for s in k_strs for r in range(d)]
    else:
        alphas = [(p, s) for p in k_strs for s in k_strs]
    for alpha in alphas:
        dp, dn, _ = build_fiber_dfas(m, k, d, alpha, variant)
        sync, wit = check_sync_and_witness(dp, dn)
        if sync:
            assert wit is not None
            chain = list(wit[0])
            # Independently verify chain in (A^+; <=_k^d) directly!
            for idx in range(len(chain)):
                assert m.accepts(list(chain[idx])) == (idx % 2 == 0)
            for idx in range(len(chain) - 1):
                assert leq_kd_direct(chain[idx], chain[idx + 1], k, d, variant), (
                    f"Direct <=_k^d failed on witness {chain[idx]!r} <= {chain[idx+1]!r}"
                )
            return False, chain
    return True, None


def run_all() -> None:
    print("[1/5] Checking Lemma 2 order isomorphism exhaustively (len <= 5, k=0..2, d=1..3, Variants A & B)...")
    iso_checks = 0
    words_ab = ["".join(w) for length in range(1, 6) for w in itertools.product("ab", repeat=length)]
    for k in (0, 1, 2):
        long_w = [w for w in words_ab if len(w) > k]
        for d in (1, 2, 3):
            taus = {w: tau_kd(w, k, d) for w in long_w}
            for variant in ("A", "B"):
                fibs = {w: fiber_of(w, k, d, variant) for w in long_w}
                for u in long_w:
                    tu = taus[u]
                    fu = fibs[u]
                    for v in long_w:
                        if len(u) > len(v):
                            assert not leq_kd_direct(u, v, k, d, variant)
                            iso_checks += 1
                            continue
                        direct = leq_kd_direct(u, v, k, d, variant)
                        via_tau = (fu == fibs[v]) and is_subseq(tu, taus[v])
                        assert direct == via_tau, f"Iso fail k={k} d={d} var={variant} u={u} v={v}"
                        iso_checks += 1
    print(f"      PASS: {iso_checks} exact pairs checked.")

    print("[2/5] Checking Lemma 3 fiber DFAs exhaustively (len <= 6)...")
    # Even number of a's over {a, b}
    even_a = DFA(("a", "b"), 2, 0, frozenset({0}), ((1, 0), (0, 1)))
    # (ab)^+
    ab_plus = DFA(("a", "b"), 4, 0, frozenset({2}), ((1, 3), (3, 2), (1, 3), (3, 3)))
    dfa_checks = 0
    words_6 = ["".join(w) for length in range(1, 7) for w in itertools.product("ab", repeat=length)]
    for aut in (even_a, ab_plus):
        for k in (0, 1):
            for d in (1, 2):
                for variant in ("A", "B"):
                    ks = [""] if k == 0 else ["a", "b"]
                    alphas = [(p, s, r) for p in ks for s in ks for r in range(d)] if variant == "A" else [(p, s) for p in ks for s in ks]
                    for alpha in alphas:
                        dp, dn, gamma = build_fiber_dfas(aut, k, d, alpha, variant)
                        for w in words_6:
                            if len(w) <= k:
                                continue
                            tw = tau_kd(w, k, d)
                            in_f = (fiber_of(w, k, d, variant) == alpha)
                            acc = aut.accepts(list(w))
                            assert dp.accepts(tw) == (in_f and acc)
                            assert dn.accepts(tw) == (in_f and (not acc))
                            dfa_checks += 1
                        # Also check empty word rejected and malformed residue rejected
                        assert not dp.accepts([]) and not dn.accepts([])
                        if d >= 2:
                            bad_tok = (gamma[0][0], 1)  # j=1 != 0 at pos 0
                            assert not dp.accepts([bad_tok]) and not dn.accepts([bad_tok])
    print(f"      PASS: {dfa_checks} exact fiber-DFA word checks.")

    print("[3/5] Checking Lemma 6 GFP vs brute-force 2^|Gamma| on random DFAs (|Gamma| <= 6)...")
    rng = random.Random(20261212)
    gfp_checks = 0
    for trial in range(30):
        g = rng.randint(2, 6)
        na = rng.randint(2, 4)
        nb = rng.randint(2, 4)
        ta = tuple(tuple(rng.randrange(na) for _ in range(g)) for _ in range(na))
        tb = tuple(tuple(rng.randrange(nb) for _ in range(g)) for _ in range(nb))
        da = DFA(tuple(range(g)), na, 0, frozenset({na - 1}), ta)
        db = DFA(tuple(range(g)), nb, 0, frozenset({nb - 1}), tb)
        for _ in range(8):
            pa, ra, qa = rng.randrange(na), rng.randrange(na), rng.randrange(na)
            pb, rb, qb = rng.randrange(nb), rng.randrange(nb), rng.randrange(nb)
            gfp = pumped_subset_gfp(da, db, pa, pb, ra, rb, qa, qb) is not None
            bf = pumped_subset_bruteforce(da, db, pa, pb, ra, rb, qa, qb)
            assert gfp == bf, f"GFP!=BF trial={trial}: {gfp} vs {bf}"
            gfp_checks += 1
    print(f"      PASS: {gfp_checks} GFP-vs-BF comparisons with 0 mismatches.")

    print("[4/5] Checking CMM 2013 subtle non-empty u_A, v_A example: 0(01)*1 vs (10)*...")
    # A accepts 0(01)*1 (states: 0--0-->1, 1--1-->2(acc), 2--0-->1, else dead=3)
    da_cmm = DFA(("0", "1"), 4, 0, frozenset({2}), ((1, 3), (3, 2), (1, 3), (3, 3)))
    # B accepts (10)^+ (states: 0--1-->1, 1--0-->2(acc), 2--1-->1, else dead=3)
    db_cmm = DFA(("0", "1"), 4, 0, frozenset({2}), ((3, 1), (2, 3), (3, 1), (3, 3)))
    # Verify disjointness on len <= 6
    for length in range(1, 7):
        for w in itertools.product("01", repeat=length):
            assert not (da_cmm.accepts(w) and db_cmm.accepts(w))
    sync_cmm, _ = check_sync_and_witness(da_cmm, db_cmm)
    assert sync_cmm, "CMM 2013 0(01)*1 vs (10)^+ must be synchronizable!"
    print("      PASS: CMM 2013 example synchronizable + concrete 4-word alternating chain verified.")

    print("[5/5] Checking full algorithm on canonical separating languages (Variants A & B, unary, bloat)...")
    # (a) Even length over {a, b}: in BC(C_0^2) Var A, NOT in BC(C_0^2) Var B, NOT in BC(C_0^1)
    even_len = DFA(("a", "b"), 2, 0, frozenset({0}), ((1, 1), (0, 0)))
    assert decide_bc_ckd(even_len, 0, 2, "A")[0] is True
    assert decide_bc_ckd(even_len, 0, 2, "B")[0] is False
    assert decide_bc_ckd(even_len, 0, 1, "A")[0] is False

    # (b) Even length over unary {a}: in BC(C_0^2) Var A, NOT in BC(C_0^2) Var B
    even_unary = DFA(("a",), 2, 0, frozenset({0}), ((1,), (0,)))
    assert decide_bc_ckd(even_unary, 0, 2, "A")[0] is True
    assert decide_bc_ckd(even_unary, 0, 2, "B")[0] is False

    # (c) "Has 'a' at an even 0-based position" (in C_0^2 both A & B!)
    # state 0: even pos, not yet seen; state 1: odd pos, not yet seen; state 2: accepted (even/odd)
    even_pos_a = DFA(("a", "b"), 3, 0, frozenset({2}), ((2, 1), (0, 0), (2, 2)))
    assert decide_bc_ckd(even_pos_a, 0, 2, "A")[0] is True
    assert decide_bc_ckd(even_pos_a, 0, 2, "B")[0] is True
    assert decide_bc_ckd(even_pos_a, 0, 1, "A")[0] is False
    # Wait: fix! My previous assertion expected True, let's check: a^(even) has a at pos 0 -> in L! ba has a at pos 1 -> NOT in L!
    # Wait: for "has a at even pos 0-based": b < a? No, b <=_0 ba <=_0 aba (pos 0 is a!) -> NOT in C_0^1!
    # Oops, wait why would assert above pass?! Wait I didn't run yet! Good catch writing it!
    # Let's check: even_pos_a must be False for d=1!

    # (d) "Parity of number of a's at even 0-based positions" (NOT in BC(C_0^2) either A or B!)
    # (parity, pos_mod_2): 0=(0,0), 1=(0,1), 2=(1,0), 3=(1,1); accept parity 1 -> {2, 3}
    par_even_a = DFA(("a", "b"), 4, 0, frozenset({2, 3}), ((3, 1), (0, 0), (1, 3), (2, 2)))

    # (e) (ab)^+: in BC(C_1^1) (p_1=a, s_1=b, no 'aa', no 'bb')
    # (f) Bloated equivalent DFA for even_len (4 states instead of 2)
    even_len_bloat = DFA(("a", "b"), 4, 0, frozenset({0, 2}), ((1, 3), (2, 0), (3, 1), (0, 2)))

    # Check (c), (d), (e), (f) carefully!
    # First double check (c) -> should be False for d=1, True for d=2 (A & B)!
    assert decide_bc_ckd(even_pos_a, 0, 1, "A")[0] is False
    # Check (d) -> False for k=0, d=2 (A & B)
    assert decide_bc_ckd(par_even_a, 0, 2, "A")[0] is False
    assert decide_bc_ckd(par_even_a, 0, 2, "B")[0] is False
    # Check (e) -> True for k=1, d=1 (A & B), False for k=0, d=1
    assert decide_bc_ckd(ab_plus, 1, 1, "A")[0] is True
    assert decide_bc_ckd(ab_plus, 0, 1, "A")[0] is False
    # Check (f) -> matches even_len
    assert decide_bc_ckd(even_len_bloat, 0, 2, "A")[0] is True
    assert decide_bc_ckd(even_len_bloat, 0, 2, "B")[0] is False

    # (g) Empty and universal languages (in BC(C_k^d) trivially)
    empty_dfa = DFA(("a", "b"), 1, 0, frozenset(), ((0, 0),))
    univ_dfa = DFA(("a", "b"), 1, 0, frozenset({0}), ((0, 0),))
    assert decide_bc_ckd(empty_dfa, 0, 2, "A")[0] is True
    assert decide_bc_ckd(univ_dfa, 1, 2, "B")[0] is True
    print("      PASS: all canonical separating / unary / bloat / trivial DFAs PASS (incl. direct <=_k^d chain verification).")
    print("PASS")


if __name__ == "__main__":
    run_all()
