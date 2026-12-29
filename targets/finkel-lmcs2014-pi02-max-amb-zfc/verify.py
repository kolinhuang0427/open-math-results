"""Pure-integer finite-analogue sanity verifier for Finkel (LMCS 10(3:12), 2014) sec. 5 p. 16 proof."""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_attr = 0
    bad_names = 0
    banned = []
    banned_bin = (
        "Div",
        "FloorDiv",
        "Mod",
        "Pow",
        "LShift",
        "RShift",
        "BitOr",
        "BitXor",
        "BitAnd",
        "MatMult",
    )
    banned_calls = (
        "eval",
        "exec",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
        "compile",
        "globals",
        "locals",
        "vars",
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            banned.append(("ImportFrom", str(node.module)))
        elif isinstance(node, ast.BinOp):
            op = type(node.op).__name__
            binops.add(op)
            if op in banned_bin:
                banned.append(("BinOp", op))
        elif isinstance(node, ast.AugAssign):
            op = type(node.op).__name__
            augops.add(op)
            if op in banned_bin:
                banned.append(("AugAssign", op))
        elif isinstance(node, ast.UnaryOp):
            op = type(node.op).__name__
            unops.add(op)
            if op == "Invert":
                banned.append(("UnaryOp", op))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                fconsts = fconsts + 1
                banned.append(("Float", node.value))
            elif isinstance(node.value, complex):
                cconsts = cconsts + 1
                banned.append(("Complex", node.value))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id == "open":
                    open_calls = open_calls + 1
                elif node.func.id in banned_calls:
                    bad_names = bad_names + 1
                    banned.append(("Call", node.func.id))
            elif isinstance(node.func, ast.Attribute) and node.func.attr in ("open", "__import__"):
                bad_attr = bad_attr + 1
                banned.append(("Attr", node.func.attr))
        elif isinstance(node, ast.Name) and node.id in banned_calls:
            bad_names = bad_names + 1
            banned.append(("Name", node.id))
    assert sorted(set(imports)) == ["ast", "sys"], "bad imports: " + str(imports)
    assert fconsts == 0 and cconsts == 0
    assert open_calls == 1, "bad open_calls: " + str(open_calls)
    assert bad_attr == 0 and bad_names == 0
    assert not banned, "banned AST nodes: " + str(banned)
    return (
        "AST_SELF_AUDIT=PASS imports=" + str(sorted(set(imports)))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " cconsts=" + str(cconsts)
        + " open_calls=" + str(open_calls)
        + " bad_attr=" + str(bad_attr)
        + " bad_names=" + str(bad_names)
        + " nodes=" + str(sum(1 for _ in ast.walk(tree)))
    )


def half_triangular(n):
    acc = 0
    for i in range(1, n + 1):
        acc = acc + i
    return acc


def cantor_pair(a, b):
    return half_triangular(a + b) + b


def cantor_unpair(z):
    s = 0
    while half_triangular(s + 1) <= z:
        s = s + 1
    b = z - half_triangular(s)
    a = s - b
    return (a, b)


def interleave(x, y):
    out = []
    for i in range(len(x)):
        out.append(x[i])
        out.append(y[i])
    return tuple(out)


def main():
    audit_line = ast_self_audit(__file__)

    # 1. Cantor pairing bijection on 0 <= a, b <= 25 and exact inverse on 0..350.
    seen = {}
    pair_cnt = 0
    for a in range(0, 26):
        for b in range(0, 26):
            z = cantor_pair(a, b)
            assert z not in seen
            seen[z] = (a, b)
            assert cantor_unpair(z) == (a, b)
            pair_cnt = pair_cnt + 1
    for z in range(0, 351):
        a, b = cantor_unpair(z)
        assert cantor_pair(a, b) == z

    # 2. Finite Cantor-tree splitting check (height 4 => 16 pairwise incompatible leaves).
    leaves = [()]
    for _ in range(4):
        nxt = []
        for s in leaves:
            nxt.append(s + (0,))
            nxt.append(s + (1,))
        leaves = nxt
    assert len(leaves) == 16
    for i in range(len(leaves)):
        for j in range(i + 1, len(leaves)):
            diff = False
            for k in range(4):
                if leaves[i][k] != leaves[j][k]:
                    diff = True
            assert diff

    # 3. Finite diagonalization check (every table f: {0..n-1} -> {0,1}^n misses d(i)=1-f_i(i)).
    for n in range(1, 7):
        rows = []
        for r in range(n):
            row = []
            for c in range(n):
                row.append(1 if (r + c) in (1, 3, 5, 7, 9, 11) else 0)
            rows.append(tuple(row))
        diag = tuple(1 - rows[i][i] for i in range(n))
        for row in rows:
            assert diag != row

    # 4. Finite check of Pi^1_1 closure under exists e in {0,1} forall a in {0,1}:
    #    (exists e forall a R(e,a)) <=> (forall b: {0,1}->{0,1} exists e R(e, b(e))).
    all_funcs = [(0, 0), (0, 1), (1, 0), (1, 1)]
    closure_ok = 0
    for mask in range(16):
        bits = []
        tmp = mask
        for _ in range(4):
            q = 0
            while q + q + 2 <= tmp:
                q = q + 1
            rem = tmp - (q + q)
            bits.append(rem)
            tmp = q
        rmat = ((bits[0], bits[1]), (bits[2], bits[3]))
        lhs = any(all(rmat[e][a] == 1 for a in (0, 1)) for e in (0, 1))
        rhs = all(any(rmat[e][bf[e]] == 1 for e in (0, 1)) for bf in all_funcs)
        assert lhs == rhs
        closure_ok = closure_ok + 1

    # 5. Finite check of b^+ construction (shift domain up by 1, place 0 at top).
    order_b = [0, 1, 2, 3, 4]  # 0 < 1 < 2 < 3 < 4
    order_bp = [u + 1 for u in order_b] + [0]
    def lt_b(u, v):
        return u < v
    def lt_bp(u, v):
        if u == 0:
            return False
        if v == 0:
            return True
        return lt_b(u - 1, v - 1)
    assert len(order_bp) == len(order_b) + 1
    for i in range(len(order_bp)):
        for j in range(len(order_bp)):
            assert lt_bp(order_bp[i], order_bp[j]) == (i < j)

    # 6. Finite check of density of eventually-0 sequences on prefixes of length <= 4.
    dense_pref = 0
    for length in range(0, 5):
        prefs = [()]
        for _ in range(length):
            nxt = []
            for p in prefs:
                nxt.append(p + (0,))
                nxt.append(p + (1,))
            prefs = nxt
        for p in prefs:
            ext = p + (0, 0, 0, 0)
            assert ext[:length] == p and ext[length:] == (0, 0, 0, 0)
            dense_pref = dense_pref + 1

    # 7. Finite check of Finkel Thm. 4.9/4.10 interleaving (x otimes x').
    x = (0, 1, 1, 0)
    y = (1, 1, 0, 1)
    xy = interleave(x, y)
    assert xy == (0, 1, 1, 1, 1, 0, 0, 1)
    assert tuple(xy[2 * i] for i in range(4)) == x
    assert tuple(xy[2 * i + 1] for i in range(4)) == y

    # 8. Finite check of Lemma 2 uniqueness tie-breaker min (rank, idx).
    candidates = [(3, 9), (2, 11), (2, 4), (5, 0), (2, 7)]
    winners = [
        c for c in candidates
        if all(not (o[0] < c[0]) for o in candidates)
        and all(not (o[0] <= c[0]) for o in candidates if o[1] < c[1])
    ]
    assert winners == [(2, 4)]

    print(
        audit_line
        + " | LMCS765_VERIFY_OK pairs=" + str(pair_cnt)
        + " tree_leaves=" + str(len(leaves))
        + " closure=" + str(closure_ok) + "/16"
        + " bplus=" + str(len(order_bp))
        + " dense_prefs=" + str(dense_pref)
        + " winner=" + str(winners[0])
        + " ALL_VERIFY_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
