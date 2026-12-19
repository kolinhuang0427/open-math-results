"""Independent exact verifier for targets/mundhenk-1107.1963-bpl0-k40-impl.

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


# ---------------------------------------------------------------------------
# ASTs, strict syntax checkers, serializers/parsers, and Kripke evaluators
# ---------------------------------------------------------------------------
BOT = ("BOT",)


def imp(a, b):
    return ("IMP", a, b)


def boximp(a, b):
    return ("BOXIMP", a, b)


def check_bpl0_syntax(phi):
    if phi == BOT:
        return True
    if isinstance(phi, tuple) and len(phi) == 3 and phi[0] == "IMP":
        return check_bpl0_syntax(phi[1]) and check_bpl0_syntax(phi[2])
    return False


def check_k40_syntax(phi):
    if phi == BOT:
        return True
    if isinstance(phi, tuple) and len(phi) == 3 and phi[0] == "BOXIMP":
        return check_k40_syntax(phi[1]) and check_k40_syntax(phi[2])
    return False


def serialize_bpl0(phi):
    if phi == BOT:
        return "bot"
    return "(" + serialize_bpl0(phi[1]) + "=>" + serialize_bpl0(phi[2]) + ")"


def serialize_k40_from_text(bpl_text):
    return bpl_text.replace("(", "[](").replace("=>", "->")


def parse_bpl0(text):
    pos = [0]
    def parse():
        if text.startswith("bot", pos[0]):
            pos[0] += 3
            return BOT
        assert text[pos[0]] == "(", f"Expected '(' at {pos[0]} in {text}"
        pos[0] += 1
        left = parse()
        assert text.startswith("=>", pos[0]), f"Expected '=>' at {pos[0]}"
        pos[0] += 2
        right = parse()
        assert text[pos[0]] == ")", f"Expected ')' at {pos[0]}"
        pos[0] += 1
        return imp(left, right)
    res = parse()
    assert pos[0] == len(text)
    return res


def parse_k40(text):
    pos = [0]
    def parse():
        if text.startswith("bot", pos[0]):
            pos[0] += 3
            return BOT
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


def gt_prime(phi):
    if phi == BOT:
        return BOT
    return boximp(gt_prime(phi[1]), gt_prime(phi[2]))


def eval_truth_set(n, succs, phi, memo=None):
    """Exact truth set (as Python int bitmask) on finite transitive frame (range(n), succs)."""
    if memo is None:
        memo = {}
    if phi in memo:
        return memo[phi]
    if phi == BOT:
        res = 0
    else:
        tag, a, b = phi
        assert tag in ("IMP", "BOXIMP")
        ta = eval_truth_set(n, succs, a, memo)
        tb = eval_truth_set(n, succs, b, memo)
        bad = ta & (~tb)
        res = 0
        for u in range(n):
            if (succs[u] & bad) == 0:
                res |= (1 << u)
    memo[phi] = res
    return res


def is_transitive(n, succs):
    for x in range(n):
        sx = succs[x]
        for y in range(n):
            if (sx >> y) & 1:
                if (succs[y] & (~sx)) != 0:
                    return False
    return True


def eval_asagap(slices, edges, t):
    """Direct recursive definition of apath_G(w, t) from PROOF.md L25-27."""
    m = len(slices)
    assert m >= 2 and m % 2 == 0
    ap = {}
    for w in slices[m - 1]:
        ap[w] = (w == t)
    for i in range(m - 2, -1, -1):
        sl_num = i + 1  # 1-indexed
        for w in slices[i]:
            nbs = edges[w]
            assert len(nbs) >= 1
            if sl_num % 2 == 1:  # existential
                ap[w] = any(ap[v] for v in nbs)
            else:  # universal
                ap[w] = all(ap[v] for v in nbs)
    return ap


def build_Mstar(slices, edges, t):
    m = len(slices)
    V = [u for sl in slices for u in sl]
    sl_of = {u: i + 1 for i, sl in enumerate(slices) for u in sl}
    W = ["_a1", "_a2", "_b", "_c1", "_c2"]
    assert set(V).isdisjoint(W)
    U = V + W
    idx = {u: i for i, u in enumerate(U)}
    n = len(U)
    succs = [0] * n
    # Rule 1: E' on V
    for u in V:
        su = sl_of[u]
        for v in edges.get(u, ()):
            assert sl_of[v] == su + 1
            succs[idx[u]] |= (1 << idx[v])
        for v in V:
            if sl_of[v] >= su + 2:
                succs[idx[u]] |= (1 << idx[v])
    # Rule 2: no edges W -> V
    # Rule 3: R_W
    for a, b in (("_a2", "_a1"), ("_c2", "_c1"), ("_c2", "_b"), ("_b", "_b")):
        succs[idx[a]] |= (1 << idx[b])
    # Rule 4: V -> W
    for u in V:
        for w in ("_c2", "_c1", "_b"):
            succs[idx[u]] |= (1 << idx[w])
        if u != t:
            for w in ("_a2", "_a1"):
                succs[idx[u]] |= (1 << idx[w])
    return U, W, V, idx, succs


def build_formulas(m):
    top = imp(BOT, BOT)
    g1 = imp(top, BOT)
    g2 = imp(top, g1)
    delta = imp(g1, BOT)
    b1 = imp(g2, g1)
    b2 = imp(top, delta)
    theta = {m: b2}
    psi = {m: b1}
    for i in range(m - 1, 0, -1):
        theta[i] = imp(top, theta[i + 1])
        psi[i] = imp(psi[i + 1], theta[i + 1])
    return g1, g2, delta, b1, b2, theta, psi


def emit_psi1_logspace_text(m):
    """Exact unrolled logspace emission from PROOF.md L133-134."""
    top_s = "(bot=>bot)"
    g1_s = f"({top_s}=>bot)"
    g2_s = f"({top_s}=>{g1_s})"
    d_s = f"({g1_s}=>bot)"
    b1_s = f"({g2_s}=>{g1_s})"
    b2_s = f"({top_s}=>{d_s})"
    parts = ["(" * (m - 1), b1_s]
    for k in range(m, 1, -1):
        tk = f"({top_s}=>" * (m - k) + b2_s + ")" * (m - k)
        parts.append("=>")
        parts.append(tk)
        parts.append(")")
    return "".join(parts)


def mask_to_set(U, mask):
    return {U[i] for i in range(len(U)) if (mask >> i) & 1}


def verify_instance(slices, edges, s, t, check_serialization=False):
    m = len(slices)
    ap = eval_asagap(slices, edges, t)
    U, W, V, idx, succs = build_Mstar(slices, edges, t)
    n = len(U)
    # Lemma 1: valid transitive frame
    assert n == len(V) + 5 >= 7
    assert is_transitive(n, succs), "R* is not transitive!"

    g1, g2, delta, b1, b2, theta, psi = build_formulas(m)
    memo = {}
    # Lemma 2: exact base truth sets
    assert mask_to_set(U, eval_truth_set(n, succs, g1, memo)) == {"_a1", "_c1"}
    assert mask_to_set(U, eval_truth_set(n, succs, g2, memo)) == {"_a1", "_a2", "_c1"}
    assert mask_to_set(U, eval_truth_set(n, succs, delta, memo)) == {"_a1", "_c1", "_b"}
    assert mask_to_set(U, eval_truth_set(n, succs, b2, memo)) == set(W)
    assert mask_to_set(U, eval_truth_set(n, succs, b1, memo)) == set(W) | {t}

    # Lemma 3: exact slice yardsticks
    for i in range(1, m + 1):
        exp = set(W) | {u for sl in slices[i:] for u in sl}
        assert mask_to_set(U, eval_truth_set(n, succs, theta[i], memo)) == exp

    # Lemma 4: exact alternating path equivalence on every slice and every vertex
    for i in range(1, m + 1):
        tset = mask_to_set(U, eval_truth_set(n, succs, psi[i], memo))
        for w in slices[i - 1]:
            if i % 2 == 0:
                assert (w in tset) == ap[w]
            else:
                assert (w not in tset) == ap[w]

    # Headline equivalence for BPL_0^=>
    psi1_mask = eval_truth_set(n, succs, psi[1], memo)
    bpl_sat = bool((psi1_mask >> idx[s]) & 1)
    assert bpl_sat == (not ap[s])

    # GT' translation equivalence for K4_0^->
    assert check_bpl0_syntax(psi[1])
    gt_psi1 = gt_prime(psi[1])
    assert check_k40_syntax(gt_psi1)
    k4_mask = eval_truth_set(n, succs, gt_psi1, {})
    assert k4_mask == psi1_mask
    assert bool((k4_mask >> idx[s]) & 1) == (not ap[s])

    if check_serialization:
        txt = emit_psi1_logspace_text(m)
        assert txt == serialize_bpl0(psi[1])
        assert parse_bpl0(txt) == psi[1]
        ktxt = serialize_k40_from_text(txt)
        assert parse_k40(ktxt) == gt_psi1

    return ap[s]


def verify_all():
    # Edge cases incl. m=2 (YES/NO), m=4 (YES/NO), m=6, disconnected non-t, multi-vertex last slice
    edge_cases = [
        # m=2 YES: s->t and s->other
        ([["s"], ["t", "u"]], {"s": ["t", "u"]}, "s", "t", True),
        # m=2 NO: s->u only
        ([["s"], ["t", "u"]], {"s": ["u"]}, "s", "t", False),
        # m=2 NO: single vertex each slice, s->u!=t
        ([["s"], ["u"]], {"s": ["u"]}, "s", "u", True),
        # m=4 YES: s has two branches, one hits universal node whose all edges lead to winning slice-3
        ([["s"], ["a", "b"], ["c", "d"], ["t", "x"]],
         {"s": ["a", "b"], "a": ["c"], "b": ["d"], "c": ["t"], "d": ["x"]}, "s", "t", True),
        # m=4 NO: both branches of s hit a universal node with a losing edge
        ([["s"], ["a", "b"], ["c", "d"], ["t", "x"]],
         {"s": ["a", "b"], "a": ["c", "d"], "b": ["d"], "c": ["t"], "d": ["x"]}, "s", "t", False),
        # m=6 alternating
        ([["s"], ["a"], ["b", "c"], ["d", "e"], ["f", "g"], ["t", "x"]],
         {"s": ["a"], "a": ["b", "c"], "b": ["d"], "c": ["e"],
          "d": ["f"], "e": ["f", "g"], "f": ["t"], "g": ["x"]}, "s", "t", False),
    ]
    for slices, edges, s, t, exp in edge_cases:
        got = verify_instance(slices, edges, s, t, check_serialization=True)
        assert got == exp

    # Fixed yes-instance for invalid ASAGAP inputs: <top, ({u0}, empty), u0>
    assert is_transitive(1, [0])
    assert eval_truth_set(1, [0], imp(BOT, BOT)) == 1

    # 200 random ASAGAP instances (m in {2, 4, 6, 8})
    rng = random.Random(20261214)
    yes_cnt = no_cnt = 0
    for trial in range(200):
        m = rng.choice((2, 4, 6, 8))
        slices = [[f"v{i}_{j}" for j in range(rng.randint(1, 4))] for i in range(m)]
        edges = {}
        for i in range(m - 1):
            nxt = slices[i + 1]
            for u in slices[i]:
                k = rng.randint(1, len(nxt))
                edges[u] = rng.sample(nxt, k)
        s = rng.choice(slices[0])
        t = rng.choice(slices[m - 1])
        ap_s = verify_instance(slices, edges, s, t, check_serialization=(trial < 20))
        if ap_s:
            yes_cnt += 1
        else:
            no_cnt += 1
    assert yes_cnt > 0 and no_cnt > 0
    print(f"[PASS] 6 edge cases + 200 random ASAGAP ({yes_cnt}Y/{no_cnt}N): Lemmas 1-4, BPL_0^=>, K4_0^->, unrolled serializer/parser OK")


def main():
    self_audit_ast(__file__)
    verify_all()
    print("CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)")


if __name__ == "__main__":
    main()
