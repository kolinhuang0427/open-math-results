#!/usr/bin/env python3
"""Exact pure-stdlib verification of targets/amarilli-1707.04310-cts-k1-k2-pcomplete/PROOF.md."""

import itertools
import random


def in_k1(w: str) -> bool:
    i = 0
    while i + 1 < len(w) and w[i : i + 2] == "ab":
        i += 2
    rem = w[i:]
    return rem == "" or rem[0] == "b"


def in_k2(w: str) -> bool:
    i = 0
    while i + 1 < len(w) and w[i : i + 2] == "ab":
        i += 2
    rem = w[i:]
    return rem == "" or rem.startswith("aa")


def swap_ab(w: str) -> str:
    return "".join("b" if c == "a" else "a" for c in w)


def cts_k1_greedy(labels, edges) -> bool:
    n = len(labels)
    rem = set(range(n))
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    while rem:
        if any(labels[v] == "b" and indeg[v] == 0 for v in rem):
            return True
        picked = None
        for v in rem:
            if labels[v] == "a" and indeg[v] == 0:
                for w in adj[v]:
                    if w in rem and labels[w] == "b" and indeg[w] == 1:
                        picked = (v, w)
                        break
                if picked is not None:
                    break
        if picked is None:
            return False
        for x in picked:
            rem.remove(x)
            for y in adj[x]:
                if y in rem:
                    indeg[y] -= 1
    return True


def cts_bf(labels, edges, lang: str) -> bool:
    n = len(labels)
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    memo = {}

    def dfs(st: int, mask: int) -> bool:
        if mask == 0:
            return st == 0
        key = (st, mask)
        if key in memo:
            return memo[key]
        ans = False
        for v in range(n):
            if not ((mask >> v) & 1) or indeg[v] != 0:
                continue
            ch = labels[v]
            if lang == "K1":
                if st == 0 and ch == "b":
                    ans = True
                    break
                if st == 1 and ch == "a":
                    continue
                nst = 1 if st == 0 else 0
            else:
                if st == 1 and ch == "a":
                    ans = True
                    break
                if st == 0 and ch == "b":
                    continue
                nst = 1 if st == 0 else 0
            for u in adj[v]:
                indeg[u] -= 1
            if dfs(nst, mask ^ (1 << v)):
                ans = True
            for u in adj[v]:
                indeg[u] += 1
            if ans:
                break
        memo[key] = ans
        return ans

    return dfs(0, (1 << n) - 1)


def frame(labels, edges, c: str, d: str):
    n = len(labels)
    lbl2 = [swap_ab(ch) for ch in labels] + [c, d]
    r, q = n, n + 1
    e2 = list(edges) + [(r, v) for v in range(n)] + [(v, q) for v in range(n)]
    return lbl2, e2


def reduce_nand_cvp_to_k1(n_in: int, inp_vals, gates):
    """Exact reduction from PROOF.md Theorem 5.
    gates: list of (u, v) for g = n_in .. n_in + len(gates) - 1 (1-indexed inputs 0..n_in-1 internally).
    """
    m = n_in + len(gates)
    # Build C'
    cp = []  # (kind, val, parents_set)

    def add_node(kind, val, parents):
        ps = []
        for q in parents:
            if q not in ps:
                ps.append(q)
        cp.append((kind, val, ps))
        return len(cp) - 1

    val_g = list(inp_vals)
    pos = []
    neg = []
    for i in range(n_in):
        pos.append(add_node("IN", inp_vals[i], []))
        neg.append(add_node("IN", 1 - inp_vals[i], []))
    for u, v in gates:
        vu, vv = val_g[u], val_g[v]
        vg = 1 - (vu & vv)
        val_g.append(vg)
        gF = add_node("AND", vu & vv, [pos[u], pos[v]])
        gmid = add_node("AND", 1 - vu, [neg[u]])
        gh = add_node("AND", vu & (1 - vv), [pos[u], neg[v]])
        assert cp[gmid][1] + cp[gh][1] <= 1  # (P1) disjointness
        assert cp[gmid][0] == "AND" and cp[gh][0] == "AND"  # (P2)
        gT = add_node("DOR", cp[gmid][1] | cp[gh][1], [gmid, gh])
        assert cp[gT][1] == vg and cp[gF][1] == 1 - vg
        pos.append(gT)
        neg.append(gF)
    out_raw = pos[m - 1]
    fin = add_node("AND", cp[out_raw][1], [out_raw])
    out_val = cp[fin][1]
    assert out_val == val_g[m - 1]

    # Build G
    labels = []
    edges = []
    edge_set = set()

    def add_v(ch):
        labels.append(ch)
        return len(labels) - 1

    def add_e(u, v):
        assert u != v
        if (u, v) not in edge_set:
            edge_set.add((u, v))
            edges.append((u, v))

    s = add_v("a")
    b_win = add_v("b")
    a_of = []
    for kind, val, ps in cp:
        ap = add_v("a")
        a_of.append(ap)
        if kind == "IN":
            if val == 1:
                add_e(ap, add_v("b"))
            else:
                add_e(s, ap)
        elif kind == "AND":
            for q in ps:
                add_e(a_of[q], ap)
            add_e(ap, add_v("b"))
        else:
            q1, q2 = ps
            b1, b2 = add_v("b"), add_v("b")
            add_e(a_of[q1], b1)
            add_e(ap, b1)
            add_e(a_of[q2], b2)
            add_e(ap, b2)
    add_e(a_of[fin], b_win)

    # Verify size bound and acyclicity (Kahn)
    assert len(labels) <= 9 * m + 4
    indeg = [0] * len(labels)
    adj = [[] for _ in range(len(labels))]
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
        assert indeg[v] <= 2
    q = [v for v in range(len(labels)) if indeg[v] == 0]
    seen = 0
    while q:
        u = q.pop()
        seen += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    assert seen == len(labels)
    return labels, edges, out_val


def main():
    # 1. Lemma 3 exact word-level verification for all |w| <= 10 (2047 words)
    for L in range(11):
        for tup in itertools.product("ab", repeat=L):
            w = "".join(tup)
            assert in_k1(w) == in_k2("a" + swap_ab(w) + "b"), w
            if L % 2 == 0:
                assert in_k2(w) == in_k1("a" + swap_ab(w) + "b"), w
            else:
                assert in_k2(w) == in_k1("a" + swap_ab(w) + "a"), w
    # Confirm counterexample to closureproof.tex L72 claim a^{-1} K_1 b^{-1} == swap(K_2)
    assert in_k1("abb") and not in_k2(swap_ab("b"))

    # 2. Lemma 4 greedy vs brute force on 1000 random DAGs (and K2 via parity frame)
    rng = random.Random(20261212)
    for _ in range(1000):
        n = rng.randint(1, 10)
        lbls = [rng.choice("ab") for _ in range(n)]
        es = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.35]
        g1 = cts_k1_greedy(lbls, es)
        b1 = cts_bf(lbls, es, "K1")
        assert g1 == b1
        # Verify frame reductions K1 -> K2 and K2 -> K1
        if n <= 8:
            l2, e2 = frame(lbls, es, "a", "b")
            assert cts_bf(l2, e2, "K2") == b1
            d = "b" if n % 2 == 0 else "a"
            l1p, e1p = frame(lbls, es, "a", d)
            assert cts_k1_greedy(l1p, e1p) == cts_bf(lbls, es, "K2")

    # 3. Theorem 5: edge cases (m=n input-only, self-input NAND u==v, 0/1 outputs)
    for x in (0, 1):
        lbls, es, val = reduce_nand_cvp_to_k1(1, [x], [])
        assert cts_k1_greedy(lbls, es) == bool(val)
        assert cts_bf(lbls, es, "K1") == bool(val)
        l2, e2 = frame(lbls, es, "a", "b")
        assert cts_bf(l2, e2, "K2") == bool(val)
    for x in (0, 1):
        lbls, es, val = reduce_nand_cvp_to_k1(1, [x], [(0, 0)])  # NOT x via u == v
        assert val == 1 - x
        assert cts_k1_greedy(lbls, es) == bool(val)
        assert cts_bf(lbls, es, "K1") == bool(val)
        l2, e2 = frame(lbls, es, "a", "b")
        assert cts_bf(l2, e2, "K2") == bool(val)

    # 4. Theorem 5: all 2^4 = 16 inputs on a deep NAND circuit with fanout & self-NAND
    deep_gates = [
        (0, 1),  # 4: NAND(x0, x1)
        (2, 2),  # 5: NOT(x2)
        (4, 3),  # 6: NAND(g4, x3)
        (4, 5),  # 7: NAND(g4, g5)
        (6, 7),  # 8: NAND(g6, g7)
        (8, 8),  # 9: NOT(g8)
    ]
    for bits in range(16):
        inps = [(bits >> i) & 1 for i in range(4)]
        lbls, es, val = reduce_nand_cvp_to_k1(4, inps, deep_gates)
        assert cts_k1_greedy(lbls, es) == bool(val)

    # 5. Theorem 5: 2000 random NAND circuits (incl. u==v and high fanout)
    t_cnt = f_cnt = bf_cnt = 0
    for _ in range(2000):
        n_in = rng.randint(1, 6)
        inps = [rng.randrange(2) for _ in range(n_in)]
        n_g = rng.randint(0, 15)
        gates = [(rng.randrange(n_in + g), rng.randrange(n_in + g)) for g in range(n_g)]
        lbls, es, val = reduce_nand_cvp_to_k1(n_in, inps, gates)
        assert cts_k1_greedy(lbls, es) == bool(val)
        if len(lbls) <= 14:
            assert cts_bf(lbls, es, "K1") == bool(val)
            l2, e2 = frame(lbls, es, "a", "b")
            assert cts_bf(l2, e2, "K2") == bool(val)
            bf_cnt += 1
        if val:
            t_cnt += 1
        else:
            f_cnt += 1

    print(
        f"PASS: Lemma 3 (2047 words + L72 bug confirmed), Lemma 4 (1000 DAGs), "
        f"Theorem 5 (edge cases + 16/16 deep + 2000 random: TRUE={t_cnt}, FALSE={f_cnt}, BF_K1+K2={bf_cnt})"
    )


if __name__ == "__main__":
    main()
