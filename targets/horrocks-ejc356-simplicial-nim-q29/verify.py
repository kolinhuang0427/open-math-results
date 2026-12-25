"""Pure-integer exact verifier for Horrocks (E-JC 2010, #R84) Question 29 converse.

Verifies:
1. Suite 0 (sanity check against paper): reproduces Horrocks's p. 12 counterexample
   on the 5-vertex fork tree (edges {1,2},{2,3},{3,4},{3,5}): confirms (2,1,2,1,1) is P,
   (4,2,4,2,2) is N, and (4,1,3,2,2) is P.
2. Suite 1 (explicit kernel certificate): checks directly from the 11 nonempty faces
   of the house graph complex (vertices 1..5, edges {1,2},{2,3},{3,4},{4,5},{5,1},{1,3})
   that the explicit 93-element set K is a kernel of the move-closed box
   B = [0..4] x [0..4] x [0..6] x [0..6] x [0..2] (internal stability + external dominance).
3. Suite 2 (independent DP cross-check): computes P_B from scratch without referencing K,
   asserts P_B == K, and checks 2*x = (4,4,6,6,2) in P_B (all 142 moves -> N with winning
   reply in P_B), x = (2,2,3,3,1) not in P_B (explicit move along {2,3} to y = (2,1,1,3,1)
   in P_B), and 2*y = (4,2,2,6,2) not in P_B (explicit move along {3,4} to (4,2,1,4,2) in P_B).
4. Suite 3: strict AST self-audit forbidding float, complex, Decimal, Fraction, Div,
   FloorDiv, Pow, eval, exec, compile, __import__, and unapproved imports.
"""

import ast
import itertools
from pathlib import Path

# 0-indexed vertices 0..4 correspond to paper's 1..5.
HOUSE_EDGES = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2))
HOUSE_FACES = frozenset(
    frozenset((v,)) for v in range(5)
) | frozenset(frozenset(e) for e in HOUSE_EDGES)

BOX_BOUNDS = (4, 4, 6, 6, 2)

# Explicit 93-element kernel K (same list as COUNTEREXAMPLE.md Section 2).
K_CERT = (
    (0, 0, 0, 0, 0),
    (0, 0, 1, 0, 1), (0, 1, 0, 0, 1), (0, 1, 0, 1, 0), (1, 0, 0, 1, 0),
    (1, 1, 1, 0, 0),
    (0, 0, 2, 0, 2), (0, 1, 1, 0, 2), (0, 2, 0, 0, 2), (0, 2, 0, 1, 1),
    (0, 2, 0, 2, 0), (1, 0, 1, 1, 1), (1, 1, 0, 2, 0), (2, 0, 0, 2, 0),
    (0, 3, 0, 1, 2), (0, 3, 0, 2, 1), (0, 3, 0, 3, 0), (1, 0, 2, 1, 2),
    (1, 2, 0, 3, 0), (1, 2, 2, 0, 1), (2, 0, 1, 2, 1), (2, 1, 0, 3, 0),
    (2, 2, 1, 1, 0), (2, 2, 2, 0, 0), (3, 0, 0, 3, 0),
    (1, 1, 2, 2, 1), (1, 2, 1, 1, 2), (1, 2, 1, 2, 1), (2, 1, 1, 1, 2),
    (2, 1, 2, 1, 1),
    (0, 4, 0, 2, 2), (0, 4, 0, 3, 1), (0, 4, 0, 4, 0), (1, 3, 0, 4, 0),
    (2, 0, 2, 2, 2), (2, 1, 1, 3, 1), (2, 2, 0, 4, 0), (3, 0, 1, 3, 1),
    (3, 1, 0, 4, 0), (4, 0, 0, 4, 0),
    (1, 1, 3, 2, 2), (1, 3, 1, 2, 2), (1, 3, 1, 3, 1), (1, 3, 3, 0, 2),
    (2, 3, 3, 0, 1), (3, 1, 1, 2, 2), (3, 3, 1, 2, 0), (3, 3, 2, 1, 0),
    (3, 3, 3, 0, 0),
    (1, 4, 0, 5, 0), (2, 3, 0, 5, 0), (3, 0, 2, 3, 2), (3, 1, 1, 4, 1),
    (3, 2, 0, 5, 0), (4, 0, 1, 4, 1), (4, 1, 0, 5, 0),
    (1, 4, 1, 3, 2), (1, 4, 1, 4, 1), (2, 3, 1, 4, 1), (3, 2, 1, 3, 2),
    (2, 2, 3, 3, 2), (2, 2, 3, 4, 1), (2, 3, 2, 3, 2), (2, 4, 0, 6, 0),
    (2, 4, 4, 0, 2), (3, 2, 1, 5, 1), (3, 3, 0, 6, 0), (3, 3, 4, 1, 1),
    (3, 4, 3, 1, 1), (3, 4, 4, 0, 1), (4, 0, 2, 4, 2), (4, 1, 1, 5, 1),
    (4, 2, 0, 6, 0), (4, 2, 2, 3, 1), (4, 3, 3, 1, 1), (4, 4, 1, 3, 0),
    (4, 4, 2, 2, 0), (4, 4, 3, 1, 0), (4, 4, 4, 0, 0),
    (2, 4, 1, 5, 1), (4, 1, 3, 3, 2), (4, 2, 1, 4, 2),
    (2, 4, 2, 4, 2), (4, 1, 2, 5, 2), (4, 2, 1, 6, 1), (4, 2, 4, 2, 2),
    (3, 4, 1, 6, 1), (3, 4, 5, 1, 2), (4, 3, 1, 5, 2),
    (3, 4, 2, 5, 2), (4, 4, 5, 2, 1),
    (3, 3, 5, 4, 2),
    (4, 4, 6, 6, 2),
)


def is_legal_move(src, dst, faces):
    """Exact Simplicial Nim move relation: dst <= src, dst != src, and
    {i : dst[i] < src[i]} is a nonempty face in faces."""
    if len(src) != len(dst):
        return False
    changed = []
    for i, (a, b) in enumerate(zip(src, dst)):
        if b < 0 or b > a:
            return False
        if b < a:
            changed.append(i)
    return bool(changed) and (frozenset(changed) in faces)


def all_legal_moves(pos, faces):
    """Enumerate all legal destination positions from pos using literal face set."""
    out = set()
    for face in faces:
        # Must decrease at least one coordinate in face; every coordinate in face
        # can stay at pos[i] or drop to any integer 0..pos[i]-1.
        fl = sorted(face)
        ranges = [range(pos[i] + 1) for i in fl]
        for vals in itertools.product(*ranges):
            if any(vals[t] < pos[fl[t]] for t in range(len(fl))):
                nxt = list(pos)
                for t, i in enumerate(fl):
                    nxt[i] = vals[t]
                out.add(tuple(nxt))
    return out


def compute_p_positions(bounds, faces):
    """Independent exact DP computation of all P-positions in the box [0..bounds]."""
    states = sorted(
        itertools.product(*(range(b + 1) for b in bounds)),
        key=lambda s: (sum(s), s),
    )
    p_set = set()
    for s in states:
        moves = all_legal_moves(s, faces)
        if not any(m in p_set for m in moves):
            p_set.add(s)
    return p_set, states


def suite0_paper_sanity():
    # Horrocks p. 12 fork tree: edges {1,2},{2,3},{3,4},{3,5} (0-indexed: (0,1),(1,2),(2,3),(2,4))
    fork_edges = ((0, 1), (1, 2), (2, 3), (2, 4))
    fork_faces = frozenset(frozenset((v,)) for v in range(5)) | frozenset(
        frozenset(e) for e in fork_edges
    )
    p_set, _ = compute_p_positions((4, 2, 4, 2, 2), fork_faces)
    n_pos = (2, 1, 2, 1, 1)
    n2_pos = (4, 2, 4, 2, 2)
    reply = (4, 1, 3, 2, 2)
    assert n_pos in p_set
    assert n2_pos not in p_set
    assert reply in p_set
    assert is_legal_move(n2_pos, reply, fork_faces)
    print("SUITE0_OK paper_fork_forward_ce_verified=True")


def suite1_verify_kernel_certificate():
    k_set = set(K_CERT)
    assert len(k_set) == len(K_CERT) == 93
    # Verify K subseteq B
    for pos in K_CERT:
        assert len(pos) == 5
        assert all(0 <= pos[i] <= BOX_BOUNDS[i] for i in range(5))

    # Internal stability: no legal move between any two elements of K
    pair_checks = 0
    for i in range(len(K_CERT)):
        for j in range(i + 1, len(K_CERT)):
            a, b = K_CERT[i], K_CERT[j]
            assert not is_legal_move(a, b, HOUSE_FACES), (a, b)
            assert not is_legal_move(b, a, HOUSE_FACES), (b, a)
            pair_checks += 1

    # External dominance: every z in B \ K has at least one legal move into K
    dom_checks = 0
    for z in itertools.product(*(range(b + 1) for b in BOX_BOUNDS)):
        if z in k_set:
            continue
        assert any(m in k_set for m in all_legal_moves(z, HOUSE_FACES)), z
        dom_checks += 1

    assert pair_checks == 4278
    assert dom_checks == 3675 - 93 == 3582
    print(f"SUITE1_OK kernel_size={len(k_set)} pairs={pair_checks} dominated={dom_checks}")


def suite2_independent_dp_and_ce():
    p_set, states = compute_p_positions(BOX_BOUNDS, HOUSE_FACES)
    assert len(states) == 3675
    assert p_set == set(K_CERT)

    x = (2, 2, 3, 3, 1)
    x2 = (4, 4, 6, 6, 2)
    y = (2, 1, 1, 3, 1)
    y2 = (4, 2, 2, 6, 2)
    y2_reply = (4, 2, 1, 4, 2)

    assert x2 == tuple(2 * v for v in x)
    assert y2 == tuple(2 * v for v in y)
    assert x2 in p_set
    assert x not in p_set
    assert y in p_set
    assert is_legal_move(x, y, HOUSE_FACES)
    assert y2 not in p_set
    assert y2_reply in p_set
    assert is_legal_move(x2, y2, HOUSE_FACES)
    assert is_legal_move(y2, y2_reply, HOUSE_FACES)

    # Confirm every legal move from 2x lands in N and has a winning reply in P_B
    x2_moves = all_legal_moves(x2, HOUSE_FACES)
    for m in x2_moves:
        assert m not in p_set
        assert any(r in p_set for r in all_legal_moves(m, HOUSE_FACES))

    # Confirm uniqueness of the counterexample inside B (for all z with 2*z in B)
    ces = [
        z for z in states
        if all(2 * z[i] <= BOX_BOUNDS[i] for i in range(5))
        and z not in p_set
        and tuple(2 * v for v in z) in p_set
    ]
    assert ces == [x]
    print(f"SUITE2_OK box={len(states)} |P|={len(p_set)} x2_moves={len(x2_moves)} unique_ce={ces[0]}")


def ast_self_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "itertools", "pathlib"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction",
        "eval", "exec", "compile", "__import__",
    }
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            bad.append(("const", node.lineno, type(node.value).__name__))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            bad.append(("attr", node.lineno, node.attr))
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Pow)
        ):
            bad.append(("op", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_imports or (alias.asname and alias.asname in banned_names):
                    bad.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] not in allowed_imports:
                bad.append(("from_import", node.lineno, node.module))
            for alias in node.names:
                if alias.name in banned_names or (alias.asname and alias.asname in banned_names):
                    bad.append(("from_alias", node.lineno, alias.name))
    assert not bad, f"AST self-audit failed: {bad}"
    print("AST_SELF_AUDIT=PASS")


def main():
    suite0_paper_sanity()
    suite1_verify_kernel_certificate()
    suite2_independent_dp_and_ce()
    ast_self_audit()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
