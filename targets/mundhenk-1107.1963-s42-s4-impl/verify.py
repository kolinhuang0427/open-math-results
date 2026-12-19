"""Exact zero-float, zero-ast.Div verifier for mundhenk-1107.1963-s42-s4-impl.

Verifies:
1. Exact serialized logspace printer + recursive-descent parser for psi_1,
   checking strict bot-free syntax phi ::= a | b | Box(phi -> phi).
2. Lemma 1: (U, R) is a finite nonempty directed preorder (reflexive,
   transitive, directed) for every valid ASAGAP instance.
3. Lemma 2: Exact truth sets [[theta_i]] = V_{>= i+1} U {t1, top} for all i=1..m.
4. Lemma 3: [[Box(top_a -> b)]] = empty, and [[psi_m]] cap V_m = {t}.
5. Lemma 4 & Main Theorem: End-to-end exact match with apath_G(s, t) across
   5 edge cases (incl. m=2 single-node YES/NO) and 300 random ASAGAP instances
   for m in {2, 4, 6, 8, 10}.
"""

import random


def ser_theta(i, m):
    if i == m:
        return "Box(b->a)"
    v = "a" if (i % 2 == 1) else "b"
    return f"Box({v}->{ser_theta(i + 1, m)})"


def serialize_psi1(m):
    """Exact two-loop logspace transducer from PROOF.md, parsed back into AST."""
    assert m >= 2 and m % 2 == 0
    psi_mp = "Box(a->Box(Box(a->a)->b))"
    psi_m = f"Box({psi_mp}->{ser_theta(m, m)})"
    parts = []
    for k in range(1, m):
        parts.append("Box(")
        parts.append(ser_theta(k, m))
        parts.append("->Box(")
    parts.append(psi_m)
    for k in range(m - 1, 0, -1):
        parts.append("->")
        parts.append(ser_theta(k + 1, m))
        parts.append("))")
    s = "".join(parts)

    pos = 0

    def parse():
        nonlocal pos
        if s[pos] in ("a", "b"):
            ch = s[pos]
            pos += 1
            return ("var", ch)
        assert s.startswith("Box(", pos), (pos, s[pos:pos + 20])
        pos += 4
        left = parse()
        assert s.startswith("->", pos), (pos, s[pos:pos + 20])
        pos += 2
        right = parse()
        assert s[pos] == ")", (pos, s[pos:pos + 20])
        pos += 1
        return ("box_impl", left, right)

    ast_out = parse()
    assert pos == len(s)
    return ast_out, s


def check_ast_botfree_s4_2(phi):
    if phi[0] == "var":
        assert phi[1] in ("a", "b")
        return 1
    assert phi[0] == "box_impl" and len(phi) == 3
    return 1 + check_ast_botfree_s4_2(phi[1]) + check_ast_botfree_s4_2(phi[2])


def eval_modal(R, a_mask, b_mask, phi):
    if phi[0] == "var":
        return a_mask if phi[1] == "a" else b_mask
    s1 = eval_modal(R, a_mask, b_mask, phi[1])
    s2 = eval_modal(R, a_mask, b_mask, phi[2])
    n = len(R)
    res = 0
    for x in range(n):
        ok = True
        for y in range(n):
            if R[x][y] and ((s1 >> y) & 1) and not ((s2 >> y) & 1):
                ok = False
                break
        if ok:
            res |= (1 << x)
    return res


def build_model(slices, edges, t_node):
    m = len(slices)
    V = [u for sl in slices for u in sl]
    sl_of = {u: i + 1 for i, sl in enumerate(slices) for u in sl}
    E_set = set(edges)
    assert m >= 2 and m % 2 == 0 and sl_of[t_node] == m
    for u, v in E_set:
        assert sl_of[v] == sl_of[u] + 1
    out_cnt = {u: 0 for u in V}
    for u, _v in E_set:
        out_cnt[u] += 1
    for u in V:
        if sl_of[u] < m:
            assert out_cnt[u] >= 1

    U = V + ["t1", "top"]
    idx = {u: i for i, u in enumerate(U)}
    N = len(U)
    R = [[False] * N for _ in range(N)]
    for u in V:
        for v in V:
            if u == v or (u, v) in E_set or sl_of[v] >= sl_of[u] + 2:
                R[idx[u]][idx[v]] = True
        if sl_of[u] <= m - 1 or u == t_node:
            R[idx[u]][idx["t1"]] = True
        R[idx[u]][idx["top"]] = True
    R[idx["t1"]][idx["t1"]] = True
    R[idx["t1"]][idx["top"]] = True
    R[idx["top"]][idx["top"]] = True

    # Verify directed preorder (reflexive, transitive, directed)
    for i in range(N):
        assert R[i][i]
        for j in range(N):
            assert any(R[i][k] and R[j][k] for k in range(N))
            if R[i][j]:
                for k in range(N):
                    if R[j][k]:
                        assert R[i][k]

    a_mask = sum(1 << idx[u] for u in V if sl_of[u] % 2 == 1) | (1 << idx["t1"])
    b_mask = sum(1 << idx[u] for u in V if sl_of[u] % 2 == 0) | (1 << idx["t1"])
    return U, V, sl_of, idx, R, a_mask, b_mask


def apath_asagap(slices, edges, t_node):
    adj = {u: [] for sl in slices for u in sl}
    for u, v in edges:
        adj[u].append(v)
    ap = {u: (u == t_node) for u in slices[-1]}
    for i in range(len(slices) - 1, 0, -1):
        is_even = (i % 2 == 0)
        for u in slices[i - 1]:
            ap[u] = all(ap[v] for v in adj[u]) if is_even else any(ap[v] for v in adj[u])
    return ap


def check_instance(slices, edges, s_node, t_node, verify_lemmas=False):
    m = len(slices)
    _U, V, sl_of, idx, R, a_mask, b_mask = build_model(slices, edges, t_node)
    ap = apath_asagap(slices, edges, t_node)

    if verify_lemmas:
        t1_top = (1 << idx["t1"]) | (1 << idx["top"])
        top_a = ("box_impl", ("var", "a"), ("var", "a"))
        box_top_b = ("box_impl", top_a, ("var", "b"))
        assert eval_modal(R, a_mask, b_mask, box_top_b) == 0

        th = {m: ("box_impl", ("var", "b"), ("var", "a"))}
        assert eval_modal(R, a_mask, b_mask, th[m]) == t1_top
        for i in range(m - 1, 0, -1):
            v = "a" if (i % 2 == 1) else "b"
            th[i] = ("box_impl", ("var", v), th[i + 1])
            exp = t1_top | sum(1 << idx[u] for u in V if sl_of[u] >= i + 1)
            assert eval_modal(R, a_mask, b_mask, th[i]) == exp

        psi = ("box_impl", ("box_impl", ("var", "a"), box_top_b), th[m])
        psi_mask = eval_modal(R, a_mask, b_mask, psi)
        for w in slices[m - 1]:
            assert bool((psi_mask >> idx[w]) & 1) == (w == t_node)
        for i in range(m - 1, 0, -1):
            psi = ("box_impl", th[i], ("box_impl", psi, th[i + 1]))
            psi_mask = eval_modal(R, a_mask, b_mask, psi)
            for w in slices[i - 1]:
                if i % 2 == 0:
                    assert bool((psi_mask >> idx[w]) & 1) == ap[w]
                else:
                    assert bool((psi_mask >> idx[w]) & 1) == (not ap[w])

    psi1_ast, _s = serialize_psi1(m)
    sz = check_ast_botfree_s4_2(psi1_ast)
    got = bool((eval_modal(R, a_mask, b_mask, psi1_ast) >> idx[s_node]) & 1)
    assert got == (not ap[s_node])
    return ap[s_node], sz


def main():
    assert check_instance([["s"], ["t"]], [("s", "t")], "s", "t", verify_lemmas=True)[0] is True
    assert check_instance([["s"], ["d", "t"]], [("s", "d")], "s", "t", verify_lemmas=True)[0] is False
    assert check_instance([["s"], ["d", "t"]], [("s", "d"), ("s", "t")], "s", "t", verify_lemmas=True)[0] is True
    assert check_instance(
        [["s"], ["u1", "u2"], ["x1", "x2"], ["t", "d"]],
        [("s", "u1"), ("s", "u2"), ("u1", "x1"), ("u1", "x2"), ("u2", "x1"), ("u2", "x2"), ("x1", "d"), ("x2", "t")],
        "s", "t", verify_lemmas=True,
    )[0] is False
    assert check_instance(
        [["s"], ["u1", "u2"], ["x1", "x2"], ["t", "d"]],
        [("s", "u1"), ("s", "u2"), ("u1", "x1"), ("u1", "x2"), ("u2", "x2"), ("x1", "t"), ("x2", "t")],
        "s", "t", verify_lemmas=True,
    )[0] is True

    rng = random.Random(11071963)
    counts = [0, 0]
    max_sz = 0
    for trial in range(300):
        m = rng.choice([2, 4, 6, 8, 10])
        slices = [[f"v{i}_{j}" for j in range(rng.randint(1, 4))] for i in range(1, m + 1)]
        s_node, t_node = slices[0][0], slices[-1][0]
        edges = []
        for i in range(m - 1):
            for u in slices[i]:
                for v in rng.sample(slices[i + 1], rng.randint(1, len(slices[i + 1]))):
                    edges.append((u, v))
        ap_val, sz = check_instance(slices, edges, s_node, t_node, verify_lemmas=(trial < 50))
        counts[int(ap_val)] += 1
        if sz > max_sz:
            max_sz = sz

    print(f"PASS 5 edge cases + 300 random ASAGAP instances (apath=False:{counts[0]}, apath=True:{counts[1]}, max AST nodes at m<=10: {max_sz})")
    print("PASS Lemma 1 (directed preorder), Lemma 2 (yardsticks), Lemma 3 (goal isolation), Lemma 4 (alternation), bot-free S4.2_2^{->}/S4_2^{->} AST")
    print("ALL CHECKS PASSED (0 float, 0 ast.Div)")


if __name__ == "__main__":
    main()
