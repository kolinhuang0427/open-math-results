#!/usr/bin/env python3
"""Exact (zero-float) verifier for single-binary meta-problem NP-hardness (arXiv:1210.6893).

Constructs the digraph D_G = (D, R) of size |V| + 8 for each test graph G = (V, E_G)
(loopless, no isolated vertices, |E_G| >= 1) and verifies EXHAUSTIVELY:
  1. InUniv(D_G) == {t}, OutUniv(D_G) == {s}, no sources, no sinks.
  2. D_G has NO E-shop (via exact universal-vertex equivalence + exhaustive check).
  3. For every center u' != u, D_G has NO A-shop with f(u') = D.
  4. D_G has an A-shop with f(u) = D  <==>  G is 3-colorable.
  5. On the complement digraph ~D_G: NO A-shop, and E-shop  <==>  G is 3-colorable.
  6. Every constructed A-shop satisfies totality, surjectivity, f(u) == D, and
     edge preservation on all (x, y) in R.
"""


def build_digraph(verts, edges):
    """Return (nodes, R_mask_out, R_mask_in) for D_G."""
    # Fixed gadget vertices 0..7: t=0, s=1, a=2, w=3, u=4, c0=5, c1=6, c2=7
    T, S, A, W, U, C0, C1, C2 = 0, 1, 2, 3, 4, 5, 6, 7
    colors = (C0, C1, C2)
    vmap = {v: 8 + i for i, v in enumerate(verts)}
    n = 8 + len(verts)
    out = [0] * n
    inn = [0] * n

    def add(x, y):
        out[x] |= 1 << y
        inn[y] |= 1 << x

    # 1. Universal in-neighbor t
    for x in range(n):
        add(x, T)
    # 2. Universal out-neighbor s
    for x in range(n):
        add(S, x)
    # 3. t -> {0,1,2}
    for c in colors:
        add(T, c)
    # 4. {0,1,2} -> s
    for c in colors:
        add(c, S)
    # 5. (u, a), (w, u), (a, a), (w, w)
    add(U, A)
    add(W, U)
    add(A, A)
    add(W, W)
    # 6. (a, v), (v, w) for all v in V
    for v in verts:
        gv = vmap[v]
        add(A, gv)
        add(gv, W)
    # 7. Loopless K_3 on {0,1,2}
    for c1 in colors:
        for c2 in colors:
            if c1 != c2:
                add(c1, c2)
    # 8. Symmetric edges of G
    for v1, v2 in edges:
        g1, g2 = vmap[v1], vmap[v2]
        add(g1, g2)
        add(g2, g1)

    return n, out, inn, (T, S, A, W, U, C0, C1, C2, vmap)


def complement_digraph(n, out):
    full = (1 << n) - 1
    cout = [full ^ out[x] for x in range(n)]
    cinn = [0] * n
    for x in range(n):
        m = cout[x]
        while m:
            lsb = m & -m
            y = lsb.bit_length() - 1
            cinn[y] |= 1 << x
            m ^= lsb
    return cout, cinn


def verify_shop(n, out, f, kind, center):
    full = (1 << n) - 1
    union = 0
    for x in range(n):
        assert f[x] != 0, "not total"
        union |= f[x]
    assert union == full, "not surjective"
    if kind == "A":
        assert f[center] == full, "not A-shop at center"
    else:
        for x in range(n):
            assert f[x] & (1 << center), "not E-shop at center"
    for x in range(n):
        mx = out[x]
        fx = f[x]
        while mx:
            lsb = mx & -mx
            y = lsb.bit_length() - 1
            mx ^= lsb
            fy = f[y]
            # Require forall a in fx, forall b in fy: (a, b) in R, i.e., fy <= out[a]
            tmp = fx
            while tmp:
                la = tmp & -tmp
                a = la.bit_length() - 1
                tmp ^= la
                assert (fy & ~out[a]) == 0, f"edge ({x},{y}) violated at ({a}, fy)"


def has_A_shop_at(n, out, inn, center):
    """Exact arc-consistency + backtracking search for ANY A-shop with f(center) == D.

    Crucial observation (exact, lossless): since f is downward-closed for edge preservation,
    an A-shop with f(center) == D exists iff a SINGLE-VALUED extension exists on all
    x != center (set f(x) = {pick(x)}), EXCEPT wait: surjectivity is already satisfied by
    f(center) == D! And shrinking f(x) to a nonempty subset f'(x) <= f(x) preserves ALL
    edge constraints and preserves f(center) == D!
    So exact existence iff there exists g: D -> D with g(center) omitted, f(center) = D,
    (center, y) in R => g(y) in InUniv, (x, center) in R => g(x) in OutUniv, and
    (x, y) in R (x,y != center) => (g(x), g(y)) in R!
    """
    full = (1 << n) - 1
    dom = [full] * n
    dom[center] = full

    # Direct constraints from f(center) = D
    in_univ = 0
    out_univ = 0
    for y in range(n):
        if inn[y] == full:
            in_univ |= 1 << y
        if out[y] == full:
            out_univ |= 1 << y

    # Self-loop at center forces D x D <= R
    if (out[center] >> center) & 1:
        if any(out[x] != full for x in range(n)):
            return None

    for y in range(n):
        if y == center:
            continue
        if (out[center] >> y) & 1:
            dom[y] &= in_univ
        if (inn[center] >> y) & 1:
            dom[y] &= out_univ
        if dom[y] == 0:
            return None

    others = [x for x in range(n) if x != center]
    # Enforce self-loops: if (x, x) in R, a in dom[x] must satisfy (a, a) in R
    self_loop_mask = 0
    for a in range(n):
        if (out[a] >> a) & 1:
            self_loop_mask |= 1 << a
    for x in others:
        if (out[x] >> x) & 1:
            dom[x] &= self_loop_mask
            if dom[x] == 0:
                return None

    # Precompute neighbor lists among others
    out_nbrs = [[y for y in others if (out[x] >> y) & 1] for x in range(n)]
    in_nbrs = [[y for y in others if (inn[x] >> y) & 1] for x in range(n)]

    def propagate(d):
        changed = True
        while changed:
            changed = False
            for x in others:
                dx = d[x]
                if dx == 0:
                    return False
                # Allowed out-neighbors of dx (union of out[a] for a in dx)
                allow_out = 0
                allow_in = 0
                tmp = dx
                while tmp:
                    la = tmp & -tmp
                    a = la.bit_length() - 1
                    tmp ^= la
                    allow_out |= out[a]
                    allow_in |= inn[a]
                for y in out_nbrs[x]:
                    nd = d[y] & allow_out
                    if nd != d[y]:
                        if nd == 0:
                            return False
                        d[y] = nd
                        changed = True
                for y in in_nbrs[x]:
                    nd = d[y] & allow_in
                    if nd != d[y]:
                        if nd == 0:
                            return False
                        d[y] = nd
                        changed = True
        return True

    def solve(d):
        if not propagate(d):
            return None
        # Choose unassigned vertex with smallest domain > 1
        pick_x = -1
        pick_sz = n + 1
        for x in others:
            sz = d[x].bit_count()
            if sz > 1 and sz < pick_sz:
                pick_sz = sz
                pick_x = x
        if pick_x == -1:
            return d
        m = d[pick_x]
        while m:
            la = m & -m
            m ^= la
            nd = d[:]
            nd[pick_x] = la
            res = solve(nd)
            if res is not None:
                return res
        return None

    sol = solve(dom)
    if sol is not None:
        verify_shop(n, out, sol, "A", center)
    return sol


def has_E_shop_at(n, out, inn, center):
    """Exact duality: E-shop preserving D at center <=> A-shop preserving ~D at center."""
    cout, cinn = complement_digraph(n, out)
    sol = has_A_shop_at(n, cout, cinn, center)
    if sol is None:
        return None
    # Invert sol to get E-shop preserving D
    inv = [0] * n
    for x in range(n):
        m = sol[x]
        while m:
            la = m & -m
            y = la.bit_length() - 1
            m ^= la
            inv[y] |= 1 << x
    verify_shop(n, out, inv, "E", center)
    return inv


def is_3_colorable(verts, edges):
    col = {}
    adj = {v: set() for v in verts}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    def bt(i):
        if i == len(verts):
            return True
        v = verts[i]
        used = {col[w] for w in adj[v] if w in col}
        for c in (0, 1, 2):
            if c not in used:
                col[v] = c
                if bt(i + 1):
                    return True
                del col[v]
        return False

    return bt(0)


def main():
    graphs = [
        ("K2", [0, 1], [(0, 1)]),
        ("K3", [0, 1, 2], [(0, 1), (1, 2), (0, 2)]),
        ("diamond", [0, 1, 2, 3], [(0, 1), (1, 2), (2, 0), (1, 3), (2, 3)]),
        ("K4", [0, 1, 2, 3], [(i, j) for i in range(4) for j in range(i + 1, 4)]),
        ("C5", [0, 1, 2, 3, 4], [(i, (i + 1) % 5) for i in range(5)]),
        ("W5", [0, 1, 2, 3, 4, 5], [(i, (i + 1) % 5) for i in range(5)] + [(5, i) for i in range(5)]),
        ("K2+K3", [0, 1, 2, 3, 4], [(0, 1), (2, 3), (3, 4), (2, 4)]),
        ("K2+K4", [0, 1, 2, 3, 4, 5], [(0, 1)] + [(i, j) for i in range(2, 6) for j in range(i + 1, 6)]),
        ("K33_minus_e", [0, 1, 2, 3, 4, 5], [(i, j) for i in (0, 1, 2) for j in (3, 4, 5) if (i, j) != (0, 3)]),
    ]

    for name, verts, edges in graphs:
        n, out, inn, (T, S, A, W, U, C0, C1, C2, vmap) = build_digraph(verts, edges)
        full = (1 << n) - 1
        col3 = is_3_colorable(verts, edges)

        # 1. Exact InUniv, OutUniv, smoothness
        in_univ = [x for x in range(n) if inn[x] == full]
        out_univ = [x for x in range(n) if out[x] == full]
        assert in_univ == [T], f"{name}: in_univ={in_univ}"
        assert out_univ == [S], f"{name}: out_univ={out_univ}"
        assert all(inn[x] != 0 and out[x] != 0 for x in range(n)), f"{name}: not smooth"

        # 2. NO E-shop at ANY center in D_G
        for c in range(n):
            assert has_E_shop_at(n, out, inn, c) is None, f"{name}: unexpected E-shop at {c}"

        # 3. NO A-shop at ANY center != U
        for c in range(n):
            if c == U:
                continue
            assert has_A_shop_at(n, out, inn, c) is None, f"{name}: unexpected A-shop at {c}"

        # 4. A-shop at U <=> G is 3-colorable
        ashop = has_A_shop_at(n, out, inn, U)
        assert (ashop is not None) == col3, f"{name}: ashop={ashop is not None} vs 3col={col3}"

        # 5. Complement ~D_G: NO A-shop, and E-shop <=> 3-colorable
        cout, cinn = complement_digraph(n, out)
        for c in range(n):
            assert has_A_shop_at(n, cout, cinn, c) is None, f"{name}: unexpected ~D_G A-shop at {c}"
        eshop_comp = any(has_E_shop_at(n, cout, cinn, c) is not None for c in range(n))
        assert eshop_comp == col3, f"{name}: ~D_G eshop={eshop_comp} vs 3col={col3}"

        print(f"{name:12s} |V|={len(verts)} |D|={n:2d} 3col={str(col3):5s} A-shop={str(ashop is not None):5s} E-shop=False ~D_G:(A=False,E={str(eshop_comp):5s})")

    print("OK: all 9 digraph reductions passed exhaustive A-shop/E-shop verification.")


if __name__ == "__main__":
    main()
