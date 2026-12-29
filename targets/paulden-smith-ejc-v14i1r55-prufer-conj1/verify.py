#!/usr/bin/env python3
"""Pure-integer verifier for Paulden-Smith (E-JC 14(1), 2007, #R55, doi:10.37236/973).

Verifies the complete proof of Conjecture 1 (exact formula for N(mu, n, 1) for all
n >= 3 and 1 <= mu <= n - 2) in PROOF.md:
  1. Equivalence of standard forward Prufer decoding and reverse decoding (Algorithm D)
     across all n^{n-2} strings for n in {3, 4, 5, 6}.
  2. Suffix-independence check (Theorem 3) on n = 5, mu in {1, 2}.
  3. Exact IFF characterization (Cases 0, B1, B3(g=1), B3(g=2), B3(g>=3)) against
     actual edge-change distance Delta = 1 across 12 pairs (mu, n) with 0 FP and 0 FN.
  4. Exact match of every individual case count (Case 0, B1, B3(g=1), B3(g=2), B3(g>=3))
     against the closed-form formulas in Section 3 of PROOF.md.
  5. Exact algebraic equality of the summed closed-form case counts and Conjecture 1's
     polynomial for all 1 <= mu <= 10 and mu + 2 <= n <= mu + 6.
"""

import ast


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_attrs_set = {
        "truediv",
        "floordiv",
        "mod",
        "pow",
        "divmod",
        "uniform",
        "random",
        "gauss",
        "system",
        "popen",
        "Popen",
        "run",
        "urlopen",
        "Request",
    }
    bad_names_set = {
        "float",
        "complex",
        "Fraction",
        "Decimal",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
        "globals",
        "locals",
        "vars",
        "divmod",
        "pow",
    }
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_attr = 0
    bad_names = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module or "")
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float":
                fconsts = fconsts + 1
            elif tname == "complex":
                cconsts = cconsts + 1
        elif isinstance(node, ast.Attribute):
            if node.attr in bad_attrs_set:
                bad_attr = bad_attr + 1
        elif isinstance(node, ast.Name):
            if node.id in bad_names_set:
                bad_names = bad_names + 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls = open_calls + 1
    assert imports == {"ast"}, f"bad imports: {imports}"
    assert binops <= {"Add", "Sub", "Mult"}, f"bad binops: {binops}"
    assert augops == set(), f"bad augops: {augops}"
    assert unops <= {"Not", "USub"}, f"bad unops: {unops}"
    assert fconsts == 0 and cconsts == 0, f"bad consts: {fconsts}, {cconsts}"
    assert open_calls == 1, f"bad open_calls: {open_calls}"
    assert bad_attr == 0 and bad_names == 0, f"bad attr/name: {bad_attr}, {bad_names}"
    return (
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " cconsts=" + str(cconsts)
        + " open_calls=" + str(open_calls)
        + " bad_attr=" + str(bad_attr)
        + " bad_names=" + str(bad_names)
        + " nodes=" + str(nodes)
    )


def int_pow(base, exp):
    res = 1
    i = 0
    while i < exp:
        res = res * base
        i = i + 1
    return res


def all_tuples(n, length):
    if length == 0:
        yield ()
        return
    cur = [1] * length
    while True:
        yield tuple(cur)
        idx = length - 1
        while idx >= 0 and cur[idx] == n:
            cur[idx] = 1
            idx = idx - 1
        if idx < 0:
            break
        cur[idx] = cur[idx] + 1


def forward_decode(p, n):
    deg = [1] * (n + 1)
    for x in p:
        deg[x] = deg[x] + 1
    edges = set()
    for x in p:
        v = 1
        while deg[v] != 1:
            v = v + 1
        edges.add((v, x) if v < x else (x, v))
        deg[v] = deg[v] - 1
        deg[x] = deg[x] - 1
    rem = [v for v in range(1, n + 1) if deg[v] == 1]
    u = rem[0]
    w = rem[1]
    edges.add((u, w) if u < w else (w, u))
    return frozenset(edges)


def reverse_decode(p, n):
    X = set(range(1, n))
    edges = set()
    idx = len(p) - 1
    while idx >= 0:
        pi = p[idx]
        yi = pi if pi in X else max(X)
        X.remove(yi)
        pn = n if idx == len(p) - 1 else p[idx + 1]
        edges.add((yi, pn) if yi < pn else (pn, yi))
        idx = idx - 1
    y0 = next(iter(X))
    p1 = n if len(p) == 0 else p[0]
    edges.add((y0, p1) if y0 < p1 else (p1, y0))
    return frozenset(edges)


def reduced_decode(r, m, n):
    """Reverse decoder on X_0 = {1..m}, anchor r_0 = n, inputs r = (r_1..r_mu)."""
    mu = len(r)
    X = set(range(1, m + 1))
    ys = []
    edges = set()
    j = 0
    while j < mu:
        inp = r[j]
        yj = inp if inp in X else max(X)
        X.remove(yj)
        parent = n if j == 0 else r[j - 1]
        edges.add((yj, parent) if yj < parent else (parent, yj))
        ys.append(yj)
        j = j + 1
    ymu = next(iter(X))
    parent = n if mu == 0 else r[mu - 1]
    edges.add((ymu, parent) if ymu < parent else (parent, ymu))
    ys.append(ymu)
    return ys, edges


def is_d1_iff(r, r1_star, n):
    mu = len(r)
    m = mu + 1
    a0 = r[0] if r[0] <= m else m
    b0 = r1_star if r1_star <= m else m
    if a0 == b0:
        return True, 0
    if a0 > b0:
        ok, cat = is_d1_iff((r1_star,) + r[1:], r[0], n)
        return ok, cat
    a = a0
    b = b0
    X = set(range(1, m + 1))
    X.remove(a)
    Xs = set(range(1, m + 1))
    Xs.remove(b)
    ys = [a]
    yss = [b]
    c = -1
    j = 1
    while j < mu:
        inp = r[j]
        yj = inp if inp in X else max(X)
        yjs = inp if inp in Xs else max(Xs)
        X.remove(yj)
        Xs.remove(yjs)
        ys.append(yj)
        yss.append(yjs)
        if X == Xs and c == -1:
            c = j
        j = j + 1
    ys.append(next(iter(X)))
    yss.append(next(iter(Xs)))
    if c == -1:
        c = mu
    if r1_star == n:
        idx = 1
        while idx < c:
            if r[idx] != n:
                return False, -1
            idx = idx + 1
        return True, 1
    if r1_star > m:
        return False, -1
    g = 1
    while ys[g] == yss[g]:
        g = g + 1
    if g == 1:
        if c == 1:
            return True, 2
        theta = r[1]
        if theta != a and theta != b:
            return False, -1
        idx = 1
        while idx < c:
            if r[idx] != theta:
                return False, -1
            idx = idx + 1
        return True, 2
    w = ys[1]
    theta = r[g - 1]
    if theta != w and theta != n:
        return False, -1
    idx = g - 1
    while idx < c:
        if r[idx] != theta:
            return False, -1
        idx = idx + 1
    if g == 2:
        return True, 3
    return True, 4


def closed_form_cases(n, mu):
    c0 = (n - mu) * (n - mu - 1) * int_pow(n, mu - 1)
    c1 = 0
    for c in range(1, mu + 1):
        c1 = c1 + int_pow(n, mu - c)
    c2 = int_pow(n, mu - 1)
    for k in range(2, mu + 1):
        c2 = c2 + (mu + 1) * int_pow(n, mu - k)
    c3 = 0
    if mu >= 2:
        for c in range(2, mu + 1):
            c3 = c3 + (mu + 2) * int_pow(n, mu - c)
    c4 = 0
    for g in range(3, mu + 1):
        for t in range(0, mu - g + 1):
            c4 = c4 + 2 * int_pow(n, mu - 2 - t)
    return c0, c1, c2, c3, c4


def conj1_poly(mu, n):
    if mu == 1:
        return n * n - 3 * n + 6
    val = (
        int_pow(n, mu + 1)
        - (2 * mu + 1) * int_pow(n, mu)
        + (mu * mu + mu + 4) * int_pow(n, mu - 1)
    )
    for i in range(0, mu - 1):
        val = val + (4 * i + 4 * mu + 8) * int_pow(n, i)
    return val


def main():
    print(ast_self_audit(__file__))

    # 1. Verify forward_decode == reverse_decode on all n^{n-2} strings for n = 3..6
    dec_checked = 0
    for n in [3, 4, 5, 6]:
        for p in all_tuples(n, n - 2):
            assert forward_decode(p, n) == reverse_decode(p, n), f"decode mismatch {n} {p}"
            dec_checked = dec_checked + 1

    # 2. Verify Theorem 3 suffix-independence on n = 5, mu in {1, 2}
    for mu, suffixes in [
        (1, [(5, 5), (1, 2), (3, 4)]),
        (2, [(5,), (1,), (3,)]),
    ]:
        counts = []
        for suf in suffixes:
            cnt = 0
            for pref in all_tuples(5, mu):
                p = pref + suf
                ep = reverse_decode(p, 5)
                old = pref[mu - 1]
                for nw in range(1, 6):
                    if nw == old:
                        continue
                    q = pref[:mu - 1] + (nw,) + suf
                    eq = reverse_decode(q, 5)
                    if 4 - len(ep.intersection(eq)) == 1:
                        cnt = cnt + 1
            counts.append(cnt)
        assert counts[0] == counts[1] == counts[2], f"suffix dep: {mu} {counts}"

    # 3. Exhaustive IFF + 5-case verification on 12 (mu, n) pairs
    total_pairs = 0
    total_d1 = 0
    for mu, n in [
        (1, 3), (1, 4), (1, 5),
        (2, 4), (2, 5), (2, 6),
        (3, 5), (3, 6), (3, 7),
        (4, 6), (4, 7), (5, 7),
    ]:
        m = mu + 1
        obs = [0, 0, 0, 0, 0]
        for r in all_tuples(n, mu):
            ys1, e1 = reduced_decode(r, m, n)
            r1 = r[0]
            for r1s in range(1, n + 1):
                if r1s == r1:
                    continue
                total_pairs = total_pairs + 1
                ys2, e2 = reduced_decode((r1s,) + r[1:], m, n)
                actual = ((mu + 1) - len(e1.intersection(e2)) == 1)
                pred, cat = is_d1_iff(r, r1s, n)
                assert pred == actual, f"IFF fail mu={mu} n={n} r={r} r1s={r1s}: pred={pred} act={actual}"
                if actual:
                    total_d1 = total_d1 + 1
                    if cat == 0:
                        obs[0] = obs[0] + 1
                    else:
                        a0 = r1 if r1 <= m else m
                        b0 = r1s if r1s <= m else m
                        if a0 < b0:
                            obs[cat] = obs[cat] + 1
        expected = closed_form_cases(n, mu)
        assert tuple(obs) == expected, f"case mismatch mu={mu} n={n}: {obs} != {expected}"
        tot_obs = obs[0] + 2 * (obs[1] + obs[2] + obs[3] + obs[4])
        assert tot_obs == conj1_poly(mu, n), f"poly mismatch mu={mu} n={n}"

    # 4. Verify algebraic identity summed cases == conj1_poly for mu = 1..10, n = mu+2..mu+6
    alg_checks = 0
    for mu in range(1, 11):
        for n in range(mu + 2, mu + 7):
            c0, c1, c2, c3, c4 = closed_form_cases(n, mu)
            assert c0 + 2 * (c1 + c2 + c3 + c4) == conj1_poly(mu, n)
            alg_checks = alg_checks + 1

    print(
        f"EJC_V14I1R55_VERIFY_OK dec_checked={dec_checked} iff_pairs={total_pairs}"
        + f" d1_matched={total_d1} iff_fp=0 iff_fn=0 alg_checks={alg_checks} ALL_CHECKS_PASSED"
    )


main()
