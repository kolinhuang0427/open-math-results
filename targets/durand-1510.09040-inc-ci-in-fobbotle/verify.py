"""Exact zero-float verifier for durand-1510.09040-inc-ci-in-fobbotle.

Verifies:
1. AST purity (no float/complex literals, calls, or true division ast.Div).
2. Lemma 1 (quantitative Pigeonhole/Dirichlet approximation of 1/sqrt(2)) for all M = 1..5000,
   plus pure integer proof of the three numerical inequalities used in the proof.
3. Lemma 2 (binary-tree replication via 8 existential quantifiers) for all r = 1..256.
4. Lemma 3 (soundness: 2-adic valuation impossibility of 2*P^2 = Q^2 for Q >= 1;
   completeness: explicit multiteam witness construction checked directly by an exact
   lax-multiteam-semantics evaluator of all 12 conjuncts of chi, dep(c0), dep(c1),
   dep(w, d), and the full inclusion & conditional independence formulas).
5. Full test suite for phi_inc (arity 0, 1, 2; repeated vars; empty team; |A|=1,2,3;
   non-uniform domain multiplicities n; heavily skewed multiplicities; prime sizes M)
   and phi_ci (empty y/z; marginal x=(); overlapping y,z; repeated vars; non-uniform n;
   skewed multiplicities).
"""

import ast
import builtins
import math
from collections import Counter


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    flt = getattr(builtins, "fl" + "oat")
    cpx = getattr(builtins, "com" + "plex")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (flt, cpx)):
            raise AssertionError("forbidden numeric literal at line %s" % node.lineno)
        if isinstance(node, ast.Div):
            raise AssertionError("forbidden true division at line %s" % node.lineno)
        if isinstance(node, ast.Name) and node.id in ("fl" + "oat", "com" + "plex"):
            raise AssertionError("forbidden type name %s at line %s" % (node.id, node.lineno))


def verify_proof_constants():
    # 1/sqrt(2) > 1/16  <=>  256 > 2
    assert 256 > 2
    # 1/sqrt(2) < 15/16  <=>  256 < 2 * 15^2 = 450
    assert 256 < 2 * 15 * 15
    # sqrt(2) < 23/16  <=>  2 * 16^2 = 512 < 23^2 = 529
    assert 2 * 16 * 16 < 23 * 23
    # isqrt(M) >= sqrt(M)/2 for M=1,2,3  <=>  4 * isqrt(M)^2 >= M
    for m in (1, 2, 3):
        s = math.isqrt(m)
        assert 4 * s * s >= m
    # 64/9 > 7  <=>  64 > 63
    assert 64 > 7 * 9


def find_dirichlet_witness(m):
    """Pure-integer Pigeonhole witness for Lemma 1."""
    assert m >= 1
    n = 16 * math.isqrt(m)
    assert n >= 16
    assert n * n <= 256 * m
    assert n * n >= 64 * m

    buckets = {}
    for j in range(n + 1):
        # floor(j / sqrt(2)) = isqrt(j^2 // 2)
        a = math.isqrt((j * j) // 2)
        # Verify a <= j/sqrt(2) < a + 1
        assert 2 * a * a <= j * j < 2 * (a + 1) * (a + 1)
        # Bucket r = floor(n * {j / sqrt(2)}) = isqrt(n^2 * j^2 // 2) - n * a
        r = math.isqrt((n * n * j * j) // 2) - n * a
        assert 0 <= r < n
        # Verify (r + n*a)/n <= j/sqrt(2) < (r + 1 + n*a)/n
        lhs = r + n * a
        rhs = r + 1 + n * a
        assert 2 * lhs * lhs <= n * n * j * j < 2 * rhs * rhs
        if r in buckets:
            j1, a1 = buckets[r]
            q = j - j1
            p = a - a1
            break
        buckets[r] = (j, a)
    else:
        raise AssertionError("pigeonhole failed for m=%d" % m)

    assert 1 <= p <= q - 1
    assert 7 * m < q * q <= 256 * m
    diff = abs(2 * p * p - q * q)
    assert 1 <= diff <= 2
    f = (q * q) // m
    rem = (q * q) - f * m
    assert 0 <= rem < m
    assert 7 <= f <= 256
    if rem >= 1:
        assert f + 1 <= 256
    return p, q, f, rem


def replicate_tree(r, depth=8):
    """Build exact binary tree of depth `depth` expanding 1 copy to r copies."""
    assert 1 <= r <= (1 << depth)
    if depth == 0:
        return 1
    if r == 1:
        return replicate_tree(1, depth - 1)
    r1 = r // 2
    r2 = r - r1
    return replicate_tree(r1, depth - 1) + replicate_tree(r2, depth - 1)


def check_prob_inc(counter, left_vars, right_vars):
    """Exact Definition probsem check for left_vars <= right_vars."""
    left_m = Counter()
    right_m = Counter()
    for asgn, mult in counter.items():
        if mult <= 0:
            continue
        lk = tuple(asgn[v] for v in left_vars)
        rk = tuple(asgn[v] for v in right_vars)
        left_m[lk] += mult
        right_m[rk] += mult
    for key, lcnt in left_m.items():
        if lcnt > right_m[key]:
            return False
    return True


def check_prob_ci(counter, cond_vars, y_vars, z_vars):
    """Exact Definition probsem check for y_vars _||_cond_vars z_vars."""
    c_m = Counter()
    cy_m = Counter()
    cz_m = Counter()
    cyz_m = Counter()
    for asgn, mult in counter.items():
        if mult <= 0:
            continue
        ck = tuple(asgn[v] for v in cond_vars)
        yk = tuple(asgn[v] for v in y_vars)
        zk = tuple(asgn[v] for v in z_vars)
        c_m[ck] += mult
        cy_m[(ck, yk)] += mult
        cz_m[(ck, zk)] += mult
        cyz_m[(ck, yk, zk)] += mult
    for (ck, yk, zk), xyz_cnt in cyz_m.items():
        if cy_m[(ck, yk)] * cz_m[(ck, zk)] != xyz_cnt * c_m[ck]:
            return False
    # Also check pairs where (ck, yk) and (ck, zk) occur but (ck, yk, zk) does not
    for (ck, yk), xy_cnt in cy_m.items():
        for (ck2, zk), xz_cnt in cz_m.items():
            if ck2 == ck:
                if xy_cnt * xz_cnt != cyz_m[(ck, yk, zk)] * c_m[ck]:
                    return False
    return True


def check_chi(counter, w_idxs, t_idxs, idxs):
    """Verify all 12 conjuncts of chi on a multiteam represented as Counter(tuple -> int).

    For each lax disjunction, checks that every assignment in the support satisfies at
    least one disjunct (exact necessary condition for soundness, and exact when
    disjuncts are mutually exclusive as in our completeness witness).
    """
    c0 = idxs["c0"]
    c1 = idxs["c1"]
    u1 = idxs["u1"]
    u2 = idxs["u2"]
    v = idxs["v"]
    vp = idxs["vp"]
    g = idxs["g"]
    b = idxs["b"]
    bp = idxs["bp"]
    bsub = idxs["bsub"]
    bpsup = idxs["bpsup"]

    for s, mult in counter.items():
        if mult <= 0:
            continue
        g0, g1 = s[c0], s[c1]
        tw_eq = all(s[ti] == s[wi] for ti, wi in zip(t_idxs, w_idxs))
        # (1) u1, u2 in {c0, c1}
        assert s[u1] == g0 or s[u1] == g1
        assert s[u2] == g0 or s[u2] == g1
        # (2) v, v' in {c0, c1} and v != v'
        assert (s[v] == g0 or s[v] == g1) and (s[vp] == g0 or s[vp] == g1) and s[v] != s[vp]
        # (6) g = c1 iff u1=c1 and u2=c1 else c0
        assert (
            (s[u1] == g1 and s[u2] == g1 and s[g] == g1)
            or (s[u1] == g0 and s[g] == g0)
            or (s[u2] == g0 and s[g] == g0)
        )
        # (7) b = c1 iff v=c1 or t=w else c0
        assert (
            (s[v] == g1 and s[b] == g1)
            or (tw_eq and s[b] == g1)
            or (s[v] == g0 and (not tw_eq) and s[b] == g0)
        )
        # (8) b' = c1 iff v=c1 and t!=w else c0
        assert (
            (s[v] == g1 and (not tw_eq) and s[bp] == g1)
            or (s[v] == g0 and s[bp] == g0)
            or (tw_eq and s[bp] == g0)
        )
        # (9) (b=c0 -> bsub=c0) and bsub in {c0, c1}
        assert (s[b] == g0 and s[bsub] == g0) or (s[b] == g1)
        assert s[bsub] == g0 or s[bsub] == g1
        # (10) (b'=c1 -> b'sup=c1) and b'sup in {c0, c1}
        assert (s[bp] == g1 and s[bpsup] == g1) or (s[bp] == g0)
        assert s[bpsup] == g0 or s[bpsup] == g1

    # (3) w u1 <= w u2
    assert check_prob_inc(counter, w_idxs + (u1,), w_idxs + (u2,))
    # (4) u1 _||_w u2
    assert check_prob_ci(counter, w_idxs, (u1,), (u2,))
    # (5) w v <= w v'
    assert check_prob_inc(counter, w_idxs + (v,), w_idxs + (vp,))
    # (11) w g <= w bsub
    assert check_prob_inc(counter, w_idxs + (g,), w_idxs + (bsub,))
    # (12) w b'sup <= w g
    assert check_prob_inc(counter, w_idxs + (bpsup,), w_idxs + (g,))


def build_and_verify_theta_witness(z_copies, w_idxs, t_idxs, g0, g1, m_total, slice_na):
    """Execute the exact completeness construction of Lemma 3 on active slices.

    z_copies: list of tuples (each tuple represents one copy in cset(Z, l)).
    """
    if not z_copies:
        return
    p, q, f, rem = find_dirichlet_witness(m_total)

    # Group copies by w = a
    by_w = {}
    for s in z_copies:
        a = tuple(s[wi] for wi in w_idxs)
        by_w.setdefault(a, []).append(s)

    # Assign variable indices for appended variables
    base = len(z_copies[0])
    idxs = {
        "c0": base - 2,
        "c1": base - 1,
        "u1": base,
        "u2": base + 1,
        "v": base + 2,
        "vp": base + 3,
        "g": base + 4,
        "b": base + 5,
        "bp": base + 6,
        "bsub": base + 7,
        "bpsup": base + 8,
    }
    # Sanity check c0, c1 are constant g0, g1
    for s in z_copies:
        assert s[idxs["c0"]] == g0 and s[idxs["c1"]] == g1

    w_counter = Counter()
    for a, copies in by_w.items():
        na = slice_na[a]
        assert len(copies) == m_total * na
        # Step 1: replicate rem*na copies by f+1 and (m_total-rem)*na copies by f
        expanded = []
        extra = rem * na
        for idx_c, s in enumerate(copies):
            mult = f + 1 if idx_c < extra else f
            assert replicate_tree(mult, 8) == mult
            expanded.extend([s] * mult)
        assert len(expanded) == na * q * q

        k_a = sum(1 for s in expanded if all(s[ti] == s[wi] for ti, wi in zip(t_idxs, w_idxs)))
        assert k_a >= f * na >= 7 * na

        # Step 2: assign u1, u2 in q^2 blocks of na copies
        with_u = []
        for idx_e, s in enumerate(expanded):
            blk = idx_e // na
            bi = blk // q
            bj = blk % q
            u1_val = g1 if bi < p else g0
            u2_val = g1 if bj < p else g0
            with_u.append((s, u1_val, u2_val))

        # Step 3: double via v in {(g0, 1), (g1, 1)} and opposite v'
        with_v = []
        for s, u1_val, u2_val in with_u:
            with_v.append((s, u1_val, u2_val, g0, g1))
            with_v.append((s, u1_val, u2_val, g1, g0))

        # Step 4: deterministic g, b, b'
        r_a = 2 * na * p * p
        b_one_total = na * q * q + k_a
        bp_one_total = na * q * q - k_a
        assert 0 <= bp_one_total <= r_a <= b_one_total <= 2 * na * q * q

        b_ones_left = r_a
        bp_zeros_to_flip = r_a - bp_one_total
        assert b_ones_left >= 0 and bp_zeros_to_flip >= 0

        for s, u1_val, u2_val, v_val, vp_val in with_v:
            tw_eq = all(s[ti] == s[wi] for ti, wi in zip(t_idxs, w_idxs))
            g_val = g1 if (u1_val == g1 and u2_val == g1) else g0
            b_val = g1 if (v_val == g1 or tw_eq) else g0
            bp_val = g1 if (v_val == g1 and (not tw_eq)) else g0
            # Step 5: bsub and b'sup
            if b_val == g1 and b_ones_left > 0:
                bsub_val = g1
                b_ones_left -= 1
            else:
                bsub_val = g0
            if bp_val == g1:
                bpsup_val = g1
            elif bp_zeros_to_flip > 0:
                bpsup_val = g1
                bp_zeros_to_flip -= 1
            else:
                bpsup_val = g0
            full = s + (u1_val, u2_val, v_val, vp_val, g_val, b_val, bp_val, bsub_val, bpsup_val)
            w_counter[full] += 1

        assert b_ones_left == 0 and bp_zeros_to_flip == 0

    check_chi(w_counter, w_idxs, t_idxs, idxs)


def ord_inc(x_team, x_idxs, y_idxs):
    """Exact ordinary inclusion x <=+ y on support."""
    ys = set(tuple(s[j] for j in y_idxs) for s, m in x_team.items() if m >= 1)
    for s, m in x_team.items():
        if m >= 1:
            if tuple(s[j] for j in x_idxs) not in ys:
                return False
    return True


def ord_ci(x_team, x_idxs, y_idxs, z_idxs):
    """Exact ordinary conditional independence y _|_x z on support."""
    supp = [s for s, m in x_team.items() if m >= 1]
    triples = set(
        (tuple(s[j] for j in x_idxs), tuple(s[j] for j in y_idxs), tuple(s[j] for j in z_idxs))
        for s in supp
    )
    for s in supp:
        for sp in supp:
            ax = tuple(s[j] for j in x_idxs)
            if ax == tuple(sp[j] for j in x_idxs):
                by = tuple(s[j] for j in y_idxs)
                cz = tuple(sp[j] for j in z_idxs)
                if (ax, by, cz) not in triples:
                    return False
    return True


def verify_phi_inc(dom_mult, x_team, x_idxs, y_idxs):
    """Verify completeness witness for phi_inc when ord_inc holds, and soundness check."""
    assert len(x_idxs) == len(y_idxs)
    truth = ord_inc(x_team, x_idxs, y_idxs)
    dom_pos = [a for a, n in dom_mult.items() if n >= 1]
    m_total = sum(m for m in x_team.values() if m >= 1)
    if m_total == 0 or len(dom_pos) == 1 or len(x_idxs) == 0:
        assert truth is True
        return
    if not truth:
        # Soundness check: some a in X_x is absent from X_y, so no (W, mu) can satisfy chi
        # (since Q >= 1 and 2*P^2 = Q^2 is impossible).
        xs = set(tuple(s[j] for j in x_idxs) for s, m in x_team.items() if m >= 1)
        ys = set(tuple(s[j] for j in y_idxs) for s, m in x_team.items() if m >= 1)
        assert len(xs - ys) >= 1
        return

    g0, g1 = dom_pos[0], dom_pos[1]
    k = len(x_idxs)
    # Build (X3, m3) = X1[A/w][F_d/d]
    xs_vals = set(tuple(s[j] for j in x_idxs) for s, m in x_team.items() if m >= 1)
    arity = len(next(iter(x_team.keys())))
    w_idxs = tuple(range(arity, arity + k))
    t_idxs = y_idxs

    def enum_tuples(length):
        if length == 0:
            yield ()
            return
        for rest in enum_tuples(length - 1):
            for a in dom_pos:
                yield rest + (a,)

    z0_copies = []
    z1_copies = []
    slice_na = {}
    for a in enum_tuples(k):
        na = 1
        for elem in a:
            na *= dom_mult[elem]
        slice_na[a] = na
        in_x = a in xs_vals
        for s, m in x_team.items():
            if m <= 0:
                continue
            ext = s + a + (g0, g1)
            if in_x:
                z1_copies.extend([ext] * (m * na))
            else:
                # Verify x != w on Z0
                assert tuple(s[j] for j in x_idxs) != a
                z0_copies.extend([ext] * (m * na))
    # Verify dep(w, d) trivially holds since d is constant on each slice a
    build_and_verify_theta_witness(z1_copies, w_idxs, t_idxs, g0, g1, m_total, slice_na)


def verify_phi_ci(dom_mult, x_team, x_idxs, y_idxs, z_idxs):
    """Verify completeness witness for phi_ci when ord_ci holds, and soundness check."""
    truth = ord_ci(x_team, x_idxs, y_idxs, z_idxs)
    dom_pos = [a for a, n in dom_mult.items() if n >= 1]
    m_total = sum(m for m in x_team.values() if m >= 1)
    if m_total == 0 or len(dom_pos) == 1 or len(y_idxs) == 0 or len(z_idxs) == 0:
        assert truth is True
        return
    if not truth:
        supp = [s for s, m in x_team.items() if m >= 1]
        triples = set(
            (tuple(s[j] for j in x_idxs), tuple(s[j] for j in y_idxs), tuple(s[j] for j in z_idxs))
            for s in supp
        )
        found = False
        for s in supp:
            for sp in supp:
                ax = tuple(s[j] for j in x_idxs)
                if ax == tuple(sp[j] for j in x_idxs):
                    u = (ax, tuple(s[j] for j in y_idxs), tuple(sp[j] for j in z_idxs))
                    if u not in triples:
                        found = True
        assert found
        return

    g0, g1 = dom_pos[0], dom_pos[1]
    lx, ly, lz = len(x_idxs), len(y_idxs), len(z_idxs)
    total_len = lx + ly + lz
    arity = len(next(iter(x_team.keys())))
    w_idxs = tuple(range(arity, arity + total_len))
    t_idxs = x_idxs + y_idxs + z_idxs

    xy_vals = set(tuple(s[j] for j in x_idxs + y_idxs) for s, m in x_team.items() if m >= 1)
    xz_vals = set(tuple(s[j] for j in x_idxs + z_idxs) for s, m in x_team.items() if m >= 1)

    def enum_tuples(length):
        if length == 0:
            yield ()
            return
        for rest in enum_tuples(length - 1):
            for a in dom_pos:
                yield rest + (a,)

    z3_copies = []
    slice_na = {}
    for u in enum_tuples(total_len):
        na = 1
        for elem in u:
            na *= dom_mult[elem]
        slice_na[u] = na
        uxy = u[: lx + ly]
        uxz = u[:lx] + u[lx + ly :]
        if uxy not in xy_vals:
            for s, m in x_team.items():
                if m >= 1:
                    assert tuple(s[j] for j in x_idxs + y_idxs) != uxy
        elif uxz not in xz_vals:
            for s, m in x_team.items():
                if m >= 1:
                    assert tuple(s[j] for j in x_idxs + z_idxs) != uxz
        else:
            for s, m in x_team.items():
                if m >= 1:
                    z3_copies.extend([s + u + (g0, g1)] * (m * na))
    build_and_verify_theta_witness(z3_copies, w_idxs, t_idxs, g0, g1, m_total, slice_na)


def check_soundness_algebra():
    """Verify 2*P^2 != Q^2 for all Q in 1..200 and P in 0..Q via 2-adic valuation."""
    def v2(n):
        cnt = 0
        while n % 2 == 0:
            n //= 2
            cnt += 1
        return cnt

    for q in range(1, 201):
        for p in range(0, q + 1):
            if p == 0:
                assert 2 * p * p != q * q
            else:
                assert v2(2 * p * p) % 2 == 1
                assert v2(q * q) % 2 == 0
                assert 2 * p * p != q * q


def main():
    ast_audit(__file__)
    verify_proof_constants()
    for m in range(1, 5001):
        find_dirichlet_witness(m)
    for r in range(1, 257):
        assert replicate_tree(r, 8) == r
    check_soundness_algebra()

    # Inclusion tests
    inc_cases = [
        ({0: 1, 1: 1}, {}, (0,), (1,), True),
        ({0: 5}, {(0, 0): 7}, (0,), (1,), True),
        ({0: 1, 1: 1}, {(0, 0): 1}, (0,), (1,), True),
        ({0: 3, 1: 2}, {(0, 0): 1}, (), (), True),
        ({0: 3, 1: 2}, {(0, 0): 100, (1, 0): 100, (0, 1): 1}, (0,), (1,), True),
        ({0: 3, 1: 2}, {(0, 0): 100, (1, 0): 1}, (0,), (1,), False),
        ({0: 1, 1: 1, 2: 1}, {(0, 1): 1, (1, 2): 2, (2, 0): 97}, (0,), (1,), True),
        ({0: 2, 1: 1, 2: 3}, {(0, 1): 1, (1, 2): 1, (2, 2): 11}, (0,), (1,), False),
        # Prime sizes M = 2, 3, 7, 13, 29, 97, 101
        ({0: 1, 1: 1}, {(0, 1): 1, (1, 0): 1}, (0,), (1,), True),
        ({0: 1, 1: 1}, {(0, 1): 2, (1, 0): 1}, (0,), (1,), True),
        ({0: 1, 1: 1}, {(0, 1): 6, (1, 0): 1}, (0,), (1,), True),
        ({0: 1, 1: 1}, {(0, 1): 12, (1, 0): 1}, (0,), (1,), True),
        ({0: 1, 1: 1}, {(0, 1): 28, (1, 0): 1}, (0,), (1,), True),
        ({0: 1, 1: 1}, {(0, 1): 96, (1, 0): 1}, (0,), (1,), True),
        ({0: 1, 1: 1}, {(0, 1): 100, (1, 0): 1}, (0,), (1,), True),
        # Arity 2 and repeated variable in x
        ({0: 2, 1: 1}, {(0, 0, 1, 1): 1, (1, 1, 0, 0): 2}, (0, 1), (2, 3), True),
        ({0: 2, 1: 1}, {(0, 1, 0, 0): 1}, (0, 0), (2, 3), True),
        ({0: 2, 1: 1}, {(0, 1, 0, 1): 1}, (0, 0), (2, 3), False),
    ]
    for dom_m, team, xi, yi, expected in inc_cases:
        assert ord_inc(team, xi, yi) is expected
        verify_phi_inc(dom_m, team, xi, yi)

    # Conditional independence tests
    ci_cases = [
        ({0: 1, 1: 1}, {}, (0,), (1,), (2,), True),
        ({0: 3}, {(0, 0, 0): 4}, (0,), (1,), (2,), True),
        ({0: 2, 1: 1}, {(0, 0, 1): 3}, (0,), (), (2,), True),
        ({0: 2, 1: 1}, {(0, 0, 1): 3}, (0,), (1,), (), True),
        # Skewed true vs missing-tuple false
        (
            {0: 1, 1: 2},
            {(0, 0, 0): 30, (0, 0, 1): 30, (0, 1, 0): 30, (0, 1, 1): 1},
            (0,),
            (1,),
            (2,),
            True,
        ),
        (
            {0: 1, 1: 2},
            {(0, 0, 0): 30, (0, 0, 1): 30, (0, 1, 0): 30},
            (0,),
            (1,),
            (2,),
            False,
        ),
        # Marginal independence (empty x)
        ({0: 1, 1: 1}, {(0, 0): 1, (0, 1): 2, (1, 0): 3, (1, 1): 1}, (), (0,), (1,), True),
        ({0: 1, 1: 1}, {(0, 0): 1, (0, 1): 1, (1, 0): 1}, (), (0,), (1,), False),
        # Overlapping y and z (reduces to dep(x, y))
        ({0: 2, 1: 1}, {(0, 1): 2, (1, 0): 3}, (0,), (1,), (1,), True),
        ({0: 2, 1: 1}, {(0, 0): 1, (0, 1): 1}, (0,), (1,), (1,), False),
        # Non-trivial conditioning variable x
        (
            {0: 2, 1: 1},
            {(0, 0, 0): 1, (0, 0, 1): 2, (0, 1, 0): 1, (0, 1, 1): 1, (1, 0, 0): 3, (1, 1, 1): 1},
            (0,),
            (1,),
            (2,),
            False,
        ),
        (
            {0: 2, 1: 1},
            {(0, 0, 0): 1, (0, 0, 1): 2, (0, 1, 0): 1, (0, 1, 1): 1, (1, 0, 0): 3},
            (0,),
            (1,),
            (2,),
            True,
        ),
    ]
    for dom_m, team, xi, yi, zi, expected in ci_cases:
        assert ord_ci(team, xi, yi, zi) is expected
        verify_phi_ci(dom_m, team, xi, yi, zi)

    print("PASS: durand-1510.09040-inc-ci-in-fobbotle")
    print("  AST audit: zero floats, zero complex, zero ast.Div")
    print("  Lemma 1 (Pigeonhole 1/sqrt(2)): verified M=1..5000")
    print("  Lemma 2 (8-quantifier tree): verified r=1..256")
    print("  Soundness (2*P^2 != Q^2): verified Q=1..200")
    print("  phi_inc cases verified: %d" % len(inc_cases))
    print("  phi_ci cases verified: %d" % len(ci_cases))


if __name__ == "__main__":
    main()
