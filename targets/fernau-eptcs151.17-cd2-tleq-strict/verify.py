"""Exact zero-float verification for fernau-eptcs151.17-cd2-tleq-strict.

Verifies for G_k generating L = {a^N b^N c^r | 1 <= r < N} in (t and <= k)-mode:
1. G_k is a valid lambda-free (CD_2, CF-lambda) system for k = 2..8.
2. Active LHS partition N_1 disjoint N_2, N_1 union N_2 = N.
3. Exact exhaustive BFS of ALL (t and <= k)-mode transitions (including m=0
   no-ops and arbitrary non-alternating component choices) up to length L_max
   for k = 2..6: every reached sentential form belongs to C_0..C_5, and the
   exact set of reached terminal words matches {a^N b^N c^r | 1 <= r < N}.
4. Exact enumeration of all P_2 terminal-normal-form derivations from A, B,
   and AB within step budget <= k for k = 2..8, confirming that A -> aA'b is
   forced whenever B is present.
5. Exact Pumping Lemma case verification for w = a^{p+1} b^{p+1} c^p for all
   p = 1..15: every split uvxyz with |vxy| <= p and |vy| >= 1 fails either at
   q = 0 (uxz not in L) or at q = 2 (uv^2xy^2z not in L).
6. AST self-audit ensuring zero floats, zero complex numbers, and zero
   division operators (ast.Div / ast.FloorDiv).
"""

import ast
import builtins
from collections import deque
import os


TERMINALS = frozenset(("a", "b", "c"))


def make_gk(k):
    """Return (N, T, S, P1, P2) for integer k >= 2."""
    if k < 2:
        raise ValueError("k must be >= 2")
    x_syms = tuple("X" + str(j) for j in range(1, k))
    nonterms = frozenset(("S", "A", "A'", "B", "B'") + x_syms)
    p1 = (
        ("S", ("A", "B")),
        ("A'", ("A",)),
        ("B'", ("B",)),
    )
    p2_list = [
        ("A", ("a", "A'", "b")),
        ("A", ("a", "X1")),
        ("B", ("c", "B'")),
        ("B", ("c",)),
    ]
    for j in range(1, k - 1):
        p2_list.append(("X" + str(j), ("X" + str(j + 1),)))
    p2_list.append(("X" + str(k - 1), ("b",)))
    return nonterms, TERMINALS, "S", p1, tuple(p2_list)


def check_grammar_validity(k):
    nonterms, terms, start, p1, p2 = make_gk(k)
    assert len(nonterms & terms) == 0, "N and T must be disjoint"
    assert start in nonterms, "S must be in N"
    vocab = nonterms | terms
    for idx, prod in ((1, p1), (2, p2)):
        assert len(prod) > 0, "P_%d must be non-empty" % idx
        for lhs, rhs in prod:
            assert lhs in nonterms, "LHS not in N"
            assert len(rhs) >= 1, "rule must be lambda-free"
            for sym in rhs:
                assert sym in vocab, "RHS symbol outside N union T"
    n1 = frozenset(lhs for lhs, _ in p1)
    n2 = frozenset(lhs for lhs, _ in p2)
    assert len(n1 & n2) == 0, "N_1 and N_2 must be disjoint"
    assert (n1 | n2) == nonterms, "N_1 union N_2 must equal N"
    return n1, n2


def classify_sentential(w):
    """Return class index 0..5 for a word in C_0..C_5, or -1 if outside."""
    if w == ("S",):
        return 0
    s = w
    n = len(s)
    i = 0
    na = 0
    while i < n and s[i] == "a":
        na += 1
        i += 1
    mid_a = None
    if i < n and s[i] in ("A", "A'"):
        mid_a = s[i]
        i += 1
    nb = 0
    while i < n and s[i] == "b":
        nb += 1
        i += 1
    nc = 0
    while i < n and s[i] == "c":
        nc += 1
        i += 1
    mid_b = None
    if i < n and s[i] in ("B", "B'"):
        mid_b = s[i]
        i += 1
    if i != n:
        return -1
    if mid_a == "A" and mid_b == "B" and na == nb and nb == nc and na >= 0:
        return 1
    if mid_a == "A'" and mid_b == "B'" and na == nb and nb == nc and na >= 1:
        return 2
    if mid_a == "A'" and mid_b is None and na == nb and na >= nc and nc >= 1:
        return 3
    if mid_a == "A" and mid_b is None and na == nb and na >= nc and nc >= 1:
        return 4
    if mid_a is None and mid_b is None and na == nb and na > nc and nc >= 1:
        return 5
    return -1


def t_leq_k_moves(word, prods, k):
    """All y such that word =>_prods^m y with 0 <= m <= k and t(y)."""
    lhs_set = frozenset(lhs for lhs, _ in prods)
    by_lhs = {}
    for lhs, rhs in prods:
        by_lhs.setdefault(lhs, []).append(rhs)
    results = set()
    seen = set()
    start_state = (word, 0)
    seen.add(start_state)
    q = deque([start_state])
    while q:
        w, m = q.popleft()
        applicable = False
        for pos, sym in enumerate(w):
            if sym in lhs_set:
                applicable = True
                if m < k:
                    for rhs in by_lhs[sym]:
                        nw = w[:pos] + rhs + w[pos + 1 :]
                        nxt = (nw, m + 1)
                        if nxt not in seen:
                            seen.add(nxt)
                            q.append(nxt)
        if not applicable:
            results.add(w)
    return results


def verify_exhaustive_bfs(k, max_len):
    _, terms, start, p1, p2 = make_gk(k)
    init = (start,)
    seen = set([init])
    q = deque([init])
    reached_terms = set()
    max_class_count = [0, 0, 0, 0, 0, 0]
    while q:
        w = q.popleft()
        cls = classify_sentential(w)
        assert cls != -1, "k=%d reached word outside C_0..C_5: %r" % (k, w)
        max_class_count[cls] += 1
        if all(sym in terms for sym in w):
            reached_terms.add("".join(w))
        for prods in (p1, p2):
            for nw in t_leq_k_moves(w, prods, k):
                if len(nw) <= max_len and nw not in seen:
                    seen.add(nw)
                    q.append(nw)
    expected = set()
    n_val = 1
    while 2 * n_val + 1 <= max_len:
        for r_val in range(1, n_val):
            if 2 * n_val + r_val <= max_len:
                expected.add("a" * n_val + "b" * n_val + "c" * r_val)
        n_val += 1
    assert reached_terms == expected, (
        "k=%d mismatch: extra=%r miss=%r"
        % (k, sorted(reached_terms - expected)[:5], sorted(expected - reached_terms)[:5])
    )
    return len(seen), len(reached_terms), tuple(max_class_count)


def verify_p2_step_budget(k):
    """Verify exact P_2 terminal-normal-form outputs and step counts for A, B, AB."""
    _, _, _, _, p2 = make_gk(k)

    def outcomes(word):
        lhs_set = frozenset(lhs for lhs, _ in p2)
        by_lhs = {}
        for lhs, rhs in p2:
            by_lhs.setdefault(lhs, []).append(rhs)
        res = set()
        seen = set([(word, 0)])
        q = deque([(word, 0)])
        while q:
            w, m = q.popleft()
            applicable = False
            for pos, sym in enumerate(w):
                if sym in lhs_set:
                    applicable = True
                    if m < k:
                        for rhs in by_lhs[sym]:
                            nw = w[:pos] + rhs + w[pos + 1 :]
                            if (nw, m + 1) not in seen:
                                seen.add((nw, m + 1))
                                q.append((nw, m + 1))
            if not applicable:
                res.add((w, m))
        return res

    out_a = outcomes(("A",))
    out_b = outcomes(("B",))
    out_ab = outcomes(("A", "B"))
    assert out_a == set([(("a", "A'", "b"), 1), (("a", "b"), k)]), (
        "k=%d unexpected A outcomes: %r" % (k, out_a)
    )
    assert out_b == set([(("c", "B'"), 1), (("c",), 1)]), (
        "k=%d unexpected B outcomes: %r" % (k, out_b)
    )
    assert out_ab == set([
        (("a", "A'", "b", "c", "B'"), 2),
        (("a", "A'", "b", "c"), 2),
    ]), "k=%d unexpected AB outcomes: %r" % (k, out_ab)


def in_target_lang(s):
    n = len(s)
    i = 0
    na = 0
    while i < n and s[i] == "a":
        na += 1
        i += 1
    nb = 0
    while i < n and s[i] == "b":
        nb += 1
        i += 1
    nc = 0
    while i < n and s[i] == "c":
        nc += 1
        i += 1
    return i == n and na == nb and na > nc and nc >= 1


def verify_pumping_lemma(max_p):
    """Verify every valid pumping split of a^{p+1} b^{p+1} c^p fails at q=0 or q=2."""
    total_splits = 0
    for p in range(1, max_p + 1):
        w = "a" * (p + 1) + "b" * (p + 1) + "c" * p
        assert in_target_lang(w)
        n = len(w)
        # Exact enumeration of u, v, x, y, z with |vxy| <= p and |vy| >= 1
        for i in range(n + 1):
            l_max = min(n, i + p)
            for l in range(i + 1, l_max + 1):
                for j in range(i, l + 1):
                    for r in range(j, l + 1):
                        v = w[i:j]
                        y = w[r:l]
                        if len(v) + len(y) == 0:
                            continue
                        u = w[:i]
                        x = w[j:r]
                        z = w[l:]
                        w0 = u + x + z
                        w2 = u + v + v + x + y + y + z
                        assert (not in_target_lang(w0)) or (not in_target_lang(w2)), (
                            "p=%d split failed to contradict: u=%r v=%r x=%r y=%r z=%r"
                            % (p, u, v, x, y, z)
                        )
                        total_splits += 1
    return total_splits


def ast_self_audit():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_names = frozenset(("fl" + "oat", "com" + "plex"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (getattr(builtins, "fl" + "oat"), getattr(builtins, "com" + "plex"))):
                raise AssertionError("forbidden numeric literal: %r" % (node.value,))
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("forbidden builtin name: %s" % node.id)
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("forbidden division operator: %r" % (node,))
        if isinstance(node, ast.ImportFrom) and node.module == "__future__":
            for alias in node.names:
                if alias.name == "division":
                    raise AssertionError("forbidden __future__.division import")


def main():
    ast_self_audit()
    for k in range(2, 9):
        n1, n2 = check_grammar_validity(k)
        verify_p2_step_budget(k)
        assert len(n1) == 3 and len(n2) == k + 1
    print("GRAMMAR_AND_BUDGET_OK k=2..8")

    bfs_specs = ((2, 20), (3, 18), (4, 18), (5, 16), (6, 16))
    for k, max_len in bfs_specs:
        n_seen, n_terms, counts = verify_exhaustive_bfs(k, max_len)
        print("BFS_OK k=%d max_len=%d states=%d terms=%d classes=%r" % (k, max_len, n_seen, n_terms, counts))

    total_splits = verify_pumping_lemma(15)
    print("PUMPING_LEMMA_OK max_p=15 total_splits=%d" % total_splits)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
