#!/usr/bin/env python3
"""
Self-contained exact-arithmetic verifier for the 4-element digraph counterexample
to Q-core uniqueness (arXiv:1310.1016v3, Section 6, L1207).

Zero floats, zero division (`/`), zero randomness. Self-checks its own AST.
"""
import ast
from itertools import permutations, product
from pathlib import Path


def ast_check(path: Path) -> None:
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    forbidden_type = "fl" + "oat"
    forbidden_mod = "ran" + "dom"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == forbidden_type:
            raise AssertionError(f"Forbidden float literal: {node.value}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Forbidden division operator in AST")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in (forbidden_type, forbidden_mod):
            raise AssertionError(f"Forbidden call: {node.func.id}")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                if alias.name == forbidden_mod:
                    raise AssertionError("Forbidden import")


def verify_surhom(A_verts, A_edges, B_verts, B_edges, r: int, mapping: dict) -> None:
    dom = list(product(A_verts, repeat=r))
    assert set(mapping.keys()) == set(dom), "Mapping domain mismatch"
    assert set(mapping.values()) == set(B_verts), "Mapping is not surjective onto B_verts"
    A_set = set(A_edges)
    B_set = set(B_edges)
    for t1 in dom:
        for t2 in dom:
            if all((t1[d], t2[d]) in A_set for d in range(r)):
                assert (mapping[t1], mapping[t2]) in B_set, (
                    f"Edge ({t1}, {t2}) in A^{r} maps to non-edge ({mapping[t1]}, {mapping[t2]})"
                )


def is_isomorphic(V1, E1, V2, E2) -> bool:
    v1_list = sorted(V1)
    v2_list = sorted(V2)
    if len(v1_list) != len(v2_list) or len(E1) != len(E2):
        return False
    e1_set = set(E1)
    e2_set = set(E2)
    for perm in permutations(v2_list):
        phi = dict(zip(v1_list, perm))
        if {(phi[u], phi[v]) for u, v in e1_set} == e2_set:
            return True
    return False


def eval_ph_sentences(verts, edges):
    eset = set(edges)
    return {
        "phi1_loop": any((x, x) in eset for x in verts),
        "phi2_out": all(any((x, y) in eset for y in verts) for x in verts),
        "phi3_in": all(any((y, x) in eset for y in verts) for x in verts),
        "phi4_univ_out": any(all((x, y) in eset for y in verts) for x in verts),
        "phi5_out_loop": all(any((x, y) in eset and (y, y) in eset for y in verts) for x in verts),
        "phi6_sym_nbr": all(any((x, y) in eset and (y, x) in eset for y in verts) for x in verts),
        "phi7_common_out": all(
            any((x1, y) in eset and (x2, y) in eset for y in verts)
            for x1 in verts
            for x2 in verts
        ),
        "psi1_all_loops": all((x, x) in eset for x in verts),
        "psi2_univ_sym": any(
            all((x, y) in eset and (y, x) in eset for x in verts) for y in verts
        ),
    }


def main() -> None:
    ast_check(Path(__file__))

    V_A4 = {0, 1, 2, 3}
    E_A4 = {(0, 0), (0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (2, 1), (3, 0), (3, 1)}

    V_B1 = {0, 1, 2}
    E_B1 = {(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 1)}

    V_B2p = {0, 3, 1}
    E_B2p = {(0, 0), (0, 3), (0, 1), (3, 0), (3, 1), (1, 1)}

    # 1. Substructure checks (both non-induced and induced)
    assert V_B1.issubset(V_A4)
    assert E_B1 == {(u, v) for (u, v) in E_A4 if u in V_B1 and v in V_B1}
    assert V_B2p.issubset(V_A4)
    assert E_B2p == {(u, v) for (u, v) in E_A4 if u in V_B2p and v in V_B2p}

    # 2. Non-isomorphism
    assert not is_isomorphic(V_B1, E_B1, V_B2p, E_B2p), "B1 and B2' must not be isomorphic"

    # 3. Exact surjective homomorphisms proving A4 ~_pH B1 ~_pH B2'
    g1 = {(0,): 0, (1,): 1, (2,): 2, (3,): 0}
    g2 = {(0,): 0, (1,): 1, (2,): 1, (3,): 3}
    h1 = {
        (0, 0): 0, (0, 1): 0, (0, 2): 3,
        (1, 0): 0, (1, 1): 1, (1, 2): 2,
        (2, 0): 0, (2, 1): 1, (2, 2): 1,
    }
    h2 = {
        (0, 0): 0, (0, 3): 3, (0, 1): 0,
        (3, 0): 0, (3, 3): 0, (3, 1): 0,
        (1, 0): 1, (1, 3): 2, (1, 1): 1,
    }
    verify_surhom(V_A4, E_A4, V_B1, E_B1, 1, g1)
    verify_surhom(V_A4, E_A4, V_B2p, E_B2p, 1, g2)
    verify_surhom(V_B1, E_B1, V_A4, E_A4, 2, h1)
    verify_surhom(V_B2p, E_B2p, V_A4, E_A4, 2, h2)

    # 4. Evaluate separating pH sentences on B1, B2', all 16 2-element digraphs, and all edge deletions
    s_B1 = eval_ph_sentences(V_B1, E_B1)
    s_B2p = eval_ph_sentences(V_B2p, E_B2p)
    assert s_B1 == s_B2p
    for k in ("phi1_loop", "phi2_out", "phi3_in", "phi4_univ_out", "phi5_out_loop", "phi6_sym_nbr", "phi7_common_out"):
        assert s_B1[k] is True
    for k in ("psi1_all_loops", "psi2_univ_sym"):
        assert s_B1[k] is False

    # Check both 1-element digraphs on {0} directly in equality-free pH
    for E1_unit in (set(), {(0, 0)}):
        s_1 = eval_ph_sentences({0}, E1_unit)
        assert s_1 != s_B1, f"1-element digraph {sorted(E1_unit)} was not separated by pH sentences!"

    # Check all 16 2-element digraphs on {0, 1}
    all2 = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for mask in range(16):
        E2 = {all2[i] for i in range(4) if (mask >> i) & 1}
        s_2 = eval_ph_sentences({0, 1}, E2)
        assert s_2 != s_B1, f"2-element digraph {sorted(E2)} was not separated by pH sentences!"

    # Check all 6 single-edge deletions of B1 and all 6 single-edge deletions of B2'
    # Explicitly verify one of the positive sentences phi1..phi7 turns False (matching C ->> B \ {e} monotonicity)
    pos_keys = ("phi1_loop", "phi2_out", "phi3_in", "phi4_univ_out", "phi5_out_loop", "phi6_sym_nbr", "phi7_common_out")
    for e in E_B1:
        s_sub = eval_ph_sentences(V_B1, E_B1 - {e})
        assert any(s_sub[k] is False for k in pos_keys), f"B1 without {e} did not falsify phi1..phi7!"
    for e in E_B2p:
        s_sub = eval_ph_sentences(V_B2p, E_B2p - {e})
        assert any(s_sub[k] is False for k in pos_keys), f"B2' without {e} did not falsify phi1..phi7!"

    print("Suite 1: Substructure inclusion & non-isomorphism (B1 != B2') PASS")
    print("Suite 2: Exact surhoms A4->>B1, A4->>B2', B1^2->>A4, B2'^2->>A4 PASS")
    print("Suite 3: Minimality against 2 1-elem, 16 2-elem digraphs, and all 12 edge-deletions PASS")
    print("PASS")


if __name__ == "__main__":
    main()
