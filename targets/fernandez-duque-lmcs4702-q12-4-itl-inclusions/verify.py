"""Pure-integer verifier for the resolution of Question 12.4 in
David Fernandez-Duque (LMCS 14(3:3), 2018, pp. 1-35).
"""

import ast
from itertools import product


def ast_self_audit(path):
    """Verify this script uses pure-integer arithmetic and no forbidden constructs."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)

    forbidden_modules = {"math", "cmath", "decimal", "fractions", "numpy", "scipy"}
    forbidden_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "pow",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                raise AssertionError(f"Forbidden numeric constant: {node.value!r}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in forbidden_modules:
                    raise AssertionError(f"Forbidden import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                root = node.module.split(".")[0]
                if root in forbidden_modules:
                    raise AssertionError(f"Forbidden import-from: {node.module}")
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, forbidden_ops):
                raise AssertionError(f"Forbidden BinOp: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, forbidden_ops):
                raise AssertionError(f"Forbidden AugAssign: {type(node.op).__name__}")
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError(f"Forbidden Name: {node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in forbidden_names:
                raise AssertionError(f"Forbidden Attribute: {node.attr}")
        elif isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name) and func.id in forbidden_names:
                raise AssertionError(f"Forbidden Call: {func.id}")
            if isinstance(func, ast.Attribute) and func.attr in forbidden_names:
                raise AssertionError(f"Forbidden Attr Call: {func.attr}")


def iabs(x):
    return x if x >= 0 else -x


# ---------------------------------------------------------------------------
# Suite 1: Exact integer-scaled geometry & dynamics of countermodel (X, f_X)
# ---------------------------------------------------------------------------

def point_num_den(k, j):
    """Return exact integer numerators (nx, ny) for p_{k,j} = (nx/k, ny/k)."""
    if j <= k:
        return (j, 1)
    return (2 * k - j, -1)


def next_j(k, j):
    return 0 if j + 1 == 2 * k else j + 1


def prev_j(k, j):
    return 2 * k - 1 if j == 0 else j - 1


def verify_suite1_countermodel():
    """Verify distinctness, isolation, periodicity, 2-Lipschitz, and valuation on X for k=1..30."""
    max_k = 30
    points = []  # (k, j, nx, ny)
    for k in range(1, max_k + 1):
        for j in range(2 * k):
            nx, ny = point_num_den(k, j)
            points.append((k, j, nx, ny))

    # 1. Pairwise distinctness & isolation bound >= 1/(k*(k+1)) in cross-multiplied integer form:
    # For p = (nx1/k1, ny1/k1) and q = (nx2/k2, ny2/k2),
    # max(|nx1*k2 - nx2*k1|, |ny1*k2 - ny2*k1|) >= k1*k2 / (k1*(k1+1))
    # <=> (k1 + 1) * max(|nx1*k2 - nx2*k1|, |ny1*k2 - ny2*k1|) >= k2.
    for idx1 in range(len(points)):
        k1, j1, nx1, ny1 = points[idx1]
        # Distinct from (0, 0) and distance from (0,0) >= 1/k1 > 1/(k1*(k1+1))
        assert ny1 != 0
        # Separation from U: if j1 == k1 then x = 1 >= 1/2 (i.e. 2*nx1 >= k1)
        if j1 == k1:
            assert 2 * nx1 == 2 * k1 and 2 * nx1 > k1
        # Check against all other points
        for idx2 in range(idx1 + 1, len(points)):
            k2, j2, nx2, ny2 = points[idx2]
            dx = iabs(nx1 * k2 - nx2 * k1)
            dy = iabs(ny1 * k2 - ny2 * k1)
            dmax = dx if dx >= dy else dy
            assert dmax > 0, f"Collision between {(k1, j1)} and {(k2, j2)}"
            assert (k1 + 1) * dmax >= k2, f"Isolation failed for {(k1, j1)} vs {(k2, j2)}"
            assert (k2 + 1) * dmax >= k1, f"Isolation failed for {(k2, j2)} vs {(k1, j1)}"

    # 2. Exact period 2k, 2-Lipschitz at (0,0) for f_X and f_X^{-1}, and orbit hits U
    for k in range(1, max_k + 1):
        for j in range(2 * k):
            nx, ny = point_num_den(k, j)
            norm_p = nx if nx >= iabs(ny) else iabs(ny)  # scaled by k

            # Forward step
            jf = next_j(k, j)
            nxf, nyf = point_num_den(k, jf)
            norm_f = nxf if nxf >= iabs(nyf) else iabs(nyf)
            assert norm_f <= 2 * norm_p, f"2-Lipschitz failed for f at {(k, j)}"

            # Backward step
            jb = prev_j(k, j)
            nxb, nyb = point_num_den(k, jb)
            norm_b = nxb if nxb >= iabs(nyb) else iabs(nyb)
            assert norm_b <= 2 * norm_p, f"2-Lipschitz failed for f^-1 at {(k, j)}"
            assert next_j(k, jb) == j and prev_j(k, jf) == j

            # Periodicity and hit of U = {p_{k,k}}
            cur = j
            hit_u = (cur == k)
            for step in range(1, 2 * k):
                cur = next_j(k, cur)
                assert cur != j, f"Premature period {step} < {2 * k}"
                if cur == k:
                    hit_u = True
            cur = next_j(k, cur)
            assert cur == j, f"Period 2k failed at {(k, j)}"
            assert hit_u, f"Orbit from {(k, j)} did not hit U"

    print(f"[OK] Suite 1: Countermodel (X, f_X) verified for k=1..{max_k} ({len(points)} cycle points)")


# ---------------------------------------------------------------------------
# Helpers for finite Alexandroff dynamical systems (down-set topology D_<=)
# ---------------------------------------------------------------------------

def all_posets(n):
    """Generate all partial orders on {0..n-1} as lists of down-set bitmasks."""
    # down[w] has bit v set iff v <= w.
    # For n <= 3, brute-force all reflexive binary relations and filter by antisymmetry + transitivity.
    pairs = [(v, w) for v in range(n) for w in range(n) if v != w]
    posets = []
    for mask in range(1 << len(pairs)):
        down = [1 << w for w in range(n)]
        for idx, (v, w) in enumerate(pairs):
            if (mask >> idx) & 1:
                down[w] |= (1 << v)
        # Antisymmetry
        ok = True
        for v in range(n):
            for w in range(v + 1, n):
                if ((down[w] >> v) & 1) and ((down[v] >> w) & 1):
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        # Transitivity: v <= u <= w => v <= w
        for w in range(n):
            for u in range(n):
                if (down[w] >> u) & 1:
                    if (down[u] & down[w]) != down[u]:
                        ok = False
                        break
            if not ok:
                break
        if ok:
            posets.append(tuple(down))
    return posets


def downsets_of(n, down):
    """Return all open sets (down-sets) in (0..n-1, D_<=) as bitmasks."""
    opens = []
    for s in range(1 << n):
        ok = True
        for w in range(n):
            if (s >> w) & 1:
                if (down[w] & s) != down[w]:
                    ok = False
                    break
        if ok:
            opens.append(s)
    return opens


def monotone_maps(n, down):
    """Return all continuous (monotone) maps f: {0..n-1} -> {0..n-1}."""
    maps = []
    for f in product(range(n), repeat=n):
        ok = True
        for w in range(n):
            for v in range(n):
                if (down[w] >> v) & 1:
                    if not ((down[f[w]] >> f[v]) & 1):
                        ok = False
                        break
            if not ok:
                break
        if ok:
            maps.append(f)
    return maps


def sem_impl(n, down, a_mask, b_mask):
    """Alexandroff semantics of a => b: w in [[a => b]] iff down[w] subset (not a) union b."""
    full = (1 << n) - 1
    raw = (full ^ a_mask) | b_mask
    res = 0
    for w in range(n):
        if (down[w] & raw) == down[w]:
            res |= (1 << w)
    return res


def sem_neg(n, down, a_mask):
    return sem_impl(n, down, a_mask, 0)


def sem_forall(n, a_mask):
    full = (1 << n) - 1
    return full if a_mask == full else 0


def sem_exists(n, a_mask):
    full = (1 << n) - 1
    return full if a_mask != 0 else 0


def sem_preimage(n, f, a_mask):
    res = 0
    for w in range(n):
        if (a_mask >> f[w]) & 1:
            res |= (1 << w)
    return res


def sem_diamond(n, f, a_mask):
    """Eventually a: union_{k >= 0} f^{-k}(a)."""
    cur = a_mask
    while True:
        nxt = cur | sem_preimage(n, f, cur)
        if nxt == cur:
            return cur
        cur = nxt


def sem_box(n, down, f, a_mask):
    """Henceforth a: interior of intersection_{k >= 0} f^{-k}(a) (equal to raw intersection here)."""
    cur = a_mask
    while True:
        nxt = cur & sem_preimage(n, f, cur)
        if nxt == cur:
            break
        cur = nxt
    # Compute interior explicitly too and assert equality on Alexandroff space!
    interior = 0
    for w in range(n):
        if (down[w] & cur) == down[w]:
            interior |= (1 << w)
    assert interior == cur, "Alexandroff infinite intersection must already be open"
    return interior


def is_minimal_system(n, down, f):
    """Check Proposition 11.3: every forward orbit is dense (intersects every nonempty open set)."""
    opens = [u for u in downsets_of(n, down) if u != 0]
    for x in range(n):
        orb = 0
        cur = x
        for _ in range(n + 1):
            orb |= (1 << cur)
            cur = f[cur]
        for u in opens:
            if (orb & u) == 0:
                return False
    return True


# ---------------------------------------------------------------------------
# Suite 2: Exhaustive check of phi_{3.6} on all finite Alexandroff models (n<=3)
# ---------------------------------------------------------------------------

def verify_suite2_alexandroff_phi36():
    total_models = 0
    for n in (1, 2, 3):
        full = (1 << n) - 1
        posets = all_posets(n)
        for down in posets:
            opens = downsets_of(n, down)
            maps = monotone_maps(n, down)
            for f in maps:
                for p_mask in opens:
                    total_models = total_models + 1
                    not_p = sem_neg(n, down, p_mask)
                    dia_p = sem_diamond(n, f, p_mask)
                    not_dia_p = sem_neg(n, down, dia_p)
                    lhs = sem_forall(n, not_p | dia_p)
                    rhs = not_dia_p | dia_p
                    phi = sem_impl(n, down, lhs, rhs)
                    assert phi == full, f"phi_3.6 falsified on Alexandroff n={n}"
    print(f"[OK] Suite 2: phi_3.6 verified valid on all {total_models} finite Alexandroff models (n=1..3)")


# ---------------------------------------------------------------------------
# Suite 3: Minimal Box-Fixed-Point & Density on Fig. 7 (m) and all minimal n<=3
# ---------------------------------------------------------------------------

def verify_suite3_minimal_box_lemmas():
    # Part A: All finite minimal Alexandroff systems for n = 1, 2, 3
    checked_min_models = 0
    for n in (1, 2, 3):
        full = (1 << n) - 1
        for down in all_posets(n):
            opens = downsets_of(n, down)
            nonempty_opens = [u for u in opens if u != 0]
            for f in monotone_maps(n, down):
                if not is_minimal_system(n, down, f):
                    continue
                for u in opens:
                    checked_min_models = checked_min_models + 1
                    # Theorem 11.9: diamond u == exists u
                    assert sem_diamond(n, f, u) == sem_exists(n, u)
                    # Lemma 3.2(2): box u == u cap f^{-1}(box u)
                    box_u = sem_box(n, down, f, u)
                    assert box_u == (u & sem_preimage(n, f, box_u))
                    # Lemma 3.2(3): if box_u != 0, box_u is dense (meets every nonempty open set)
                    if box_u != 0:
                        for o in nonempty_opens:
                            assert (box_u & o) != 0

    # Part B: Fernandez-Duque Figure 7 (p. 29): 5-world non-open disconnected minimal system m
    # Worlds: 0=w, 1=v, 2=z, 3=y, 4=x
    # Down-set order (dashed arrows): w <= v, z <= y <= x
    # Transition map fm (solid arrows): w -> z, v -> x, z -> w, y -> w, x -> w
    # Example 11.7 (p. 28): JpK={y, z}, JqK={z} falsifies (op => oq) => o(p => q) at v.
    n_m = 5
    down_m = (
        1 << 0,                       # w: {w}
        (1 << 0) | (1 << 1),          # v: {w, v}
        1 << 2,                       # z: {z}
        (1 << 2) | (1 << 3),          # y: {z, y}
        (1 << 2) | (1 << 3) | (1 << 4),  # x: {z, y, x}
    )
    f_m = (2, 4, 0, 0, 0)
    # Check monotonicity and minimality
    for w in range(n_m):
        for v in range(n_m):
            if (down_m[w] >> v) & 1:
                assert (down_m[f_m[w]] >> f_m[v]) & 1
    assert is_minimal_system(n_m, down_m, f_m)
    # Check Example 11.7 falsification of (op=>oq)=>o(p=>q)
    p_ex = (1 << 2) | (1 << 3)
    q_ex = 1 << 2
    op = sem_preimage(n_m, f_m, p_ex)
    oq = sem_preimage(n_m, f_m, q_ex)
    lhs_ex = sem_impl(n_m, down_m, op, oq)
    rhs_ex = sem_preimage(n_m, f_m, sem_impl(n_m, down_m, p_ex, q_ex))
    fs_val = sem_impl(n_m, down_m, lhs_ex, rhs_ex)
    assert ((fs_val >> 1) & 1) == 0, "v must falsify (op=>oq)=>o(p=>q)"
    # Verify Lemma 3.2 on ALL open valuations of m
    opens_m = downsets_of(n_m, down_m)
    nonempty_m = [u for u in opens_m if u != 0]
    for u in opens_m:
        assert sem_diamond(n_m, f_m, u) == sem_exists(n_m, u)
        box_u = sem_box(n_m, down_m, f_m, u)
        assert box_u == (u & sem_preimage(n_m, f_m, box_u))
        if box_u != 0:
            for o in nonempty_m:
                assert (box_u & o) != 0

    print(
        f"[OK] Suite 3: Minimal Box-Fixed-Point & Density verified on "
        f"{checked_min_models} minimal models (n=1..3) and Fig. 7 system m ({len(opens_m)} opens)"
    )


# ---------------------------------------------------------------------------
# Suite 4: Quasimodel m_max-leaf unwinding & Example 5.6 contrast
# ---------------------------------------------------------------------------

def verify_suite4_quasimodel_unwinding():
    """Verify Lemmas 3.3-3.5 on the 3-world irrational-rotation quasimodel Q,
    and contrast with Example 5.6's non-minimal quasimodel.
    """
    # Part A: Concrete 3-world Sigma-quasimodel Q arising from minimal (S^1, R_alpha)
    # with [[p]] = S^1 \ {0}, [[q]] = S^1 \ {1/2}, and Sigma = {p, q, Box p, Box q, Dia p, p=>q, q=>p}.
    # Types on S^1:
    #   w_pq (idx 0, m_max): {p, q, Dia p, p=>q, q=>p}  (points in S^1 \ {0, 1/2})
    #   w_q  (idx 1):        {q, Dia p, p=>q}           (point 0; defect q=>p revoked by w_pq? No, q in w_q, p not in w_q -> not a defect, just false!)
    #   w_p  (idx 2):        {p, Dia p, q=>p}           (point 1/2)
    # Partial order <=_Q (down-set): w_pq <= w_q and w_pq <= w_p; w_pq is a leaf!
    # Sensible relation S_Q from (S^1, R_alpha):
    #   w_pq S w_pq (generic), w_pq S w_q (from -alpha -> 0), w_pq S w_p (from 1/2 - alpha -> 1/2),
    #   w_q S w_pq (from 0 -> alpha), w_p S w_pq (from 1/2 -> 1/2 + alpha).
    # Note Box p = Box q = empty, Dia p = full!
    down_q = (
        1 << 0,              # w_pq (leaf m_max)
        (1 << 0) | (1 << 1), # w_q
        (1 << 0) | (1 << 2), # w_p
    )
    labels = (
        frozenset({"p", "q", "Dia_p", "p=>q", "q=>p"}),
        frozenset({"q", "Dia_p", "p=>q"}),
        frozenset({"p", "Dia_p", "q=>p"}),
    )
    s_rel = {
        (0, 0), (0, 1), (0, 2),
        (1, 0),
        (2, 0),
    }

    # Check continuity of labels (v <= w => label[w] subset label[v])
    for w in range(3):
        for v in range(3):
            if (down_q[w] >> v) & 1:
                assert labels[w].issubset(labels[v])

    # Check forward confluence of S_Q
    for (w0, w1) in s_rel:
        for v0 in range(3):
            if (down_q[w0] >> v0) & 1:
                found = False
                for v1 in range(3):
                    if ((down_q[w1] >> v1) & 1) and ((v0, v1) in s_rel):
                        found = True
                        break
                assert found, f"Forward confluence failed at v0={v0} <= w0={w0} S w1={w1}"

    # Check Box-sensibility and Dia-sensibility on every pair in S_Q
    for (u, v) in s_rel:
        # Box p in u <=> p in u and Box p in v (both sides False here)
        assert ("Box_p" in labels[u]) == (("p" in labels[u]) and ("Box_p" in labels[v]))
        assert ("Box_q" in labels[u]) == (("q" in labels[u]) and ("Box_q" in labels[v]))
        # Dia p in u <=> p in u or Dia p in v
        assert ("Dia_p" in labels[u]) == (("p" in labels[u]) or ("Dia_p" in labels[v]))

    # Verify m_max = 0 is a leaf and universally reachable
    assert down_q[0] == (1 << 0)
    # Build witness loop L = (0, 1, 0, 2, 0) of length P = 4:
    # visits w_q (1, p false, witnesses Box p = empty), w_p (2, q false, witnesses Box q = empty),
    # and w_pq (0, p true, witnesses Dia p = full).
    loop = (0, 1, 0, 2, 0)
    P = 4
    for i in range(P):
        assert (loop[i], loop[i + 1]) in s_rel
    assert any("p" not in labels[u] for u in loop[:P])
    assert any("q" not in labels[u] for u in loop[:P])
    assert any("p" in labels[u] for u in loop[:P])

    # Build the exact finite-prefix family of ultimately L-periodic paths with prefix length r <= 2
    # (every path represented by its prefix up to r=2 followed by L^omega, canonicalized to length 6 = 2 + P).
    def extend_with_loop(prefix):
        # prefix ends at 0 (m_max)
        r = len(prefix) - 1
        seq = list(prefix[:-1])
        while len(seq) < 2 + P:
            idx = len(seq) - r
            # reduce idx mod P using subtraction
            while idx >= P:
                idx = idx - P
            seq.append(loop[idx])
        return tuple(seq)

    # Generate all valid S_Q-paths of length <= 2 ending at 0
    prefixes = [(0,)]
    for w0 in range(3):
        if (w0, 0) in s_rel:
            prefixes.append((w0, 0))
        for w1 in range(3):
            if (w0, w1) in s_rel and (w1, 0) in s_rel:
                prefixes.append((w0, w1, 0))
    paths = sorted({extend_with_loop(pr) for pr in prefixes})

    # Verify Down-Shadow Lemma on all generated paths: for every w in paths and v0 <= w[0],
    # build down-shadow collapsing at first index r with w[r] == 0 (m_max)!
    path_set = set(paths)
    for w in paths:
        r = 0
        while w[r] != 0:
            r = r + 1
        for v0 in range(3):
            if not ((down_q[w[0]] >> v0) & 1):
                continue
            # Build (v0, ..., vr) by forward confluence
            v_pref = [v0]
            for i in range(r):
                cand = None
                for nxt in range(3):
                    if ((down_q[w[i + 1]] >> nxt) & 1) and ((v_pref[-1], nxt) in s_rel):
                        cand = nxt
                        break
                assert cand is not None
                v_pref.append(cand)
            # Leaf collapse at m_max!
            assert v_pref[r] == 0 == w[r], "Leaf collapse at m_max failed!"
            v_full = tuple(v_pref) + w[r + 1:]
            assert v_full in path_set
            for i in range(len(w)):
                assert (down_q[w[i]] >> v_full[i]) & 1

    # Part B: Contrast with Example 5.6 (Fig. 2, p. 14) non-minimal quasimodel:
    # Worlds: u=0, v=1, w=2; order v <= u (and w isolated); S = {(u,u), (v,v), (v,w), (w,w)}.
    # Labels: u has NO Dia_p, v HAS Dia_p, w HAS p and Dia_p.
    # On realizing path (u, u, u, ...), v <= u has NO down-shadow realizing path!
    down_ex = (
        (1 << 0) | (1 << 1),  # u: {u, v}
        1 << 1,               # v: {v}
        1 << 2,               # w: {w}
    )
    s_ex = {(0, 0), (1, 1), (1, 2), (2, 2)}
    # Any infinite path v_i <= u must have v_i in {u, v} for all i;
    # starting at v_0 = v (1), the only S-successor in {u, v} is v itself,
    # which NEVER visits w (2), so NO realizing down-shadow path exists!
    reachable_under_u = set()
    frontier = [1]
    while frontier:
        cur = frontier.pop()
        if cur in reachable_under_u:
            continue
        reachable_under_u.add(cur)
        for nxt in range(3):
            if ((down_ex[0] >> nxt) & 1) and ((cur, nxt) in s_ex):
                frontier.append(nxt)
    assert 2 not in reachable_under_u, "Example 5.6 must block realizing down-shadow under (u,u,...)"

    print(
        f"[OK] Suite 4: Irrational-rotation quasimodel Q ({len(paths)} unwound paths) "
        f"m_max leaf collapse & Example 5.6 non-minimal contrast verified"
    )


def main():
    ast_self_audit(__file__)
    print("[OK] AST self-audit passed")
    verify_suite1_countermodel()
    verify_suite2_alexandroff_phi36()
    verify_suite3_minimal_box_lemmas()
    verify_suite4_quasimodel_unwinding()
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
