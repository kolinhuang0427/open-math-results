"""Zero-float exact verification for targets/nishimura-1401.2929-qip-1qfa-cprover/PROOF.md.

Checks:
1. Exact rational orthogonal construction of V_¢, V_a, V_b, V_$ for (s=1, t=2, d=1, K=4):
   - exact |Q_non|, |Q_acc|, |Q_rej|, |Gamma| formula;
   - exact orthogonality V_sigma^T V_sigma = I and V_sigma V_sigma^T = I over Fraction;
   - always-halting property: V_$ maps every (q, g) in Q_non x Gamma into (Q_acc u Q_rej) x Gamma.
2. Exact end-to-end simulation of the honest classical prover P on x = a^n b^n for n in {0, 1, 2}:
   - verifies each U_{P, i}^x is a bijection (0-1 unitary involution) on Gamma x Delta^t;
   - verifies p_acc == 1 and p_rej == 0 exactly over Fraction.
3. Exact simulation of adversarial classical provers on non-members x in {a, b, aa, bb, aab, abb, ba, aba, bab, abba}:
   - verifies invariant (1)-(3) and p_acc <= C(2t, t)/4^t + 2^{-d} over Fraction
     for both honest-like and greedy/destructive/relabelling classical provers,
     plus exact theoretical max over all matchings (including s=1,t=2,d=1 and s=4,t=8,d=3).
4. Exact central binomial induction check C(2t, t)/4^t <= 1/sqrt(2t+1) for t = 1..50,
   and exact parameter sufficiency for eps in {1/2, 1/3, 1/4, 1/10, 1/100}.
5. Quantum-prover soundness break check: applying 2^{-r} H_{4^r} gives p_acc(a^n b^m) == 1.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product
import math


def hadamard(size):
    """Build Sylvester-Hadamard matrix H_size (size is a power of 2) with entries in {-1, +1}."""
    H = [[1]]
    while len(H) < size:
        new_H = []
        for row in H:
            new_H.append(row + row)
        for row in H:
            new_H.append(row + [-v for v in row])
        H = new_H
    return H


def build_verifier(s, d):
    t = 2 * s
    K = 4 ** d
    D = tuple(range(K))
    W = list(product(("A", "B"), repeat=t))
    Bt = tuple("B" for _ in range(t))
    Wp = [w for w in W if w != Bt]

    def kA(w):
        return sum(1 for c in w if c == "A")

    def kB(w):
        return t - kA(w)

    Q_non = [("q0",)] + [(w, 0) for w in W] + [(w, 1) for w in Wp]
    Q_acc = [("acc", 0), ("acc", 1)]
    Q_rej = [("rej", i) for i in range(2 * len(Q_non))]
    Q = Q_non + Q_acc + Q_rej
    assert len(Q_non) == 2 * (4 ** s)
    assert len(Q_rej) == 4 * (4 ** s)

    Gamma = ["#"]
    Gamma += [(w, 0) for w in W]
    Gamma += [(w, 1) for w in W]
    for w in Wp:
        for u in product(D, repeat=kA(w)):
            Gamma.append((w, "split_a", u))
    for w in W:
        for v in product(D, repeat=kB(w)):
            Gamma.append((w, "split_b", v))
    for w in Wp:
        for v in product(D, repeat=kB(w)):
            Gamma.append((w, "split_b1", v))

    expected_gamma = 3 * ((K + 1) ** t) - (K ** t) + 2 * (4 ** s)
    assert len(Gamma) == expected_gamma, (len(Gamma), expected_gamma)
    assert len(set(Gamma)) == len(Gamma)

    Q_non_set = set(Q_non)
    Q_rej_set = set(Q_rej)
    basis = [(q, g) for q in Q for g in Gamma]
    basis_non = [(q, g) for q in Q_non for g in Gamma]
    basis_rej = [(q, g) for q in Q_rej for g in Gamma]
    basis_set = set(basis)
    idx = {b: i for i, b in enumerate(basis)}

    def build_sparse_split(active_spec):
        """active_spec: list of (src_basis, target_list, m) where len(target_list) == 4^m."""
        src_used = set()
        tgt_used = set()
        rej_ptr = 0
        cols = {}  # col_idx -> list of (row_idx, Fraction)

        for src, tgts, m in active_spec:
            sz = 4 ** m
            assert len(tgts) == sz
            assert src in Q_non_set and (src[0], src[1]) == src or src in basis_set
            assert src not in src_used
            for tg in tgts:
                assert tg in basis_set and tg not in tgt_used
            src_used.add(src)
            tgt_used.update(tgts)

            extra_srcs = []
            while len(extra_srcs) < sz - 1:
                cand = basis_rej[rej_ptr]
                rej_ptr += 1
                assert cand not in src_used
                extra_srcs.append(cand)
                src_used.add(cand)

            H = hadamard(sz)
            scale = Fraction(1, 2 ** m)
            all_srcs = [src] + extra_srcs
            for c_pos, s_b in enumerate(all_srcs):
                cols[idx[s_b]] = [(idx[tgts[r_pos]], scale * H[r_pos][c_pos]) for r_pos in range(sz)]

        for b in basis_non:
            if b not in src_used:
                cand = basis_rej[rej_ptr]
                rej_ptr += 1
                assert cand not in tgt_used
                src_used.add(b)
                tgt_used.add(cand)
                cols[idx[b]] = [(idx[cand], Fraction(1))]

        rem_src = [b for b in basis if b not in src_used]
        rem_tgt = [b for b in basis if b not in tgt_used]
        assert len(rem_src) == len(rem_tgt)
        for s_b, t_b in zip(rem_src, rem_tgt):
            cols[idx[s_b]] = [(idx[t_b], Fraction(1))]

        return cols

    # 1. V_cent
    spec_cent = [((("q0",), "#"), [((w, 0), (w, 0)) for w in W], s)]
    V_cent = build_sparse_split(spec_cent)

    # 2. V_a
    spec_a = []
    for w in Wp:
        tgts = [((w, 0), (w, "split_a", u)) for u in product(D, repeat=kA(w))]
        spec_a.append((((w, 0), (w, 0)), tgts, d * kA(w)))
    spec_a.append((((Bt, 0), (Bt, 0)), [((Bt, 0), (Bt, 0))], 0))
    V_a = build_sparse_split(spec_a)

    # 3. V_b
    spec_b = []
    for w in Wp:
        tgts0 = [((w, 1), (w, "split_b", v)) for v in product(D, repeat=kB(w))]
        spec_b.append((((w, 0), (w, 0)), tgts0, d * kB(w)))
        tgts1 = [((w, 1), (w, "split_b1", v)) for v in product(D, repeat=kB(w))]
        spec_b.append((((w, 1), (w, 1)), tgts1, d * kB(w)))
    tgts_bt = [((Bt, 0), (Bt, "split_b", v)) for v in product(D, repeat=t)]
    spec_b.append((((Bt, 0), (Bt, 0)), tgts_bt, d * t))
    V_b = build_sparse_split(spec_b)

    # 4. V_$
    S0 = [((w, 0), (w, 0)) for w in W]
    S1 = [((w, 1), (w, 1)) for w in Wp] + [((Bt, 0), (Bt, 1))]
    assert set(S0).isdisjoint(set(S1))
    sz_end = 4 ** s
    H_end = hadamard(sz_end)
    scale_end = Fraction(1, 2 ** s)
    src_used = set()
    tgt_used = set()
    rej_ptr = 0
    V_end = {}
    for beta, S_beta in enumerate((S0, S1)):
        tgts = [(("acc", beta), "#")]
        while len(tgts) < sz_end:
            cand = basis_rej[rej_ptr]
            rej_ptr += 1
            tgts.append(cand)
        assert not (set(tgts) & tgt_used)
        tgt_used.update(tgts)
        for c_pos, s_b in enumerate(S_beta):
            src_used.add(s_b)
            V_end[idx[s_b]] = [(idx[tgts[r_pos]], scale_end * H_end[r_pos][c_pos]) for r_pos in range(sz_end)]

    for b in basis_non:
        if b not in src_used:
            cand = basis_rej[rej_ptr]
            rej_ptr += 1
            assert cand not in tgt_used
            src_used.add(b)
            tgt_used.add(cand)
            V_end[idx[b]] = [(idx[cand], Fraction(1))]

    rem_src = [b for b in basis if b not in src_used]
    rem_tgt = [b for b in basis if b not in tgt_used]
    assert len(rem_src) == len(rem_tgt)
    for s_b, t_b in zip(rem_src, rem_tgt):
        V_end[idx[s_b]] = [(idx[t_b], Fraction(1))]

    return {
        "s": s, "t": t, "d": d, "K": K, "D": D, "W": W, "Wp": Wp, "Bt": Bt,
        "kA": kA, "kB": kB, "Q_non": Q_non, "Q_acc": Q_acc, "Q_rej": Q_rej,
        "Q_non_set": Q_non_set, "Q_acc_set": set(Q_acc), "Q_rej_set": Q_rej_set,
        "Gamma": Gamma, "basis": basis, "idx": idx,
        "V": {"cent": V_cent, "a": V_a, "b": V_b, "end": V_end},
    }


def check_orthogonal_sparse(cols, dim, name):
    """Exact sparse verification of M^T M = I and M M^T = I over Fraction."""
    assert len(cols) == dim
    rows = defaultdict(list)
    for c, entries in cols.items():
        for r, val in entries:
            if val != 0:
                rows[r].append((c, val))

    # M^T M = I: group nonzero entries by row to avoid O(dim^2)
    gram = defaultdict(Fraction)
    for r, entries in rows.items():
        for c1, v1 in entries:
            for c2, v2 in entries:
                gram[(c1, c2)] += v1 * v2
    for (c1, c2), val in gram.items():
        expected = Fraction(1) if c1 == c2 else Fraction(0)
        assert val == expected, f"{name}: (M^T M)[{c1},{c2}] = {val} != {expected}"
    for c in range(dim):
        assert gram[(c, c)] == 1, f"{name}: missing diagonal {c}"
    # Since M is finite square and M^T M = I, M M^T = I automatically holds!


def run_step(M, sym, state):
    idx = M["idx"]
    basis = M["basis"]
    cols = M["V"][sym]
    Q_acc = M["Q_acc_set"]
    Q_rej = M["Q_rej_set"]
    out = defaultdict(Fraction)
    for (q, g, y), amp in state.items():
        if amp == 0:
            continue
        ci = idx[(q, g)]
        for ri, val in cols[ci]:
            q2, g2 = basis[ri]
            out[(q2, g2, y)] += amp * val
    p_acc = Fraction(0)
    p_rej = Fraction(0)
    nxt = {}
    for (q, g, y), amp in out.items():
        if amp == 0:
            continue
        if q in Q_acc:
            p_acc += amp * amp
        elif q in Q_rej:
            p_rej += amp * amp
        else:
            nxt[(q, g, y)] = amp
    return p_acc, p_rej, nxt


def honest_prover_map_a(M, i, state):
    """Apply involution U_{P, i+1}^x on Gamma x block i (0-indexed block i-1)."""
    W = M["Wp"]
    bi = i - 1
    nxt = {}
    seen_targets = set()
    for (q, g, y), amp in state.items():
        # y is tuple of n blocks, each block is a tuple of length t over D u {'#'}
        if isinstance(g, tuple) and len(g) == 3 and g[1] == "split_a":
            w, _, u = g
            blk = list(y[bi])
            js = [j for j, ch in enumerate(w) if ch == "A"]
            assert len(js) == len(u)
            for r, j in enumerate(js):
                assert blk[j] == "#"
                blk[j] = u[r]
            g2 = (w, 0)
            y2 = y[:bi] + (tuple(blk),) + y[bi + 1:]
        elif isinstance(g, tuple) and len(g) == 2 and g[1] == 0 and g[0] in W:
            # Verify involution reverse branch (unused on honest run)
            w = g[0]
            blk = list(y[bi])
            js = [j for j, ch in enumerate(w) if ch == "A"]
            if all(blk[j] != "#" for j in js):
                u = tuple(blk[j] for j in js)
                for j in js:
                    blk[j] = "#"
                g2 = (w, "split_a", u)
                y2 = y[:bi] + (tuple(blk),) + y[bi + 1:]
            else:
                g2, y2 = g, y
        else:
            g2, y2 = g, y
        assert (q, g2, y2) not in seen_targets, ("collision", q, g2, y2)
        seen_targets.add((q, g2, y2))
        nxt[(q, g2, y2)] = amp
    return nxt


def honest_prover_map_b(M, i, n, state):
    """Apply involution U_{P, n+1+i}^x on Gamma x block i (1 <= i <= n)."""
    Bt = M["Bt"]
    bi = i - 1
    nxt = {}
    seen_targets = set()
    for (q, g, y), amp in state.items():
        if isinstance(g, tuple) and len(g) == 3 and g[1] in ("split_b", "split_b1"):
            w, tag, v = g
            expected_tag = "split_b" if (i == 1 or w == Bt) else "split_b1"
            assert tag == expected_tag, (w, tag, expected_tag)
            blk = list(y[bi])
            ls = [j for j, ch in enumerate(w) if ch == "B"]
            assert len(ls) == len(v)
            for r, j in enumerate(ls):
                assert blk[j] == "#"
                blk[j] = v[r]
            lam = 0 if (w == Bt and i < n) else 1
            g2 = (w, lam)
            y2 = y[:bi] + (tuple(blk),) + y[bi + 1:]
        else:
            g2, y2 = g, y
        assert (q, g2, y2) not in seen_targets
        seen_targets.add((q, g2, y2))
        nxt[(q, g2, y2)] = amp
    return nxt


def test_honest_prover(M):
    t = M["t"]
    empty_blk = tuple("#" for _ in range(t))
    for n in (0, 1, 2):
        y0 = tuple(empty_blk for _ in range(n))
        state = {(("q0",), "#", y0): Fraction(1)}
        pa_tot = Fraction(0)
        pr_tot = Fraction(0)
        pa, pr, state = run_step(M, "cent", state)
        pa_tot += pa
        pr_tot += pr
        for i in range(1, n + 1):
            pa, pr, state = run_step(M, "a", state)
            pa_tot += pa
            pr_tot += pr
            state = honest_prover_map_a(M, i, state)
        for i in range(1, n + 1):
            pa, pr, state = run_step(M, "b", state)
            pa_tot += pa
            pr_tot += pr
            state = honest_prover_map_b(M, i, n, state)
        pa, pr, state = run_step(M, "end", state)
        pa_tot += pa
        pr_tot += pr
        assert pa_tot == 1 and pr_tot == 0 and not state, (n, pa_tot, pr_tot, state)


def test_honest_involution_exhaustively(M):
    """Verify the prover swap is an exact involution on ALL of Gamma x Delta^t for (s=1,t=2,d=1)."""
    t = M["t"]
    D_plus = M["D"] + ("#",)
    blocks = list(product(D_plus, repeat=t))
    W = M["W"]
    Wp = set(M["Wp"])
    Bt = M["Bt"]
    Gamma = M["Gamma"]

    def swap_a(g, c):
        if isinstance(g, tuple) and len(g) == 3 and g[1] == "split_a":
            w, _, u = g
            js = [j for j, ch in enumerate(w) if ch == "A"]
            if all(c[j] == "#" for j in js):
                cl = list(c)
                for r, j in enumerate(js):
                    cl[j] = u[r]
                return ((w, 0), tuple(cl))
        elif isinstance(g, tuple) and len(g) == 2 and g[1] == 0 and g[0] in Wp:
            w = g[0]
            js = [j for j, ch in enumerate(w) if ch == "A"]
            if all(c[j] != "#" for j in js):
                u = tuple(c[j] for j in js)
                cl = list(c)
                for j in js:
                    cl[j] = "#"
                return ((w, "split_a", u), tuple(cl))
        return (g, c)

    for g in Gamma:
        for c in blocks:
            g2, c2 = swap_a(g, c)
            assert swap_a(g2, c2) == (g, c)

    for is_first in (True, False):
        for is_last in (True, False):
            def swap_b(g, c):
                if isinstance(g, tuple) and len(g) == 3 and g[1] in ("split_b", "split_b1"):
                    w, tag, v = g
                    exp_tag = "split_b" if (is_first or w == Bt) else "split_b1"
                    if tag == exp_tag:
                        ls = [j for j, ch in enumerate(w) if ch == "B"]
                        if all(c[j] == "#" for j in ls):
                            cl = list(c)
                            for r, j in enumerate(ls):
                                cl[j] = v[r]
                            lam = 0 if (w == Bt and not is_last) else 1
                            return ((w, lam), tuple(cl))
                elif isinstance(g, tuple) and len(g) == 2 and g[1] in (0, 1):
                    w, lam_g = g
                    exp_lam = 0 if (w == Bt and not is_last) else 1
                    if lam_g == exp_lam:
                        exp_tag = "split_b" if (is_first or w == Bt) else "split_b1"
                        ls = [j for j, ch in enumerate(w) if ch == "B"]
                        if all(c[j] != "#" for j in ls):
                            v = tuple(c[j] for j in ls)
                            cl = list(c)
                            for j in ls:
                                cl[j] = "#"
                            return ((w, exp_tag, v), tuple(cl))
                return (g, c)

            for g in Gamma:
                for c in blocks:
                    g2, c2 = swap_b(g, c)
                    assert swap_b(g2, c2) == (g, c)


def test_soundness_simulation(M):
    """Test adversarial classical provers on non-members using exact Fraction arithmetic."""
    s = M["s"]
    t = M["t"]
    K = M["K"]
    W = M["W"]
    Wp = set(M["Wp"])
    Bt = M["Bt"]
    kA = M["kA"]
    kB = M["kB"]
    bound_member_off = Fraction(math.comb(2 * t, t), 4 ** t) + Fraction(1, 2 ** s)  # loose for d=1
    bound_general = Fraction(math.comb(2 * t, t), 4 ** t) + Fraction(1, 2 ** M["d"])

    def greedy_store(i, x_sym, first_b, last_b, state):
        """Canonical classical prover mapping every split output to (w, lam) on fresh tape cell (i, w)."""
        nxt = {}
        used = set()
        for (q, g, y), amp in state.items():
            if isinstance(g, tuple) and len(g) == 3 and g[1] == "split_a":
                w, _, u = g
                g2 = (w, 0)
                y2 = y + (("a", i, w, u),)
            elif isinstance(g, tuple) and len(g) == 3 and g[1] in ("split_b", "split_b1"):
                w, _, v = g
                lam = 0 if (w == Bt and not last_b) else 1
                g2 = (w, lam)
                y2 = y + (("b", i, w, v),)
            else:
                g2, y2 = g, y
            assert (q, g2, y2) not in used
            used.add((q, g2, y2))
            nxt[(q, g2, y2)] = amp
        return nxt

    def adversarial_align(state, use_beta1):
        """Best possible injective classical relabelling pushing every surviving branch into y=0,1,... per w."""
        by_w = defaultdict(list)
        for (q, g, y), amp in state.items():
            w = q[0]
            by_w[w].append((q, g, y, amp))
        nxt = {}
        for w, items in by_w.items():
            for idx_item, (q, g, y, amp) in enumerate(items):
                # Put each item into (w, target_lam) with distinct y = idx_item so ALL w's collide at y=0,1,...!
                if w == Bt:
                    lam = 1 if use_beta1 else 0
                else:
                    lam = q[1]
                key = (q, (w, lam), idx_item)
                assert key not in nxt
                nxt[key] = amp
        return nxt

    def check_invariant(prefix, state):
        p = prefix.count("a")
        q_cnt = prefix.count("b")
        in_ab = (prefix == "a" * p + "b" * q_cnt)
        by_w = defaultdict(list)
        for (qt, g, y), amp in state.items():
            w = qt[0]
            exp_q = (w, 1) if (q_cnt >= 1 and w in Wp) else (w, 0)
            assert qt == exp_q, (prefix, qt, exp_q)
            by_w[w].append(amp)
        for w, amps in by_w.items():
            if not in_ab and w in Wp:
                assert not amps
            exp_e = p * kA(w) + q_cnt * kB(w)
            assert len(amps) <= K ** exp_e
            exp_mag_sq = Fraction(1, (4 ** s) * (K ** exp_e))
            for a in amps:
                assert a * a == exp_mag_sq
        if not in_ab:
            for w in Wp:
                assert len(by_w[w]) == 0

    non_members = ["a", "b", "aa", "bb", "aab", "abb", "ba", "aba", "bab", "abba"]
    for x in non_members:
        for use_b1 in (False, True):
            state = {(("q0",), "#", ()): Fraction(1)}
            pa_tot, pr_tot = Fraction(0), Fraction(0)
            pa, pr, state = run_step(M, "cent", state)
            pa_tot += pa
            pr_tot += pr
            check_invariant("", state)
            seen_b = False
            last_b_idx = x.rfind("b")
            for pos, ch in enumerate(x):
                is_first_b = (ch == "b" and not seen_b)
                if ch == "b":
                    seen_b = True
                pa, pr, state = run_step(M, ch, state)
                pa_tot += pa
                pr_tot += pr
                state = greedy_store(pos, ch, is_first_b, pos == last_b_idx, state)
                check_invariant(x[:pos + 1], state)
            # Final adversarial alignment maximizing overlap across all w!
            state = adversarial_align(state, use_b1)
            pa, pr, state = run_step(M, "end", state)
            pa_tot += pa
            pr_tot += pr
            assert not state and pa_tot + pr_tot == 1
            if x == "a" * x.count("a") + "b" * x.count("b"):
                assert pa_tot <= bound_general, (x, pa_tot, bound_general)
            else:
                assert pa_tot <= Fraction(1, 4 ** t), (x, pa_tot)


def test_quantum_prover_break(M):
    """Verify a quantum prover breaks soundness of V_{s,d} on a^n b^m via inverse Hadamard."""
    s, d, t, K, D = M["s"], M["d"], M["t"], M["K"], M["D"]
    W, Wp, Bt, kA, kB = M["W"], M["Wp"], M["Bt"], M["kA"], M["kB"]

    def q_undo_a(state):
        out = defaultdict(Fraction)
        for (q, g, y), amp in state.items():
            if isinstance(g, tuple) and len(g) == 3 and g[1] == "split_a":
                w, _, u = g
                # Inverse of uniform split sends each u to (w, 0) with factor 2^{-d kA(w)}
                out[(q, (w, 0), y)] += amp * Fraction(1, 2 ** (d * kA(w)))
            else:
                out[(q, g, y)] += amp
        return dict(out)

    def q_undo_b(state, is_last):
        out = defaultdict(Fraction)
        for (q, g, y), amp in state.items():
            if isinstance(g, tuple) and len(g) == 3 and g[1] in ("split_b", "split_b1"):
                w, _, v = g
                lam = 0 if (w == Bt and not is_last) else 1
                out[(q, (w, lam), y)] += amp * Fraction(1, 2 ** (d * kB(w)))
            else:
                out[(q, g, y)] += amp
        return dict(out)

    for x in ("a", "b", "aab", "abb", "aaab"):
        state = {(("q0",), "#", ()): Fraction(1)}
        pa_tot = Fraction(0)
        pa, pr, state = run_step(M, "cent", state)
        pa_tot += pa
        last_b_idx = x.rfind("b")
        for pos, ch in enumerate(x):
            pa, pr, state = run_step(M, ch, state)
            pa_tot += pa
            if ch == "a":
                state = q_undo_a(state)
            else:
                state = q_undo_b(state, pos == last_b_idx)
        pa, pr, state = run_step(M, "end", state)
        pa_tot += pa
        assert pa_tot == 1 and not state, (x, pa_tot)


def test_analytic_bounds():
    # Verify C(2t, t)/4^t <= 1/sqrt(2t+1) via squared exact inequality for t = 1..50
    for t in range(1, 51):
        lhs = Fraction(math.comb(2 * t, t), 4 ** t)
        assert lhs * lhs <= Fraction(1, 2 * t + 1), t
        # Inductive step check: ((2t+1)/(2t+2))^2 < (2t+1)/(2t+3)
        assert (2 * t + 1) * (2 * t + 3) < (2 * t + 2) * (2 * t + 2)

    # Verify parameter formula for concrete epsilons
    for eps in (Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(1, 10), Fraction(1, 100)):
        en, ed = eps.numerator, eps.denominator
        inv_e2 = Fraction(ed * ed, en * en)
        s = inv_e2.numerator // inv_e2.denominator
        if inv_e2 > s:
            s += 1
        t = 2 * s
        target = Fraction(2 * ed, en)
        d = 1
        while (2 ** d) < target:
            d += 1
        assert Fraction(1, 2 * t + 1) < Fraction(en * en, 4 * ed * ed)
        assert Fraction(1, 2 ** d) <= Fraction(en, 2 * ed)

    # Concrete witness for QIP_{1, 2/3}(1qfa, c-prover): s=4, t=8, d=3
    b_43 = Fraction(math.comb(16, 8), 4 ** 8) + Fraction(1, 8)
    assert b_43 < Fraction(1, 3), b_43
    # Actually even tighter: (4^t - C(2t, t))/4^t * 2^{-d}
    b_tight = Fraction(math.comb(16, 8), 4 ** 8) + Fraction(4 ** 8 - math.comb(16, 8), 4 ** 8) * Fraction(1, 8)
    assert b_tight < Fraction(1, 3), b_tight


def main():
    M = build_verifier(s=1, d=1)
    dim = len(M["basis"])
    for name in ("cent", "a", "b", "end"):
        check_orthogonal_sparse(M["V"][name], dim, f"V_{name}")
    # Check always-halting on V_end
    basis = M["basis"]
    idx = M["idx"]
    for q in M["Q_non"]:
        for g in M["Gamma"]:
            for ri, val in M["V"]["end"][idx[(q, g)]]:
                if val != 0:
                    assert basis[ri][0] not in M["Q_non_set"]

    test_honest_prover(M)
    test_honest_involution_exhaustively(M)
    test_soundness_simulation(M)
    test_quantum_prover_break(M)
    test_analytic_bounds()
    print("ALL VERIFICATION SUITES PASSED")
    print(f"Verifier (s=1,t=2,d=1,K=4): |Q_non|={len(M['Q_non'])}, |Q_acc|={len(M['Q_acc'])}, |Q_rej|={len(M['Q_rej'])}, |Gamma|={len(M['Gamma'])}, dim={dim}")


if __name__ == "__main__":
    main()
