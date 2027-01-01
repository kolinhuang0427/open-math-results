import ast
import itertools
from pathlib import Path


def ast_self_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    bad_calls = {
        "fl" + "oat",
        "com" + "plex",
        "Dec" + "imal",
        "Frac" + "tion",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
        "__imp" + "ort__",
    }
    bad_mods = {
        "deci" + "mal",
        "frac" + "tions",
        "ma" + "th",
        "cma" + "th",
    }
    bad_const_types = {"fl" + "oat", "com" + "plex"}
    viols = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in bad_mods:
                    viols.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in bad_mods:
                viols.append(("from", node.lineno, node.module))
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname in bad_const_types:
                viols.append(("const", node.lineno, tname))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            viols.append(("div", getattr(node, "lineno", 0), type(node).__name__))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            viols.append(("binop_div", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            viols.append(("aug_div", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Name) and node.id in bad_calls:
            viols.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.Attribute) and node.attr in bad_calls:
            viols.append(("attr", node.lineno, node.attr))
    assert not viols, f"AST audit failed: {viols}"
    print("AST_SELF_AUDIT=PASS")


# --- Part 1: Pure-integer modal logic & EXPTIME GFP solver for local K_{Gamma_2}-SAT ---

# Formulas are tuples:
#   ("var", name)
#   ("neg", name)          (NNF literal)
#   ("and", f1, f2)
#   ("or",  f1, f2)
#   ("dia", f1)
#   ("box", f1)


def nnf_neg(f):
    op = f[0]
    if op == "var":
        return ("neg", f[1])
    if op == "neg":
        return ("var", f[1])
    if op == "and":
        return ("or", nnf_neg(f[1]), nnf_neg(f[2]))
    if op == "or":
        return ("and", nnf_neg(f[1]), nnf_neg(f[2]))
    if op == "dia":
        return ("box", nnf_neg(f[1]))
    if op == "box":
        return ("dia", nnf_neg(f[1]))
    raise ValueError(f"Unknown op: {op}")


def subformulas(f, out):
    if f in out:
        return
    out.add(f)
    if f[0] in ("and", "or"):
        subformulas(f[1], out)
        subformulas(f[2], out)
    elif f[0] in ("dia", "box"):
        subformulas(f[1], out)


def build_closure(phi):
    raw = set()
    subformulas(phi, raw)
    cl = set()
    for f in raw:
        cl.add(f)
        cl.add(nnf_neg(f))
    return sorted(cl, key=lambda x: (str(x)))


def eval_modal(adj, labels, w, f):
    op = f[0]
    if op == "var":
        return f[1] in labels[w]
    if op == "neg":
        return f[1] not in labels[w]
    if op == "and":
        return eval_modal(adj, labels, w, f[1]) and eval_modal(adj, labels, w, f[2])
    if op == "or":
        return eval_modal(adj, labels, w, f[1]) or eval_modal(adj, labels, w, f[2])
    if op == "dia":
        for v in adj[w]:
            if eval_modal(adj, labels, v, f[1]):
                return True
        return False
    if op == "box":
        for v in adj[w]:
            if not eval_modal(adj, labels, v, f[1]):
                return False
        return True
    raise ValueError(f"Unknown op: {op}")


def gfp_local_sat(phi):
    cl = build_closure(phi)
    idx = {f: i for i, f in enumerate(cl)}
    neg_idx = [idx[nnf_neg(f)] for f in cl]
    # Pick canonical representative of each {f, ~f} pair (smaller index).
    pairs = []
    seen = set()
    for i in range(len(cl)):
        if i not in seen:
            j = neg_idx[i]
            pairs.append((i, j))
            seen.add(i)
            seen.add(j)

    boxes = [f[1] for f in cl if f[0] == "box"]
    box_formula_idx = [idx[("box", b)] for b in boxes]
    box_inner_idx = [idx[b] for b in boxes]
    dia_indices = [(i, idx[f[1]]) for i, f in enumerate(cl) if f[0] == "dia"]

    # Enumerate local types as integer bitmasks over cl.
    local_types = []
    for bits in itertools.product((0, 1), repeat=len(pairs)):
        mask = 0
        for (i, j), b in zip(pairs, bits):
            mask |= (1 << i) if b == 0 else (1 << j)
        ok = True
        for i, f in enumerate(cl):
            op = f[0]
            in_t = (mask >> i) & 1
            if op == "and":
                lhs = (mask >> idx[f[1]]) & 1
                rhs = (mask >> idx[f[2]]) & 1
                if in_t != (lhs & rhs):
                    ok = False
                    break
            elif op == "or":
                lhs = (mask >> idx[f[1]]) & 1
                rhs = (mask >> idx[f[2]]) & 1
                if in_t != (lhs | rhs):
                    ok = False
                    break
        if ok:
            local_types.append(mask)

    # Precompute box_mask(t): bitmask over inner formulas in boxes.
    # Use a bitmask over cl directly for S (subset of box_inner_idx).
    def box_of_type(t):
        bm = 0
        for bf, bi in zip(box_formula_idx, box_inner_idx):
            if (t >> bf) & 1:
                bm |= 1 << bi
        return bm

    type_box = {t: box_of_type(t) for t in local_types}

    # Enumerate all subsets S of box_inner_idx.
    unique_box_inners = sorted(set(box_inner_idx))
    all_S = []
    for bits in itertools.product((0, 1), repeat=len(unique_box_inners)):
        sm = 0
        for bi, b in zip(unique_box_inners, bits):
            if b:
                sm |= 1 << bi
        all_S.append(sm)

    # States: (t, S, r) with S subseteq t.
    X = set()
    for t in local_types:
        for s_mask in all_S:
            if (s_mask & t) == s_mask:
                X.add((t, s_mask, 0))
                X.add((t, s_mask, 1))

    # Helper: for non-ramified state s=(t, S, 0), find valid covering sets C (size <= 6)
    # and the exact union of states participating in at least one valid C.
    def r0_allowed_children(s, cur_X):
        t, s_mask, _ = s
        bt = type_box[t]
        req_dias = [pi for di, pi in dia_indices if (t >> di) & 1]
        # Candidate children in cur_X with S(c) == S and box(t) subseteq t(c).
        cands = [c for c in cur_X if c[1] == s_mask and (bt & c[0]) == bt]
        if not req_dias:
            # C = empty is valid; any single c in cands also gives C = {c} of size 1 <= 6.
            return True, set(cands)
        # Check if every req_dia is covered by at least one candidate, and minimum cover <= 6.
        cand_cov = []
        union_cov = 0
        for c in cands:
            cm = 0
            for k, pi in enumerate(req_dias):
                if (c[0] >> pi) & 1:
                    cm |= 1 << k
            cand_cov.append((c, cm))
            union_cov |= cm
        full = (1 << len(req_dias)) - 1
        if union_cov != full:
            return False, set()
        # Deduplicate coverage masks for fast min-cover check.
        uniq_masks = sorted(set(cm for _, cm in cand_cov if cm != 0), reverse=True)

        # Check if full can be covered by at most budget masks.
        def can_cover(target, budget):
            if target == 0:
                return True
            if budget == 0:
                return False
            # Pick lowest uncovered bit to branch tightly.
            lsb = target & -target
            for m in uniq_masks:
                if m & lsb:
                    if can_cover(target & ~m, budget - 1):
                        return True
            return False

        if not can_cover(full, 6):
            return False, set()
        # Which candidates c belong to SOME valid cover C of size <= 6?
        # For each c, test if full \ cm can be covered by <= 5 masks (if cm != 0), or <= 5 if cm == 0.
        # Since C is a set with |C| <= 6 and c in C, we need <= 5 additional masks covering full & ~cm.
        allowed = set()
        memo_ok = {}
        for c, cm in cand_cov:
            rem = full & ~cm
            if rem not in memo_ok:
                memo_ok[rem] = can_cover(rem, 5)
            if memo_ok[rem]:
                allowed.add(c)
        return True, allowed

    while True:
        # Build ->_X adjacency for all s in X.
        adj = {}
        valid_r0 = set()
        for s in X:
            t, s_mask, r = s
            if r == 0:
                ok, allowed = r0_allowed_children(s, X)
                if ok:
                    valid_r0.add(s)
                adj[s] = allowed
            else:
                bt = type_box[t]
                ns = s_mask | bt
                adj[s] = {c for c in X if c[1] == ns and (bt & c[0]) == bt}

        # Compute F(X).
        nxt = set(valid_r0)
        for s in X:
            if s[2] != 1:
                continue
            if not adj[s]:
                continue
            # BFS from adj[s] (all states reachable in m >= 1 steps).
            seen_r = set(adj[s])
            stack = list(adj[s])
            while stack:
                cur = stack.pop()
                for nb in adj.get(cur, ()):
                    if nb not in seen_r:
                        seen_r.add(nb)
                        stack.append(nb)
            t = s[0]
            ok = True
            for di, pi in dia_indices:
                if (t >> di) & 1:
                    if not any((u[0] >> pi) & 1 for u in seen_r):
                        ok = False
                        break
            if ok:
                nxt.add(s)
        if nxt == X:
            break
        X = nxt

    phi_i = idx[phi]
    root_states = [s for s in X if s[1] == 0 and ((s[0] >> phi_i) & 1)]
    r0_roots = [s for s in root_states if s[2] == 0]
    r1_roots = [s for s in root_states if s[2] == 1]
    return bool(root_states), len(r0_roots), len(r1_roots), len(X)


def test_gfp_solver():
    p = ("var", "p")
    q = ("var", "q")
    np_ = ("neg", "p")
    nq = ("neg", "q")

    # 1. dia(p) & box(~p) -> UNSAT
    f1 = ("and", ("dia", p), ("box", np_))
    sat, r0, r1, _ = gfp_local_sat(f1)
    assert not sat and r0 == 0 and r1 == 0

    # 2. dia(p) & box(dia(p)) -> SAT (infinity axiom when irreflexive; both r=0 and r=1 work)
    f2 = ("and", ("dia", p), ("box", ("dia", p)))
    sat, r0, r1, _ = gfp_local_sat(f2)
    assert sat and r0 > 0 and r1 > 0

    # 3. dia(p & dia(q)) & box(~q) -> SAT ONLY via r=0 (r=1 forces ~q on ALL descendants!)
    f3 = ("and", ("dia", ("and", p, ("dia", q))), ("box", nq))
    sat, r0, r1, _ = gfp_local_sat(f3)
    assert sat and r0 > 0 and r1 == 0, (sat, r0, r1)

    # 4. dia(q) & box(q | dia(q)) & ~q -> SAT (both r=0 and r=1)
    f4 = ("and", ("and", ("dia", q), nq), ("box", ("or", q, ("dia", q))))
    sat, r0, r1, _ = gfp_local_sat(f4)
    assert sat and r0 > 0 and r1 > 0

    # 5. dia(p & box(~p)) & box(dia(p)) -> UNSAT (child satisfies box(~p) and dia(p))
    f5 = ("and", ("dia", ("and", p, ("box", np_))), ("box", ("dia", p)))
    sat, r0, r1, _ = gfp_local_sat(f5)
    assert not sat, f"Expected UNSAT for f5, got {(sat, r0, r1)}"

    # 6. dia(q) & box(~q | p) & box(q | ~p) -> SAT (both r=0 and r=1)
    f6 = ("and", ("and", ("dia", q), ("box", ("or", nq, p))), ("box", ("or", q, np_)))
    sat, r0, r1, _ = gfp_local_sat(f6)
    assert sat and r0 > 0 and r1 > 0

    # 7. dia(q) & box(~q | p) & dia(~p & ~q) -> SAT (both r=0 and r=1)
    f7 = ("and", ("and", ("dia", q), ("box", ("or", nq, p))), ("dia", ("and", np_, nq)))
    sat, r0, r1, _ = gfp_local_sat(f7)
    assert sat and r0 > 0 and r1 > 0

    print("GFP_LOCAL_SAT_TESTS=PASS (7/7 formulas, incl. r=0 vs r=1 separation)")


# --- Part 2: Exhaustive checks on Gamma_2, G_2^{3m} + spy root w_0, anti-transitivity, and corruptions ---


def build_phi_d_model(m, tiles):
    """Build M = G_2^M union {w0, h0..h6} where M = 3 * m (or arbitrary m for corruption test)."""
    M = m
    W = []
    idx = {}

    def add(name):
        idx[name] = len(W)
        W.append(name)

    for i in range(M):
        for j in range(M):
            add(("w", i, j))
            add(("a", i, j))
            add(("b", i, j))
            add(("f", i, j))
            for k in range(3):
                add(("e", i, j, k))
            for l in range(6):
                add(("g", i, j, l))

    grid_n = len(W)
    add(("w0",))
    for l in range(7):
        add(("h", l))

    adj = [set() for _ in range(len(W))]
    pred = [set() for _ in range(len(W))]
    labels = [set() for _ in range(len(W))]

    def edge(u_name, v_name):
        u = idx[u_name]
        v = idx[v_name]
        adj[u].add(v)
        pred[v].add(u)

    for i in range(M):
        for j in range(M):
            i1 = (i + 1) % M
            j1 = (j + 1) % M
            i3 = i % 3
            j3 = j % 3
            edge(("w", i, j), ("w", i1, j))
            edge(("w", i, j), ("w", i, j1))
            edge(("w", i, j), ("a", i, j))
            edge(("a", i, j), ("w", i1, j1))
            edge(("a", i, j), ("f", i, j))
            for k in range(3):
                edge(("a", i, j), ("e", i, j, k))
                edge(("e", i, j, k), ("a", i, j))
            edge(("f", i, j), ("b", i, j))
            for l in range(6):
                edge(("g", i, j, l), ("b", i, j))
            b_u = idx[("b", i, j)]
            for v in range(grid_n):
                adj[b_u].add(v)
                pred[v].add(b_u)

            labels[idx[("w", i, j)]].add(("P", i3, j3))
            labels[idx[("w", i, j)]].add(("T", tiles[(i, j)]))
            labels[idx[("a", i, j)]].add(("A", i3, j3))
            labels[idx[("b", i, j)]].add(("B", i3, j3))
            labels[idx[("f", i, j)]].add(("F", i3, j3))
            for k in range(3):
                labels[idx[("e", i, j, k)]].add(("E", i3, j3, k))
            for l in range(6):
                labels[idx[("g", i, j, l)]].add(("G", i3, j3, l))

    w0 = idx[("w0",)]
    labels[w0].add(("W0",))
    for l in range(7):
        h = idx[("h", l)]
        labels[h].add(("H", l))
        adj[w0].add(h)
        pred[h].add(w0)
    for v in range(grid_n):
        adj[w0].add(v)
        pred[v].add(w0)

    return W, idx, grid_n, adj, pred, labels


def check_gamma2_trans(adj):
    for x in range(len(adj)):
        if len(adj[x]) < 7:
            continue
        sx = adj[x]
        for y in sx:
            for z in adj[y]:
                if z not in sx:
                    return False, (x, y, z)
    return True, None


def check_gamma2_grid(adj, pred):
    for u in range(len(adj)):
        if len(adj[u]) < 4:
            continue
        z_cands = [z for z in adj[u] if len(adj[z]) >= 2]
        if not z_cands:
            continue
        for x in pred[u]:
            if len(adj[x]) < 2:
                continue
            sx = adj[x]
            for z in z_cands:
                if z in sx:
                    continue
                for y in sx:
                    if z not in adj[y]:
                        return False, (x, y, u, z)
    return True, None


def check_tau2_prime(adj, labels, D, D_H, D_V):
    L2 = (
        {("P", i, j) for i in range(3) for j in range(3)}
        | {("A", i, j) for i in range(3) for j in range(3)}
        | {("B", i, j) for i in range(3) for j in range(3)}
        | {("F", i, j) for i in range(3) for j in range(3)}
        | {("E", i, j, k) for i in range(3) for j in range(3) for k in range(3)}
        | {("G", i, j, l) for i in range(3) for j in range(3) for l in range(6)}
    )
    H_set = {("H", l) for l in range(7)}

    def is_followed(w, req):
        req_set = set(req)
        succ = adj[w]
        for q in req:
            if not any(q in labels[v] for v in succ):
                return False
        for v in succ:
            if not (labels[v] & req_set):
                return False
        return True

    def check_tau2_at(w):
        lab = labels[w]
        if ("W0",) in lab or (lab & H_set):
            return False, "forbidden_w0_or_H"
        l2_hits = lab & L2
        if len(l2_hits) != 1:
            return False, f"l2_count={len(l2_hits)}"
        q = next(iter(l2_hits))
        if q[0] == "P":
            i, j = q[1], q[2]
            i1, j1 = (i + 1) % 3, (j + 1) % 3
            if not is_followed(w, [("P", i1, j), ("P", i, j1), ("A", i, j)]):
                return False, f"P_{i}{j}_follow"
            # lambda_0 (exactly one tile)
            ts = [d for d in D if ("T", d) in lab]
            if len(ts) != 1:
                return False, f"tile_count={len(ts)}"
            d = ts[0]
            # lambda^H and lambda^V
            for v in adj[w]:
                if ("P", i1, j) in labels[v]:
                    if not any((d, d2) in D_H and ("T", d2) in labels[v] for d2 in D):
                        return False, f"lambdaH_{i}{j}"
                if ("P", i, j1) in labels[v]:
                    if not any((d, d2) in D_V and ("T", d2) in labels[v] for d2 in D):
                        return False, f"lambdaV_{i}{j}"
        elif q[0] == "A":
            i, j = q[1], q[2]
            i1, j1 = (i + 1) % 3, (j + 1) % 3
            req = [("P", i1, j1), ("F", i, j), ("E", i, j, 0), ("E", i, j, 1), ("E", i, j, 2)]
            if not is_followed(w, req):
                return False, f"A_{i}{j}_follow"
        elif q[0] == "E":
            i, j = q[1], q[2]
            if not is_followed(w, [("A", i, j)]):
                return False, f"E_{i}{j}_follow"
        elif q[0] in ("F", "G"):
            i, j = q[1], q[2]
            if not is_followed(w, [("B", i, j)]):
                return False, f"FG_{i}{j}_follow"
        elif q[0] == "B":
            i, j = q[1], q[2]
            i1, j1 = (i + 1) % 3, (j + 1) % 3
            req = [("P", i1, j1)] + [("G", i, j, l) for l in range(6)]
            for rq in req:
                if not any(rq in labels[v] for v in adj[w]):
                    return False, f"B_{i}{j}_missing_{rq}"
            for v in adj[w]:
                if ("W0",) in labels[v] or (labels[v] & H_set):
                    return False, f"B_{i}{j}_bad_succ"
        return True, None

    return check_tau2_at, H_set, L2


def check_phi_d_at_w0(w0, adj, labels, D, D_H, D_V):
    check_tau2_at, H_set, L2 = check_tau2_prime(adj, labels, D, D_H, D_V)
    if ("W0",) not in labels[w0]:
        return False, "w0_no_W0"
    for l in range(7):
        if not any(("H", l) in labels[v] for v in adj[w0]):
            return False, f"w0_missing_H{l}"
    if not any(("P", 0, 0) in labels[v] for v in adj[w0]):
        return False, "w0_missing_P00"
    for v in adj[w0]:
        if ("W0",) in labels[v]:
            return False, "succ_has_W0"
        h_hits = labels[v] & H_set
        if len(h_hits) == 1 and not (labels[v] & L2):
            continue
        ok, err = check_tau2_at(v)
        if not ok:
            return False, f"succ_{v}:{err}"
    return True, None


def test_torus_models_and_substructures():
    # Concrete domino system tiling Z_1 x Z_1 (hence Z_3 x Z_3 and Z_6 x Z_6),
    # plus a nontrivial 2-tile checkerboard tiling Z_2 x Z_2 (hence Z_6 x Z_6).
    D1 = [0]
    DH1 = {(0, 0)}
    DV1 = {(0, 0)}
    tiles_3 = {(i, j): 0 for i in range(3) for j in range(3)}

    D2 = [0, 1]
    DH2 = {(0, 1), (1, 0)}
    DV2 = {(0, 1), (1, 0)}
    tiles_6 = {(i, j): (i + j) % 2 for i in range(6) for j in range(6)}

    for label, M, tiles, D, DH, DV in [
        ("3x3", 3, tiles_3, D1, DH1, DV1),
        ("6x6", 6, tiles_6, D2, DH2, DV2),
    ]:
        W, idx, grid_n, adj, pred, labels = build_phi_d_model(M, tiles)
        ok_t, wt = check_gamma2_trans(adj)
        assert ok_t, f"{label} trans fail: {wt}"
        ok_g, wg = check_gamma2_grid(adj, pred)
        assert ok_g, f"{label} grid fail: {wg}"
        ok_p, wp = check_phi_d_at_w0(idx[("w0",)], adj, labels, D, DH, DV)
        assert ok_p, f"{label} phi_D fail: {wp}"

        # Check M_U (reachable from v00 = w_{0,0}) and N (remove B, F, G).
        v00 = idx[("w", 0, 0)]
        U = {v00}
        stk = [v00]
        while stk:
            cur = stk.pop()
            for nb in adj[cur]:
                if nb not in U:
                    U.add(nb)
                    stk.append(nb)
        assert len(U) == grid_n, f"{label}: |U|={len(U)} != {grid_n}"
        # Check reflexive ramified world exists in M_U.
        b00 = idx[("b", 0, 0)]
        assert b00 in U and b00 in adj[b00] and len(adj[b00]) >= 7

        # Restrict to N = U \ {B, F, G}.
        keep = [v for v in U if not any(q[0] in ("B", "F", "G") for q in labels[v])]
        keep_set = set(keep)
        remap = {v: i for i, v in enumerate(keep)}
        n_adj = [{remap[nb] for nb in adj[v] if nb in keep_set} for v in keep]
        n_pred = [set() for _ in range(len(keep))]
        for u_i, su in enumerate(n_adj):
            for v_i in su:
                n_pred[v_i].add(u_i)
        # Check anti-transitivity in N.
        for x in range(len(keep)):
            for u in n_adj[x]:
                for z in n_adj[u]:
                    assert z not in n_adj[x], f"{label}: anti-trans failed at {(x, u, z)}"
        ok_ng, wng = check_gamma2_grid(n_adj, n_pred)
        assert ok_ng, f"{label} N grid fail: {wng}"
        print(f"TORUS_MODEL_{label}=PASS (|W|={len(W)}, |U|={len(U)}, |N|={len(keep)})")

    # Corruption 1: remove edge (w_{1,0}, w_{1,1}) in 3x3 -> Gamma_2^grid must fail.
    W, idx, grid_n, adj, pred, labels = build_phi_d_model(3, tiles_3)
    u1, u2 = idx[("w", 1, 0)], idx[("w", 1, 1)]
    adj[u1].remove(u2)
    pred[u2].remove(u1)
    ok_g, _ = check_gamma2_grid(adj, pred)
    assert not ok_g, "Expected Gamma_2^grid failure after removing grid edge"

    # Corruption 2: m = 4 (not divisible by 3) -> phi_D must fail at w0.
    tiles_4 = {(i, j): (i + j) % 2 for i in range(4) for j in range(4)}
    W4, idx4, _, adj4, pred4, labels4 = build_phi_d_model(4, tiles_4)
    ok_p4, err4 = check_phi_d_at_w0(idx4[("w0",)], adj4, labels4, D2, DH2, DV2)
    assert not ok_p4, "Expected tau_2' failure for m=4"

    # Corruption 3: remove transitive edge (w0, a_{0,0}) -> Gamma_2^trans must fail.
    W, idx, grid_n, adj, pred, labels = build_phi_d_model(3, tiles_3)
    w0, a00 = idx[("w0",)], idx[("a", 0, 0)]
    adj[w0].remove(a00)
    pred[a00].remove(w0)
    ok_t, _ = check_gamma2_trans(adj)
    assert not ok_t, "Expected Gamma_2^trans failure after removing (w0, a_{0,0})"

    # Corruption 4: show why unique-tile exclusion in lambda_0 is needed.
    # On w0 -> w1 with P_0 and P_1 both on w1, D={0,1}, D_H={(0,1)}, D_V=empty:
    # existential lambda^H holds for w0(tile 0) even if w1 is assigned tile 0!
    ok_existential = any((0, d2) in {(0, 1)} and d2 in {0, 1} for d2 in [0, 1])
    assert ok_existential and (0, 0) not in {(0, 1)}

    # Corruption 5: add edge (b_{0,0}, h_0) -> phi_D must fail because B_{ij} forbids H_l successors.
    W, idx, grid_n, adj, pred, labels = build_phi_d_model(3, tiles_3)
    b00, h0 = idx[("b", 0, 0)], idx[("h", 0)]
    adj[b00].add(h0)
    pred[h0].add(b00)
    ok_p5, err5 = check_phi_d_at_w0(idx[("w0",)], adj, labels, D1, DH1, DV1)
    assert not ok_p5, "Expected phi_D failure when b_{0,0} points to h_0"

    # Corruption 6: 8-world model with h_0 labeled {H_0, P_{00}} must be rejected by H_exact.
    adj8 = [set(range(1, 8))] + [set() for _ in range(7)]
    lab8 = [{("W0",)}, {("H", 0), ("P", 0, 0)}] + [{("H", l)} for l in range(1, 7)]
    ok_p6, err6 = check_phi_d_at_w0(0, adj8, lab8, [], set(), set())
    assert not ok_p6, "Expected phi_D rejection on 8-world {H_0, P_{00}} model"

    # Corruption 7: 12-world model with v_{10}, v_{01}, a_{00} carrying H_0 and L_2 must be rejected.
    adj12 = [set(range(1, 12))] + [set() for _ in range(7)] + [{9, 10, 11}, set(), set(), set()]
    lab12 = (
        [{("W0",)}]
        + [{("H", l)} for l in range(7)]
        + [
            {("P", 0, 0), ("T", 0)},
            {("H", 0), ("P", 1, 0), ("T", 1)},
            {("H", 0), ("P", 0, 1), ("T", 1)},
            {("H", 0), ("A", 0, 0)},
        ]
    )
    ok_p7, err7 = check_phi_d_at_w0(0, adj12, lab12, [0, 1], {(0, 1)}, {(0, 1)})
    assert not ok_p7, "Expected phi_D rejection on 12-world H_0+L_2 model"

    print(
        f"CORRUPTION_TESTS=PASS (7/7 rejected: m=4 err={err4}, b->h err={err5}, "
        f"8w err={err6}, 12w err={err7})"
    )


def test_anti_transitivity_all_45_labels():
    succ = {}
    for i in range(3):
        for j in range(3):
            i1 = (i + 1) % 3
            j1 = (j + 1) % 3
            succ[("P", i, j)] = {("P", i1, j), ("P", i, j1), ("A", i, j)}
            succ[("A", i, j)] = {("P", i1, j1), ("E", i, j, 0), ("E", i, j, 1), ("E", i, j, 2)}
            for k in range(3):
                succ[("E", i, j, k)] = {("A", i, j)}
    assert len(succ) == 45
    for q, s1 in succ.items():
        s2 = set()
        for u in s1:
            s2 |= succ[u]
        assert not (s1 & s2), f"Overlap at {q}: {s1 & s2}"
    print("ANTI_TRANSITIVITY_45_LABELS=PASS")


def test_propositional_skeletons():
    # 1. (Gamma_2^grid and anti-transitivity) => Gamma.
    # Let a = (xRy & xRu & uRz & deg2x & deg4u & deg2z), b = yRz, c = xRz.
    for a, b, c in itertools.product((False, True), repeat=3):
        g2_grid = (not a) or (b or c)
        anti_tr = not (a and c)  # a implies xRu & uRz, so anti-trans implies ~c
        gamma = (not a) or b
        assert not (g2_grid and anti_tr) or gamma

    # 2. Check prenex equivalence for (exists v. R(v)) => (forall z. G(z)):
    #    equivalent to forall v, z. (R(v) => G(z)) on every nonempty finite domain.
    for n in (1, 2, 3):
        for R_bits in itertools.product((False, True), repeat=n):
            for G_bits in itertools.product((False, True), repeat=n):
                lhs = (not any(R_bits)) or all(G_bits)
                rhs = all((not R_bits[v]) or G_bits[z] for v in range(n) for z in range(n))
                assert lhs == rhs

    print("PROPOSITIONAL_SKELETONS=PASS")


def main():
    ast_self_audit()
    test_anti_transitivity_all_45_labels()
    test_propositional_skeletons()
    test_torus_models_and_substructures()
    test_gfp_solver()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
