"""Exact zero-float verifier for Wu (arXiv:1106.1235v1, EPTCS 54:116-130, 2011):
L_pca is not recognizable by any Data Automaton (Theorem 1) nor directly by any
Extended Data Automaton (Corollary 2).

Zero floats, zero '/', zero float() calls.
"""

import math
import random


def in_L_pca(tags, data):
    assert len(tags) == len(data)
    last_a = {}
    last_diff_b = {}
    # Direct O(n^2) exact spec check
    n = len(tags)
    for i in range(n):
        if tags[i] != "a":
            continue
        for j in range(i + 1, n):
            if tags[j] == "a" and data[j] == data[i]:
                if not any(tags[k] == "b" and data[k] != data[i] for k in range(i + 1, j)):
                    return False
    return True


def in_L_pca_fast(tags, data):
    # O(n) equivalent: for each data value d, between consecutive (a, d) positions i < j
    # there must be a b-position k with data[k] != d.
    # Track last two distinct b data values seen so far and their positions:
    # the most recent b position b1_pos (with value b1_val) and the most recent b position
    # b2_pos with value != b1_val.
    b1_pos = -1
    b1_val = None
    b2_pos = -1
    last_a = {}
    for idx, (t, d) in enumerate(zip(tags, data)):
        if t == "b":
            if d != b1_val:
                b2_pos = b1_pos
                b1_pos = idx
                b1_val = d
            else:
                b1_pos = idx
        else:
            prev = last_a.get(d)
            if prev is not None:
                # Does there exist b in (prev, idx) with val != d?
                if b1_val is not None and b1_val != d and b1_pos > prev:
                    pass
                elif b2_pos > prev:
                    pass
                else:
                    return False
            last_a[d] = idx
    return True


def find_mono_2path(n, chi):
    # Lemma 1 constructive proof via outgoing color sets S(k)
    seen = {}
    for r in range(1, n + 1):
        out_set = frozenset(chi[(r, s)] for s in range(r + 1, n + 1))
        if out_set in seen:
            r1, r2 = seen[out_set], r
            col = chi[(r1, r2)]
            for r3 in range(r2 + 1, n + 1):
                if chi[(r2, r3)] == col:
                    return (r1, r2, r3, col)
            raise AssertionError("impossible: col must be in S(r2)")
        seen[out_set] = r
    raise AssertionError("impossible: n = 2^c + 1 forces S(r1) = S(r2)")


def check_lemma1():
    # Exhaustive check for c=2, n=5 (2^10 = 1024 colorings)
    edges5 = [(r, s) for r in range(1, 6) for s in range(r + 1, 6)]
    for mask in range(1 << len(edges5)):
        chi = {e: (mask >> idx) & 1 for idx, e in enumerate(edges5)}
        r1, r2, r3, col = find_mono_2path(5, chi)
        assert 1 <= r1 < r2 < r3 <= 5
        assert chi[(r1, r2)] == col == chi[(r2, r3)]

    # Verify sharpness counterexample at c=2, n=4:
    chi4 = {(1, 2): 2, (1, 3): 1, (1, 4): 1, (2, 3): 1, (2, 4): 1, (3, 4): 2}
    for r1 in range(1, 5):
        for r2 in range(r1 + 1, 5):
            for r3 in range(r2 + 1, 5):
                assert chi4[(r1, r2)] != chi4[(r2, r3)]

    # Random tests for c=3 (n=9) and c=4 (n=17)
    rng = random.Random(20261223)
    for c, trials in ((3, 300), (4, 150)):
        n = (1 << c) + 1
        edges = [(r, s) for r in range(1, n + 1) for s in range(r + 1, n + 1)]
        for _ in range(trials):
            chi = {e: rng.randrange(c) for e in edges}
            r1, r2, r3, col = find_mono_2path(n, chi)
            assert 1 <= r1 < r2 < r3 <= n
            assert chi[(r1, r2)] == col == chi[(r2, r3)]


def build_base_word(n):
    tags = []
    data = []
    i_pos = {}
    j_pos = {}
    block_of = []
    for k in range(1, n + 1):
        for s in range(k + 1, n + 1):
            i_pos[(k, s)] = len(tags)
            tags.append("a")
            data.append((k, s))
            block_of.append(k)
        for r in range(1, k):
            j_pos[(r, k)] = len(tags)
            tags.append("a")
            data.append((r, k))
            block_of.append(k)
        if k < n:
            tags.append("b")
            data.append(0)
            block_of.append(-k)
    assert len(tags) == n * n - 1
    return tags, data, i_pos, j_pos, block_of


def class_strings(data, out):
    classes = {}
    for d, ch in zip(data, out):
        classes.setdefault(d, []).append(ch)
    return {d: tuple(v) for d, v in classes.items()}


def check_theorem1():
    rng = random.Random(11061235)
    tested = 0
    for g in (1, 2, 3):
        n = (1 << (g * g)) + 1
        tags, data, i_pos, j_pos, block_of = build_base_word(n)
        assert in_L_pca_fast(tags, data)
        if g <= 2:
            assert in_L_pca(tags, data)

        # Build several adversarial output assignments w' (incl. avoiding alpha==beta on edges)
        outs = []
        # 1. Alternating/block-dependent coloring trying to avoid cc
        outs.append([((block_of[idx] if block_of[idx] > 0 else 0) % g) for idx in range(len(tags))])
        # 2. First half of each block gets 0, second half gets 1%g (tries to make alpha != beta)
        out_split = []
        for idx in range(len(tags)):
            if tags[idx] == "b":
                out_split.append(0)
            else:
                k = block_of[idx]
                d = data[idx]
                out_split.append(0 if d[0] == k else (1 if g >= 2 else 0))
        outs.append(out_split)
        # 3. Random coloring
        if g <= 2:
            for _ in range(5):
                outs.append([rng.randrange(g) for _ in range(len(tags))])
        else:
            outs.append([rng.randrange(g) for _ in range(len(tags))])

        for out in outs:
            chi = {(r, s): (out[i_pos[(r, s)]], out[j_pos[(r, s)]]) for r in range(1, n + 1) for s in range(r + 1, n + 1)}
            r1, r2, r3, (alpha, beta) = find_mono_2path(n, chi)
            p1 = i_pos[(r1, r2)]
            p3 = i_pos[(r2, r3)]
            p2 = j_pos[(r1, r2)]
            p4 = j_pos[(r2, r3)]
            assert p1 < p3 < p2 < p4
            assert block_of[p3] == r2 and block_of[p2] == r2
            assert all(tags[idx] == "a" for idx in range(p3, p2 + 1))

            data2 = list(data)
            d1, d2 = (r1, r2), (r2, r3)
            data2[p1] = d2
            data2[p3] = d1
            assert not in_L_pca_fast(tags, data2)
            if g <= 2:
                assert not in_L_pca(tags, data2)

            # Exact class-string preservation on every single class!
            if g <= 2:
                assert class_strings(data, out) == class_strings(data2, out)
            else:
                # Check changed classes d1, d2 directly (and note all other positions untouched)
                assert out[p3] == alpha and out[p2] == beta
                assert out[p1] == alpha and out[p4] == beta
                assert (out[p1], out[p2]) == (alpha, beta) == (out[p3], out[p2])
                assert (out[p3], out[p4]) == (alpha, beta) == (out[p1], out[p4])
            tested += 1
    return tested


def check_corollary2_eda():
    # 1. Verify 0-cycle congruence lemma on all deterministic maps for t = 1..3
    for t in (1, 2, 3):
        tfac = math.factorial(t)
        P = 2 * tfac
        assert P - 1 >= t
        # Enumerate all t^t functions delta0: {0..t-1} -> {0..t-1}
        for code in range(t ** t):
            delta0 = []
            x = code
            for _ in range(t):
                delta0.append(x % t)
                x //= t
            for q in range(t):
                seq = [q]
                for _ in range(3 * P + 5):
                    seq.append(delta0[seq[-1]])
                for u in range(t, 2 * P + 5):
                    for v in range(u, 3 * P + 5, tfac):
                        assert seq[u] == seq[v], (t, delta0, q, u, v)

    # 2. Full end-to-end EDA simulation for t=3, g=2 (P=12, n=17, total len=3468)
    t = 3
    g = 2
    P = 2 * math.factorial(t)  # 12
    n = (1 << (g * g)) + 1  # 17
    rng = random.Random(20110607)

    # Non-trivial 3-state complete DFA over {0, 1} union {'Z'} (where 'Z' denotes the blank 0 symbol)
    delta = {
        (0, "Z"): 1, (1, "Z"): 2, (2, "Z"): 1,  # tail of length 1 + 2-cycle
        (0, 0): 2, (1, 0): 0, (2, 0): 1,
        (0, 1): 1, (1, 1): 2, (2, 1): 0,
    }
    q0 = 0

    def run_dfa_class(out, target_pos_set):
        st = q0
        for idx, ch in enumerate(out):
            st = delta[(st, ch if idx in target_pos_set else "Z")]
        return st

    # Build padded word
    tags = []
    data = []
    dummy_id = 1
    for _ in range(P):
        tags.append("a")
        data.append(("D", dummy_id))
        dummy_id += 1
    base_tags, base_data, bi, bj, bblk = build_base_word(n)
    i_pos = {}
    j_pos = {}
    real_pos = []
    for bidx, (tg, dt) in enumerate(zip(base_tags, base_data)):
        pos = len(tags)
        assert pos % P == 0 and pos >= P
        tags.append(tg)
        data.append(dt)
        real_pos.append(pos)
        if tg == "a":
            k = bblk[bidx]
            if dt[0] == k:
                i_pos[dt] = pos
            else:
                j_pos[dt] = pos
        for _ in range(P - 1):
            tags.append("a")
            data.append(("D", dummy_id))
            dummy_id += 1
    assert in_L_pca_fast(tags, data)

    # Random transducer output w'
    out = [rng.randrange(g) for _ in range(len(tags))]
    chi = {(r, s): (out[i_pos[(r, s)]], out[j_pos[(r, s)]]) for r in range(1, n + 1) for s in range(r + 1, n + 1)}
    r1, r2, r3, (alpha, beta) = find_mono_2path(n, chi)
    p1, p3, p2, p4 = i_pos[(r1, r2)], i_pos[(r2, r3)], j_pos[(r1, r2)], j_pos[(r2, r3)]
    assert p1 < p3 < p2 < p4
    assert all(tags[idx] == "a" for idx in range(p3, p2 + 1))

    # Verify DFA final states match identically for d1 and d2!
    s_d1_old = run_dfa_class(out, {p1, p2})
    s_d1_new = run_dfa_class(out, {p3, p2})
    s_d2_old = run_dfa_class(out, {p3, p4})
    s_d2_new = run_dfa_class(out, {p1, p4})
    assert s_d1_old == s_d1_new and s_d2_old == s_d2_new

    data2 = list(data)
    data2[p1] = (r2, r3)
    data2[p3] = (r1, r2)
    assert not in_L_pca_fast(tags, data2)
    return len(tags)


def check_pca_automaton_example():
    # Example exm-pca: 3-state 0-priority class automaton over {a,b} x {0,1}
    # q0: no unmatched 'a' seen yet
    # q1: saw (a, 1) and no (b, 0) since
    # q_rej: saw another (a, 1) while in q1
    def pca_accepts(tags, data):
        for target in set(data):
            st = 0
            for t, d in zip(tags, data):
                bit = 1 if d == target else 0
                if st == 0:
                    if t == "a" and bit == 1:
                        st = 1
                elif st == 1:
                    if t == "a" and bit == 1:
                        st = 2
                    elif t == "b" and bit == 0:
                        st = 0
                else:
                    st = 2
            if st == 2:
                return False
        return True

    def rgs(n, max_v=0, pref=()):
        if n == 0:
            yield pref
            return
        for v in range(max_v + 1):
            yield from rgs(n - 1, max(max_v, v + 1), pref + (v,))

    checked = 0
    for length in range(1, 6):
        # Enumerate all set partitions of length 1..5 via restricted growth strings
        for mask in range(1 << length):
            tags = ["a" if ((mask >> i) & 1) == 0 else "b" for i in range(length)]
            for data in rgs(length):
                assert pca_accepts(tags, data) == in_L_pca(tags, data)
                assert in_L_pca(tags, data) == in_L_pca_fast(tags, data)
                checked += 1
    return checked


def main():
    check_lemma1()
    n_t1 = check_theorem1()
    eda_len = check_corollary2_eda()
    n_pca = check_pca_automaton_example()
    print(f"PASS lemma1=OK theorem1_tests={n_t1} corollary2_eda_len={eda_len} pca_exm_checked={n_pca}")


if __name__ == "__main__":
    main()
