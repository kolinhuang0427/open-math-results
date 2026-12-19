"""Independent zero-float verifier for targets/madelaine-1303.0041-conj-lemgen/PROOF.md.

Written strictly from primary source (arXiv:1303.0041v1, CSRcycles_final-ext.tex L193, L351-354)
and PROOF.md before reading verify.py. Uses only Python stdlib int arithmetic (zero floats, zero /).
"""

import random


def build_Em(m: int, shift_dir: int = 1):
    """Build E_m using 1-indexed labels (copy r in 0..m-1, vertex v in 1..m) matching source L193.

    shift_dir=+1 joins v in copy r to v and v+1 (mod m) in copy r+1;
    shift_dir=-1 joins v in copy r to v and v-1 (mod m) in copy r+1.
    Returns (vertices, edges, x_v, y_v, last_labels).
    """
    assert m >= 4 and shift_dir in (-1, 1)
    verts = []
    edges = []

    def add_e(u, v):
        edges.append((u, v))

    # m copies of reflexive C_m
    for r in range(m):
        for v in range(1, m + 1):
            node = ("c", r, v)
            verts.append(node)
            add_e(node, node)  # self-loop
            nxt_v = 1 if v == m else v + 1
            add_e(node, ("c", r, nxt_v))

    # Inter-copy edges
    for r in range(m - 1):
        for v in range(1, m + 1):
            add_e(("c", r, v), ("c", r + 1, v))
            nbr = ((v - 1 + shift_dir) % m) + 1
            add_e(("c", r, v), ("c", r + 1, nbr))

    # First copy attachments
    if m % 2 == 0:
        y_v = ("c", 0, m // 2 + 1)
        path_len = m // 2 - 1
        prev = ("c", 0, 1)
        for step in range(1, path_len + 1):
            p = ("p", step)
            verts.append(p)
            add_e(p, p)
            add_e(prev, p)
            prev = p
        x_v = prev
        assert len(verts) == m * m + (m // 2 - 1)
    else:
        y_v = ("c", 0, (m + 1) // 2 + 1)
        p0 = ("p", 0)
        verts.append(p0)
        add_e(p0, p0)
        add_e(p0, ("c", 0, 1))
        add_e(p0, ("c", 0, 2))
        prev = p0
        path_len = (m - 3) // 2
        for step in range(1, path_len + 1):
            p = ("p", step)
            verts.append(p)
            add_e(p, p)
            add_e(prev, p)
            prev = p
        x_v = prev
        assert len(verts) == m * m + (m - 1) // 2

    last_labels = [("c", m - 1, v) for v in range(1, m + 1)]
    return verts, edges, x_v, y_v, last_labels


def c_adj(u: int, v: int, m: int) -> bool:
    d = (u - v) % m
    return d == 0 or d == 1 or d == m - 1


def is_valid_seq(seq: list[int], m: int) -> bool:
    return all(abs(seq[(k + 1) % m] - seq[k]) <= 1 for k in range(m))


def prec(g: list[int], h: list[int], m: int) -> bool:
    return is_valid_seq(g, m) and is_valid_seq(h, m) and all(
        abs(g[k] - h[k]) <= 1 and abs(g[k] - h[(k + 1) % m]) <= 1 for k in range(m)
    )


def collapse_chain(h: list[int], mu: int, M: int, s: int, c: int, m: int) -> list[list[int]]:
    assert M - s <= c <= mu + s
    if s == 0:
        assert all(x == c for x in h)
        return [list(h)]
    lo = mu + 1 if mu + 1 <= c else c
    hi = M - 1 if M - 1 >= c else c
    z_prev = [lo if x < lo else (hi if x > hi else x) for x in h]
    assert prec(z_prev, h, m)
    chain = collapse_chain(z_prev, lo, hi, s - 1, c, m)
    chain.append(list(h))
    return chain


def expand_chain(g: list[int], t: int, c: int, m: int) -> list[list[int]]:
    assert all(c - t <= x <= c + t for x in g)
    g_rev = [g[(-k) % m] for k in range(m)]
    z_chain = collapse_chain(g_rev, c - t, c + t, t, c, m)
    w_chain = [[z_chain[t - r][(-k) % m] for k in range(m)] for r in range(t + 1)]
    for r in range(t):
        assert prec(w_chain[r], w_chain[r + 1], m)
    assert w_chain[0] == g
    assert all(x == c for x in w_chain[t])
    return w_chain


def construct_extension(m: int, f_0idx: list[int], i0: int, j0: int, shift_dir: int) -> dict:
    # Apply automorphism from PROOF.md L14 if shift_dir == -1
    if shift_dir == 1:
        f_work = list(f_0idx)
    elif m % 2 == 0:
        f_work = [f_0idx[(-k) % m] for k in range(m)]
    else:
        f_work = [f_0idx[(1 - k) % m] for k in range(m)]

    img = set(f_work)
    assert len(img) < m
    missed = next(a for a in range(m) if a not in img)
    # Lift to {missed+1, ..., missed+m-1}
    f_tilde = [missed + 1 + ((val - missed - 1) % m) for val in f_work]
    assert all(missed + 1 <= x <= missed + m - 1 for x in f_tilde)
    assert all(x % m == v for x, v in zip(f_tilde, f_work))
    assert is_valid_seq(f_tilde, m)

    mu = min(f_tilde)
    M = max(f_tilde)
    assert 0 <= M - mu <= m - 2

    s = (M - mu + 1) // 2  # ceil((M - mu)/2)
    t = (m - 1) - s
    c = (mu + M) // 2      # floor((mu + M)/2)
    q = m // 2
    assert t >= q >= 2
    assert M - s <= c <= mu + s

    # Pick j_tilde in [c-q, c+q] congruent to j0 mod m
    j_tilde = None
    for cand in range(c - q, c + q + 1):
        if cand % m == j0:
            j_tilde = cand
            break
    assert j_tilde is not None

    path_vals = {}
    if m % 2 == 0:
        if j0 != (i0 + q) % m:
            i_prime = j_tilde
        elif j_tilde < c + q:
            i_prime = j_tilde + 1
        else:
            i_prime = j_tilde - 1
        assert c - q <= i_prime <= c + q
        assert abs(i_prime - j_tilde) <= 1
        assert i_prime % m != (i0 + q) % m
        g0 = [i_prime] + [j_tilde] * (m - 1)
        # Distance from i_prime % m to i0
        ip = i_prime % m
        cw = (i0 - ip) % m
        ccw = (ip - i0) % m
        if cw <= ccw:
            d, sigma = cw, 1
        else:
            d, sigma = ccw, -1
        assert 0 <= d <= q - 1
        for u in range(q):
            step = u if u < d else d
            val = (ip + step * sigma) % m
            if u == 0:
                pass
            else:
                path_vals[("p", u)] = val
        assert ((ip + min(q - 1, d) * sigma) % m) == i0
    else:
        g0 = [j_tilde] * m
        cw = (i0 - j0) % m
        ccw = (j0 - i0) % m
        if cw <= ccw:
            d, sigma = cw, 1
        else:
            d, sigma = ccw, -1
        assert 0 <= d <= q
        for u in range(q):
            step = (u + 1) if (u + 1) < d else d
            path_vals[("p", u)] = (j0 + step * sigma) % m
        assert path_vals[("p", q - 1)] == i0

    assert all(c - t <= x <= c + t for x in g0)
    w_chain = expand_chain(g0, t, c, m)
    z_chain = collapse_chain(f_tilde, mu, M, s, c, m)
    assert w_chain[t] == z_chain[0]
    chain = w_chain + z_chain[1:]
    assert len(chain) == m
    assert chain[-1] == f_tilde
    for r in range(m - 1):
        assert prec(chain[r], chain[r + 1], m)

    # Map back to 1-indexed Em
    assign = {}
    for r in range(m):
        for k in range(m):
            if shift_dir == 1:
                v_1idx = k + 1
            elif m % 2 == 0:
                v_1idx = ((-k) % m) + 1
            else:
                v_1idx = ((1 - k) % m) + 1
            assign[("c", r, v_1idx)] = chain[r][k] % m
    assign.update(path_vals)
    return assign


def compile_Em(verts, edges, x_v, y_v, last_labels, m: int):
    v2i = {v: i for i, v in enumerate(verts)}
    iedges = [(v2i[u], v2i[v]) for u, v in edges]
    adj = [[False] * m for _ in range(m)]
    for u in range(m):
        adj[u][u] = True
        adj[u][(u + 1) % m] = True
        adj[u][(u - 1) % m] = True
    return v2i, iedges, v2i[x_v], v2i[y_v], [v2i[n] for n in last_labels], adj


def verify_hom_fast(m: int, v2i, iedges, ix, iy, ilast, adj, f_0idx, i0, j0, assign):
    arr = [0] * len(v2i)
    for k, val in assign.items():
        arr[v2i[k]] = val
    for idx, vi in enumerate(ilast):
        assert arr[vi] == f_0idx[idx]
    assert arr[ix] == i0
    assert arr[iy] == j0
    for u, v in iedges:
        assert adj[arr[u]][arr[v]], f"bad edge ({u},{v}): {arr[u]} vs {arr[v]}"


def enum_nonsurj_homs(m: int):
    res = []

    def dfs(pos: int, cur: list[int]):
        if pos == m:
            if c_adj(cur[-1], cur[0], m) and len(set(cur)) < m:
                res.append(tuple(cur))
            return
        if pos == 0:
            for v in range(m):
                cur.append(v)
                dfs(1, cur)
                cur.pop()
        else:
            prev = cur[-1]
            for delta in (-1, 0, 1):
                cur.append((prev + delta) % m)
                dfs(pos + 1, cur)
                cur.pop()

    dfs(0, [])
    return res


def random_nonsurj_hom(m: int, rng: random.Random):
    while True:
        # Random walk on I_0 = {1..m-1} returning to start
        cur = [rng.randint(1, m - 1)]
        for _ in range(m - 1):
            lo = max(1, cur[-1] - 1)
            hi = min(m - 1, cur[-1] + 1)
            cur.append(rng.randint(lo, hi))
        if abs(cur[-1] - cur[0]) <= 1:
            shift = rng.randint(0, m - 1)
            return [(x + shift) % m for x in cur]


def main():
    # Confirm surhomcref4/56 counts
    for m, exp_v in ((4, 17), (5, 27), (6, 38)):
        verts, _, _, _, _ = build_Em(m, 1)
        assert len(verts) == exp_v

    total = 0
    # Exhaustive for m = 4, 5, 6 in both orientations
    for m in (4, 5, 6):
        homs = enum_nonsurj_homs(m)
        cnt_m = 0
        for shift_dir in (1, -1):
            verts, edges, x_v, y_v, last_labels = build_Em(m, shift_dir)
            v2i, iedges, ix, iy, ilast, adj = compile_Em(verts, edges, x_v, y_v, last_labels, m)
            for f in homs:
                f_list = list(f)
                for i0 in range(m):
                    for j0 in range(m):
                        assign = construct_extension(m, f_list, i0, j0, shift_dir)
                        verify_hom_fast(m, v2i, iedges, ix, iy, ilast, adj, f, i0, j0, assign)
                        cnt_m += 1
        total += cnt_m
        print(f"  exhaustive m={m}: non-surj homs={len(homs)}, verified={cnt_m} (both orientations) PASS")

    # Stress suite m = 7..21
    rng = random.Random(20261213)
    for m in (7, 8, 9, 10, 11, 12, 13, 14, 15, 20, 21):
        # Construct extremal homomorphisms: constant, max-spread palindrome, zigzag
        max_up = [k for k in range(m // 2)] + [m - 1 - k for k in range(m // 2, m)]
        # Make exact max-spread walk in {1..m-1}
        q = m // 2
        if m % 2 == 0:
            ext1 = [1 + k for k in range(q - 1)] + [q] + [q + 1] + [q + 1 - k for k in range(1, q + 1)]
            ext1 = [1 + min(k, m - 1 - k) for k in range(m)]
            ext2 = [((1 + min(k, m - 1 - k) * 2) if k < q - 1 else 1) for k in range(m)]
        # Cleaner universal max-spread walk of length m in {1..m-1}:
        w_ext = [1]
        up = True
        for step in range(m - 1):
            rem = m - 1 - step
            if up and w_ext[-1] + 1 <= rem:
                w_ext.append(w_ext[-1] + 1)
            elif w_ext[-1] > 1:
                up = False
                w_ext.append(w_ext[-1] - 1)
            else:
                w_ext.append(1)
        assert is_valid_seq(w_ext, m) and len(set(w_ext)) < m
        samples = [
            [0] * m,
            [m - 1] * m,
            w_ext,
            [(x + m // 2) % m for x in w_ext],
            [1 + (k % 2) for k in range(m - (m % 2))] + ([1] if m % 2 == 1 else []),
        ]
        # Ensure all valid & non-surjective
        for s in samples:
            assert c_adj(s[-1], s[0], m)
            assert all(c_adj(s[k], s[k + 1], m) for k in range(m - 1))
            assert len(set(s)) < m
        for _ in range(12):
            samples.append(random_nonsurj_hom(m, rng))

        cnt_m = 0
        for shift_dir in (1, -1):
            verts, edges, x_v, y_v, last_labels = build_Em(m, shift_dir)
            v2i, iedges, ix, iy, ilast, adj = compile_Em(verts, edges, x_v, y_v, last_labels, m)
            for f in samples:
                # Adversarial (i, j) pairs + random pairs
                pairs = [
                    (0, 0),
                    (0, q),
                    (q, 0),
                    (m - 1, q - 1),
                    (1, (1 + q) % m),
                    (rng.randrange(m), rng.randrange(m)),
                ]
                for i0, j0 in pairs:
                    assign = construct_extension(m, f, i0, j0, shift_dir)
                    verify_hom_fast(m, v2i, iedges, ix, iy, ilast, adj, f, i0, j0, assign)
                    cnt_m += 1
        total += cnt_m
        print(f"  stress m={m}: samples={len(samples)}, verified={cnt_m} PASS")

    print(f"CHECK-3 ALL CHECKS PASSED ({total} exact extensions verified)")


if __name__ == "__main__":
    main()
