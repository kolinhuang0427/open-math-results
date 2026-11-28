"""Independent Gate 1 verifier for targets/vagnozzi-2611.27740-ks2-hardness/."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[3]
EPRINT_SRC = ROOT / "tools" / ".arxiv_cache" / "eprint" / "2611.27740.src"
ABS_HTML = ROOT / "tools" / ".arxiv_cache" / "abs" / "2611.27740.html"
PROOF_MD = ROOT / "targets" / "vagnozzi-2611.27740-ks2-hardness" / "PROOF.md"


def read_eprint_tex():
    with tarfile.open(EPRINT_SRC, "r:*") as tf:
        for m in tf.getmembers():
            if m.isfile() and m.name == "weaver2.tex":
                return tf.extractfile(m).read().decode("utf-8", errors="replace")
    raise FileNotFoundError("weaver2.tex not found in eprint src")


def suite_0_primary_source():
    if not (ABS_HTML.exists() and EPRINT_SRC.exists()):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        return
    html = ABS_HTML.read_text(encoding="utf-8", errors="replace")
    assert "arXiv:2611.27740" in html
    assert "Vagnozzi, Danny" in html
    assert "20 Nov 2026" in html
    assert "Computational Complexity (cs.CC)" in html

    tex = read_eprint_tex()
    assert r"\begin{problem}[Algorithmic Kadison-Singer problem (decision version)]\label{prob:ks}" in tex
    assert r"\begin{theorem}\label{thm:main}" in tex
    assert "The reader may note that we talked about an indexed family of vectors as the input" in tex
    assert r"\cite{JourdanMacgregorSun2023} achieve hardness for $c=1/(2\sqrt{2})$" in tex
    assert r"\begin{theorem}\label{thm:fixedarity}" in tex
    assert r"\begin{lemma}\label{lem:validity}" in tex
    assert r"\begin{lemma}\label{lem:completeness}" in tex
    assert r"\begin{lemma}\label{lem:soundness}" in tex
    assert r"\begin{lemma}\label{lem:column}" in tex
    assert r"\begin{lemma}\label{lem:scalar}" in tex
    print("Suite 0 PASS: primary source, metadata, and environment labels verified.")


def rot2(t):
    d = t * t + 1
    return (
        (Fraction(t * t - 1, d), Fraction(-2 * t, d)),
        (Fraction(2 * t, d), Fraction(t * t - 1, d)),
    )


def householder3(t):
    d = 1 + t * t + t**4
    w = (1, t, t * t)
    mat = []
    for r in range(3):
        row = []
        for c in range(3):
            entry = Fraction(1 if r == c else 0) - Fraction(2 * w[r] * w[c], d)
            row.append(entry)
        mat.append(tuple(row))
    return tuple(mat)


def outer_key(vec):
    n = len(vec)
    return tuple(vec[i] * vec[j] for i in range(n) for j in range(n))


def suite_1_gadgets():
    # Lemma 1.1: R^(2)(t)
    r2_outers = set()
    for t in range(2, 25):
        m = rot2(t)
        for a in range(2):
            col = (m[0][a], m[1][a])
            assert all(x != 0 for x in col)
            assert sum(x * x for x in col) == 1
            ok = outer_key(col)
            assert ok not in r2_outers
            r2_outers.add(ok)
        assert m[0][0] * m[0][1] + m[1][0] * m[1][1] == 0
    assert len(r2_outers) == 2 * 23

    # Lemma 1.2: H^(3)(t)
    h3_outers = set()
    for t in range(2, 25):
        m = householder3(t)
        d = 1 + t * t + t**4
        # Verify explicit column formulas
        c0 = (Fraction(t**4 + t * t - 1, d), Fraction(-2 * t, d), Fraction(-2 * t * t, d))
        c1 = (Fraction(-2 * t, d), Fraction(t**4 - t * t + 1, d), Fraction(-2 * t**3, d))
        c2 = (Fraction(-2 * t * t, d), Fraction(-2 * t**3, d), Fraction(1 + t * t - t**4, d))
        for a, expected in enumerate([c0, c1, c2]):
            col = tuple(m[r][a] for r in range(3))
            assert col == expected
            assert all(x != 0 for x in col)
            assert sum(x * x for x in col) == 1
            ok = outer_key(col)
            assert ok not in h3_outers
            h3_outers.add(ok)
        for a in range(3):
            for b in range(a + 1, 3):
                assert sum(m[r][a] * m[r][b] for r in range(3)) == 0
    assert len(h3_outers) == 3 * 23

    # Lemma 1.3: Hadamard quadruples
    s4 = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    u_hats = [
        (Fraction(1, 2), Fraction(s[0], 2), Fraction(s[1], 2), Fraction(s[2], 2))
        for s in s4
    ]
    u_outers = {outer_key(u) for u in u_hats}
    assert len(u_outers) == 4
    for u in u_hats:
        assert sum(x * x for x in u) == 1
    # Sum of outer products = I_4
    for i in range(4):
        for j in range(4):
            s = sum(u[i] * u[j] for u in u_hats)
            assert s == (1 if i == j else 0)
    # Check all 16 signings sigma: [4] -> {+-1}
    for sig in product([-1, 1], repeat=4):
        sig_bar = Fraction(sum(sig), 4)
        z = [
            sum(sig[t] * u_hats[t][k] * u_hats[t][0] for t in range(4))
            for k in range(4)
        ]
        assert z[0] == sig_bar
        assert sum(z[k] * z[k] for k in range(1, 4)) == 1 - sig_bar * sig_bar

    # Lemma 1.3(4): Multilinear minimization across rational grid
    grid = [Fraction(k, 4) for k in range(-4, 5)]
    for S in [Fraction(-5, 2), Fraction(-1, 1), Fraction(0, 1), Fraction(3, 4), Fraction(7, 3)]:
        opt = min((S + tau) ** 2 for tau in (0, 2, -2))
        for x in grid:
            for y in grid:
                lhs = (S + x + y) ** 2 + (1 - x * x) + (1 - y * y)
                rhs = S * S + 2 * S * (x + y) + 2 * x * y + 2
                assert lhs == rhs
                assert lhs >= opt
    print("Suite 1 PASS: Lemmas 1.1, 1.2, 1.3 verified in exact arithmetic.")


def sylvester_hadamard(n):
    """Unnormalized Sylvester-Hadamard matrix of order n = 2^k."""
    mat = [[1]]
    while len(mat) < n:
        m = len(mat)
        new_mat = [[0] * (2 * m) for _ in range(2 * m)]
        for i in range(m):
            for j in range(m):
                v = mat[i][j]
                new_mat[i][j] = v
                new_mat[i][j + m] = v
                new_mat[i + m][j] = v
                new_mat[i + m][j + m] = -v
        mat = new_mat
    return mat


def build_ks_instance(r, vertices, edges, scale_c):
    """Build V'_H with scaling factor scale_c (exact Fraction when r = 4k^2 - 2)."""
    if not edges:
        vecs = []
        tags = []
        for t in range(2, r + 4):
            m = rot2(t)
            for a in range(2):
                vecs.append((scale_c * m[0][a], scale_c * m[1][a]))
                tags.append(("triv", t, a))
        return 2, vecs, tags, {}, {}, {}, {}

    # Linearity check
    for h in edges:
        assert len(h) == r and len(set(h)) == r
    for i in range(len(edges)):
        for j in range(i + 1, len(edges)):
            assert len(set(edges[i]) & set(edges[j])) <= 1

    deg = {v: sum(1 for h in edges if v in h) for v in vertices}
    q_v = {}
    j_v = {}
    T_v = {}
    coord_index = {}
    idx = 0
    for h_i in range(len(edges)):
        coord_index[("e", h_i)] = idx
        idx += 1
    for v in vertices:
        t_pow = 1
        while 4**t_pow < deg[v] + 4:
            t_pow += 1
        q_v[v] = 4**t_pow
        j_v[v] = q_v[v] - deg[v]
        assert j_v[v] >= 4
        assert q_v[v] < 4 * (deg[v] + 4)
        for j in range(1, j_v[v] + 1):
            coord_index[("priv", v, j)] = idx
            idx += 1
        T_v[v] = [("e", h_i) for h_i, h in enumerate(edges) if v in h] + [
            ("priv", v, j) for j in range(1, j_v[v] + 1)
        ]
        assert len(T_v[v]) == q_v[v]
    for h_i in range(len(edges)):
        for ell in (1, 2):
            for k in (1, 2, 3):
                coord_index[("b", h_i, ell, k)] = idx
                idx += 1

    d_prime = idx
    vecs = []
    tags = []

    def make_vec(entries):
        v = [Fraction(0)] * d_prime
        for c_key, val in entries:
            v[coord_index[c_key]] = val
        return tuple(v)

    # 1. Vertex vectors S_v
    sv_indices = {v: [] for v in vertices}
    for v in vertices:
        q = q_v[v]
        # sqrt(q) is exact power of 2 since q = 4^t_pow
        sqrt_q = 1
        while sqrt_q * sqrt_q < q:
            sqrt_q *= 2
        assert sqrt_q * sqrt_q == q
        H = sylvester_hadamard(q)
        for col_idx in range(q):
            entries = [
                (T_v[v][row_idx], scale_c * Fraction(H[row_idx][col_idx], sqrt_q))
                for row_idx in range(q)
            ]
            sv_indices[v].append(len(vecs))
            vecs.append(make_vec(entries))
            tags.append(("S", v, col_idx))

    # 2. Private vertex auxiliary vectors A'_v
    av_indices = {v: [] for v in vertices}
    for v in vertices:
        privs = [("priv", v, j) for j in range(1, j_v[v] + 1)]
        blocks = []
        pos = 0
        rem = len(privs)
        if rem % 2 == 1:
            blocks.append(privs[0:3])
            pos = 3
        while pos < rem:
            blocks.append(privs[pos : pos + 2])
            pos += 2
        for p_idx, blk in enumerate(blocks):
            s = len(blk)
            for i_val in range(2, r + 3):
                mat = rot2(i_val) if s == 2 else householder3(i_val)
                for a in range(s):
                    entries = [(blk[row], scale_c * mat[row][a]) for row in range(s)]
                    av_indices[v].append((p_idx, i_val, len(vecs)))
                    vecs.append(make_vec(entries))
                    tags.append(("A", v, p_idx, i_val, a))

    # 3. Hyperedge Hadamard quadruples U_{h,ell}
    s4 = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    uh_indices = {(h_i, ell): [] for h_i in range(len(edges)) for ell in (1, 2)}
    for h_i in range(len(edges)):
        for ell in (1, 2):
            for t in range(4):
                s = s4[t]
                entries = [
                    (("e", h_i), scale_c * Fraction(1, 2)),
                    (("b", h_i, ell, 1), scale_c * Fraction(s[0], 2)),
                    (("b", h_i, ell, 2), scale_c * Fraction(s[1], 2)),
                    (("b", h_i, ell, 3), scale_c * Fraction(s[2], 2)),
                ]
                uh_indices[(h_i, ell)].append(len(vecs))
                vecs.append(make_vec(entries))
                tags.append(("U", h_i, ell, t))

    # 4. Hyperedge auxiliary balancing vectors C_{h,ell}
    ch_indices = {(h_i, ell): [] for h_i in range(len(edges)) for ell in (1, 2)}
    for h_i in range(len(edges)):
        for ell in (1, 2):
            for i_val in range(2, r + 3):
                mat = householder3(i_val)
                for a in range(3):
                    entries = [
                        (("b", h_i, ell, k + 1), scale_c * mat[k][a])
                        for k in range(3)
                    ]
                    ch_indices[(h_i, ell)].append((i_val, len(vecs)))
                    vecs.append(make_vec(entries))
                    tags.append(("C", h_i, ell, i_val, a))

    return d_prime, vecs, tags, sv_indices, av_indices, uh_indices, ch_indices, coord_index


def verify_validity_and_distinctness(d_prime, vecs, alpha_r, diag_target=Fraction(1)):
    # Distinct outer products & sparse resolution-of-identity sum: sum v v^T == diag_target * I_{d_prime}
    outers = set()
    gram = {}
    for v in vecs:
        assert sum(x * x for x in v) == alpha_r
        nz = [(i, v[i]) for i in range(d_prime) if v[i] != 0]
        key_list = []
        for idx_a, (i, vi) in enumerate(nz):
            for (j, vj) in nz[idx_a:]:
                prod = vi * vj
                key_list.append((i, j, prod))
                gram[(i, j)] = gram.get((i, j), Fraction(0)) + prod
        key = tuple(key_list)
        assert key not in outers
        outers.add(key)
    assert len(outers) == len(vecs)

    # Check every entry (i <= j) in gram equals diag_target * I_{d_prime}[i, j]
    for i in range(d_prime):
        assert gram.get((i, i), Fraction(0)) == diag_target
    for (i, j), val in gram.items():
        if i != j:
            assert val == 0


def suite_2_full_construction():
    # Case A: E = empty for r = 4 (working with c^2 = alpha_r over Q[sqrt(alpha_r)] or rational r=14)
    # Use r = 14 (4*2^2 - 2 => alpha_14 = 1/16, c = 1/4 in Q) for full rational arithmetic!
    d0, v0, _, *_ = (lambda res: (res[0], res[1], res[2]))(build_ks_instance(14, [0, 1], [], Fraction(1, 4)))
    verify_validity_and_distinctness(d0, v0, Fraction(1, 16))
    # Signing: half +1, half -1 across t in {2..17} (16 values => 8 +1, 8 -1)
    assert len(v0) == 2 * 16
    sig0 = [1 if (i // 2) < 8 else -1 for i in range(len(v0))]
    for i in range(d0):
        for j in range(d0):
            assert sum(sig0[k] * v0[k][i] * v0[k][j] for k in range(len(v0))) == 0

    # Case B: r = 14 linear hypergraph with 2 edges sharing 1 vertex + 1 isolated vertex (deg=0)
    # V = {0..27}, e0 = (0..13), e1 = (13..26), vertex 27 isolated.
    # f(v) = +1 on even v, -1 on odd v => sum on e0 is 0, sum on e1 is 0 => H -> B^(14)
    r = 14
    scale_c = Fraction(1, 4)
    alpha_r = Fraction(1, 16)
    verts = list(range(28))
    edges = [tuple(range(0, 14)), tuple(range(13, 27))]
    d_prime, vecs, tags, sv_idx, av_idx, uh_idx, ch_idx, c_idx = build_ks_instance(r, verts, edges, scale_c)
    verify_validity_and_distinctness(d_prime, vecs, alpha_r)

    # Completeness signing
    f = {v: (1 if v % 2 == 0 else -1) for v in verts}
    sigma = [0] * len(vecs)
    for v in verts:
        for idx in sv_idx[v]:
            sigma[idx] = f[v]
        # Partition i in {2..16} (15 values): 8 get -f(v), 7 get +f(v)
        for p_idx, i_val, idx in av_idx[v]:
            sigma[idx] = -f[v] if i_val <= 9 else f[v]
    for h_i, h in enumerate(edges):
        b_h = sum(f[v] for v in h)
        assert b_h in (0, 2, -2)
        if b_h == 0:
            taus = (1, -1)
        elif b_h == 2:
            taus = (-1, -1)
        else:
            taus = (1, 1)
        for ell in (1, 2):
            tau = taus[ell - 1]
            for idx in uh_idx[(h_i, ell)]:
                sigma[idx] = tau
            for i_val, idx in ch_idx[(h_i, ell)]:
                sigma[idx] = -tau if i_val <= 9 else tau
    assert all(s in (-1, 1) for s in sigma)
    # Check Z_sigma == 0 identically (check only nonzero outer product coordinates)
    Z_rows = [dict() for _ in range(d_prime)]
    for s_val, v in zip(sigma, vecs):
        nz = [(i, v[i]) for i in range(d_prime) if v[i] != 0]
        for i, vi in nz:
            for j, vj in nz:
                Z_rows[i][j] = Z_rows[i].get(j, Fraction(0)) + s_val * vi * vj
    for i in range(d_prime):
        for j, val in Z_rows[i].items():
            assert val == 0

    # Soundness Lemma 3.4 column formula check on arbitrary mixed signing
    # Reuse r = 4 (working over unit scaling scale_c=1 so Z / alpha_4 is rational, and checking ||Ze_h||_2^2 / alpha_4^2!)
    r4 = 4
    verts4 = list(range(8))
    edges4 = [(0, 1, 2, 3), (3, 4, 5, 6)]  # linear 4-uniform with isolated vertex 7
    d4, vecs4, _, sv4, av4, uh4, ch4, c_idx4 = build_ks_instance(r4, verts4, edges4, Fraction(1))
    verify_validity_and_distinctness(d4, vecs4, Fraction(1), diag_target=Fraction(r4 + 2))

    # Construct an arbitrary asymmetric signing pattern
    sig4 = [1 if (k * 7 + 3) % 5 < 2 else -1 for k in range(len(vecs4))]
    for h_i, h in enumerate(edges4):
        eh_idx = c_idx4[("e", h_i)]
        col = [Fraction(0)] * d4
        for s_val, v in zip(sig4, vecs4):
            if v[eh_idx] != 0:
                for row in range(d4):
                    if v[row] != 0:
                        col[row] += s_val * v[row] * v[eh_idx]
        norm_sq = sum(x * x for x in col)
        a_sum = Fraction(0)
        a_sq_sum = Fraction(0)
        for v in h:
            a_v = Fraction(sum(sig4[idx] for idx in sv4[v]), len(sv4[v]))
            a_sum += a_v
            a_sq_sum += a_v * a_v
        sig_bar1 = Fraction(sum(sig4[idx] for idx in uh4[(h_i, 1)]), 4)
        sig_bar2 = Fraction(sum(sig4[idx] for idx in uh4[(h_i, 2)]), 4)
        expected = (a_sum + sig_bar1 + sig_bar2) ** 2 + (1 - sig_bar1**2) + (1 - sig_bar2**2) + r4 - a_sq_sum
        assert norm_sq == expected
        min_fr = min((a_sum + tau) ** 2 + r4 - a_sq_sum for tau in (0, 2, -2))
        assert norm_sq >= min_fr

    print(f"Suite 2 PASS: Full construction verified (E=empty, r=14 rational d'={d_prime}, r=4 column identity exact).")


def suite_3_scalar_and_asymptotics():
    # Lemma 3.5: F_r >= C_r on all 3 intervals
    for r in [4, 6, 8, 14]:
        kappa = Fraction(2, r - 1)
        C_r = Fraction(r) - Fraction(4 * r, (r - 1) ** 2)
        assert C_r == Fraction(r) * (1 - kappa * kappa) > 0

        # Check eqs (15)-(18) on rational tuples in [kappa, 1]^r
        # Sample tuples with components near kappa, midpoint, and 1
        pts = [kappa, (kappa + 1) / 2, Fraction(1)]
        for ys in product(pts, repeat=min(r, 4)):
            if r > 4:
                ys = ys + (kappa,) * (r - 4)
            # All in [kappa, 1]
            assert sum(ys) >= r * kappa > 2
            bs = [y - kappa for y in ys]
            B = sum(bs)
            F_neg2 = (sum(ys) - 2) ** 2 + r - sum(y * y for y in ys)
            eq15 = (r * kappa + B - 2) ** 2 + r - r * kappa**2 - 2 * kappa * B - sum(b * b for b in bs)
            eq16 = r - (r - 1) * kappa**2 + B * B - sum(b * b for b in bs)
            cross = sum(bs[i] * bs[j] for i in range(r) for j in range(i + 1, r))
            eq17 = r - Fraction(4, r - 1) + 2 * cross
            assert F_neg2 == eq15 == eq16 == eq17
            assert F_neg2 >= r - Fraction(4, r - 1) == C_r + Fraction(4, (r - 1) ** 2) >= C_r
            for tau in (0, 2, -2):
                F_tau = (sum(ys) + tau) ** 2 + r - sum(y * y for y in ys)
                assert F_tau >= F_neg2 >= C_r
                # Mirror in [-1, -kappa]
                F_mir = (-sum(ys) - tau) ** 2 + r - sum(y * y for y in ys)
                assert F_mir >= C_r

        # Check [-kappa, kappa]^r
        mid_pts = [-kappa, Fraction(0), kappa]
        for ys in product(mid_pts, repeat=min(r, 4)):
            if r > 4:
                ys = ys + (Fraction(0),) * (r - 4)
            for tau in (0, 2, -2):
                F_tau = (sum(ys) + tau) ** 2 + r - sum(y * y for y in ys)
                assert F_tau >= r - r * kappa**2 == C_r

    # Theorem 1 asymptotic threshold check for rational epsilons
    for eps in [Fraction(1, 2), Fraction(9, 10), Fraction(99, 100), Fraction(999, 1000)]:
        k = 2
        while True:
            r = 4 * k * k - 2
            ratio_sq = Fraction(r, r + 2) * (1 - Fraction(4, (r - 1) ** 2))
            if ratio_sq > eps * eps:
                assert ratio_sq < 1
                break
            k += 1
    print("Suite 3 PASS: Lemma 3.5 scalar optimization and r=4k^2-2 threshold bounds verified.")


def suite_4_barrier_prop41():
    # Test Proposition 4.1 on concrete frames:
    # Frame 1 (d=2, m=3): symmetric Mercedes-Benz vectors (rational/exact in Q[sqrt(3)]? No, let's use exact rational tight frame!)
    # Example exact rational tight frame in R^2 with alpha < 1:
    # 4 vectors of squared norm 1/2: (+-1/2, +-1/2)? Sum of outer products:
    # v1=(1/2, 1/2), v2=(1/2, -1/2), v3=(-1/2, 1/2), v4=(-1/2, -1/2) => sum = I_2, ||v_i||^2 = 1/2 = alpha < 1.
    # For u = (1, 0), ||Z_sigma u||^2 < 1/2 MUST occur for some sigma! (Actually with (+1,+1,-1,-1) etc., or uniform average <= 1/2).
    # Even better: non-collinear unequal norms with sum v_i v_i^T = I_2 and ||v_i||^2 <= alpha < 1:
    # Let's build a rational tight frame using 2 rotations R^(2)(2) (5x5? denom 5: (3/5, 4/5) and (-4/5, 3/5)):
    # Two orthogonal bases scaled by 1/sqrt(2)? To keep rational entries, use 4 orthogonal bases -> factor 1/2!
    # So take 4 rotations R^(2)(t) scaled by 1/2 -> 8 vectors in Q^2, ||v_i||^2 = 1/4 = alpha, sum = I_2!
    vecs_r2 = []
    for t in (2, 3, 4, 5):
        m = rot2(t)
        for a in (0, 1):
            vecs_r2.append((Fraction(1, 2) * m[0][a], Fraction(1, 2) * m[1][a]))
    alpha = Fraction(1, 4)
    for v in vecs_r2:
        assert v[0] ** 2 + v[1] ** 2 == alpha
    for i in (0, 1):
        for j in (0, 1):
            assert sum(v[i] * v[j] for v in vecs_r2) == (1 if i == j else 0)

    for u in [(Fraction(1), Fraction(0)), (Fraction(3, 5), Fraction(4, 5))]:
        total_sq = Fraction(0)
        min_sq = None
        for sig in product([-1, 1], repeat=len(vecs_r2)):
            Zu = [Fraction(0), Fraction(0)]
            for s_i, v in zip(sig, vecs_r2):
                dot = v[0] * u[0] + v[1] * u[1]
                Zu[0] += s_i * dot * v[0]
                Zu[1] += s_i * dot * v[1]
            sq = Zu[0] ** 2 + Zu[1] ** 2
            total_sq += sq
            if min_sq is None or sq < min_sq:
                min_sq = sq
        mean_sq = total_sq / (2 ** len(vecs_r2))
        assert mean_sq == sum((v[0] * u[0] + v[1] * u[1]) ** 2 * (v[0] ** 2 + v[1] ** 2) for v in vecs_r2)
        assert mean_sq <= alpha
        assert min_sq < alpha

    # Check Section 4 reference consistency in PROOF.md
    proof_txt = PROOF_MD.read_text(encoding="utf-8")
    assert "## 4. Universal Single-Column Barrier" in proof_txt
    assert "in Section 4 we record a universal single-column barrier" in proof_txt
    assert "in Section 5" not in proof_txt
    print("Suite 4 PASS: Proposition 4.1 c<1 single-column barrier verified.")


if __name__ == "__main__":
    suite_0_primary_source()
    suite_1_gadgets()
    suite_2_full_construction()
    suite_3_scalar_and_asymptotics()
    suite_4_barrier_prop41()
    print("ALL CHECKS PASSED.")
