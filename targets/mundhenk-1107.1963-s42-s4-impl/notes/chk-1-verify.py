"""Independent exact verifier for targets/mundhenk-1107.1963-s42-s4-impl.

Written solely from TARGET.md, PROOF.md, and arXiv:1107.1963v3 (verify.py strictly unread).
Zero float, zero ast.Div.
"""

import ast
import random


def self_audit_ast(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    forbidden = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == forbidden:
            raise AssertionError(f"Forbidden float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == forbidden:
            raise AssertionError(f"Forbidden float ref at line {node.lineno}")


VA = ("VAR", "a")
VB = ("VAR", "b")


def boximp(x, y):
    return ("BOXIMP", x, y)


def check_bot_free_syntax(phi):
    if phi in (VA, VB):
        return True
    if isinstance(phi, tuple) and len(phi) == 3 and phi[0] == "BOXIMP":
        return check_bot_free_syntax(phi[1]) and check_bot_free_syntax(phi[2])
    return False


def serialize(phi):
    if phi == VA:
        return "a"
    if phi == VB:
        return "b"
    return "[](" + serialize(phi[1]) + "->" + serialize(phi[2]) + ")"


def parse_formula(text):
    pos = [0]
    def parse():
        if text[pos[0]] == "a":
            pos[0] += 1
            return VA
        if text[pos[0]] == "b":
            pos[0] += 1
            return VB
        assert text.startswith("[](", pos[0]), f"Expected '[](' at {pos[0]}"
        pos[0] += 3
        left = parse()
        assert text.startswith("->", pos[0]), f"Expected '->' at {pos[0]}"
        pos[0] += 2
        right = parse()
        assert text[pos[0]] == ")", f"Expected ')' at {pos[0]}"
        pos[0] += 1
        return boximp(left, right)
    res = parse()
    assert pos[0] == len(text)
    return res


def eval_ts(n, succs, xi_a, xi_b, phi, memo=None):
    if memo is None:
        memo = {}
    if phi in memo:
        return memo[phi]
    if phi == VA:
        res = xi_a
    elif phi == VB:
        res = xi_b
    else:
        assert phi[0] == "BOXIMP"
        ta = eval_ts(n, succs, xi_a, xi_b, phi[1], memo)
        tb = eval_ts(n, succs, xi_a, xi_b, phi[2], memo)
        bad = ta & (~tb)
        res = 0
        for u in range(n):
            if (succs[u] & bad) == 0:
                res |= (1 << u)
    memo[phi] = res
    return res


def check_directed_preorder(n, succs):
    assert n >= 1
    # Reflexive & transitive
    for x in range(n):
        sx = succs[x]
        assert (sx >> x) & 1, "Not reflexive"
        for y in range(n):
            if (sx >> y) & 1:
                assert (succs[y] & (~sx)) == 0, "Not transitive"
    # Directed
    for x in range(n):
        for y in range(n):
            assert (succs[x] & succs[y]) != 0, "Not directed"


def eval_asagap(slices, edges, t):
    m = len(slices)
    assert m >= 2 and m % 2 == 0
    ap = {w: (w == t) for w in slices[m - 1]}
    for i in range(m - 2, -1, -1):
        sl_num = i + 1
        for w in slices[i]:
            nbs = edges[w]
            assert len(nbs) >= 1
            ap[w] = any(ap[v] for v in nbs) if (sl_num % 2 == 1) else all(ap[v] for v in nbs)
    return ap


def build_MG(slices, edges, t):
    m = len(slices)
    V = [u for sl in slices for u in sl]
    sl_of = {u: i + 1 for i, sl in enumerate(slices) for u in sl}
    t1_nm, top_nm = "_t1", "_top"
    assert t1_nm not in V and top_nm not in V
    U = V + [t1_nm, top_nm]
    idx = {u: i for i, u in enumerate(U)}
    n = len(U)
    succs = [0] * n
    # Rule 1
    for u in V:
        su = sl_of[u]
        succs[idx[u]] |= (1 << idx[u])
        for v in edges.get(u, ()):
            assert sl_of[v] == su + 1
            succs[idx[u]] |= (1 << idx[v])
        for v in V:
            if sl_of[v] >= su + 2:
                succs[idx[u]] |= (1 << idx[v])
        # Rule 2
        if su <= m - 1 or u == t:
            succs[idx[u]] |= (1 << idx[t1_nm])
        # Rule 3
        succs[idx[u]] |= (1 << idx[top_nm])
    # Rule 4 & 3
    succs[idx[t1_nm]] = (1 << idx[t1_nm]) | (1 << idx[top_nm])
    succs[idx[top_nm]] = (1 << idx[top_nm])

    xi_a = (1 << idx[t1_nm])
    xi_b = (1 << idx[t1_nm])
    for u in V:
        if sl_of[u] % 2 == 1:
            xi_a |= (1 << idx[u])
        else:
            xi_b |= (1 << idx[u])
    return U, V, t1_nm, top_nm, idx, succs, xi_a, xi_b


def build_formulas(m):
    top_a = boximp(VA, VA)
    theta = {m: boximp(VB, VA)}
    for i in range(m - 1, 0, -1):
        theta[i] = boximp(VA if (i % 2 == 1) else VB, theta[i + 1])
    psi_pm = boximp(VA, boximp(top_a, VB))
    psi = {m: boximp(psi_pm, theta[m])}
    for i in range(m - 1, 0, -1):
        psi[i] = boximp(theta[i], boximp(psi[i + 1], theta[i + 1]))
    return theta, psi_pm, psi


def emit_psi1_two_loop(m):
    """Exact two-loop logspace emission from PROOF.md L113-114."""
    def th_str(k):
        s = "[](b->a)"
        for j in range(m - 1, k - 1, -1):
            x = "a" if (j % 2 == 1) else "b"
            s = f"[]({x}->{s})"
        return s
    psi_m = f"[]([](a->[]([](a->a)->b))->{th_str(m)})"
    parts = []
    for k in range(1, m):
        parts.append(f"[]({th_str(k)}->[](")
    parts.append(psi_m)
    for k in range(m - 1, 0, -1):
        parts.append(f"->{th_str(k + 1)}))")
    return "".join(parts)


def mask_to_set(U, mask):
    return {U[i] for i in range(len(U)) if (mask >> i) & 1}


def verify_instance(slices, edges, s, t, check_ser=False):
    m = len(slices)
    ap = eval_asagap(slices, edges, t)
    U, V, t1_nm, top_nm, idx, succs, xi_a, xi_b = build_MG(slices, edges, t)
    n = len(U)
    assert n == len(V) + 2 >= 4
    check_directed_preorder(n, succs)

    theta, psi_pm, psi = build_formulas(m)
    memo = {}
    # Lemma 2: exact slice yardsticks
    for i in range(1, m + 1):
        exp = {t1_nm, top_nm} | {u for sl in slices[i:] for u in sl}
        assert mask_to_set(U, eval_ts(n, succs, xi_a, xi_b, theta[i], memo)) == exp

    # Lemma 3: goal isolation on V_m
    psi_m_ts = mask_to_set(U, eval_ts(n, succs, xi_a, xi_b, psi[m], memo))
    assert (psi_m_ts & set(slices[m - 1])) == {t}

    # Lemma 4: alternating path equivalence
    for i in range(1, m + 1):
        tset = mask_to_set(U, eval_ts(n, succs, xi_a, xi_b, psi[i], memo))
        for w in slices[i - 1]:
            if i % 2 == 0:
                assert (w in tset) == ap[w]
            else:
                assert (w not in tset) == ap[w]

    # Headline equivalence & strict bot-free syntax
    assert check_bot_free_syntax(psi[1])
    psi1_s = bool((eval_ts(n, succs, xi_a, xi_b, psi[1], memo) >> idx[s]) & 1)
    assert psi1_s == (not ap[s])

    if check_ser:
        txt = emit_psi1_two_loop(m)
        assert txt == serialize(psi[1])
        assert parse_formula(txt) == psi[1]
    return ap[s]


def main():
    self_audit_ast(__file__)
    edge_cases = [
        ([["s"], ["t", "u"]], {"s": ["t", "u"]}, "s", "t", True),
        ([["s"], ["t", "u"]], {"s": ["u"]}, "s", "t", False),
        ([["s"], ["u"]], {"s": ["u"]}, "s", "u", True),
        ([["s"], ["a1", "b1"], ["c1", "d1"], ["t", "x"]],
         {"s": ["a1", "b1"], "a1": ["c1"], "b1": ["d1"], "c1": ["t"], "d1": ["x"]}, "s", "t", True),
        ([["s"], ["a1", "b1"], ["c1", "d1"], ["t", "x"]],
         {"s": ["a1", "b1"], "a1": ["c1", "d1"], "b1": ["d1"], "c1": ["t"], "d1": ["x"]}, "s", "t", False),
        ([["s"], ["a1"], ["b1", "c1"], ["d1", "e1"], ["f1", "g1"], ["t", "x"]],
         {"s": ["a1"], "a1": ["b1", "c1"], "b1": ["d1"], "c1": ["e1"],
          "d1": ["f1"], "e1": ["f1", "g1"], "f1": ["t"], "g1": ["x"]}, "s", "t", False),
    ]
    for slices, edges, s, t, exp in edge_cases:
        assert verify_instance(slices, edges, s, t, check_ser=True) == exp

    # Fixed invalid-input yes-instance <[](a->a), ({u0}, {(u0,u0)}, empty), u0>
    check_directed_preorder(1, [1])
    assert eval_ts(1, [1], 0, 0, boximp(VA, VA)) == 1

    rng = random.Random(20261214)
    yes_cnt = no_cnt = 0
    for trial in range(250):
        m = rng.choice((2, 4, 6, 8))
        slices = [[f"v{i}_{j}" for j in range(rng.randint(1, 4))] for i in range(m)]
        edges = {}
        for i in range(m - 1):
            nxt = slices[i + 1]
            for u in slices[i]:
                edges[u] = rng.sample(nxt, rng.randint(1, len(nxt)))
        s = rng.choice(slices[0])
        t = rng.choice(slices[m - 1])
        ap_s = verify_instance(slices, edges, s, t, check_ser=(trial < 25))
        if ap_s:
            yes_cnt += 1
        else:
            no_cnt += 1
    assert yes_cnt > 0 and no_cnt > 0
    print(f"[PASS] 6 edge + 250 random ASAGAP ({yes_cnt}Y/{no_cnt}N): Lemmas 1-4, bot-free S4.2_2^->/S4_2^->, two-loop serializer/parser OK")
    print("CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)")


if __name__ == "__main__":
    main()
