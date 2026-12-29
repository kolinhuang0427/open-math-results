import ast
import heapq
import itertools
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "heapq", "itertools", "sys"}
    allowed_binops = {"Add", "Sub", "Mult", "FloorDiv", "Mod"}
    allowed_augops = {"Add", "Sub", "Mult"}
    allowed_unops = {"USub", "Not"}
    banned_names = {
        "float",
        "complex",
        "round",
        "pow",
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
        "Decimal",
        "Fraction",
        "random",
        "math",
    }
    opens = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes += 1
        if isinstance(nd, ast.Import):
            for alias in nd.names:
                assert alias.name in allowed_imports, f"banned import {alias.name}"
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("banned ImportFrom")
        elif isinstance(nd, ast.Constant):
            assert type(nd.value).__name__ not in ("float", "complex"), f"banned literal {nd.value!r}"
        elif isinstance(nd, ast.BinOp):
            assert type(nd.op).__name__ in allowed_binops, f"banned binop {type(nd.op).__name__}"
        elif isinstance(nd, ast.AugAssign):
            assert type(nd.op).__name__ in allowed_augops, f"banned augop {type(nd.op).__name__}"
        elif isinstance(nd, ast.UnaryOp):
            assert type(nd.op).__name__ in allowed_unops, f"banned unop {type(nd.op).__name__}"
        elif isinstance(nd, ast.Name):
            if nd.id == "open":
                opens += 1
            elif nd.id in banned_names:
                raise AssertionError(f"banned name {nd.id}")
    assert opens == 1, f"expected 1 open call, got {opens}"
    return nodes


def int_gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def int_lcm(a, b):
    return (a // int_gcd(a, b)) * b


def int_pow(base, exp):
    res = 1
    for _ in range(exp):
        res *= base
    return res


def ceil_log2_ratio(num, den):
    # Returns smallest integer k >= 0 with num <= den * 2^k (for num >= den >= 1).
    assert num >= den >= 1
    k = 0
    rhs = den
    while num > rhs:
        rhs *= 2
        k += 1
    return k


def floor_log2_ratio(num, den):
    # Returns largest integer k >= 0 with den * 2^k <= num (for num >= den >= 1).
    assert num >= den >= 1
    k = 0
    lhs = den
    while lhs * 2 <= num:
        lhs *= 2
        k += 1
    return k


def dijkstra_all(n, adj, src, inf):
    dist = [inf] * n
    dist[src] = 0
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def check_simple_connected_pos(n, edges):
    assert n >= 1
    seen = set()
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        assert 0 <= u < n and 0 <= v < n and u != v, f"bad edge {(u, v, w)}"
        assert isinstance(w, int) and w > 0, f"non-positive weight {w}"
        key = (u, v) if u < v else (v, u)
        assert key not in seen, f"parallel edge {key}"
        seen.add(key)
        adj[u].append((v, w))
        adj[v].append((u, w))
    # BFS connectivity
    vis = [False] * n
    vis[0] = True
    stack = [0]
    while stack:
        u = stack.pop()
        for v, _ in adj[u]:
            if not vis[v]:
                vis[v] = True
                stack.append(v)
    assert all(vis), "graph is disconnected"
    return adj


def preprocess_ov(A, B):
    # Exact Theorem 1 Step 2 preprocessing:
    # 1. Drop coordinates all-0 in A or all-0 in B; if none remain, return ("YES", None, None).
    # 2. If any restricted vector in A' or B' is all-0, return ("YES", None, None).
    # 3. Otherwise return (None, A', B').
    d = len(A[0])
    active = [ell for ell in range(d) if any(a[ell] == 1 for a in A) and any(b[ell] == 1 for b in B)]
    if not active:
        return "YES", None, None
    A2 = [[a[ell] for ell in active] for a in A]
    B2 = [[b[ell] for ell in active] for b in B]
    if any(sum(a) == 0 for a in A2) or any(sum(b) == 0 for b in B2):
        return "YES", None, None
    assert len(A2) == len(A) and len(B2) == len(B)
    assert all(sum(a) >= 1 for a in A2) and all(sum(b) >= 1 for b in B2)
    assert all(any(a[ell] == 1 for a in A2) and any(b[ell] == 1 for b in B2) for ell in range(len(active)))
    return None, A2, B2


def preprocess_hs(A, B):
    # Exact Theorem 2 preprocessing:
    # 1. Drop coordinates all-0 in A or all-0 in B; if none remain, return ("NO", None, None).
    # 2. If any restricted vector b_j' is all-0, return ("NO", None, None).
    # 3. Drop restricted vectors a_i' that are all-0; if none remain, return ("NO", None, None).
    # 4. Otherwise return (None, A', B').
    d = len(A[0])
    active = [ell for ell in range(d) if any(a[ell] == 1 for a in A) and any(b[ell] == 1 for b in B)]
    if not active:
        return "NO", None, None
    A2 = [[a[ell] for ell in active] for a in A]
    B2 = [[b[ell] for ell in active] for b in B]
    if any(sum(b) == 0 for b in B2):
        return "NO", None, None
    A3 = [a for a in A2 if sum(a) >= 1]
    if not A3:
        return "NO", None, None
    assert 1 <= len(A3) <= len(A) and len(B2) == len(B)
    assert all(sum(a) >= 1 for a in A3) and all(sum(b) >= 1 for b in B2)
    assert all(any(a[ell] == 1 for a in A3) and any(b[ell] == 1 for b in B2) for ell in range(len(active)))
    return None, A3, B2


def has_orthogonal_pair(A, B):
    for a in A:
        for b in B:
            dot = 0
            for x, y in zip(a, b):
                dot += x * y
            if dot == 0:
                return True
    return False


def has_hitting_vector(A, B):
    for a in A:
        ok = True
        for b in B:
            dot = 0
            for x, y in zip(a, b):
                dot += x * y
            if dot == 0:
                ok = False
                break
        if ok:
            return True
    return False


def orth_count(a, B):
    cnt = 0
    for b in B:
        dot = 0
        for x, y in zip(a, b):
            dot += x * y
        if dot == 0:
            cnt += 1
    return cnt


def ov_params(alpha_num, alpha_den, beta_num, beta_den, a_num=1, a_den=4, b_num=1, b_den=2):
    # Choose exact integer Delta so all rational edge weights are positive integers.
    # Requires 0 < beta < a < b, alpha >= max(2a, 1), and beta < (2/5)*alpha.
    assert beta_num * a_den < a_num * beta_den
    assert a_num * b_den < b_num * a_den
    assert alpha_num * a_den >= 2 * a_num * alpha_den
    assert alpha_num >= alpha_den
    assert 5 * beta_num * alpha_den < 2 * alpha_num * beta_den

    # Pick mu = (a - beta)/2; s = a - mu/2 (or s = 7/32 * Delta when beta <= a/2).
    # Multiply by a clean common denominator.
    base = 1280 * alpha_den * beta_den * a_den * b_den
    delta = base
    r_in = (delta * beta_num) // beta_den
    r_out = (delta * alpha_num) // alpha_den
    a_d = (delta * a_num) // a_den
    b_d = (delta * b_num) // b_den
    assert r_in * beta_den == delta * beta_num
    assert r_out * alpha_den == delta * alpha_num
    assert a_d * a_den == delta * a_num
    assert b_d * b_den == delta * b_num

    if 2 * r_in <= a_d:
        eps1 = r_in // 4
        s = (7 * a_d) // 8
        eps2 = s - eps1
    else:
        mu = (a_d - r_in) // 2
        cand1 = r_in // 4
        cand2 = mu // 2
        eps1 = cand1 if cand1 < cand2 else cand2
        s = a_d - (mu // 2)
        eps2 = s - eps1
    eps_in = r_in // 8
    eps_out = r_out - (s // 2)
    w_hk_pen = (3 * r_out) // 5
    w_hk_k0 = (2 * r_out) // 5
    w0 = r_out // 2
    assert 2 * (s // 2) == s
    assert 5 * w_hk_pen == 3 * r_out
    assert 5 * w_hk_k0 == 2 * r_out
    assert 2 * w0 == r_out

    eta = min(eps1, eps_in, s // 2, w_hk_k0 - r_in, a_d - r_in) // 3
    assert eta >= 1
    w = w0 - eta
    w_hk_k = w_hk_k0 - eta
    assert w > r_in and w_hk_k > r_in and eps2 > r_in and s > r_in and s < a_d and 2 * s > a_d
    assert 2 * eps1 < r_in and 2 * eps_in < r_in
    return {
        "delta": delta,
        "r_in": r_in,
        "r_out": r_out,
        "a_d": a_d,
        "b_d": b_d,
        "eps1": eps1,
        "eps2": eps2,
        "s": s,
        "eps_in": eps_in,
        "eps_out": eps_out,
        "w_hk_pen": w_hk_pen,
        "w_hk_k": w_hk_k,
        "w": w,
        "eta": eta,
    }


def build_ov_graph(A, B, d_orig, par, compressed=False, s_a=0, s_out_override=None, m_pen_mult=100):
    # Returns (n, edges, mult, tags) where if compressed=True, each twin block (Ip, Op, OA, K)
    # is represented by 2 twin vertices (1 + (size-1)) so pairwise twin distances are preserved exactly.
    N = len(A)
    dp = len(A[0])
    s_in = 2 * N + 1
    s_out = (5 * N + dp + 4) if s_out_override is None else s_out_override
    m_pen = m_pen_mult * (N + d_orig) + 2 * N * d_orig
    assert s_in >= 2 and s_out >= 2 and m_pen >= 2
    if s_a > 0:
        assert s_a >= 1

    mult = []
    tags = []

    def add_v(tag, m=1):
        idx = len(mult)
        mult.append(m)
        tags.append(tag)
        return idx

    A_idx = [add_v(("A", i)) for i in range(N)]
    C_idx = [add_v(("C", ell)) for ell in range(dp)]
    B_idx = [add_v(("B", j)) for j in range(N)]
    hA = add_v(("hA", 0))
    p = add_v(("p", 0))
    q = add_v(("q", 0))
    hK = add_v(("hK", 0))

    if compressed:
        Ip_idx = [add_v(("Ip", 0), 1), add_v(("Ip", 1), s_in - 1)]
        Op_idx = [add_v(("Op", 0), 1), add_v(("Op", 1), s_out - 1)]
        if s_a == 0:
            OA_idx = []
        elif s_a == 1:
            OA_idx = [add_v(("OA", 0), 1)]
        else:
            OA_idx = [add_v(("OA", 0), 1), add_v(("OA", 1), s_a - 1)]
        K_idx = [add_v(("K", 0), 1), add_v(("K", 1), m_pen - 1)]
    else:
        Ip_idx = [add_v(("Ip", t)) for t in range(s_in)]
        Op_idx = [add_v(("Op", t)) for t in range(s_out)]
        OA_idx = [add_v(("OA", t)) for t in range(s_a)]
        K_idx = [add_v(("K", t)) for t in range(m_pen)]

    edges = []
    for i in range(N):
        edges.append((hA, A_idx[i], par["eps1"]))
        for ell in range(dp):
            if A[i][ell] == 1:
                edges.append((A_idx[i], C_idx[ell], par["w"]))
    for j in range(N):
        for ell in range(dp):
            if B[j][ell] == 1:
                edges.append((C_idx[ell], B_idx[j], par["w"]))
    edges.append((hA, p, par["eps2"]))
    edges.append((p, q, par["s"]))
    for u in Ip_idx:
        edges.append((p, u, par["eps_in"]))
    for u in Op_idx:
        edges.append((p, u, par["eps_out"]))
    w_oa = par["r_out"] - par["eps1"] - par["eta"]
    for u in OA_idx:
        edges.append((hA, u, w_oa))

    s_pen = [hA, q] + C_idx + B_idx + Ip_idx + Op_idx + OA_idx
    for v in s_pen:
        edges.append((v, hK, par["w_hk_pen"]))
    for u in K_idx:
        edges.append((hK, u, par["w_hk_k"]))

    return len(mult), edges, mult, tags, {"A": A_idx, "C": C_idx, "B": B_idx, "hA": hA, "p": p, "q": q, "hK": hK, "Ip": Ip_idx, "Op": Op_idx, "OA": OA_idx, "K": K_idx, "m_pen": m_pen}


def verify_ov_instance(A, B, d_orig, par, compressed=False, check_coarse=False):
    n, edges, mult, tags, ids = build_ov_graph(A, B, d_orig, par, compressed=compressed)
    adj = check_simple_connected_pos(n, edges)
    N = len(A)
    dp = len(A[0])
    total_n = sum(mult)
    assert total_n == 109 * N + 2 * N * d_orig + 100 * d_orig + 2 * dp + 9
    if not compressed:
        assert n == total_n
        assert n - 1 <= len(edges) <= 2 * n

    inf = 100 * par["r_out"]
    r_in = par["r_in"]
    r_out = par["r_out"]
    a_d = par["a_d"]
    b_d = par["b_d"]

    # Compute exact all-pairs distances (for full graphs, all vertices; for compressed, all rep vertices).
    # For speed on uncompressed graphs, twin vertices in Ip/Op/K are symmetric, so we still check ALL vertices
    # for small graphs? Actually check all n <= 600 or check all unique-role vertices.
    # For full unrolled graphs here n <= 500, checking every vertex takes ~0.05s total!
    # Check only centers u with mult[u] == 1 (every twin class has a representative with mult == 1;
    # when compressed=False, mult[u] == 1 for ALL u, so every single vertex is checked).
    centers = [u for u in range(n) if mult[u] == 1]
    bin_sz = {}
    bout_sz = {}
    diam = 0
    for u in centers:
        dist = dijkstra_all(n, adj, u, inf)
        ci = 0
        co = 0
        for v in range(n):
            dv = dist[v]
            assert dv < inf
            assert dv != r_in and dv != r_out, f"boundary hit {tags[u]}-{tags[v]}: {dv}"
            if dv <= r_in:
                ci += mult[v]
            if dv <= r_out:
                co += mult[v]
            if dv > diam:
                diam = dv
        bin_sz[u] = ci
        bout_sz[u] = co
        assert ci >= 1 and co >= ci

    assert diam > par["delta"]

    # Check exact formulas for A and p
    for i, ai in enumerate(ids["A"]):
        oc = orth_count(A[i], B)
        assert bin_sz[ai] == N + 1, f"A bin {bin_sz[ai]}"
        assert bout_sz[ai] == 4 * N + dp + 5 - oc, f"A bout {bout_sz[ai]} vs {4*N+dp+5-oc}"
        assert bout_sz[ai] > 3 * bin_sz[ai]

    p = ids["p"]
    q = ids["q"]
    assert bin_sz[p] == 2 * (N + 1)
    assert bout_sz[p] == 8 * N + 2 * dp + 9

    # Check exact argmin of chi = bout / bin via cross multiplication
    best_num = bout_sz[centers[0]]
    best_den = bin_sz[centers[0]]
    for u in centers[1:]:
        lhs = bout_sz[u] * best_den
        rhs = best_num * bin_sz[u]
        if lhs < rhs:
            best_num = bout_sz[u]
            best_den = bin_sz[u]
    argmins = [u for u in centers if bout_sz[u] * best_den == best_num * bin_sz[u]]

    yes = has_orthogonal_pair(A, B)
    if yes:
        assert all(tags[u][0] == "A" for u in argmins), f"YES argmins={[(tags[u], bout_sz[u], bin_sz[u]) for u in argmins]}"
    else:
        assert argmins == [p], f"NO argmins={[tags[u] for u in argmins]}"

    # Check every non-(A u {p}) vertex has chi >= 25 and > chi(p)
    for u in centers:
        if tags[u][0] not in ("A", "p"):
            assert bout_sz[u] >= 25 * bin_sz[u]
            assert bout_sz[u] * bin_sz[p] > bout_sz[p] * bin_sz[u]

    # Check step-1 distances between A, p, q
    dp_dist = dijkstra_all(n, adj, p, inf)
    assert dp_dist[q] == par["s"] < a_d
    for ai in ids["A"]:
        da_dist = dijkstra_all(n, adj, ai, inf)
        assert da_dist[p] == par["s"] < a_d
        assert da_dist[q] == 2 * par["s"] > a_d
        assert da_dist[p] != a_d and da_dist[q] != a_d and da_dist[q] != b_d

    if check_coarse:
        # S_core = A u {hA, p, q} u Ip
        core = set(ids["A"] + [ids["hA"], p, q] + ids["Ip"])
        core_diam = 0
        min_sep = inf
        for u in core:
            du = dijkstra_all(n, adj, u, inf)
            for v in range(n):
                if v in core:
                    if du[v] > core_diam:
                        core_diam = du[v]
                else:
                    if du[v] < min_sep:
                        min_sep = du[v]
        # For dbar in [2*delta, (2/5)*r_out], need core_diam < dbar/4 and min_sep > dbar.
        assert core_diam == 2 * par["s"]
        assert 4 * core_diam < 2 * par["delta"]
        assert 5 * min_sep > 2 * par["r_out"]
    return total_n, len(edges), yes, [bin_sz[u] for u in ids["A"] + [p]], [bout_sz[u] for u in ids["A"] + [p]]


def verify_dyadic_corollary():
    par = ov_params(8, 1, 1, 8)
    inf = 100 * par["r_out"]
    cases = [
        ("NO", [[1, 1], [1, 0], [1, 1]], [[1, 0], [1, 1], [1, 0]]),
        ("YES1", [[1, 0], [1, 1], [1, 1]], [[0, 1], [1, 0], [1, 1]]),
        ("YES2", [[1, 0], [0, 1], [1, 1]], [[0, 1], [1, 0], [1, 1]]),
    ]
    ceil_funcs = [
        (lambda co, ci: ceil_log2_ratio(co, ci), 3, 4),
        (lambda co, ci: (co + ci - 1) // ci, 8, 9),
        (lambda co, ci: int_pow(2, ceil_log2_ratio(co, ci)), 8, 16),
    ]
    floor_funcs = [
        (lambda co, ci: floor_log2_ratio(co, ci), 2, 3),
        (lambda co, ci: co // ci, 7, 8),
        (lambda co, ci: int_pow(2, floor_log2_ratio(co, ci)), 4, 8),
    ]

    def eval_ratios(A, B, s_a, s_out):
        dp = len(A[0])
        n, edges, mult, tags, _ = build_ov_graph(
            A, B, dp, par, compressed=True, s_a=s_a, s_out_override=s_out, m_pen_mult=120
        )
        adj = check_simple_connected_pos(n, edges)
        ratios = {}
        for u in range(n):
            if mult[u] != 1:
                continue
            dist = dijkstra_all(n, adj, u, inf)
            assert all(dist[v] != par["r_in"] and dist[v] != par["r_out"] for v in range(n))
            ci = sum(mult[v] for v in range(n) if dist[v] < par["r_in"])
            co = sum(mult[v] for v in range(n) if dist[v] < par["r_out"])
            ratios[u] = (co, ci)
        return ratios, tags

    checked = 0
    for label, A, B in cases:
        N = len(A)
        dp = len(A[0])
        configs = [
            (ceil_funcs, 4 * N - dp + 4, 13 * N - dp + 11, 13 * N - dp + 12),
            (floor_funcs, 4 * N - dp + 3, 13 * N - dp + 10, 13 * N - dp + 11),
        ]
        for funcs, s_a, s_out_u, s_out_id in configs:
            ratios_u, tags_u = eval_ratios(A, B, s_a, s_out_u)
            ratios_id, tags_id = eval_ratios(A, B, s_a, s_out_id)
            for fn, lo_val, hi_val in funcs:
                # (a) uniform tie-breaking
                fv_u = {u: fn(co, ci) for u, (co, ci) in ratios_u.items()}
                for u, val in fv_u.items():
                    if tags_u[u][0] not in ("A", "p"):
                        assert val > hi_val
                mn_u = min(fv_u.values())
                mins_u = [tags_u[u] for u in fv_u if fv_u[u] == mn_u]
                assert mn_u == lo_val
                if label == "NO":
                    assert mins_u == [("p", 0)]
                elif label == "YES1":
                    assert mins_u == [("A", 0), ("p", 0)]
                else:
                    assert mins_u == [("A", 0), ("A", 1), ("p", 0)]
                checked += 1
                # (b) ID tie-breaking (p has smallest/largest index)
                fv_id = {u: fn(co, ci) for u, (co, ci) in ratios_id.items()}
                for u, val in fv_id.items():
                    if tags_id[u][0] not in ("A", "p"):
                        assert val > hi_val
                mn_id = min(fv_id.values())
                mins_id = [tags_id[u] for u in fv_id if fv_id[u] == mn_id]
                if label == "NO":
                    assert mn_id == hi_val and ("p", 0) in mins_id and all(t[0] in ("A", "p") for t in mins_id)
                else:
                    assert mn_id == lo_val and all(t[0] == "A" for t in mins_id)
                checked += 1
    return checked


def verify_preprocessing_e2e():
    par_ov = ov_params(8, 1, 1, 8)
    par_hs = hs_params(1, 8)
    # Explicit audit-1 regressions (B1 and N1)
    dec_hs_b1, _, _ = preprocess_hs([[1, 0], [1, 0]], [[1, 0], [0, 1]])
    assert dec_hs_b1 == "NO"
    dec_ov_n1, _, _ = preprocess_ov([[1, 0], [0, 1]], [[1, 0], [1, 0]])
    assert dec_ov_n1 == "YES"
    dec_hs_n1, A_n1, B_n1 = preprocess_hs([[1, 0], [0, 1]], [[1, 0], [1, 0]])
    assert dec_hs_n1 is None and A_n1 == [[1]] and B_n1 == [[1], [1]]
    _, _, yes_n1 = verify_hs_instance(A_n1, B_n1, 2, 2, par_hs, compressed=False)
    assert yes_n1 is True
    # All unconstrained binary instances for (N, d) in {(1,1), (1,2), (2,1), (2,2)}
    checked = 0
    for N, d in ((1, 1), (1, 2), (2, 1), (2, 2)):
        all_vecs = [list(v) for v in itertools.product((0, 1), repeat=d)]
        for A in itertools.combinations_with_replacement(all_vecs, N):
            for B in itertools.combinations_with_replacement(all_vecs, N):
                raw_ov = has_orthogonal_pair(A, B)
                dec, A2, B2 = preprocess_ov(A, B)
                if dec is not None:
                    assert dec == "YES" and raw_ov is True
                else:
                    _, _, yes_ov, _, _ = verify_ov_instance(A2, B2, d, par_ov, compressed=True)
                    assert yes_ov == raw_ov
                raw_hs = has_hitting_vector(A, B)
                dec2, Ah, Bh = preprocess_hs(A, B)
                if dec2 is not None:
                    assert dec2 == "NO" and raw_hs is False
                else:
                    _, _, yes_hs = verify_hs_instance(Ah, Bh, N, d, par_hs, compressed=True)
                    assert yes_hs == raw_hs
                checked += 1
    return checked


def hs_params(beta_num, beta_den, a_num=1, a_den=4, b_num=1, b_den=2):
    assert beta_num * a_den < a_num * beta_den
    assert a_num * b_den < b_num * a_den
    delta = 1280 * beta_den * a_den * b_den
    r_in = (delta * beta_num) // beta_den
    a_d = (delta * a_num) // a_den
    b_d = (delta * b_num) // b_den
    if 2 * r_in <= a_d:
        eps1 = r_in // 4
        s = (7 * a_d) // 8
        eps2 = s - eps1
    else:
        mu = (a_d - r_in) // 2
        eps1 = min(r_in // 4, mu // 2)
        s = a_d - (mu // 2)
        eps2 = s - eps1
    eta = min(eps1, r_in // 10, eps2 - r_in, a_d - s) // 3
    assert eta >= 1
    w = (r_in // 2) - eta
    eps_L = r_in - eps1 - eta
    assert 2 * w < r_in and 2 * eps1 + w < r_in and 2 * eps1 + 2 * w > r_in
    assert eps_L + eps1 < r_in and 2 * eps_L > r_in
    assert eps2 > r_in and s > r_in and s < a_d and 2 * s > a_d
    return {
        "delta": delta,
        "r_in": r_in,
        "a_d": a_d,
        "b_d": b_d,
        "eps1": eps1,
        "eps2": eps2,
        "s": s,
        "eps_L": eps_L,
        "w": w,
        "eta": eta,
    }


def verify_hs_instance(A, B, N_orig, d_orig, par, compressed=False):
    n_a = len(A)
    n_b = len(B)
    dp = len(A[0])
    s_L = 5 * N_orig
    M = s_L + n_a + 2 * n_b + dp + 1
    s_p = M - 2
    tail_len = max(16, 3 * N_orig * d_orig)

    mult = []
    tags = []

    def add_v(tag, m=1):
        idx = len(mult)
        mult.append(m)
        tags.append(tag)
        return idx

    A_idx = [add_v(("A", i)) for i in range(n_a)]
    C_idx = [add_v(("C", ell)) for ell in range(dp)]
    B1_idx = [add_v(("B1", j)) for j in range(n_b)]
    B2_idx = [add_v(("B2", j)) for j in range(n_b)]
    hA = add_v(("hA", 0))
    p = add_v(("p", 0))
    q = add_v(("q", 0))
    if compressed:
        L_idx = [add_v(("L", 0), 1), add_v(("L", 1), s_L - 1)]
        Lp_idx = [add_v(("Lp", 0), 1), add_v(("Lp", 1), s_p - 1)]
        z_idx = [add_v(("Z", 0), 1), add_v(("Z", 1), 1), add_v(("Z", 2), tail_len - 2)]
    else:
        L_idx = [add_v(("L", t)) for t in range(s_L)]
        Lp_idx = [add_v(("Lp", t)) for t in range(s_p)]
        z_idx = [add_v(("Z", t)) for t in range(tail_len)]

    edges = []
    for i in range(n_a):
        edges.append((hA, A_idx[i], par["eps1"]))
        for ell in range(dp):
            if A[i][ell] == 1:
                edges.append((A_idx[i], C_idx[ell], par["w"]))
    for j in range(n_b):
        for ell in range(dp):
            if B[j][ell] == 1:
                edges.append((C_idx[ell], B1_idx[j], par["w"]))
                edges.append((C_idx[ell], B2_idx[j], par["w"]))
    for u in L_idx:
        edges.append((hA, u, par["eps_L"]))
    edges.append((hA, p, par["eps2"]))
    edges.append((p, q, par["s"]))
    w_lp = (3 * par["r_in"]) // 4 - par["eta"]
    for u in Lp_idx:
        edges.append((p, u, w_lp))
    prev = q
    for z in z_idx:
        edges.append((prev, z, par["s"]))
        prev = z

    n = len(mult)
    adj = check_simple_connected_pos(n, edges)
    total_n = sum(mult)
    assert total_n == 2 * M + tail_len
    if not compressed:
        assert n == total_n
        assert n - 1 <= len(edges) <= 2 * n

    inf = 10 * (total_n + 5) * par["delta"]
    r_in = par["r_in"]
    centers = [u for u in range(n) if mult[u] == 1]
    bin_sz = {}
    diam = 0
    for u in centers:
        dist = dijkstra_all(n, adj, u, inf)
        ci = 0
        for v in range(n):
            dv = dist[v]
            assert dv != r_in
            if dv <= r_in:
                ci += mult[v]
            if dv > diam:
                diam = dv
        bin_sz[u] = ci
    if not compressed:
        assert diam > par["delta"]

    for i, ai in enumerate(A_idx):
        oc = orth_count(A[i], B)
        assert bin_sz[ai] == M - 2 * oc
    assert bin_sz[p] == M - 1
    for u in centers:
        if tags[u][0] not in ("A", "p"):
            assert bin_sz[u] <= M - 2

    mx = max(bin_sz.values())
    argmaxs = [u for u in centers if bin_sz[u] == mx]
    yes = has_hitting_vector(A, B)
    if yes:
        assert mx == M and all(tags[u][0] == "A" for u in argmaxs)
        # chi(a_i*) = total_n / M >= 2
        assert total_n >= 2 * M
    else:
        assert mx == M - 1 and argmaxs == [p]

    dp_dist = dijkstra_all(n, adj, p, inf)
    assert dp_dist[q] == par["s"] < par["a_d"]
    for ai in A_idx:
        da = dijkstra_all(n, adj, ai, inf)
        assert da[p] == par["s"] < par["a_d"]
        assert da[q] == 2 * par["s"] > par["a_d"]
    return total_n, len(edges), yes


def verify_tail_bounds():
    # (1) Canonical truncated exponential for chi > 3 at theta = 7/16:
    # (3^(-3/2) - 3^(-2)) / (1 - 3^(-2)) = (sqrt(3) - 1) / 8 < 1/10 iff sqrt(3) < 9/5 iff 75 < 81.
    assert 3 * 5 * 5 == 75 < 81 == 9 * 9
    # Also chi > 3 => chi^2 > 9 > 8 = 2^3 => ceil(2 log_2 chi) >= 4.
    assert 3 * 3 == 9 > 8 == int_pow(2, 3)
    # (2) Canonical truncated exponential for chi >= 2 at theta = 7/16:
    # (2^(-3/2) - 2^(-2)) / (1 - 2^(-2)) = (sqrt(2) - 1) / 3 < 1/7 iff sqrt(2) < 10/7 iff 98 < 100.
    assert 2 * 7 * 7 == 98 < 100 == 10 * 10
    # (3) TV gap check for tau_0 = 1/3:
    # 1 - 1/10 - 2/3 = 7/30 > 0; 1 - 1/8 - 2/3 = 5/24 > 0; 1 - 1/7 - 2/3 = 4/21 > 0; 1 - 1/4 - 2/3 = 1/12 > 0.
    assert 30 - 3 - 20 == 7 > 0
    assert 24 - 3 - 16 == 5 > 0
    assert 21 - 3 - 14 == 4 > 0
    assert 12 - 3 - 8 == 1 > 0
    # (4) Hoeffding constant: exp(-2 * t * (3g/8)^2) = exp(-9 t g^2 / 32); for t >= 8/g^2,
    # exponent <= -9/4, and e^9 > 2^9 = 512 > 81 = 3^4 => exp(-9/4) < 1/3.
    assert int_pow(2, 9) == 512 > 81 == int_pow(3, 4)
    # (5) Discrete geometric-bucket distribution on [1/4, 1/2] for L = 2..200:
    # Bucket h (1-indexed) has interval [1/4 + (h-1)/(4L), 1/4 + h/(4L)],
    # prob 2^(-h) for h < L, and prob 2^(-(L-1)) for h = L.
    # Exact probability of [7/16, 1/2] = [1/4 + 3/16, 1/4 + 1/4]:
    for L in range(2, 201):
        # Multiply intervals by 16*L; shifted by 1/4 gives [0, 4L], threshold T = 3L, bucket h = [4(h-1), 4h].
        T = 3 * L
        # Express total prob * 2^(L-1) * 4 as exact integer numerator over 4 * 2^(L-1)
        den = 4 * int_pow(2, L - 1)
        num = 0
        for h in range(1, L + 1):
            lo = 4 * (h - 1)
            hi = 4 * h
            w_h = int_pow(2, L - 1 - h) if h < L else 1
            if hi <= T:
                overlap = 0
            elif lo >= T:
                overlap = 4
            else:
                overlap = hi - T
            num += w_h * overlap
        if L >= 4:
            assert 8 * num <= den, f"L={L}: {num}/{den} > 1/8"
        else:
            assert 4 * num <= den, f"L={L}: {num}/{den} > 1/4"
    # (6) Algebraic bounds for all N in 1..200, d in 1..50:
    for N in range(1, 201):
        for d in range(1, 51):
            # Theorem 1: m <= 2n and chi(u) >= 25 and chi(u) > chi(a_i)
            for dp in (1, d):
                n1 = 109 * N + 2 * N * d + 100 * d + 2 * dp + 9
                m1_max = 2 * N * dp + 116 * N + 2 * N * d + 100 * d + 3 * dp + 14
                assert m1_max <= 2 * n1
            m_pen = 100 * (N + d) + 2 * N * d
            assert m_pen >= 25 * (2 * N + 2)
            assert m_pen * (N + 1) > (4 * N + d + 5) * (2 * N + 2)
            # Corollary 1 (dyadic): for N >= d, m <= 2n and chi(u) >= 30 > 16
            if N >= d:
                n_dy = 141 * N + 120 * d - d + 2 * N * d + 21
                m_dy_max = 4 * N * d + 160 * N + 120 * d + 38
                assert m_dy_max <= 2 * n_dy
                m_pen_dy = 120 * (N + d) + 2 * N * d
                assert m_pen_dy >= 30 * (2 * N + 2)
            # Theorem 2 (HS): m <= 2n for all n_a in 1..N, dp in 1..d
            tail = 3 * N * d if 3 * N * d > 16 else 16
            for dp in (1, d):
                for n_a in (1, N):
                    M_val = 5 * N + n_a + 2 * N + dp + 1
                    n2 = 2 * M_val + tail
                    m2_max = 3 * N * dp + n_a + 5 * N + 2 + (M_val - 2) + tail
                    assert m2_max <= 2 * n2
    return 199


def verify_problem2_metrics():
    # Delta = 8, rho_0(x, y) = 16, rho_e(u, v) = 1 (all other distinct = 16).
    # CKR radius R in [2, 4].
    checked_triples = 0
    checked_perms = 0
    for n in range(2, 9):
        rho0 = [[0 if i == j else 16 for j in range(n)] for i in range(n)]
        rhoe = [[0 if i == j else 16 for j in range(n)] for i in range(n)]
        rhoe[0][1] = 1
        rhoe[1][0] = 1
        for rho in (rho0, rhoe):
            for x in range(n):
                assert rho[x][x] == 0
                for y in range(n):
                    assert rho[x][y] == rho[y][x]
                    if x != y:
                        assert rho[x][y] > 0
                    for z in range(n):
                        assert rho[x][z] <= rho[x][y] + rho[y][z]
                        checked_triples += 1
        if n <= 6:
            for perm in itertools.permutations(range(n)):
                for R in (2, 3, 4):
                    # On rho0: all singletons
                    p0 = [0] * n
                    for idx, c in enumerate(perm, 1):
                        for y in range(n):
                            if p0[y] == 0 and rho0[y][c] <= R:
                                p0[y] = idx
                    assert len(set(p0)) == n
                    # On rhoe: {0, 1} merged, rest singletons
                    pe = [0] * n
                    for idx, c in enumerate(perm, 1):
                        for y in range(n):
                            if pe[y] == 0 and rhoe[y][c] <= R:
                                pe[y] = idx
                    assert pe[0] == pe[1] and len(set(pe)) == n - 1
                    checked_perms += 1
    # Check exact query bound for R in [2, 4] with rho_e(0, 1) = 2 (Delta/4) and other = 8 (Delta):
    # triangle inequality still holds on all triples for n = 2..8.
    for n in range(2, 9):
        rhoe2 = [[0 if i == j else 8 for j in range(n)] for i in range(n)]
        rhoe2[0][1] = 2
        rhoe2[1][0] = 2
        for x in range(n):
            for y in range(n):
                for z in range(n):
                    assert rhoe2[x][z] <= rhoe2[x][y] + rhoe2[y][z]
                    checked_triples += 1
    return checked_triples, checked_perms


def verify_slack_pruning():
    graphs = [
        # (n, edges)
        (4, [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 0, 3), (0, 2, 2)]),
        (5, [(0, 1, 2), (1, 2, 1), (2, 3, 3), (3, 4, 1), (1, 3, 2), (0, 4, 5)]),
        (5, [(0, 1, 1), (0, 2, 2), (0, 3, 1), (1, 4, 2), (2, 4, 1), (3, 4, 3)]),
    ]
    total_runs = 0
    for n, edges in graphs:
        adj = check_simple_connected_pos(n, edges)
        inf = 10000
        apsp = [dijkstra_all(n, adj, u, inf) for u in range(n)]
        radii_sets = [
            tuple((i * 2 + 1) % 5 for i in range(n)),
            tuple((n - i) for i in range(n)),
            tuple(0 if i % 2 == 0 else 4 for i in range(n)),
            tuple(2 for _ in range(n)),
        ]
        # Compute exact H_n = num / den
        h_den = 1
        for i in range(1, n + 1):
            h_den = int_lcm(h_den, i)
        h_num = sum(h_den // i for i in range(1, n + 1))
        n_fact = 1
        for i in range(2, n + 1):
            n_fact *= i

        for radii in radii_sets:
            tot_extracts = [0] * n
            for perm in itertools.permutations(range(n)):
                # Brute force partition
                bf = [0] * n
                for step, c in enumerate(perm, 1):
                    for v in range(n):
                        if bf[v] == 0 and apsp[c][v] <= radii[c]:
                            bf[v] = step
                # Slack-pruning Dijkstra (min-heap on negated slack)
                sigma = [None] * n
                P = [0] * n
                for step, c in enumerate(perm, 1):
                    R = radii[c]
                    if sigma[c] is None or R > sigma[c]:
                        sigma[c] = R
                        pq = [(-R, c)]
                        extracted = set()
                        while pq:
                            neg_s, w = heapq.heappop(pq)
                            sw = -neg_s
                            if w in extracted:
                                continue
                            extracted.add(w)
                            assert sw == sigma[w]
                            tot_extracts[w] += 1
                            if P[w] == 0:
                                P[w] = step
                            for u, wgt in adj[w]:
                                t = sw - wgt
                                if t >= 0 and (sigma[u] is None or t > sigma[u]):
                                    sigma[u] = t
                                    heapq.heappush(pq, (-t, u))
                    # Check exact invariant on sigma after step
                    for v in range(n):
                        best = None
                        for j in range(step):
                            cj = perm[j]
                            sj = radii[cj] - apsp[cj][v]
                            if sj >= 0 and (best is None or sj > best):
                                best = sj
                        assert sigma[v] == best
                assert P == bf
                total_runs += 1
            for v in range(n):
                assert tot_extracts[v] * h_den <= n_fact * h_num
    return total_runs


def enumerate_nontrivial_instances(N, d):
    nonzero = [v for v in itertools.product((0, 1), repeat=d) if sum(v) >= 1]
    res = []
    for A in itertools.combinations_with_replacement(nonzero, N):
        if not all(any(a[ell] == 1 for a in A) for ell in range(d)):
            continue
        for B in itertools.combinations_with_replacement(nonzero, N):
            if not all(any(b[ell] == 1 for b in B) for ell in range(d)):
                continue
            res.append((list(A), list(B)))
    return res


def main():
    nodes = ast_self_audit(sys.argv[0])

    # Theorem 1: full unrolled verification + compressed cross-check
    param_sets = [
        ("G8", ov_params(8, 1, 1, 8)),
        ("G16", ov_params(16, 1, 1, 16)),
        ("G64", ov_params(64, 1, 1, 64)),
        ("A1_B1_8", ov_params(1, 1, 1, 8)),
        ("A2_B1_16", ov_params(2, 1, 1, 16)),
        ("A1_B3_16", ov_params(1, 1, 3, 16)),  # beta > a/2 regime
        ("A1_B1_16_b4a", ov_params(1, 1, 1, 16, 1, 8, 1, 2)),  # b > 2a regime
    ]
    full_ov = 0
    rep_ov = [
        ([[1]], [[1]]),
        ([[1, 1], [1, 0]], [[1, 0], [1, 1]]),
        ([[1, 0], [0, 1]], [[1, 0], [0, 1]]),
        ([[1, 1, 0], [1, 0, 1], [0, 1, 1]], [[1, 1, 1], [1, 1, 1], [1, 1, 1]]),
        ([[1, 1, 0], [1, 0, 1], [1, 1, 1]], [[0, 0, 1], [1, 1, 0], [1, 0, 1]]),
    ]
    for A, B in rep_ov:
        par8 = param_sets[0][1]
        nf, mf, yf, bin_f, bout_f = verify_ov_instance(A, B, len(A[0]), par8, compressed=False, check_coarse=True)
        nc, _, yc, bin_c, bout_c = verify_ov_instance(A, B, len(A[0]), par8, compressed=True, check_coarse=True)
        assert nf == nc and yf == yc and bin_f == bin_c and bout_f == bout_c
        full_ov += 1
    # Also test canonical compact integer tuple (Gamma=8, Delta=640, eta=3) and A1_B3_16, A1_B1_16_b4a unrolled
    par_compact = {
        "delta": 640, "r_in": 80, "r_out": 5120, "a_d": 160, "b_d": 320,
        "eps1": 20, "eps2": 120, "s": 140, "eps_in": 10, "eps_out": 5050,
        "w_hk_pen": 3072, "w_hk_k": 2045, "w": 2557, "eta": 3,
    }
    for par_extra, cc in ((par_compact, True), (param_sets[5][1], False), (param_sets[6][1], False)):
        verify_ov_instance([[1, 1], [1, 0]], [[1, 0], [1, 1]], 2, par_extra, compressed=False, check_coarse=cc)
        verify_ov_instance([[1, 0], [0, 1]], [[1, 0], [0, 1]], 2, par_extra, compressed=False, check_coarse=cc)
        full_ov += 2

    # Also test all 6 param sets on exhaustive (N, d) in {(1,1), (2,2), (3,2)} (compressed) + (4,3) reps
    ex_ov = 0
    inst_11 = enumerate_nontrivial_instances(1, 1)
    inst_22 = enumerate_nontrivial_instances(2, 2)
    inst_32 = enumerate_nontrivial_instances(3, 2)
    for name, par in param_sets:
        for A, B in inst_11 + inst_22 + inst_32:
            verify_ov_instance(A, B, len(A[0]), par, compressed=True, check_coarse=(name in ("G8", "G16", "G64")))
            ex_ov += 1
        # (4, 3) structured YES and NO
        A_no = [[1, 1, 1], [1, 1, 0], [1, 0, 1], [1, 1, 1]]
        B_no = [[1, 0, 0], [1, 1, 0], [1, 0, 1], [1, 1, 1]]
        verify_ov_instance(A_no, B_no, 3, par, compressed=True)
        A_yes = [[1, 0, 0], [1, 1, 0], [1, 0, 1], [1, 1, 1]]
        B_yes = [[0, 1, 1], [1, 1, 0], [1, 0, 1], [1, 1, 1]]
        verify_ov_instance(A_yes, B_yes, 3, par, compressed=True)
        ex_ov += 2

    # Full unrolled dyadic edge-count check (N=3, d=2, uniform tie-breaking)
    nf_dy, ef_dy, mf_dy, tf_dy, _ = build_ov_graph(
        [[1, 1], [1, 0], [1, 1]], [[1, 0], [1, 1], [1, 0]], 2, par_compact,
        compressed=False, s_a=4 * 3 - 2 + 4, s_out_override=13 * 3 - 2 + 11, m_pen_mult=120,
    )
    check_simple_connected_pos(nf_dy, ef_dy)
    assert nf_dy - 1 <= len(ef_dy) <= 2 * nf_dy
    dyadic_ok = verify_dyadic_corollary() + 1

    # Theorem 2: HS reduction
    hs_sets = [
        ("B1_8", hs_params(1, 8)),
        ("B1_16", hs_params(1, 16)),
        ("B1_64", hs_params(1, 64)),
        ("B3_16", hs_params(3, 16)),
        ("B1_16_b4a", hs_params(1, 16, 1, 8, 1, 2)),
    ]
    full_hs = 0
    for A, B in rep_ov:
        nhf, _, yhf = verify_hs_instance(A, B, len(A), len(A[0]), hs_sets[0][1], compressed=False)
        nhc, _, yhc = verify_hs_instance(A, B, len(A), len(A[0]), hs_sets[0][1], compressed=True)
        assert nhf == nhc and yhf == yhc
        full_hs += 1
    for par_extra in (hs_sets[3][1], hs_sets[4][1]):
        verify_hs_instance([[1, 1], [1, 0]], [[1, 0], [1, 1]], 2, 2, par_extra, compressed=False)
        verify_hs_instance([[1, 0], [0, 1]], [[1, 0], [0, 1]], 2, 2, par_extra, compressed=False)
        full_hs += 2
    ex_hs = 0
    for _, par in hs_sets:
        for A, B in inst_11 + inst_22 + inst_32:
            verify_hs_instance(A, B, len(A), len(A[0]), par, compressed=True)
            ex_hs += 1
    # Also test N_orig > len(A) (after dropping a zero vector in A)
    verify_hs_instance([[1, 0], [0, 1]], [[1, 0], [0, 1], [1, 1]], 3, 2, hs_sets[0][1], compressed=False)
    verify_hs_instance([[1, 1], [0, 1]], [[1, 0], [0, 1], [1, 1]], 3, 2, hs_sets[0][1], compressed=False)
    full_hs += 2

    prep_ok = verify_preprocessing_e2e()
    tail_ok = verify_tail_bounds()
    p2_triples, p2_perms = verify_problem2_metrics()
    sp_runs = verify_slack_pruning()

    print(
        f"AST_AUDIT=PASS nodes={nodes} | "
        f"THM1_OV full={full_ov} exhaustive={ex_ov} dyadic={dyadic_ok} | "
        f"THM2_HS full={full_hs} exhaustive={ex_hs} | "
        f"PREP_E2E={prep_ok} | "
        f"TAIL_BOUNDS=PASS buckets={tail_ok} | "
        f"THM3_P2 triples={p2_triples} perms={p2_perms} | "
        f"PROP4_SLACK runs={sp_runs} | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
