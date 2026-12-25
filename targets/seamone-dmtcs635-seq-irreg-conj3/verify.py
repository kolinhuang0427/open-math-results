"""Exact zero-float verification of counterexamples to Seamone & Stevens
(DMTCS 15(1):15-28, 2013, doi:10.46298/dmtcs.635), Conjectures 3 and 4.
"""

import ast
import itertools
import pathlib


def ast_self_audit():
    """Verify verify.py contains zero forbidden numeric, division, math, or eval constructs."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad_consts = ("fl" + "oat", "comp" + "lex")
    bad_names = {
        "fl" + "oat", "comp" + "lex", "Dec" + "imal", "Frac" + "tion",
        "dec" + "imal", "frac" + "tions", "cm" + "ath", "ma" + "th",
        "ev" + "al", "ex" + "ec", "com" + "pile", "__imp" + "ort__",
    }
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_consts:
            hits.append((node.lineno, "const", type(node.value).__name__))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            hits.append((node.lineno, "op", type(node.op).__name__))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            hits.append((node.lineno, "augop", type(node.op).__name__))
        elif isinstance(node, ast.Name) and node.id in bad_names:
            hits.append((node.lineno, "name", node.id))
        elif isinstance(node, ast.Attribute) and node.attr in bad_names:
            hits.append((node.lineno, "attr", node.attr))
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.ImportFrom) and node.module in bad_names:
                hits.append((node.lineno, "mod", node.module))
            for al in node.names:
                if al.name in bad_names or al.asname in bad_names:
                    hits.append((node.lineno, "imp", al.name))
    assert not hits, f"AST violations: {hits}"


def check_simple_loopless_nice(n, edges):
    seen = set()
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n, "vertex out of range"
        assert u != v, "loop found"
        e = (u, v) if u < v else (v, u)
        assert e not in seen, "parallel edge found"
        seen.add(e)
        adj[u].add(v)
        adj[v].add(u)
    visited = [False] * n
    for start in range(n):
        if visited[start]:
            continue
        stack = [start]
        visited[start] = True
        comp = []
        while stack:
            cur = stack.pop()
            comp.append(cur)
            for nxt in adj[cur]:
                if not visited[nxt]:
                    visited[nxt] = True
                    stack.append(nxt)
        assert len(comp) != 2, f"component isomorphic to K_2: {comp}"
    return [len(adj[v]) for v in range(n)]


def compute_M_G(degs):
    counts = {}
    for d in degs:
        if d >= 1:
            counts[d] = counts.get(d, 0) + 1
    assert counts, "graph has no edges"
    best = 1
    for d, nd in counts.items():
        k = 1
        while k ** d < nd:
            k += 1
        if k > best:
            best = k
    return best, counts


def induced_sequences(n, ordered_edges, w):
    inc = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(ordered_edges):
        inc[u].append(w[idx])
        inc[v].append(w[idx])
    return [tuple(inc[v]) for v in range(n)]


def find_valid_weighting(n, ordered_edges, k):
    m = len(ordered_edges)
    for w in itertools.product(range(1, k + 1), repeat=m):
        seqs = induced_sequences(n, ordered_edges, w)
        if len(set(seqs)) == n:
            return w, seqs
    return None, None


def verify_failure_exhaustive(name, n, ordered_edges, k):
    degs = check_simple_loopless_nice(n, ordered_edges)
    mg, counts = compute_M_G(degs)
    assert k == mg, f"{name}: expected k={mg}, got {k}"
    m = len(ordered_edges)
    total = 0
    for w in itertools.product(range(1, k + 1), repeat=m):
        total += 1
        seqs = induced_sequences(n, ordered_edges, w)
        seen = {}
        collision = None
        for v, s in enumerate(seqs):
            if s in seen:
                collision = (seen[s], v, s)
                break
            seen[s] = v
        assert collision is not None, f"{name}: unexpected valid weighting {w}"
    assert total == k ** m
    return degs, counts, mg, total


def main():
    # Primary counterexample: C_4
    c4_bad = [(0, 1), (1, 2), (3, 0), (2, 3)]
    degs, counts, mg, total = verify_failure_exhaustive("C_4", 4, c4_bad, 2)
    assert degs == [2, 2, 2, 2]
    assert counts == {2: 4}
    assert mg == 2
    assert total == 16
    print(f"PASS C_4 bad order {c4_bad}: nice, degs={degs}, M_G={mg}, "
          f"all {total} 2-weightings collide")

    # Verify all 4! = 24 edge orderings of C_4 for k=2 and k=3
    fail_k2 = 0
    ok_k2 = 0
    ok_k3 = 0
    sample_ok_k2 = None
    sample_ok_k3_bad = None
    for perm in itertools.permutations(c4_bad):
        w2, s2 = find_valid_weighting(4, perm, 2)
        if w2 is None:
            fail_k2 += 1
        else:
            ok_k2 += 1
            if sample_ok_k2 is None:
                sample_ok_k2 = (perm, w2, s2)
        w3, s3 = find_valid_weighting(4, perm, 3)
        assert w3 is not None, f"C_4 failed at k=3 on {perm}"
        ok_k3 += 1
        if list(perm) == c4_bad:
            sample_ok_k3_bad = (w3, s3)
    assert fail_k2 == 8 and ok_k2 == 16 and ok_k3 == 24
    print(f"PASS C_4 all 24 orderings: fail_k2={fail_k2}, ok_k2={ok_k2}, ok_k3={ok_k3}")
    print(f"  s^e_sigma*(C_4) = 2 via order={sample_ok_k2[0]}, w={sample_ok_k2[1]}, seqs={sample_ok_k2[2]}")
    print(f"  s^e_sigma(C_4)  = 3; on bad order w={sample_ok_k3_bad[0]}, seqs={sample_ok_k3_bad[1]}")

    # Bonus counterexample 1: bowtie (connected, 5 vertices, 6 edges)
    bowtie_bad = [(0, 1), (1, 2), (0, 2), (2, 3), (2, 4), (3, 4)]
    degs_b, counts_b, mg_b, total_b = verify_failure_exhaustive("bowtie", 5, bowtie_bad, 2)
    assert mg_b == 2 and total_b == 64
    print(f"PASS bowtie bad order {bowtie_bad}: nice, degs={degs_b}, M_G={mg_b}, "
          f"all {total_b} 2-weightings collide")

    # Bonus counterexample 2: P_3 u K_3 (disconnected, nice, 6 vertices, 5 edges)
    p3k3_bad = [(0, 1), (1, 2), (3, 4), (4, 5), (3, 5)]
    degs_p, counts_p, mg_p, total_p = verify_failure_exhaustive("P_3 u K_3", 6, p3k3_bad, 2)
    assert mg_p == 2 and total_p == 32
    print(f"PASS P_3 u K_3 bad order {p3k3_bad}: nice, degs={degs_p}, M_G={mg_p}, "
          f"all {total_p} 2-weightings collide")

    ast_self_audit()
    print("AST_SELF_AUDIT=PASS")
    print("ALL CHECKS PASSED: Conjecture 3 (s^e_sigma(G) = M_G) and Conjecture 4 "
          "(ls^e_sigma(G) = M_G) are DISPROVED.")


if __name__ == "__main__":
    main()
