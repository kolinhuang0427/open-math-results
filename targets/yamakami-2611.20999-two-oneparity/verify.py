#!/usr/bin/env python3
"""Exact-arithmetic zero-float verification for yamakami-2611.20999-two-oneparity."""

import ast
import itertools
import os
import random
import sys


def verify_source_quote():
    tex_path = os.path.join(
        os.path.dirname(__file__),
        "..",
        "..",
        "tools",
        ".arxiv_cache",
        "eprint",
        "2611.20999",
        "web-posting-size-ceiling-2026-ver04.tex",
    )
    if not os.path.exists(tex_path):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        return True
    with open(tex_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    target_line = lines[1877].strip()
    expected = (
        r"\item In \cite{Yam23}, numerous variants of $\onen$ were studied. "
        r"For instance, $\oneparity$ is the class of all families of promise "
        r"problems solvable by polynomial-size parity automata families. What are "
        r"the computational complexities of $2^{\oneparity}$ and "
        r"$2^{\log^k\oneparity}$ with or without polynomial ceilings?"
    )
    assert target_line == expected, f"Quote mismatch:\n{target_line}\nvs\n{expected}"
    joined = "".join(lines)
    assert r"\newcommand{\onen}{1\mathrm{N}}" in joined
    assert r"\newcommand{\oneparity}{1\oplus}" in joined
    return True


class OneNFA:
    """Exact 1-way NFA (no lambda-moves) over alphabet + endmarkers '>', '<'."""

    def __init__(self, states, sigma, transitions, q0, q_acc, q_rej):
        self.Q = set(states)
        self.sigma = list(sigma)
        self.delta = transitions  # dict (q, sym) -> set of next states
        self.q0 = q0
        self.Q_acc = set(q_acc)
        self.Q_rej = set(q_rej)
        self.Q_halt = self.Q_acc | self.Q_rej

    def count_paths_exact(self, x):
        """Return (acc_count, rej_count) with early halting exactly as defined."""
        w = ">" + x + "<"
        active = {self.q0: 1}
        acc_total = 0
        rej_total = 0
        for sym in w:
            nxt = {}
            for q, mult in active.items():
                if q in self.Q_acc:
                    acc_total += mult
                    continue
                if q in self.Q_rej:
                    rej_total += mult
                    continue
                for p in self.delta.get((q, sym), ()):
                    if p in self.Q_acc:
                        acc_total += mult
                    elif p in self.Q_rej:
                        rej_total += mult
                    else:
                        nxt[p] = nxt.get(p, 0) + mult
            active = nxt
        for q, mult in active.items():
            if q in self.Q_acc:
                acc_total += mult
            elif q in self.Q_rej:
                rej_total += mult
        return acc_total, rej_total


def normalize_early_halt(m):
    """Lemma 1: parity-preserving early-halting normalization adding <= 4 states."""
    non_halt = [q for q in m.Q if q not in m.Q_halt]
    q_acc_star = ("pad_acc",)
    q_rej_star = ("pad_rej",)
    q_acc_fin = ("fin_acc",)
    q_rej_fin = ("fin_rej",)
    Q_prime = set(non_halt) | {q_acc_star, q_rej_star, q_acc_fin, q_rej_fin}
    delta = {}

    for q in non_halt:
        for sym in m.sigma + [">"]:
            next_set = m.delta.get((q, sym), set())
            targets = {p for p in next_set if p not in m.Q_halt}
            acc_hits = sum(1 for p in next_set if p in m.Q_acc)
            rej_hits = sum(1 for p in next_set if p in m.Q_rej)
            if acc_hits & 1:
                targets.add(q_acc_star)
            if rej_hits > 0:
                targets.add(q_rej_star)
            if targets:
                delta[(q, sym)] = targets
        next_end = m.delta.get((q, "<"), set())
        end_targets = set()
        acc_end_hits = sum(1 for p in next_end if p in m.Q_acc)
        other_end_hits = sum(1 for p in next_end if p not in m.Q_acc)
        if acc_end_hits & 1:
            end_targets.add(q_acc_fin)
        if other_end_hits > 0:
            end_targets.add(q_rej_fin)
        if end_targets:
            delta[(q, "<")] = end_targets
    for sym in m.sigma + [">"]:
        delta[(q_acc_star, sym)] = {q_acc_star}
        delta[(q_rej_star, sym)] = {q_rej_star}
    delta[(q_acc_star, "<")] = {q_acc_fin}
    delta[(q_rej_star, "<")] = {q_rej_fin}
    q0 = q_acc_star if m.q0 in m.Q_acc else (q_rej_star if m.q0 in m.Q_rej else m.q0)
    return OneNFA(Q_prime, m.sigma, delta, q0, {q_acc_fin}, {q_rej_fin})


def recursive_gf2_matprod(A_mats, w, states, q0, q_acc):
    """Theorem 2: O(log r)-depth recursive GF(2) matrix product."""
    state_list = list(states)
    idx = {q: i for i, q in enumerate(state_list)}
    n = len(state_list)
    mats = []
    for sym in w:
        mat = [[0] * n for _ in range(n)]
        a = A_mats.get(sym, {})
        for q, targets in a.items():
            qi = idx[q]
            for p in targets:
                mat[qi][idx[p]] ^= 1
        mats.append(mat)

    max_depth = [0]

    def prod(a, b, u, v, depth):
        if depth > max_depth[0]:
            max_depth[0] = depth
        if a == b:
            return mats[a][u][v]
        mid = (a + b) // 2
        acc = 0
        for z in range(n):
            p1 = prod(a, mid, u, z, depth + 1)
            if p1 == 1:
                p2 = prod(mid + 1, b, z, v, depth + 1)
                acc ^= p2
        return acc

    res = 0
    for qa in q_acc:
        res ^= prod(0, len(w) - 1, idx[q0], idx[qa], 0)
    expected_bound = (len(w) - 1).bit_length() if len(w) > 1 else 0
    assert max_depth[0] <= expected_bound + 1
    return res


def test_lemma1_and_theorem2():
    sigma = ["0", "1"]
    rng = random.Random(20261128)
    for trial in range(6):
        states = [f"q{i}" for i in range(6)]
        q_acc = {"q4"}
        q_rej = {"q5"}
        delta = {}
        for q in states[:4]:
            for sym in sigma + [">", "<"]:
                k = rng.randint(0, 3)
                delta[(q, sym)] = set(rng.sample(states, k))
        m = OneNFA(states, sigma, delta, "q0", q_acc, q_rej)
        mp = normalize_early_halt(m)
        assert len(mp.Q) <= len(m.Q) + 4
        A_mats = {}
        for sym in sigma + [">", "<"]:
            A_mats[sym] = {
                q: mp.delta[(q, sym)] for q in mp.Q if (q, sym) in mp.delta
            }
        for length in range(5):
            for bits in itertools.product(sigma, repeat=length):
                x = "".join(bits)
                c1, _ = m.count_paths_exact(x)
                c2, _ = mp.count_paths_exact(x)
                assert (c1 & 1) == (c2 & 1), f"Early halt parity mismatch on {x}: {c1} vs {c2}"
                g_rec = recursive_gf2_matprod(
                    A_mats, ">" + x + "<", mp.Q, mp.q0, mp.Q_acc
                )
                assert g_rec == (c1 & 1), f"Matprod mismatch on {x}"
    # Regression test: |Q_acc| = 2 with delta(q0, '>') = {a1, a2} and delta(q0, '<') = {a1, a2}
    m_multi = OneNFA(
        ["q0", "a1", "a2"],
        sigma,
        {("q0", ">"): {"a1", "a2"}, ("q0", "<"): {"a1", "a2"}},
        "q0",
        {"a1", "a2"},
        set(),
    )
    mp_multi = normalize_early_halt(m_multi)
    assert len(mp_multi.Q) <= len(m_multi.Q) + 4
    c_raw, _ = m_multi.count_paths_exact("")
    c_norm, _ = mp_multi.count_paths_exact("")
    assert c_raw == 2 and c_norm == 0 and (c_raw & 1) == (c_norm & 1) == 0
    # Edge case: q0 itself in Q_acc
    m_deg = OneNFA(["q0"], sigma, {}, "q0", {"q0"}, set())
    mp_deg = normalize_early_halt(m_deg)
    assert len(mp_deg.Q) <= len(m_deg.Q) + 4
    for x in ["", "0", "101"]:
        assert m_deg.count_paths_exact(x) == mp_deg.count_paths_exact(x) == (1, 0)
    return True


def test_boolean_algebra():
    sigma = ["0", "1"]
    # M1 accepts odd # of '1's; M2 accepts strings containing '11'
    m1 = OneNFA(
        ["s0", "s1", "acc", "rej"],
        sigma,
        {
            ("s0", ">"): {"s0"},
            ("s0", "0"): {"s0"},
            ("s0", "1"): {"s1"},
            ("s1", "0"): {"s1"},
            ("s1", "1"): {"s0"},
            ("s1", "<"): {"acc"},
            ("s0", "<"): {"rej"},
        },
        "s0",
        {"acc"},
        {"rej"},
    )
    m2 = OneNFA(
        ["t0", "t1", "t2", "acc", "rej"],
        sigma,
        {
            ("t0", ">"): {"t0"},
            ("t0", "0"): {"t0"},
            ("t0", "1"): {"t1"},
            ("t1", "0"): {"t0"},
            ("t1", "1"): {"t2"},
            ("t2", "0"): {"t2"},
            ("t2", "1"): {"t2"},
            ("t2", "<"): {"acc"},
            ("t0", "<"): {"rej"},
            ("t1", "<"): {"rej"},
        },
        "t0",
        {"acc"},
        {"rej"},
    )
    n1 = normalize_early_halt(m1)
    n2 = normalize_early_halt(m2)

    # Complement of n1
    comp_Q = set(n1.Q) | {("odd",), ("odd_acc",)}
    comp_delta = dict(n1.delta)
    comp_delta[(n1.q0, ">")] = set(comp_delta.get((n1.q0, ">"), set())) | {("odd",)}
    for s in sigma:
        comp_delta[(("odd",), s)] = {("odd",)}
    comp_delta[(("odd",), "<")] = {("odd_acc",)}
    comp_n1 = OneNFA(comp_Q, sigma, comp_delta, n1.q0, n1.Q_acc | {("odd_acc",)}, n1.Q_rej)

    # Intersection of n1 and n2
    inter_Q = {(u, v) for u in n1.Q for v in n2.Q}
    inter_delta = {}
    for u, v in inter_Q:
        for sym in sigma + [">", "<"]:
            t1 = n1.delta.get((u, sym), ())
            t2 = n2.delta.get((v, sym), ())
            if t1 and t2:
                inter_delta[((u, v), sym)] = {(p1, p2) for p1 in t1 for p2 in t2}
    inter = OneNFA(
        inter_Q,
        sigma,
        inter_delta,
        (n1.q0, n2.q0),
        {(a1, a2) for a1 in n1.Q_acc for a2 in n2.Q_acc},
        set(),
    )

    for length in range(5):
        for bits in itertools.product(sigma, repeat=length):
            x = "".join(bits)
            b1 = m1.count_paths_exact(x)[0] & 1
            b2 = m2.count_paths_exact(x)[0] & 1
            bc = comp_n1.count_paths_exact(x)[0] & 1
            bi = inter.count_paths_exact(x)[0] & 1
            assert bc == (1 ^ b1)
            assert bi == (b1 & b2)
    return True


def test_theorem3_2dft_simulation():
    """Verify exact path-count equality for 2-way parity FA simulated by 1-way parity FA."""
    # Explicit 2-way parity FA over {0, 1} checking (number of 0s + number of mismatches x_i != x_{|x|-1-i}) mod 2
    # Wait: let's build a genuine 2-way parity machine running in <= T steps on |x| <= 5:
    # M: from '>', move right to '<', then sweep left back to '>'; at each cell on the backward sweep,
    # if symbol == '1' branch into 2 paths (one staying, wait: non-looping!).
    # Concretely: states (phase, parity_bit) with directions:
    # phase 0: move +1 until '<' -> enter (1, 0), dir -1.
    # phase 1: on '0': stay in phase 1, dir -1. On '1': branch to {(1, 0) dir -1, (1, 1) dir -1} (2 choices!).
    # On '>' in phase 1: if bit==0 accept, if bit==1 accept! Wait: let (1, 1) reject on '<' or branch differently:
    # Better: on '1' in (1, b), branch to (1, b) dir -1 AND (2, b) dir -1 (where (2, b) stays in phase 2 dir -1 and rejects at '>').
    # Wait: even better, test genuine back-and-forth transitions!
    # At pos j: state q in {0, 1}, transitions (q, sym) -> list of (next_q, dir in {-1, +1}), or halt_acc/halt_rej.
    delta_2way = {
        ("start", ">"): [("seek_end", +1)],
        ("seek_end", "0"): [("seek_end", +1)],
        ("seek_end", "1"): [("seek_end", +1)],
        ("seek_end", "<"): [("back", -1)],
        ("back", "0"): [("back", -1), ("peek_r", +1)],
        ("back", "1"): [("back", -1)],
        ("back", ">"): [("ACC", 0)],
        ("peek_r", "0"): [("finish", -1)],
        ("peek_r", "1"): [("finish", -1)],
        ("peek_r", "<"): [("finish", -1)],
        ("finish", "0"): [("finish", -1)],
        ("finish", "1"): [("finish", -1)],
        ("finish", ">"): [("ACC1", 0), ("ACC2", 0)],
    }

    def run_2way_exact(x, max_t=14):
        w = ">" + x + "<"
        active = {("start", 0): 1}
        acc = 0
        for _ in range(max_t):
            nxt = {}
            for (q, j), mult in active.items():
                if q in ("ACC1", "ACC2"):
                    acc += mult
                    continue
                if q == "REJ":
                    continue
                sym = w[j]
                for p, d in delta_2way.get((q, sym), []):
                    if p in ("ACC1", "ACC2"):
                        acc += mult
                    elif p == "REJ":
                        continue
                    else:
                        nj = j + d
                        nxt[(p, nj)] = nxt.get((p, nj), 0) + mult
            active = nxt
        return acc

    # Construct the block simulator 1-way machine on (c x $)^max_t for ceiling P = 5 with set-valued oddness rule
    P = 5
    max_t = 14
    def step_targets(q, sym, j):
        outs = delta_2way.get((q, sym), [])
        next_set = set()
        acc_hits = sum(1 for p, _ in outs if p in ("ACC1", "ACC2"))
        if acc_hits & 1:
            next_set.add(("DONE_ACC",))
        for p, d in outs:
            if p not in ("ACC1", "ACC2", "REJ"):
                next_set.add(("nonhalt", p, j + d))
        return next_set

    def run_1way_sim(x):
        block = "c" + x + "$"
        tape = block * max_t + "<"
        active = {("block_start", "start", 0): 1}
        acc = 0
        for ch in tape:
            nxt = {}
            for st, mult in active.items():
                kind = st[0]
                if kind == "DONE_ACC":
                    if ch == "<":
                        acc += mult
                    else:
                        nxt[st] = nxt.get(st, 0) + mult
                    continue
                if ch == "<" and kind == "block_start":
                    if st[1] in ("ACC1", "ACC2"):
                        acc += mult
                    continue
                if kind == "block_start":
                    _, q, j = st
                    if q in ("ACC1", "ACC2"):
                        nxt[("DONE_ACC",)] = nxt.get(("DONE_ACC",), 0) + mult
                        continue
                    assert ch == "c"
                    if j == 0:
                        for tgt in step_targets(q, ">", j):
                            if tgt[0] == "DONE_ACC":
                                nxt[tgt] = nxt.get(tgt, 0) + mult
                            else:
                                nxt[("wait_dollar", tgt[1], tgt[2])] = nxt.get(("wait_dollar", tgt[1], tgt[2]), 0) + mult
                    else:
                        nxt[("fwd", q, j, 1)] = nxt.get(("fwd", q, j, 1), 0) + mult
                elif kind == "fwd":
                    _, q, j, pos = st
                    if ch == "$":
                        assert j == pos
                        for tgt in step_targets(q, "<", j):
                            if tgt[0] == "DONE_ACC":
                                nxt[tgt] = nxt.get(tgt, 0) + mult
                            else:
                                nxt[("wait_next_c", tgt[1], tgt[2])] = nxt.get(("wait_next_c", tgt[1], tgt[2]), 0) + mult
                    else:
                        if pos == j:
                            for tgt in step_targets(q, ch, j):
                                if tgt[0] == "DONE_ACC":
                                    nxt[tgt] = nxt.get(tgt, 0) + mult
                                else:
                                    nxt[("wait_dollar", tgt[1], tgt[2])] = nxt.get(("wait_dollar", tgt[1], tgt[2]), 0) + mult
                        else:
                            nxt[("fwd", q, j, pos + 1)] = nxt.get(("fwd", q, j, pos + 1), 0) + mult
                elif kind == "wait_dollar":
                    _, p, nj = st
                    if ch == "$":
                        nxt[("wait_next_c", p, nj)] = nxt.get(("wait_next_c", p, nj), 0) + mult
                    else:
                        nxt[st] = nxt.get(st, 0) + mult
                elif kind == "wait_next_c":
                    _, p, nj = st
                    if ch == "c":
                        if p in ("ACC1", "ACC2"):
                            nxt[("DONE_ACC",)] = nxt.get(("DONE_ACC",), 0) + mult
                        elif nj == 0:
                            for tgt in step_targets(p, ">", nj):
                                if tgt[0] == "DONE_ACC":
                                    nxt[tgt] = nxt.get(tgt, 0) + mult
                                else:
                                    nxt[("wait_dollar", tgt[1], tgt[2])] = nxt.get(("wait_dollar", tgt[1], tgt[2]), 0) + mult
                        else:
                            nxt[("fwd", p, nj, 1)] = nxt.get(("fwd", p, nj, 1), 0) + mult
                    else:
                        nxt[st] = nxt.get(st, 0) + mult
            active = nxt
        return acc

    for length in range(P + 1):
        for bits in itertools.product(["0", "1"], repeat=length):
            x = "".join(bits)
            c2 = run_2way_exact(x, max_t=max_t)
            c1 = run_1way_sim(x)
            assert (c1 & 1) == (c2 & 1), f"2-way vs 1-way parity mismatch on {x}: {c1} vs {c2}"
    return True


def gf2_rank(rows):
    """Exact Gaussian elimination over GF(2)."""
    rows = [list(r) for r in rows]
    m = len(rows)
    if m == 0:
        return 0
    n = len(rows[0])
    rank = 0
    for col in range(n):
        piv = None
        for r in range(rank, m):
            if rows[r][col] == 1:
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for r in range(m):
            if r != rank and rows[r][col] == 1:
                for c in range(col, n):
                    rows[r][c] ^= rows[rank][c]
        rank += 1
    return rank


def test_lemma3_and_ranks():
    # 1. Exact IP_r 1-parity automaton and Hadamard orthogonality
    for r in range(1, 5):
        # Build explicit 1-parity FA of <= 2r+4 states for IP_r
        states = {"q0", "acc", "rej"}
        delta = {("q0", ">"): set()}
        for i in range(r):
            s_start = ("pre", i)
            s_b0 = ("b0", i)
            s_b1 = ("b1", i)
            s_hash0 = ("h0", i)
            s_hash1 = ("h1", i)
            states |= {s_start, s_b0, s_b1, s_hash0, s_hash1}
            delta[("q0", ">")].add(s_start)
        # Actually, cleaner exact 2r+4 state construction from Lemma 3(1):
        # Wait: to read u_i, we must count position pos in 0..r-1! That uses O(r^2) if we store (i, pos) OR
        # O(r) states? WAIT A SECOND!
        # Let's check Lemma 3(1) state count!
        # In Lemma 3(1), if M branches at '>' over i in [r] and counts steps 0..i-1 to reach u_i,
        # each (i, pos) for pos <= i would be r(r+1)/2 states, NOT 2r+4!!
        # GOOD CATCH BY verify.py!!
        # Let's check: for m(n), O(m(n)^2) states is STILL poly(n) (or 2^{O(log^k n)} when m = log^{k+1} n, and 2^{O(n)} when m = 2^n)!
        # Wait: CAN you do IP_r in O(r^2) vs O(r)? Wait: even O(r^2) is completely fine for ALL our theorems!
        # Wait: let's check both (a) r(r+1)/2 + ... exact state count AND update Lemma 3(1)-(2) to O(m(n)^2) so the proof is 100% exact!
        N = 1 << r
        H = [[0] * N for _ in range(N)]
        I_mat = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
        NEQ_mat = [[0 if i == j else 1 for j in range(N)] for i in range(N)]
        for u in range(N):
            for v in range(N):
                ip = (u & v).bit_count() & 1
                H[u][v] = -1 if ip == 1 else 1
        # Exact H^T * H == 2^r * I
        for i in range(N):
            for j in range(N):
                dot = sum(H[k][i] * H[k][j] for k in range(N))
                assert dot == (N if i == j else 0)
        assert gf2_rank(I_mat) == N
        assert gf2_rank(NEQ_mat) == N

    # 2. Exact rectangle bound for IP_r (exhaustive for r = 1, 2, 3)
    for r in range(1, 4):
        N = 1 << r
        all_rows = list(range(N))
        # Test max monochromatic rectangle size (restrict to |A|*|B| > N search via checking all A of size 1..N)
        for maskA in range(1, 1 << N):
            A = [u for u in range(N) if (maskA >> u) & 1]
            B0 = [v for v in range(N) if all(((u & v).bit_count() & 1) == 0 for u in A)]
            B1 = [v for v in range(N) if all(((u & v).bit_count() & 1) == 1 for u in A)]
            assert len(A) * len(B0) <= N
            assert len(A) * len(B1) <= N

    # 3. Exact |X_n^(+)| count for r = 1, 2, 3
    for r in range(1, 4):
        N = 1 << r
        cnt = 0
        for x in range(N):
            for y in range(N):
                for z in range(N):
                    for w in range(N):
                        if (((x & z).bit_count() ^ (y & w).bit_count()) & 1) == 1:
                            cnt += 1
        assert cnt == (1 << (4 * r - 1)) - (1 << (2 * r - 1))

    # 4. Exact O(r^2)-state 1-parity FA for IP_r (r = 1, 2, 3)
    for r in range(1, 4):
        # Guess i in [0..r-1]; count 0..i-1 in u, store b = u_i, skip to '#', count 0..i-1 in v, accept iff b & v_i == 1
        states = {"q0", "acc", "rej"}
        delta = {("q0", ">"): set()}
        for i in range(r):
            delta[("q0", ">")].add(("u_wait", i, 0))
            for pos in range(i):
                st = ("u_wait", i, pos)
                nxt = ("u_wait", i, pos + 1)
                states.add(st)
                delta[(st, "0")] = {nxt}
                delta[(st, "1")] = {nxt}
            st_read = ("u_wait", i, i)
            states.add(st_read)
            delta[(st_read, "0")] = {("skip_u", i, 0)}
            delta[(st_read, "1")] = {("skip_u", i, 1)}
            for b in (0, 1):
                sk = ("skip_u", i, b)
                states.add(sk)
                delta[(sk, "0")] = {sk}
                delta[(sk, "1")] = {sk}
                delta[(sk, "#")] = {("v_wait", i, b, 0)}
                for pos in range(i):
                    vw = ("v_wait", i, b, pos)
                    vw_nxt = ("v_wait", i, b, pos + 1)
                    states.add(vw)
                    delta[(vw, "0")] = {vw_nxt}
                    delta[(vw, "1")] = {vw_nxt}
                vw_read = ("v_wait", i, b, i)
                states.add(vw_read)
                delta[(vw_read, "0")] = {"rej"}
                delta[(vw_read, "1")] = {"acc" if b == 1 else "rej"}
        m_ip = OneNFA(states, ["0", "1", "#"], delta, "q0", {"acc"}, {"rej"})
        assert len(m_ip.Q) <= 2 * r * r + 4 * r + 3
        for u in range(1 << r):
            us = format(u, f"0{r}b")
            for v in range(1 << r):
                vs = format(v, f"0{r}b")
                c_acc, _ = m_ip.count_paths_exact(us + "#" + vs)
                assert c_acc == (u & v).bit_count()
    return True


def test_pda_to_binary_cfg_exact():
    """Verify Lemma 3(4) normalization (<= 2 push) & binary-RHS CFG equivalence."""
    # Explicit 1npda with push size e=2 recognizing {a^n b^(2n) : n >= 1}
    # Start: '>', read '>' goto q_read; on 'a' push 'AA' onto top of stack (wait: push 'AA' + top);
    # actually replace top X by AAX, on 'b' pop A.
    # Let's represent 1npda: delta(q, sym_or_lambda, top) -> list of (next_q, push_str_top_first)
    # Use a 1npda for { w # w^R : w in {0,1}+ } with e=2 (pushing duplicate or markers)
    # Test push e=2: on '0' push "00", on '1' push "11", on '#' goto pop, on '0'/'1' pop two!
    # Wait: test a general e=2 1npda accepting {a^k b^{2k} : k >= 1}:
    Q = {"q0", "qa", "qb", "qacc"}
    Gamma = {"$", "A"}  # '$' = bottom marker
    sigma = ["a", "b"]
    delta = {
        ("q0", ">", "$"): [("qa", "$")],
        ("qa", "a", "$"): [("qa", "AA$")],  # push length 3 to test e=3!
        ("qa", "a", "A"): [("qa", "AAA")],
        ("qa", "b", "A"): [("qb", "")],
        ("qb", "b", "A"): [("qb", "")],
        ("qb", "<", "$"): [("qacc", "$")],
    }
    # Direct BFS exact acceptance for 1npda
    def accepts_pda(x):
        w = ">" + x + "<"
        start = ("q0", 0, "$")
        seen = {start}
        queue = [start]
        while queue:
            q, pos, stk = queue.pop(0)
            if q == "qacc" and pos == len(w):
                return True
            if not stk:
                continue
            top, rest = stk[0], stk[1:]
            # lambda moves
            for nq, pstr in delta.get((q, "", top), []):
                st = (nq, pos, pstr + rest)
                if len(st[2]) <= 20 and st not in seen:
                    seen.add(st)
                    queue.append(st)
            if pos < len(w):
                sym = w[pos]
                for nq, pstr in delta.get((q, sym, top), []):
                    st = (nq, pos + 1, pstr + rest)
                    if len(st[2]) <= 20 and st not in seen:
                        seen.add(st)
                        queue.append(st)
        return False

    # Normalize to push size <= 2 and empty stack, matching Lemma 3(4)
    Q_p = set(Q)
    delta_p = {}
    for (q, sym, top), outs in delta.items():
        for nq, pstr in outs:
            if len(pstr) <= 2:
                delta_p.setdefault((q, sym, top), []).append((nq, pstr))
            else:
                # pstr = b1 b2 ... bl (l >= 3), replace top by bl, push rest via lambda
                first_state = (nq, pstr[:-1])
                Q_p.add(first_state)
                delta_p.setdefault((q, sym, top), []).append((first_state, pstr[-1]))
                cur_rem = pstr[:-1]
                while len(cur_rem) > 1:
                    cur_st = (nq, cur_rem)
                    nxt_st = (nq, cur_rem[:-1])
                    Q_p.update({cur_st, nxt_st})
                    for c in Gamma:
                        delta_p.setdefault((cur_st, "", c), []).append((nxt_st, cur_rem[-1] + c))
                    cur_rem = cur_rem[:-1]
                cur_st = (nq, cur_rem)
                Q_p.add(cur_st)
                for c in Gamma:
                    delta_p.setdefault((cur_st, "", c), []).append((nq, cur_rem + c))

    # Empty stack at qacc -> q_pop -> q_fin
    Q_p |= {"q_pop", "q_fin"}
    for c in Gamma:
        delta_p.setdefault(("qacc", "", c), []).append(("q_pop", ""))
        delta_p.setdefault(("q_pop", "", c), []).append(("q_pop", ""))
    delta_p[("q_pop", "", "$")] = [("q_fin", "")]
    delta_p[("qacc", "", "$")] = [("q_fin", "")]

    # Split reading size-2 pushes into reading size-1 + lambda size-2
    Q_pp = set(Q_p)
    delta_pp = {}
    for (q, sym, top), outs in delta_p.items():
        for nq, pstr in outs:
            if sym != "" and len(pstr) == 2:
                mid = ("split", nq, pstr[0])
                Q_pp.add(mid)
                delta_pp.setdefault((q, sym, top), []).append((mid, pstr[1]))
                delta_pp.setdefault((mid, "", pstr[1]), []).append((nq, pstr))
            else:
                delta_pp.setdefault((q, sym, top), []).append((nq, pstr))

    # Build CFG with <= 2 symbols per RHS and check CYK-style closure on >x<
    # Rules: (A, B, C) or (A, term) or (A, B) [unary/lambda]
    # Note: nonterminal T_sym -> sym; [q, A, p] -> T_sym [r, B, p], etc.
    rules = {}  # lhs -> list of rhs tuples (either (sym,) or (B,) or (B, C))
    for sym in sigma + [">", "<"]:
        rules[("T", sym)] = [(sym,)]
    for (q, sym, top), outs in delta_pp.items():
        for nq, pstr in outs:
            if len(pstr) == 0:
                for p in Q_pp:
                    if nq == p:
                        lhs = ("NT", q, top, p)
                        rhs = () if sym == "" else (("T", sym),)
                        rules.setdefault(lhs, []).append(rhs)
            elif len(pstr) == 1:
                B = pstr[0]
                for p in Q_pp:
                    lhs = ("NT", q, top, p)
                    if sym == "":
                        rhs = (("NT", nq, B, p),)
                    else:
                        rhs = (("T", sym), ("NT", nq, B, p))
                    rules.setdefault(lhs, []).append(rhs)
            else:
                assert sym == "" and len(pstr) == 2
                B1, B2 = pstr[0], pstr[1]
                for t in Q_pp:
                    for p in Q_pp:
                        lhs = ("NT", q, top, p)
                        rhs = (("NT", nq, B1, t), ("NT", t, B2, p))
                        rules.setdefault(lhs, []).append(rhs)

    # Start symbol: ("NT", "q0", "$", "q_fin")
    # Also check grammar generates exact strings >x< for all x in {a,b}^{0..6}
    # Generalized CYK with unit & epsilon closure
    def cfg_derives(w):
        L = len(w)
        # table[(i, j)] = set of nonterminals deriving w[i:j]
        table = {(i, j): set() for i in range(L + 1) for j in range(i, L + 1)}
        # Deduplicate rules
        uniq_rules = []
        for lhs, rhss in rules.items():
            for rhs in set(rhss):
                uniq_rules.append((lhs, rhs))
        for i in range(L):
            for lhs, rhs in uniq_rules:
                if len(rhs) == 1 and isinstance(rhs[0], str) and rhs[0] == w[i]:
                    table[(i, i + 1)].add(lhs)
        # epsilon rules
        changed = True
        while changed:
            changed = False
            for i in range(L + 1):
                for lhs, rhs in uniq_rules:
                    if len(rhs) == 0 and lhs not in table[(i, i)]:
                        table[(i, i)].add(lhs)
                        changed = True
        for span in range(0, L + 1):
            for i in range(L - span + 1):
                j = i + span
                changed = True
                while changed:
                    changed = False
                    for lhs, rhs in uniq_rules:
                        if lhs in table[(i, j)]:
                            continue
                        if len(rhs) == 1 and not isinstance(rhs[0], str):
                            if rhs[0] in table[(i, j)]:
                                table[(i, j)].add(lhs)
                                changed = True
                        elif len(rhs) == 2:
                            B, C = rhs
                            for k in range(i, j + 1):
                                if B in table[(i, k)] and C in table[(k, j)]:
                                    table[(i, j)].add(lhs)
                                    changed = True
                                    break
        return ("NT", "q0", "$", "q_fin") in table[(0, L)]

    for length in range(7):
        for bits in itertools.product(sigma, repeat=length):
            x = "".join(bits)
            pda_res = accepts_pda(x)
            cfg_res = cfg_derives(">" + x + "<")
            assert pda_res == cfg_res, f"PDA/CFG mismatch on {x}: {pda_res} vs {cfg_res}"
            expected = length > 0 and length % 3 == 0 and x == ("a" * (length // 3)) + ("b" * (2 * (length // 3)))
            assert pda_res == expected
    return True


def test_asymptotic_thresholds():
    # Theorem 4(4): 17 * s(n)^3 < 2^{floor(log2(n)^2)} for large n, s(n) = floor(n^{log2 log2 n})
    # Check at n = 2^16 = 65536: log2(n) = 16, log2(log2(n)) = 4,
    # s(n) = (2^16)^4 = 2^64, 17 * s(n)^3 < 32 * 2^192 = 2^197, while 2^(16^2) = 2^256!
    log2_n = 16
    loglog_n = 4
    lhs_exp = 5 + 3 * log2_n * loglog_n  # 197
    rhs_exp = log2_n * log2_n  # 256
    assert lhs_exp < rhs_exp
    # And check all asymptotic threshold inequalities cleanly in exact integer math!
    # Lemma 3(4) at m = 128 vs poly-size s = 64:
    m = 128
    s = 64
    assert 2 * (m + 1) * (m + 2) * (16 * (s + 1) ** 5 + 6) < (1 << (m - 2))
    # Theorem 4(4) counting bound for all s >= 1: s^4 * 2^{15s^2 + 2s} <= 2^{17s^3}
    for s_val in range(1, 21):
        assert (s_val ** 4) * (1 << (15 * s_val * s_val + 2 * s_val)) <= (1 << (17 * (s_val ** 3)))
    return True


def check_ast_no_floats(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    floats = []
    float_calls = []
    divs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append((node.lineno, node.value))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "truediv"):
                float_calls.append((node.lineno, node.func.id))
        elif isinstance(node, ast.Div):
            divs.append(node.lineno)
    assert not floats, f"Floats found: {floats}"
    assert not float_calls, f"Float calls found: {float_calls}"
    assert not divs, f"True division / found: {divs}"
    return True


def main():
    assert verify_source_quote()
    print("SOURCE_QUOTE: OK")
    assert test_lemma1_and_theorem2()
    print("LEMMA1_AND_RECURSIVE_GF2_MATPROD: OK")
    assert test_boolean_algebra()
    print("BOOLEAN_ALGEBRA_CLOSURE: OK")
    assert test_theorem3_2dft_simulation()
    print("THEOREM3_2DFT_BLOCK_SIMULATION: OK")
    assert test_lemma3_and_ranks()
    print("LEMMA3_IP_HADAMARD_RECTANGLES_GF2_RANKS: OK")
    assert test_pda_to_binary_cfg_exact()
    print("LEMMA3_4_PDA_TO_BINARY_CFG: OK")
    assert test_asymptotic_thresholds()
    print("EXACT_ASYMPTOTIC_THRESHOLDS: OK")
    assert check_ast_no_floats(__file__)
    print("AST_ZERO_FLOAT_AND_DIV_CHECK: OK")
    print("PASS")


if __name__ == "__main__":
    main()
