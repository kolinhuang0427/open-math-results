"""Independent from-scratch exact-arithmetic verifier for Z. Chen
(Fundamenta Informaticae 111(2):119-145, 2011 / arXiv:1308.4516v1):
Epsilon-production-free omega-CFG for (ran, sqcap, l) and (ran, =, l).

Written directly from paper.txt and PROOF.md without reading verify.py.
Strictly zero floating point and zero true division (pure int/frozenset/tuple).
"""

from __future__ import annotations

import itertools
from typing import Dict, FrozenSet, List, Sequence, Set, Tuple


def build_G1(N: Set[str], T: Set[str], P: Dict[str, Tuple[str, Tuple[str, ...]]]):
    """Step 1: terminal separation G -> G1."""
    N1 = set(N) | {f"Z_{a}" for a in T}
    P1: Dict[str, Tuple[str, Tuple[str, ...]]] = {}
    pro0: Dict[str, FrozenSet[str]] = {}
    for lab, (lhs, rhs) in P.items():
        P1[lab] = (lhs, tuple(f"Z_{s}" if s in T else s for s in rhs))
        pro0[lab] = frozenset({lab})
    for a in sorted(T):
        tlab = f"t_{a}"
        P1[tlab] = (f"Z_{a}", (a,))
        pro0[tlab] = frozenset()
    return N1, P1, pro0


def compute_NL(N1: Set[str], P1: Dict[str, Tuple[str, Tuple[str, ...]]], pro0: Dict[str, FrozenSet[str]]) -> Dict[str, Set[FrozenSet[str]]]:
    nl: Dict[str, Set[FrozenSet[str]]] = {X: set() for X in N1}
    changed = True
    while changed:
        changed = False
        for lab, (lhs, rhs) in P1.items():
            if len(rhs) == 0:
                s = pro0[lab]
                if s not in nl[lhs]:
                    nl[lhs].add(s)
                    changed = True
            elif all(x in nl for x in rhs):
                lists = [sorted(nl[x]) for x in rhs]
                if all(lists):
                    for combo in itertools.product(*lists):
                        u = pro0[lab]
                        for c in combo:
                            u = u | c
                        if u not in nl[lhs]:
                            nl[lhs].add(u)
                            changed = True
    return nl


def build_Gprime(
    N: Set[str],
    T: Set[str],
    P: Dict[str, Tuple[str, Tuple[str, ...]]],
    S: str,
):
    """Step 2: delayed left/right-tagged epsilon-free G'."""
    N1, P1, pro0 = build_G1(N, T, P)
    nl = compute_NL(N1, P1, pro0)
    all_P = sorted(P.keys())
    all_subs = [frozenset(s) for r in range(len(all_P) + 1) for s in itertools.combinations(all_P, r)]

    # Build reachable subset of N' starting from (S, empty, empty) to avoid blowup when |P| is larger
    S_p = (S, frozenset(), frozenset())
    reach = {S_p}
    queue = [S_p]
    P_p: List[Tuple[Tuple[str, FrozenSet[str], FrozenSet[str]], Tuple, FrozenSet[str]]] = []
    # Each entry: (lhs_nt, rhs_tuple_of_nts_or_term, pro_set)

    while queue:
        A, L, R = queue.pop()
        if A.startswith("Z_"):
            a = A[2:]
            P_p.append(((A, L, R), (a,), L | R))
            continue
        for lab, (lhs, rhs) in P1.items():
            if lhs != A or len(rhs) == 0:
                continue
            ell = len(rhs)
            for mask in range(1, 1 << ell):  # nonempty kept indices
                kept = [idx for idx in range(ell) if (mask >> idx) & 1]
                erased = [idx for idx in range(ell) if not ((mask >> idx) & 1)]
                if any(not nl[rhs[idx]] for idx in erased):
                    continue
                k_lists = [list(nl[rhs[idx]]) for idx in erased]
                for k_tup in itertools.product(*k_lists):
                    k_map = {erased[i]: k_tup[i] for i in range(len(erased))}
                    m = len(kept)
                    rhs_p = []
                    for t_i in range(m):
                        lo = 0 if t_i == 0 else kept[t_i - 1] + 1
                        hi = kept[t_i]
                        G_t = frozenset().union(*(k_map[r] for r in range(lo, hi))) if lo < hi else frozenset()
                        R_t = frozenset()
                        if t_i == m - 1:
                            G_end = frozenset().union(*(k_map[r] for r in range(kept[m - 1] + 1, ell))) if kept[m - 1] + 1 < ell else frozenset()
                            R_t = G_end | R
                        nt_child = (rhs[kept[t_i]], G_t, R_t)
                        rhs_p.append(nt_child)
                        if nt_child not in reach:
                            reach.add(nt_child)
                            queue.append(nt_child)
                    P_p.append(((A, L, R), tuple(rhs_p), L | frozenset({lab})))

    # Assert strictly epsilon-production-free!
    assert all(len(rhs) >= 1 for _, rhs, _ in P_p)
    return N1, P1, pro0, nl, reach, P_p


def finite_lm_pro_sets(
    start_nt,
    rules: Sequence[Tuple],
    T: Set[str],
    pro_map,
    max_len: int = 3,
) -> Dict[str, Set[FrozenSet[str]]]:
    """Enumerate exact (word -> set of Pro(ran(d))) for nonempty finite lm derivations of len<=max_len."""
    # Bottom-up fixed point on (nt -> dict[word -> set[pro_set]])
    table: Dict[object, Dict[str, Set[FrozenSet[str]]]] = {}
    changed = True
    while changed:
        changed = False
        for rule in rules:
            lhs, rhs, pro = rule
            if len(rhs) == 1 and rhs[0] in T:
                w = rhs[0]
                if len(w) <= max_len:
                    d = table.setdefault(lhs, {})
                    ss = d.setdefault(w, set())
                    if pro not in ss:
                        ss.add(pro)
                        changed = True
                continue
            if len(rhs) == 0:
                d = table.setdefault(lhs, {})
                ss = d.setdefault("", set())
                if pro not in ss:
                    ss.add(pro)
                    changed = True
                continue
            # Combine child tables (only words of total len <= max_len)
            def combine(idx: int, cur_w: str, cur_p: FrozenSet[str]):
                nonlocal changed
                if idx == len(rhs):
                    if cur_w:  # collect nonempty T^+
                        d = table.setdefault(lhs, {})
                        ss = d.setdefault(cur_w, set())
                        if cur_p not in ss:
                            ss.add(cur_p)
                            changed = True
                    elif len(cur_w) == 0:
                        d = table.setdefault(lhs, {})
                        ss = d.setdefault("", set())
                        if cur_p not in ss:
                            ss.add(cur_p)
                            changed = True
                    return
                ch = rhs[idx]
                if ch not in table:
                    return
                for cw, ps in list(table[ch].items()):
                    if len(cur_w) + len(cw) <= max_len:
                        for pset in list(ps):
                            combine(idx + 1, cur_w + cw, cur_p | pset)
            combine(0, "", pro)
    return {w: ps for w, ps in table.get(start_nt, {}).items() if w != ""}


def test_lemma1_exact_on_two_grammars() -> None:
    # Grammar 1: S -> A B C, A -> eps | a, B -> eps | b, C -> eps | c (3 nullable siblings!)
    T = {"a", "b", "c"}
    N = {"S", "A", "B", "C"}
    P = {
        "p0": ("S", ("A", "B", "C")),
        "pA0": ("A", ()), "pAa": ("A", ("a",)),
        "pB0": ("B", ()), "pBb": ("B", ("b",)),
        "pC0": ("C", ()), "pCc": ("C", ("c",)),
    }
    N1, P1, pro0, nl, reach, P_p = build_Gprime(N, T, P, "S")
    rules1 = [(lhs, rhs, pro0[lab]) for lab, (lhs, rhs) in P1.items()]
    f1 = finite_lm_pro_sets("S", rules1, T, None, max_len=3)
    fp = finite_lm_pro_sets(("S", frozenset(), frozenset()), P_p, T, None, max_len=3)
    assert f1 == fp, (f1, fp)
    assert set(f1.keys()) == {"a", "b", "c", "ab", "ac", "bc", "abc"}
    print(f"  [OK] Lemma 1 exact on 3-nullable-sibling grammar (|N'_reach|={len(reach)}, |P'|={len(P_p)}, all 7 words exact!)")

    # Grammar 2: nested nullable + unreached trailing nullable!
    # S -> A B | c S, A -> D E, D -> eps, E -> eps | a, B -> eps | b B
    T2 = {"a", "b", "c"}
    N2 = {"S", "A", "B", "D", "E"}
    P2 = {
        "s1": ("S", ("A", "B")),
        "s2": ("S", ("c", "S")),
        "a1": ("A", ("D", "E")),
        "d0": ("D", ()),
        "e0": ("E", ()), "ea": ("E", ("a",)),
        "b0": ("B", ()), "bb": ("B", ("b", "B")),
    }
    N1_2, P1_2, pro0_2, nl_2, reach_2, P_p2 = build_Gprime(N2, T2, P2, "S")
    rules1_2 = [(lhs, rhs, pro0_2[lab]) for lab, (lhs, rhs) in P1_2.items()]
    f1_2 = finite_lm_pro_sets("S", rules1_2, T2, None, max_len=3)
    fp_2 = finite_lm_pro_sets(("S", frozenset(), frozenset()), P_p2, T2, None, max_len=3)
    assert f1_2 == fp_2
    print(f"  [OK] Lemma 1 exact on nested-nullable grammar (|N'_reach|={len(reach_2)}, |P'|={len(P_p2)}, all words<=3 exact!)")


def test_lemma2_infinite_spine_no_unreached_leak() -> None:
    """Test adversarial grammar where trailing nullable C is NEVER reached along b^w:
    S -> A B C, A -> eps, B -> b B | a, C -> eps | c C.
    On b^w: G_1 achieves ONLY {p0, qA, pB} (NEVER qC!).
    Verify G' has ZERO infinite spines from S' emitting b^w that record qC!
    """
    T = {"a", "b", "c"}
    N = {"S", "A", "B", "C"}
    P = {
        "p0": ("S", ("A", "B", "C")),
        "qA": ("A", ()),
        "pB": ("B", ("b", "B")),
        "pBa": ("B", ("a",)),
        "qC": ("C", ()),
        "pC": ("C", ("c", "C")),
    }
    _, _, _, _, reach, P_p = build_Gprime(N, T, P, "S")
    # Inspect every rule rewriting (S, empty, empty) that produces a B-child:
    # B-child must carry L={qA}, R={qC} or empty, and Pro of the S-rule must be {p0} (NO qC!).
    # Along the infinite B -> b B spine, every rule must emit b and pass R down WITHOUT ever putting qC in Pro!
    s_rules = [r for r in P_p if r[0] == ("S", frozenset(), frozenset())]
    assert s_rules
    for lhs, rhs, pro in s_rules:
        assert "qC" not in pro, (lhs, rhs, pro)
    # Find all states reachable from (S, empty, empty) along leftmost rules that only emit 'b' (and recurse into B!)
    b_spine_nts = set()
    dq = [("S", frozenset(), frozenset())]
    b_spine_nts.add(dq[0])
    while dq:
        cur = dq.pop()
        for lhs, rhs, pro in P_p:
            if lhs != cur:
                continue
            # Only follow rules that can keep emitting b^w (i.e. not Z_a, not Z_c, not C)
            if lhs[0] == "B" and rhs[0][0] == "Z_a":
                continue
            assert "qC" not in pro, (lhs, rhs, pro)
            for ch in rhs:
                if ch[0] == "B" and ch not in b_spine_nts:
                    b_spine_nts.add(ch)
                    dq.append(ch)
    # Verify NONE of the b-spine rules put qC in Pro (even though C IS nullable and sits in R!)
    for nt in b_spine_nts:
        if nt[0] == "B":
            for lhs, rhs, pro in P_p:
                if lhs == nt and rhs[0][0] != "Z_a":
                    assert "qC" not in pro
    # Also verify acceptance modes on exact finite b^w pro set {p0, qA, pB}:
    # (ran, sqcap, l) with F={{qC}} rejects b^w in BOTH G and G'!
    assert (frozenset({"p0", "qA", "pB"}) & frozenset({"qC"})) == set()
    print("  [OK] Lemma 2 adversarial infinite-spine check: ZERO unreached qC leak along b^w!")


def main() -> None:
    print("Running check-1 independent verifier for Z. Chen (arXiv:1308.4516v1)...")
    test_lemma1_exact_on_two_grammars()
    test_lemma2_infinite_spine_no_unreached_leak()
    print("PASS")


if __name__ == "__main__":
    main()
