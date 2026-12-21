r"""Exact zero-float, zero-division verifier for piao-salomaa-1008.1657-wdta-horiz-tight.

Checks:
1. Exact combinatorial identity for Phi(d_1, ..., d_r) and strict bound
   U_{cup,sigma} - H_{cup,sigma} >= (7/3) m n > 0 (checked as
   3 * (U - H) >= 7 * m * n) across ranges of (m, n, d).
2. Explicit non-vacuous witness WDTAs A_1, A_2 for (m, n, d) in
   {(3, 3, 2), (3, 3, 3), (4, 3, 2)}: completeness, minimality (partition
   refinement), pairwise disjointness, non-emptiness, vertical reachability,
   and vertical pairwise distinguishability.
3. Explicit improved union WDTA B_cup (handling (x, dead) and (dead, y) via
   R_{i,sigma} and sentinels bot_1, bot_2, bot_{q,p}): verifies exact
   completeness, pairwise disjointness, strict horizontal state savings below
   Lemma 3.1's bound U_{cup,sigma}, and exact tree-language equivalence
   L(B_cup) == L(A_1) U L(A_2) on leaves, height-1, and height-2 test trees.
4. Incomplete-DFA remark: minimal incomplete DFA of {b}^* \ {b} has 3 > 1*2 states.
5. Exponential asymptotic gap ratios (checked via exact cross-multiplication).
"""

import ast
import itertools
from collections import deque
from pathlib import Path


def assert_zero_float_zero_div():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float constant found at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"division operator found at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call found at line {node.lineno}")


def prod(vals):
    out = 1
    for v in vals:
        out *= v
    return out


def phi(ds):
    r = len(ds)
    total = prod(d - 1 for d in ds)
    for i in range(r):
        total += prod(ds[j] - 1 for j in range(r) if j != i)
    return total


def check_phi_identity_and_margin():
    # Exact identity on small tuples
    tuples = (
        [(2, 2), (2, 3), (3, 3), (2, 2, 2), (2, 3, 4), (3, 3, 3), (2, 2, 2, 2), (2, 3, 3, 4), (3, 3, 3, 3), (5, 5, 5)]
    )
    for ds in tuples:
        lhs = prod(ds) - phi(ds)
        rhs = 0
        r = len(ds)
        for k in range(2, r + 1):
            for S in itertools.combinations(range(r), k):
                Sset = set(S)
                rhs += prod(ds[j] - 1 for j in range(r) if j not in Sset)
        assert lhs == rhs, f"Phi identity mismatch for {ds}: {lhs} != {rhs}"
        assert lhs >= (1 << r) - r - 1, f"Phi lower gap failed for {ds}"

    # Check Lemma 1(2) for r=3, ds=(3,4,4)
    ds = (3, 4, 4)
    p = phi(ds)
    for e0 in range(1, ds[0]):
        for r0 in range(1, ds[0] - e0 + 1):
            for e1 in range(1, ds[1]):
                for r1 in range(1, ds[1] - e1 + 1):
                    for e2 in range(1, ds[2]):
                        for r2 in range(1, ds[2] - e2 + 1):
                            val = r0 * r1 * r2 + e0 * r1 * r2 + e1 * r0 * r2 + e2 * r0 * r1
                            assert val <= p

    # Check exact margin bound 3 * (U - H) >= 7 * m * n for all 3 <= m, n <= 8, uniform and mixed d >= 2
    for m in range(3, 9):
        for n in range(3, 9):
            for d1_base, d2_base in [(2, 2), (2, 3), (3, 3), (2, 5), (5, 5)]:
                d1s = [d1_base + (i % 2) for i in range(m)]
                d2s = [d2_base + (j % 2) for j in range(n)]
                U = sum(a * b for a in d1s for b in d2s) + sum(d1s) * prod(d2s) + sum(d2s) * prod(d1s)
                # Worst-case Theorem 1 upper bound across all (r1, r2)
                for r1 in [0, 1, 2, m]:
                    for r2 in [0, 1, 2, n]:
                        if r2 == 0:
                            t2 = sum(a + 1 for a in d1s)
                        elif r2 == 1:
                            t2 = sum(a * (d2s[0] + 1) + 1 for a in d1s)
                        elif r2 == 2:
                            t2 = sum(a * d2s[0] * d2s[1] + 1 for a in d1s)
                        else:
                            t2 = sum(a * (phi(d2s[:r2]) + 1) + 1 for a in d1s)
                        if r1 == 0:
                            t3 = sum(b + 1 for b in d2s)
                        elif r1 == 1:
                            t3 = sum(b * (d1s[0] + 1) + 1 for b in d2s)
                        elif r1 == 2:
                            t3 = sum(b * d1s[0] * d1s[1] + 1 for b in d2s)
                        else:
                            t3 = sum(b * (phi(d1s[:r1]) + 1) + 1 for b in d2s)
                        t1 = sum(a * b + 1 for a in d1s for b in d2s)
                        H = t1 + t2 + t3
                        assert H < U, f"Failed H < U for m={m}, n={n}, r1={r1}, r2={r2}"
                        assert 3 * (U - H) >= 7 * m * n, f"Failed 7mn/3 for m={m}, n={n}"

    # Check exact exponential gap and d=n ratio < 3/4 for large n
    for n in [10, 20, 40]:
        # d = 2
        U2 = 4 * n * n + 2 * n * (1 << (n + 1))
        H2 = 9 * n * n + 10 * n
        assert H2 * (1 << n) < 3 * n * U2
        # d = n: compare H / U with 3/4 (since 2/e < 3/4)
        p_n = prod([n] * n)
        pm_n = prod([n - 1] * (n - 1))
        Un = n * n * n * n + 2 * n * n * p_n
        Hn = n * n * (n * n + 1) + 2 * n * (n * (pm_n * (2 * n - 1) + 1) + 1)
        assert 4 * Hn < 3 * Un, f"Failed 4H < 3U at d=n={n}"


def make_dfa_run(dfa, word):
    s = dfa["start"]
    trans = dfa["trans"]
    for ch in word:
        s = trans[(s, ch)]
    return s


def dfa_reachable_and_min(dfa):
    alpha = dfa["alpha"]
    trans = dfa["trans"]
    start = dfa["start"]
    acc = dfa["acc"]
    seen = {start}
    q = deque([start])
    while q:
        s = q.popleft()
        for ch in alpha:
            assert (s, ch) in trans, f"Incomplete DFA at {(s, ch)}"
            ns = trans[(s, ch)]
            assert ns in dfa["states"]
            if ns not in seen:
                seen.add(ns)
                q.append(ns)
    states = sorted(seen, key=str)
    A = frozenset(s for s in states if s in acc)
    R = frozenset(s for s in states if s not in acc)
    P = [b for b in (A, R) if b]
    while True:
        s2p = {s: idx for idx, blk in enumerate(P) for s in blk}
        newP = []
        changed = False
        for blk in P:
            groups = {}
            for s in blk:
                sig = tuple(s2p[trans[(s, ch)]] for ch in alpha)
                groups.setdefault(sig, []).append(s)
            if len(groups) > 1:
                changed = True
            newP.extend(frozenset(g) for g in groups.values())
        P = newP
        if not changed:
            break
    return len(seen), len(P)


def build_witness_wdta(prefix, own_size, other_size, d, sigma, own_letters, other_letters):
    Q = [f"{prefix}{i}" for i in range(own_size)]
    F = {Q[0]}
    alpha = tuple(Q) + tuple(sigma)
    dfas = {}
    for sym in sigma:
        for i in range(own_size):
            qname = Q[i]
            states = set(range(d))
            trans = {}
            if i == 0:
                T = {own_letters[0]}
                if sym in own_letters[1:]:
                    idx = own_letters.index(sym)
                    T = {own_letters[0], Q[idx]}
                if d == 2:
                    start = 1
                    acc = {1}
                    for s in states:
                        for ch in alpha:
                            trans[(s, ch)] = 1 if ch in T else 0
                else:
                    start = d - 1
                    acc = {d - 1}
                    for s in range(d - 2):
                        for ch in alpha:
                            trans[(s, ch)] = s + 1 if ch == "c" else 0
                    for ch in alpha:
                        if ch == "c":
                            trans[(d - 2, ch)] = d - 2
                        elif ch in T:
                            trans[(d - 2, ch)] = d - 1
                        else:
                            trans[(d - 2, ch)] = 0
                    for ch in alpha:
                        trans[(d - 1, ch)] = 1 if ch == "c" else 0
            else:
                target = own_letters[i]
                start = 0
                acc = {d - 1}
                for s in range(d - 2):
                    for ch in alpha:
                        trans[(s, ch)] = s + 1 if ch == "c" else 0
                for ch in alpha:
                    if ch == "c":
                        trans[(d - 2, ch)] = d - 2
                    elif ch == target:
                        trans[(d - 2, ch)] = d - 1
                    else:
                        trans[(d - 2, ch)] = 0
                for ch in alpha:
                    if ch == "c":
                        trans[(d - 1, ch)] = 1 if d >= 3 else 0
                    elif ch == target:
                        trans[(d - 1, ch)] = d - 1 if d == 2 else 0
                    else:
                        trans[(d - 1, ch)] = 0
            dfas[(qname, sym)] = {
                "states": states,
                "alpha": alpha,
                "trans": trans,
                "start": start,
                "acc": acc,
            }
    return {"Q": Q, "F": F, "sigma": sigma, "dfas": dfas}


def eval_wdta(A, tree):
    label, children = tree
    word = []
    for ch in children:
        if not ch[1]:
            # Leaf symbol contributes its label directly (Piao-Salomaa convention)
            word.append(ch[0])
        else:
            st = eval_wdta(A, ch)
            if st is None:
                return None
            word.append(st)
    hit = None
    for q in A["Q"]:
        dfa = A["dfas"][(q, label)]
        if make_dfa_run(dfa, word) in dfa["acc"]:
            assert hit is None, f"Non-disjoint horizontal languages at {label}, {word}"
            hit = q
    return hit


def accepts_wdta(A, tree):
    st = eval_wdta(A, tree)
    return st is not None and st in A["F"]


def verify_witness_wdta(A, own_letters, d):
    Q = A["Q"]
    for sym in A["sigma"]:
        # Completeness, reachability, minimality, non-emptiness
        for q in Q:
            dfa = A["dfas"][(q, sym)]
            reach, min_sz = dfa_reachable_and_min(dfa)
            assert reach == d and min_sz == d, f"Expected size {d}, got reach={reach}, min={min_sz}"
            # Non-empty witness
            w = () if q == Q[0] else ("c",) * (d - 2) + (own_letters[Q.index(q)],)
            assert make_dfa_run(dfa, w) in dfa["acc"]
        # Pairwise disjointness via product BFS over all q in Q
        start = tuple(A["dfas"][(q, sym)]["start"] for q in Q)
        seen = {start}
        dq = deque([start])
        alpha = A["dfas"][(Q[0], sym)]["alpha"]
        while dq:
            st = dq.popleft()
            n_acc = sum(1 for i, q in enumerate(Q) if st[i] in A["dfas"][(q, sym)]["acc"])
            assert n_acc <= 1, f"Overlap at sym={sym}, st={st}"
            for ch in alpha:
                ns = tuple(A["dfas"][(q, sym)]["trans"][(st[i], ch)] for i, q in enumerate(Q))
                if ns not in seen:
                    seen.add(ns)
                    dq.append(ns)
    # Vertical reachability and distinguishability (use height-1 representative t_0 for q_0 so its label is q_0, not leaf a_0)
    leaf_a0 = (own_letters[0], ())
    assert eval_wdta(A, leaf_a0) == Q[0]
    t0 = (own_letters[0], (("c", ()),) * (d - 2) + ((own_letters[0], ()),))
    assert eval_wdta(A, t0) == Q[0]
    for i in range(1, len(Q)):
        tree_i = (own_letters[0], (("c", ()),) * (d - 2) + ((own_letters[i], ()),))
        assert eval_wdta(A, tree_i) == Q[i]
    for j1 in range(len(Q)):
        for j2 in range(j1 + 1, len(Q)):
            t1 = t0 if j1 == 0 else (own_letters[0], (("c", ()),) * (d - 2) + ((own_letters[j1], ()),))
            t2 = (own_letters[0], (("c", ()),) * (d - 2) + ((own_letters[j2], ()),))
            ctx_root = own_letters[j2]
            w1 = (ctx_root, (("c", ()),) * (d - 2) + (t1,))
            w2 = (ctx_root, (("c", ()),) * (d - 2) + (t2,))
            assert accepts_wdta(A, w2) and not accepts_wdta(A, w1)


def build_improved_union(A1, A2):
    Q1, Q2 = A1["Q"], A2["Q"]
    sigma = A1["sigma"]
    DEAD = "DEAD"
    Q1p = Q1 + [DEAD]
    Q2p = Q2 + [DEAD]
    Q_u = [(q, p) for q in Q1p for p in Q2p if not (q == DEAD and p == DEAD)]
    F_u = {(q, p) for (q, p) in Q_u if (q in A1["F"]) or (p in A2["F"])}
    alpha_u = tuple(Q_u) + tuple(sigma)
    dfas_u = {}

    for sym in sigma:
        # Reachable tuples R_{2,sym} (here all Q2 are active since every language is non-empty)
        st2 = tuple(A2["dfas"][(p, sym)]["start"] for p in Q2)
        R2 = {st2}
        dq = deque([st2])
        alpha2 = tuple(Q2) + tuple(sigma)
        while dq:
            u = dq.popleft()
            n_acc = sum(1 for i, p in enumerate(Q2) if u[i] in A2["dfas"][(p, sym)]["acc"])
            assert n_acc <= 1
            for ch in alpha2:
                nu = tuple(A2["dfas"][(p, sym)]["trans"][(u[i], ch)] for i, p in enumerate(Q2))
                if nu not in R2:
                    R2.add(nu)
                    dq.append(nu)
        d2s = [len(A2["dfas"][(p, sym)]["states"]) for p in Q2]
        assert len(R2) <= phi(d2s)

        st1 = tuple(A1["dfas"][(q, sym)]["start"] for q in Q1)
        R1 = {st1}
        dq = deque([st1])
        alpha1 = tuple(Q1) + tuple(sigma)
        while dq:
            u = dq.popleft()
            n_acc = sum(1 for i, q in enumerate(Q1) if u[i] in A1["dfas"][(q, sym)]["acc"])
            assert n_acc <= 1
            for ch in alpha1:
                nu = tuple(A1["dfas"][(q, sym)]["trans"][(u[i], ch)] for i, q in enumerate(Q1))
                if nu not in R1:
                    R1.add(nu)
                    dq.append(nu)
        d1s = [len(A1["dfas"][(q, sym)]["states"]) for q in Q1]
        assert len(R1) <= phi(d1s)

        # (1) (q, p) in Q1 x Q2
        for q in Q1:
            D1 = A1["dfas"][(q, sym)]
            for p in Q2:
                D2 = A2["dfas"][(p, sym)]
                BOT = ("BOT",)
                states = {(c1, c2) for c1 in D1["states"] for c2 in D2["states"]} | {BOT}
                trans = {}
                for ch in alpha_u:
                    trans[(BOT, ch)] = BOT
                for c1 in D1["states"]:
                    for c2 in D2["states"]:
                        for ch in alpha_u:
                            if ch in sigma:
                                trans[((c1, c2), ch)] = (D1["trans"][(c1, ch)], D2["trans"][(c2, ch)])
                            else:
                                x, y = ch
                                if x == DEAD or y == DEAD:
                                    trans[((c1, c2), ch)] = BOT
                                else:
                                    trans[((c1, c2), ch)] = (D1["trans"][(c1, x)], D2["trans"][(c2, y)])
                acc = {(c1, c2) for c1 in D1["acc"] for c2 in D2["acc"]}
                dfas_u[((q, p), sym)] = {"states": states, "alpha": alpha_u, "trans": trans, "start": (D1["start"], D2["start"]), "acc": acc}

        # (2) (q, DEAD)
        BOT1 = ("BOT1",)
        BOT2 = ("BOT2",)
        for q in Q1:
            D1 = A1["dfas"][(q, sym)]
            u_states = R2 | {BOT2}
            states = {(c1, u) for c1 in D1["states"] for u in u_states} | {BOT1}
            trans = {}
            for ch in alpha_u:
                trans[(BOT1, ch)] = BOT1
            for c1 in D1["states"]:
                for u in u_states:
                    for ch in alpha_u:
                        if ch in sigma:
                            nc1 = D1["trans"][(c1, ch)]
                            nu = BOT2 if u == BOT2 else tuple(A2["dfas"][(p, sym)]["trans"][(u[i], ch)] for i, p in enumerate(Q2))
                            trans[((c1, u), ch)] = (nc1, nu)
                        else:
                            x, y = ch
                            if x == DEAD:
                                trans[((c1, u), ch)] = BOT1
                            elif y == DEAD:
                                trans[((c1, u), ch)] = (D1["trans"][(c1, x)], BOT2)
                            else:
                                nc1 = D1["trans"][(c1, x)]
                                nu = BOT2 if u == BOT2 else tuple(A2["dfas"][(p, sym)]["trans"][(u[i], y)] for i, p in enumerate(Q2))
                                trans[((c1, u), ch)] = (nc1, nu)
            acc = set()
            for c1 in D1["acc"]:
                acc.add((c1, BOT2))
                for u in R2:
                    if all(u[i] not in A2["dfas"][(p, sym)]["acc"] for i, p in enumerate(Q2)):
                        acc.add((c1, u))
            dfas_u[((q, DEAD), sym)] = {"states": states, "alpha": alpha_u, "trans": trans, "start": (D1["start"], st2), "acc": acc}

        # (3) (DEAD, p)
        for p in Q2:
            D2 = A2["dfas"][(p, sym)]
            u_states = R1 | {BOT2}
            states = {(c2, u) for c2 in D2["states"] for u in u_states} | {BOT1}
            trans = {}
            for ch in alpha_u:
                trans[(BOT1, ch)] = BOT1
            for c2 in D2["states"]:
                for u in u_states:
                    for ch in alpha_u:
                        if ch in sigma:
                            nc2 = D2["trans"][(c2, ch)]
                            nu = BOT2 if u == BOT2 else tuple(A1["dfas"][(q, sym)]["trans"][(u[i], ch)] for i, q in enumerate(Q1))
                            trans[((c2, u), ch)] = (nc2, nu)
                        else:
                            x, y = ch
                            if y == DEAD:
                                trans[((c2, u), ch)] = BOT1
                            elif x == DEAD:
                                trans[((c2, u), ch)] = (D2["trans"][(c2, y)], BOT2)
                            else:
                                nc2 = D2["trans"][(c2, y)]
                                nu = BOT2 if u == BOT2 else tuple(A1["dfas"][(q, sym)]["trans"][(u[i], x)] for i, q in enumerate(Q1))
                                trans[((c2, u), ch)] = (nc2, nu)
            acc = set()
            for c2 in D2["acc"]:
                acc.add((c2, BOT2))
                for u in R1:
                    if all(u[i] not in A1["dfas"][(q, sym)]["acc"] for i, q in enumerate(Q1)):
                        acc.add((c2, u))
            dfas_u[((DEAD, p), sym)] = {"states": states, "alpha": alpha_u, "trans": trans, "start": (D2["start"], st1), "acc": acc}

    return {"Q": Q_u, "F": F_u, "sigma": sigma, "dfas": dfas_u}


def check_witnesses():
    for m, n, d in [(3, 3, 2), (3, 3, 3), (4, 3, 2)]:
        a_lets = tuple(f"a{i}" for i in range(m))
        b_lets = tuple(f"b{j}" for j in range(n))
        sigma = a_lets + b_lets + ("c",)
        A1 = build_witness_wdta("q", m, n, d, sigma, a_lets, b_lets)
        A2 = build_witness_wdta("p", n, m, d, sigma, b_lets, a_lets)
        verify_witness_wdta(A1, a_lets, d)
        verify_witness_wdta(A2, b_lets, d)
        Bu = build_improved_union(A1, A2)

        # Check horizontal state count vs Lemma 3.1 per symbol and in total
        total_H = 0
        total_U = 0
        for sym in sigma:
            H_s = sum(len(Bu["dfas"][(s, sym)]["states"]) for s in Bu["Q"])
            U_s = m * n * d * d + m * d * (d ** n) + n * d * (d ** m)
            assert H_s < U_s, f"Not strictly smaller at {(m, n, d, sym)}: {H_s} vs {U_s}"
            assert 3 * (U_s - H_s) >= 7 * m * n
            total_H += H_s
            total_U += U_s

        # Verify exact tree-language equivalence and state pair correspondence on diverse trees
        leaves = [(sym, ()) for sym in sigma]
        h1_trees = []
        for root in [a_lets[0], a_lets[1], b_lets[0], b_lets[1], "c"]:
            for w in [(), ("a0",), ("a1",), ("b0",), ("c", "a1"), ("c", "b1"), ("c", "a0"), ("a0", "b0")]:
                h1_trees.append((root, tuple((ch, ()) for ch in w)))
        sample_sub = [leaves[0], leaves[m], h1_trees[4], h1_trees[5], (a_lets[0], (("c", ()),) * (d - 2) + ((a_lets[1], ()),)), (b_lets[0], (("c", ()),) * (d - 2) + ((b_lets[1], ()),)), ("c", (("c", ()), ("c", ())))]
        h2_trees = []
        for root in [a_lets[0], a_lets[1], b_lets[0], b_lets[1], "c"]:
            for sub in sample_sub:
                h2_trees.append((root, (("c", ()),) * (d - 2) + (sub,)))
                h2_trees.append((root, (sub, sub)))
        for t in leaves + h1_trees + h2_trees:
            s1 = eval_wdta(A1, t)
            s2 = eval_wdta(A2, t)
            su = eval_wdta(Bu, t)
            exp = None if (s1 is None and s2 is None) else ("DEAD" if s1 is None else s1, "DEAD" if s2 is None else s2)
            assert su == exp, f"Mismatch on {t}: got {su}, exp {exp}"
            assert accepts_wdta(Bu, t) == (accepts_wdta(A1, t) or accepts_wdta(A2, t))
        print(f"WITNESS (m={m}, n={n}, d={d}): total_H={total_H} < total_U={total_U} (across {len(sigma)} symbols), trees_checked={len(leaves) + len(h1_trees) + len(h2_trees)}")


def check_incomplete_dfa_remark():
    # Minimal complete DFA for {b}^* \ {b} over {b} has 3 states; minimal incomplete DFA also has 3 states.
    states = {0, 1, 2}
    trans = {(0, "b"): 1, (1, "b"): 2, (2, "b"): 2}
    acc = {0, 2}
    reach, min_sz = dfa_reachable_and_min({"states": states, "alpha": ("b",), "trans": trans, "start": 0, "acc": acc})
    assert reach == 3 and min_sz == 3 and min_sz > 1 * 2


def main():
    assert_zero_float_zero_div()
    check_phi_identity_and_margin()
    check_witnesses()
    check_incomplete_dfa_remark()
    print("PASS")


if __name__ == "__main__":
    main()
