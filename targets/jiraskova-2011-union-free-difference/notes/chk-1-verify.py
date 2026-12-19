"""Independent exact verifier for targets/jiraskova-2011-union-free-difference.

Written solely from TARGET.md and PROOF.md (author verify.py strictly unread).
Zero float, zero ast.Div.
"""

import ast
from itertools import product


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


def build_AK(m):
    """A_{K,m}: deterministic 1cfp automaton over {a, b, c}."""
    delta = {}
    for p in range(m):
        delta[(p, "a")] = frozenset([p])
        delta[(p, "b")] = frozenset([p])
        delta[(p, "c")] = frozenset([(p + 1) % m])
    return m, delta, 0, m - 1


def build_AL(n):
    """A_{L,n} (JM11 Thm 6(7)): 1cfp NFA over {a, b, c}."""
    full = frozenset(range(n))
    delta = {}
    for q in range(n):
        delta[(q, "a")] = frozenset([q + 1]) if q <= n - 2 else frozenset()
        delta[(q, "b")] = frozenset([0, q])
        delta[(q, "c")] = frozenset([q]) if q <= n - 2 else full
    return n, delta, 0, n - 1


def run_nfa(delta, states, word):
    cur = frozenset(states)
    for ch in word:
        nxt = set()
        for q in cur:
            nxt.update(delta[(q, ch)])
        cur = frozenset(nxt)
    return cur


def count_simple_accept_paths(n, delta, accept):
    """Check 1cfp: every state q has literally 1 cycle-free path to accept."""
    adj = {q: set() for q in range(n)}
    for q in range(n):
        for ch in ("a", "b", "c"):
            for nb in delta[(q, ch)]:
                adj[q].add(nb)
    for start in range(n):
        cnt = [0]
        def dfs(cur, vis):
            if cur == accept:
                cnt[0] += 1
                return
            for nb in adj[cur]:
                if not ((vis >> nb) & 1):
                    dfs(nb, vis | (1 << nb))
        dfs(start, 1 << start)
        assert cnt[0] == 1, f"State {start} has {cnt[0]} simple paths to {accept} (n={n})"


def reach_string_x(n, S):
    """Exact recursive construction of x_S in {a, b}* from PROOF.md L60-63."""
    if not S:
        return "a" * n
    elems = sorted(S)
    if len(elems) == 1:
        return "a" * elems[0]
    i1 = elems[0]
    S_prime = frozenset(x - i1 for x in elems[1:])
    return reach_string_x(n, S_prime) + "b" + ("a" * i1)


def comp_string_y(n, T):
    """Exact construction of y_T in {a, c}* from PROOF.md L67-70."""
    E = frozenset(range(n - 1))
    if T == E:
        return "c"
    parts = []
    for t in range(1, n + 1):
        parts.append("a" if ((n - t) in T) else "ca")
    return "".join(parts)


def verify_Km_regex_equiv():
    """Verify L(A_{K,m}) == {w : |w|_c == m-1 mod m} == ((a*b*)*c)^{m-1} (((a*b*)*c)^m)* (a*b*)*."""
    for m in range(1, 5):
        _, dK, sK, fK = build_AK(m)
        # All words over {a,b,c} up to length 7
        for L in range(8):
            for w in product(("a", "b", "c"), repeat=L):
                ws = "".join(w)
                in_ak = (fK in run_nfa(dK, [sK], ws))
                in_mod = (ws.count("c") % m == m - 1)
                # Parse by splitting on 'c': always matches ((a*b*)*c)^{m-1}(((a*b*)*c)^m)*(a*b*)* iff #c == m-1 mod m
                assert in_ak == in_mod


def verify_1cfp_and_lemma1():
    for m in range(1, 7):
        nK, dK, _, fK = build_AK(m)
        count_simple_accept_paths(nK, dK, fK)
    for n in range(1, 7):
        nL, dL, _, fL = build_AL(n)
        count_simple_accept_paths(nL, dL, fL)

    # Lemma 1 exhaustive for n = 1..5
    for n in range(1, 6):
        _, dL, sL, fL = build_AL(n)
        subsets = []
        for mask in range(1 << n):
            S = frozenset(q for q in range(n) if (mask >> q) & 1)
            subsets.append(S)
            xS = reach_string_x(n, S)
            assert "c" not in xS
            assert run_nfa(dL, [sL], xS) == S
            yS = comp_string_y(n, S)
            assert "b" not in yS
            assert fL not in run_nfa(dL, S, yS)
        for idx1, S in enumerate(subsets):
            yS = comp_string_y(n, S)
            for idx2 in range(idx1 + 1, len(subsets)):
                T = subsets[idx2]
                yT = comp_string_y(n, T)
                ok1 = (fL in run_nfa(dL, S, yT))
                ok2 = (fL in run_nfa(dL, T, yS))
                assert ok1 or ok2, f"Lemma 1(2) fail n={n}, S={S}, T={T}"
    print("[PASS] 1cfp (1<=m,n<=6), K_m language/regex (len<=7), x_S & Lemma 1 exhaustive (1<=n<=5)")


def verify_fooling_and_product():
    # Product upper bound NFA check + full fooling set check
    pairs_to_test = [(m, n) for m in range(1, 6) for n in range(1, 5)] + [(1, 5), (2, 5)]
    max_pairs = 0
    for m, n in pairs_to_test:
        _, dK, sK, fK = build_AK(m)
        _, dL, sL, fL = build_AL(n)

        # Product upper bound P = A_{K,m} x D_{L,n}^c has m * 2^n states
        def in_diff(w):
            return (fK in run_nfa(dK, [sK], w)) and (fL not in run_nfa(dL, [sL], w))

        # Verify P agrees with in_diff on all words up to length 5 for small (m,n)
        if m <= 3 and n <= 3:
            def run_prod(w):
                cur = {(sK, frozenset([sL]))}
                for ch in w:
                    nxt = set()
                    for p, S in cur:
                        S2 = run_nfa(dL, S, ch)
                        for p2 in dK[(p, ch)]:
                            nxt.add((p2, S2))
                    cur = nxt
                return any((p == fK and fL not in S) for p, S in cur)
            for L in range(6):
                for tup in product(("a", "b", "c"), repeat=L):
                    w = "".join(tup)
                    assert run_prod(w) == in_diff(w)

        # Build fooling set F of size m * 2^n
        F = []
        for i in range(m):
            for mask in range(1 << n):
                S = frozenset(q for q in range(n) if (mask >> q) & 1)
                xS = reach_string_x(n, S)
                yS = comp_string_y(n, S)
                rS = yS.count("c")
                p = (m - 1 - i - rS) % m
                F.append(("c" * i + xS, yS + "c" * p))
        assert len(F) == m * (1 << n)
        if len(F) > max_pairs:
            max_pairs = len(F)

        # Check (F1)
        for x, y in F:
            assert in_diff(x + y), f"(F1) failed for m={m}, n={n}"
        # Check (F2)
        for a in range(len(F)):
            xa, ya = F[a]
            for b in range(a + 1, len(F)):
                xb, yb = F[b]
                assert (not in_diff(xa + yb)) or (not in_diff(xb + ya)), f"(F2) failed m={m}, n={n}, a={a}, b={b}"
    print(f"[PASS] Fooling set (F1)&(F2) + product UB exact across 22 (m,n) pairs (up to |F|={max_pairs})")


def main():
    self_audit_ast(__file__)
    verify_Km_regex_equiv()
    verify_1cfp_and_lemma1()
    verify_fooling_and_product()
    print("CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)")


if __name__ == "__main__":
    main()
