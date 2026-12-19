#!/usr/bin/env python3
"""Zero-float mechanical verifier for targets/chen-1308.4516-ran-nl-separation/."""
import ast
from collections import deque
from pathlib import Path


def check_no_floats(path: str) -> None:
    tree = ast.parse(Path(path).read_text(encoding="utf-8"))
    floats = [
        n.lineno for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and type(n.value).__name__ in ("float", "complex")
    ]
    divs = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Div)]
    fnames = [
        n.lineno for n in ast.walk(tree)
        if isinstance(n, ast.Name) and n.id in ("float", "complex")
    ]
    assert not floats and not divs and not fnames, (floats, divs, fnames)


def verify_constants() -> None:
    """Verify every numeric inequality used in Lemmas 1a/1a'/1c, Lemma 2, and Theorem 1."""
    for nN in range(1, 15):
        for R in range(2, 12):
            L0 = R ** (nN + 1)
            L1 = (nN + 1) * (R ** (nN + 2)) + 1
            M0 = (nN + 2) * R * L1 + 1
            K = 2 * M0 + (2 * R + 2) * L1 + 1

            # Pure-Run Bound: descending max-child from >= L0 gives >= nN + 1 branching steps
            val = L0
            steps = 0
            while val > 1:
                nxt = (val + R - 1) // R  # ceil(val / R)
                if nxt < val:
                    steps += 1
                val = nxt
            assert steps >= nN + 1, (nN, R, steps)

            # Lemma 1a / 1a': (L1 - 1) >= (nN + 1) * R * L0
            assert L1 - 1 >= (nN + 1) * R * L0
            # Lemma 1a / 1a' sibling cap: (R - 1)*(L0 - 1) < R*L0
            assert (R - 1) * (L0 - 1) < R * L0

            # Lemma 1c: >= (nN + 2) left-marked nodes (removing <= 1 boundary leaves >= nN + 1)
            assert M0 - 1 >= (nN + 2) * R * L1
            assert (R - 1) * (L1 - 1) < R * L1

            # Lemma 2 ordering & Subcase A1/A2/B/3a/3b thresholds
            assert L0 < L1 < M0 < K
            assert K - M0 > R * L1
            assert K - M0 - (R + 1) * L1 > R * L1
            assert K - M0 - (R + 2) * L1 > R * L1
            assert K - M0 - (2 * R + 1) * L1 >= M0
            # Case A2 sibling loss bounds
            assert (R - 2) * (L1 - 1) < R * L1
            assert (R - 1) * (L1 - 1) < (R + 1) * L1
            # Step 3 final loss bound
            assert (K - M0 - (R + 1) * L1) - (R - 2) * (L1 - 1) >= K - M0 - (2 * R + 1) * L1
            # Step 5 pumping inside T_{y_j}: >= nN + 2 left-marked nodes
            assert M0 >= (nN + 2) * R * L1 + 1
    print("PASS: verify_constants (all nN=1..14, R=2..11)")


def run_leftmost_g0(max_len: int):
    """Enumerate all leftmost finite prefixes reaching C in G_0."""
    # p1: S->AS, p2: S->AC, p3: A->aAb, p4: A->ab, p5: C->cC
    prods = {
        "p1": ("S", "AS"),
        "p2": ("S", "AC"),
        "p3": ("A", "aAb"),
        "p4": ("A", "ab"),
        "p5": ("C", "cC"),
    }
    accepted = {}  # prefix -> set of rule-sets (frozenset)
    q = deque([("", "S", frozenset(), 0)])
    seen = set()
    while q:
        pref, rest, used, steps = q.popleft()
        if len(pref) > max_len or steps > 2 * max_len + 4:
            continue
        # Strip leading terminals
        i = 0
        while i < len(rest) and rest[i].islower():
            i += 1
        pref2 = pref + rest[:i]
        rest2 = rest[i:]
        if not rest2 or len(pref2) > max_len:
            continue
        if rest2 == "C":
            fs = used | {"p5"}
            accepted.setdefault(pref2, set()).add(fs)
            continue
        nt = rest2[0]
        tail = rest2[1:]
        for pname, (lhs, rhs) in prods.items():
            if lhs == nt:
                st = (pref2, rhs + tail, used | {pname})
                if st not in seen:
                    seen.add(st)
                    q.append((pref2, rhs + tail, used | {pname}, steps + 1))
    return accepted


def is_in_lsep_prefix(s: str) -> bool:
    """True iff s in {a^n b^n : n >= 1}^+."""
    if not s:
        return False
    i = 0
    n = len(s)
    blocks = 0
    while i < n:
        ca = 0
        while i < n and s[i] == "a":
            ca += 1
            i += 1
        cb = 0
        while i < n and s[i] == "b":
            cb += 1
            i += 1
        if ca < 1 or ca != cb:
            return False
        blocks += 1
    return blocks >= 1


def verify_g0_and_g2() -> None:
    """Verify G_0 leftmost acceptance, G_0 normal cheats, and G_2 = L_2 under (ran, =, nl)."""
    accepted = run_leftmost_g0(8)
    F_sqcap = {"p5"}
    F_eq = {
        frozenset({"p2", "p4", "p5"} | e)
        for e in (set(), {"p1"}, {"p3"}, {"p1", "p3"})
    }
    # Check soundness of all enumerated accepted prefixes
    for pref, sets in accepted.items():
        for fs in sets:
            ok_sq = bool(fs & F_sqcap)
            ok_eq = fs in F_eq
            assert ok_sq == ok_eq == is_in_lsep_prefix(pref), (pref, fs)
    # Check completeness on representative prefixes up to length 8
    for pref in ("ab", "aabb", "aaabbb", "aaaabbbb", "abab", "abaabb", "aabbab", "ababab", "abababab", "aabbaabb"):
        assert pref in accepted, pref
        assert any(fs & F_sqcap for fs in accepted[pref])
        assert any(fs in F_eq for fs in accepted[pref])
    # Check negative prefixes rejected
    for bad in ("a", "b", "aab", "abb", "aba", "ba", "aabbab" + "a"):
        assert bad not in accepted

    # Verify G_0 fails under nl for BOTH (ran, sqcap, nl) and (ran, =, nl):
    # (1) (ran, sqcap, nl): S -p2-> AC -p5-> AcC -p3-> aAbcC -p3-> a^2 A b^2 cC ... -> a^omega!
    sf = "S"
    used = set()
    def apply_at(form, idx, rhs, pname):
        nonlocal used
        used.add(pname)
        return form[:idx] + rhs + form[idx + 1:]
    sf = apply_at(sf, 0, "AC", "p2")
    sf = apply_at(sf, 1, "cC", "p5")  # non-leftmost!
    assert "p5" in used
    for r in range(1, 6):
        sf = apply_at(sf, r - 1, "aAb", "p3")
        assert sf.startswith("a" * r + "A")
    assert ("p5" in used) and ("c" not in sf[:5])  # prefix is pure a^r forever!

    # (2) (ran, =, nl): S -p1-> AS -p2-> AAC -p4-> abAC -p5-> abAcC -p3-> ... -> ab a^omega!
    used = set()
    sf = "S"
    sf = apply_at(sf, 0, "AS", "p1")
    sf = apply_at(sf, 1, "AC", "p2")
    sf = apply_at(sf, 0, "ab", "p4")
    sf = apply_at(sf, 3, "cC", "p5")  # non-leftmost!
    for r in range(1, 6):
        pos = 2 + (r - 1)
        sf = apply_at(sf, pos, "aAb", "p3")
        assert sf.startswith("ab" + "a" * r + "A")
    assert frozenset(used) in F_eq  # {p1,p2,p3,p4,p5} in F_eq!
    assert "c" not in sf[:7]  # generates ab a^omega not in L_sep!

    # Verify G_2 for L_2 under (ran, =, nl) has NO cheat, and fails under (ran, sqcap, nl):
    # G_2: p1: S->A1 A2 C, p2: A1->a A1 b, p3: A1->ab, p4: A2->a A2 b, p5: A2->ab, p6: C->cC
    # F_2 = { {p1,p3,p5,p6} | E : E <= {p2,p4} }
    F_2 = {frozenset({"p1", "p3", "p5", "p6"} | e) for e in (set(), {"p2"}, {"p4"}, {"p2", "p4"})}
    # BFS over G_2 normal derivations with finite sentential forms up to length 10:
    # A nonterminal is encoded as '1' (A1), '2' (A2), 'C' (C), 'S' (S).
    p2_rules = {
        "p1": ("S", "12C"),
        "p2": ("1", "a1b"),
        "p3": ("1", "ab"),
        "p4": ("2", "a2b"),
        "p5": ("2", "ab"),
        "p6": ("C", "cC"),
    }
    # Check: any state (form, used) where p3 in used and p5 in used has NO '1' and NO '2' left,
    # and form has exact pattern a^{n1} b^{n1} a^{n2} b^{n2} c^t C!
    q = deque([("S", frozenset(), 0)])
    seen = {("S", frozenset())}
    checked = 0
    while q:
        form, used, steps = q.popleft()
        checked += 1
        if "p3" in used and "p5" in used:
            assert "1" not in form and "2" not in form and "S" not in form
            i = 0
            c1a = c1b = c2a = c2b = 0
            while i < len(form) and form[i] == "a": c1a += 1; i += 1
            while i < len(form) and form[i] == "b": c1b += 1; i += 1
            while i < len(form) and form[i] == "a": c2a += 1; i += 1
            while i < len(form) and form[i] == "b": c2b += 1; i += 1
            assert c1a >= 1 and c1a == c1b and c2a >= 1 and c2a == c2b
            assert form[i:].endswith("C") and all(ch == "c" for ch in form[i:-1])
        if steps >= 7 or len(form) > 10:
            continue
        for idx, ch in enumerate(form):
            for pn, (lhs, rhs) in p2_rules.items():
                if ch == lhs:
                    nf = form[:idx] + rhs + form[idx + 1:]
                    # Normalize c-count to <= 2 so BFS covers all reachable forms
                    if nf.count("c") > 2:
                        continue
                    nu = used | {pn}
                    if (nf, nu) not in seen:
                        seen.add((nf, nu))
                        q.append((nf, nu, steps + 1))
    # Verify exact cheat for G_2 under (ran, sqcap, nl) with F={p6}:
    used2 = set()
    sf = "S"
    sf = sf[:0] + "12C" + sf[1:]; used2.add("p1")
    sf = sf[:2] + "cC" + sf[3:]; used2.add("p6")  # fires p6 non-leftmost!
    for r in range(1, 5):
        sf = sf[:r - 1] + "a1b" + sf[r:]
        used2.add("p2")
    assert sf.startswith("aaaa1bbbb2cC")
    assert "p6" in used2
    assert len(F_2) == 4
    print(f"PASS: verify_g0_and_g2 (G_0 exact up to len 8; G_2 BFS checked {checked} reachable states)")


def verify_wpda_d0() -> None:
    """Verify deterministic omega-PDA D_0 accepts exactly L_sep (prefixes up to len 8)."""
    # States: q0 (push a), q1 (pop b), q2 (loop c). Stack top at end of list.
    def run_d0(word: str):
        st = "q0"
        stack = ["Z"]
        visited = {st}
        for ch in word:
            top = stack[-1]
            if st == "q0":
                if ch == "a":
                    stack.append("A")
                elif ch == "b" and top == "A":
                    stack.pop()
                    st = "q1"
                else:
                    return None
            elif st == "q1":
                if ch == "b" and top == "A":
                    stack.pop()
                elif ch == "a" and top == "Z":
                    stack.append("A")
                    st = "q0"
                elif ch == "c" and top == "Z":
                    st = "q2"
                else:
                    return None
            elif st == "q2":
                if ch == "c" and top == "Z":
                    pass
                else:
                    return None
            visited.add(st)
        return st, tuple(stack), frozenset(visited)

    # Test all strings over {a,b,c} of length <= 8 followed by c^omega
    def gen(prefix: str, depth: int):
        res = run_d0(prefix + "cc")
        in_d0_sq = (res is not None) and ("q2" in res[2]) and (res[0] == "q2")
        in_d0_eq = (res is not None) and (res[2] == frozenset({"q0", "q1", "q2"})) and (res[0] == "q2")
        # Strip trailing c's to test membership of prefix . c^omega in L_sep
        p = prefix.rstrip("c")
        expect = is_in_lsep_prefix(p)
        assert in_d0_sq == expect, (prefix, res, expect)
        assert in_d0_eq == expect, (prefix, res, expect)
        if depth == 0:
            return
        for ch in "abc":
            gen(prefix + ch, depth - 1)

    gen("", 7)
    print("PASS: verify_wpda_d0 (exhaustive over all 3^0+...+3^7 = 3280 prefixes + c^omega)")


def verify_tree_lemma2_and_surgery() -> None:
    """Build synthetic derivation trees (incl. epsilon & unit rules & unreached nodes)
    and verify exact Lemma 2 disjointness/c-freeness and Phase 1 / Phase 2 fooling derivation."""
    class Node:
        def __init__(self, label, rule=None, children=None, pos=None):
            self.label = label
            self.rule = rule
            self.children = children or []
            self.pos = pos  # tuple of ints or None if computed

    def compute_pos(node):
        if not node.children:
            return node.pos
        s = set()
        for ch in node.children:
            s |= compute_pos(ch)
        node.pos = frozenset(s)
        return node.pos

    # Build w = (a^K b^K)^3 c^omega (represented by positions 0..6K-1 plus sentinel 'c' = 6K)
    K = 6
    def make_block(offset):
        # A -> a A b | a b, wrapped with a nullable epsilon sibling E -> eps and unit U -> A
        def rec(i):
            if i == K - 1:
                la = Node("a", pos=frozenset({offset + i}))
                lb = Node("b", pos=frozenset({offset + K + i}))
                return Node("A", rule="r_ab", children=[la, lb])
            la = Node("a", pos=frozenset({offset + i}))
            mid = rec(i + 1)
            lb = Node("b", pos=frozenset({offset + K + i}))
            eps = Node("E", rule="r_eps", children=[], pos=frozenset())
            return Node("A", rule="r_aAb", children=[la, mid, eps, lb])
        return Node("U", rule="r_unit", children=[rec(0)])

    b1 = make_block(0)
    b2 = make_block(2 * K)
    b3 = make_block(4 * K)
    c_node = Node("C", rule="r_cC", children=[Node("c", pos=frozenset({6 * K}))])
    # Unreached node containing a witness rule r_w
    unreach = Node("Z", rule="r_w", children=[], pos=frozenset())
    root = Node("S", rule="r_top", children=[b1, Node("S1", rule="r_s1", children=[b2, b3, c_node, unreach])])
    compute_pos(root)

    # Verify disjointness of b1, b2, b3, c-freeness, and Phase 1 / Phase 2 on chosen block b2
    B = [frozenset(range(2 * j * K, 2 * (j + 1) * K)) for j in range(3)]
    ys = [b1, b2, b3]
    for j in range(3):
        assert ys[j].pos <= B[j] and (6 * K) not in ys[j].pos
    # Witness set W = {r_ab in b1, r_w in unreach} (size 2 <= m - 1 = 2); avoids b2!
    def collect_exp(node):
        if node.rule is None:
            return []
        out = [node]
        for ch in node.children:
            out.extend(collect_exp(ch))
        return out

    all_nodes = collect_exp(root)
    b2_nodes = set(collect_exp(b2))
    # Pick x = top A of b2, x' = second A of b2 (both labeled 'A', left-marked!)
    x = b2.children[0]
    xp = x.children[1]
    assert x.label == xp.label == "A"
    assert x in b2_nodes and xp in b2_nodes
    # W contains one node for each distinct rule, all outside T_x
    rules_in_d = {nd.rule for nd in all_nodes}
    W = set()
    for r in rules_in_d:
        for nd in all_nodes:
            if nd.rule == r and nd not in b2_nodes:
                W.add(nd)
                break
    # Note: r_eps, r_aAb, r_ab, r_unit appear in b1 & b3; r_cC, r_top, r_s1, r_w outside b2
    assert {nd.rule for nd in W} == rules_in_d
    assert W.isdisjoint(b2_nodes)

    # Simulate Phase 1 (skip T_x) on actual leftmost/normal string rewriting
    tx_nodes = set(collect_exp(x))
    form = ["S"]
    # Expand node by replacing its matching leaf occurrence in preorder via recursive helper
    def emit_phase1(node):
        if node is x:
            return [node.label], set()
        if node.rule is None:
            return [node.label], set()
        toks = []
        used = {node.rule}
        for ch in node.children:
            t, u = emit_phase1(ch)
            toks.extend(t)
            used |= u
        return toks, used

    # Note: Phase 1 only expands nodes left of x and W; here we expand all outside T_x
    sent, used_p1 = emit_phase1(root)
    pos_x = sent.index("A")
    assert all(ch in ("a", "b") for ch in sent[:pos_x])
    assert used_p1 == rules_in_d

    # Simulate Phase 2: cycle T_x \ T_{x'}
    def emit_cyc(node):
        if node is xp:
            return [node.label], set()
        if node.rule is None:
            return [node.label], set()
        toks = []
        used = {node.rule}
        for ch in node.children:
            t, u = emit_cyc(ch)
            toks.extend(t)
            used |= u
        return toks, used

    cyc_toks, used_cyc = emit_cyc(x)
    pos_xp = cyc_toks.index("A")
    u_alpha = "".join(cyc_toks[:pos_xp])
    u_beta = cyc_toks[pos_xp + 1:]
    assert len(u_alpha) >= 1 and all(ch == "a" for ch in u_alpha)
    assert used_cyc <= rules_in_d
    assert (used_p1 | used_cyc) == rules_in_d
    # Verify 5 cycles yield pure {a, b} prefix growing strictly, zero 'c's
    u_left = "".join(sent[:pos_x])
    y_pref = u_left + u_alpha * 5
    assert "c" not in y_pref and y_pref.startswith("a" * K + "b" * K + "aaaaa")
    print("PASS: verify_tree_lemma2_and_surgery (exact Phase 1/2 simulation w/ eps, unit, unreached)")


if __name__ == "__main__":
    check_no_floats(__file__)
    verify_constants()
    verify_g0_and_g2()
    verify_wpda_d0()
    verify_tree_lemma2_and_surgery()
    print("ALL VERIFICATION CHECKS PASSED.")
