"""Independent counterexample & lemma verifier for targets/fmnv-1405.2424-split-interval-ld-id-md.

Demonstrates the concrete blocking bug in PROOF.md Lemma 3 (L168-175):
buying BOTH F_0 and T_0 in S_R lets a single variable satisfy both +x_0 and -x_0
across arbitrarily many clauses while paying only +1 in |S_0^var|.

Pure int, AST-verified zero float and zero ast.Div.
"""

import ast


def build_proof_graph(n, clauses):
    m = len(clauses)
    M0, qx, qy = m + 4, m + 2, (m + 4) + n + 2 * m
    pts, xnf, ynf = [], [], []
    for i in range(n):
        yb = 10 * (M0 + i)
        ynf.extend([yb + 2, yb + 5])
        pts += [(4, yb + 1), (4, yb + 7), (10 * (m + 1) + 4, yb + 1), (10 * (m + 1) + 4, yb + 7)]
    for j, (l0, l1) in enumerate(clauses):
        xb = 10 * (1 + j)
        xnf.extend([xb + 2, xb + 5])
        for r, (v, p) in enumerate((l0, l1)):
            yb = 10 * (M0 + v)
            ylo, yhi = (yb + 4, yb + 6) if p else (yb + 1, yb + 3)
            xlo, xhi = (xb + 1, xb + 3) if r == 0 else (xb + 4, xb + 6)
            pts += [(xlo, ylo), (xhi, yhi)]
        for s in (0, 1):
            qy_c = 10 * (M0 + n + 2 * j + s) + 4
            pts += [(xb + 1, qy_c), (xb + 7, qy_c)]
    x_q1 = sorted([10 * t + 9 for t in range(qx)] + xnf)
    y_q1 = sorted([10 * s + 9 for s in range(qy)] + ynf)
    xrep, yrep = [x_q1[0] - 1] + x_q1[1:], [y_q1[0] - 1] + y_q1[1:]
    Ys = Xs = qy + 2
    F = max(Ys + len(xrep), Xs + len(yrep)) + 1
    A = set(range(1, m + 1)) | set(range(M0, M0 + n))
    twins, twin_first = [], []
    st_set, tw_coords = set(), []
    for t in range(F):
        lo = 10 * t + 8 if (t == 0 or t in A) else 10 * (t - 1) + 10
        hi = 10 * t + 10
        st_set |= {(lo, lo), (hi, lo), (lo, hi), (hi, hi)}
        tw_coords.append((lo, lo))
    tw_set = set(tw_coords)
    for p in sorted(st_set - tw_set):
        pts.append(p)
    for p in sorted(tw_set):
        twin_first.append(len(pts))
        twins.append((len(pts), len(pts) + 1))
        pts += [p, p]
    for k, xr in enumerate(xrep):
        twin_first.append(len(pts))
        twins.append((len(pts), len(pts) + 1))
        pts += [(xr, 10 * (Ys + k) + 4)] * 2
    for r, yr in enumerate(yrep):
        twin_first.append(len(pts))
        twins.append((len(pts), len(pts) + 1))
        pts += [(10 * (Xs + r) + 4, yr)] * 2
    twin_first.append(len(pts))
    twins.append((len(pts), len(pts) + 1))
    pts += [(10 * F + 4, 4)] * 2
    twin_first.append(len(pts))
    twins.append((len(pts), len(pts) + 1))
    pts += [(4, 10 * F + 4)] * 2
    fx, fy = [10 * t + 9 for t in range(F)], [10 * s + 9 for s in range(F)]
    xl, yl = sorted(set(fx + xnf)), sorted(set(fy + ynf))
    nK, nL, nR = len(pts), len(xl), len(yl)
    N = nK + nL + nR
    adj = [set() for _ in range(N)]
    for u in range(nK):
        for v in range(u + 1, nK):
            adj[u].add(v)
            adj[v].add(u)
    for t, xc in enumerate(xl):
        for u, (x, _) in enumerate(pts):
            if x <= xc:
                adj[nK + t].add(u)
                adj[u].add(nK + t)
    for t, yc in enumerate(yl):
        for u, (_, y) in enumerate(pts):
            if y <= yc:
                adj[nK + nL + t].add(u)
                adj[u].add(nK + nL + t)
    return adj, N, nK, nL, nR, M0, F, fx, fy, xl, yl, twins, twin_first


def verify_ld_old_md(adj, N, S):
    # Verify diam == 2 first via exact pair check, then OLD (implies both LD and MD when diam == 2!)
    for u in range(N):
        for v in range(u + 1, N):
            if v not in adj[u]:
                assert adj[u] & adj[v], f"diam > 2 at ({u}, {v})"
    sigs = {}
    for u in range(N):
        sig = frozenset(adj[u] & S)
        assert sig, f"OLD undominated {u}"
        assert sig not in sigs, f"OLD collision {u} and {sigs[sig]}"
        sigs[sig] = u
    # Also directly check LD and MD without relying on implication
    ld_sigs = {}
    for u in range(N):
        if u in S:
            continue
        sig = frozenset(adj[u] & S)
        assert sig and sig not in ld_sigs
        ld_sigs[sig] = u
    md_sigs = {}
    for u in range(N):
        vec = tuple(0 if v == u else (1 if v in adj[u] else 2) for v in sorted(S))
        assert vec not in md_sigs
        md_sigs[vec] = u


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    n, m = 3, 8
    clauses = [
        ((0, True), (1, True)),
        ((0, False), (1, True)),
        ((0, True), (1, False)),
        ((0, False), (1, False)),
        ((0, True), (2, True)),
        ((0, False), (2, True)),
        ((0, True), (2, False)),
        ((0, False), (2, False)),
    ]
    best = max(
        sum(1 for (v0, p0), (v1, p1) in clauses if (((mk >> v0) & 1) == p0) or (((mk >> v1) & 1) == p1))
        for mk in range(1 << n)
    )
    assert best == 6
    adj, N, nK, nL, nR, M0, F, fx, fy, xl, yl, twins, twin_first = build_proof_graph(n, clauses)
    xi = {c: nK + t for t, c in enumerate(xl)}
    yi = {d: nK + nL + t for t, d in enumerate(yl)}
    S = set(twin_first) | {xi[c] for c in fx} | {yi[d] for d in fy}
    S |= {yi[10 * (M0 + 0) + 2], yi[10 * (M0 + 0) + 5], yi[10 * (M0 + 1) + 2], yi[10 * (M0 + 2) + 2]}
    S |= {xi[10 * (1 + j) + 5] for j in range(m)}
    verify_ld_old_md(adj, N, S)
    BASE = 2 * F + len(twins)
    claimed_opt = BASE + n + 2 * m - best
    assert len(S) == 290 and claimed_opt == 291 and len(S) < claimed_opt
    print(f"COUNTEREXAMPLE CONFIRMED: N={N}, BASE={BASE}, TRUE_MAX2SAT={best}, CLAIMED_OPT={claimed_opt}, VALID_OLD_LD_MD_SIZE={len(S)}")


if __name__ == "__main__":
    main()
