"""Pure-integer, zero-float, AST-audited verifier for PROOF.md (PWSS_UC NP-complete)."""

import ast
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def self_audit():
    path = sys.argv[0]
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = {ast.Add, ast.Sub, ast.Mult}
    allowed_unops = {ast.Not, ast.USub}
    banned_names = {"eval", "exec", "compile", "__import__", "divmod", "pow", "round", "float", "complex"}
    found_imports = []
    found_binops = set()
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        require(not isinstance(node, ast.Assert), "assert statement forbidden")
        require(not isinstance(node, ast.AugAssign), "augmented assignment forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                require(alias.name in allowed_imports, "disallowed import: " + alias.name)
                found_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise RuntimeError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in ("float", "complex"), "float/complex constant forbidden")
        elif isinstance(node, ast.BinOp):
            require(type(node.op) in allowed_binops, "disallowed binop: " + type(node.op).__name__)
            found_binops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            require(type(node.op) in allowed_unops, "disallowed unop: " + type(node.op).__name__)
        elif isinstance(node, ast.Name):
            require(node.id not in banned_names, "banned name: " + node.id)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
            open_calls = open_calls + 1
    require(open_calls == 1, "expected exactly 1 open() call")
    return nodes, sorted(found_imports), sorted(found_binops)


def iter_bits(length):
    if length == 0:
        yield ()
        return
    cur = [0] * length
    while True:
        yield tuple(cur)
        idx = length - 1
        while idx >= 0 and cur[idx] == 1:
            cur[idx] = 0
            idx = idx - 1
        if idx < 0:
            break
        cur[idx] = 1


def is_uc_by_covering(n, adj):
    uc = set()
    for x in range(n):
        covered = False
        for y in range(n):
            if y == x:
                continue
            # Check D^+(x) subseteq D^+(y)
            sub = True
            for z in range(n):
                if adj[x][z] == 1 and adj[y][z] == 0:
                    sub = False
                    break
            if sub:
                covered = True
                break
        if not covered:
            uc.add(x)
    return uc


def is_uc_by_kings(n, adj):
    uc = set()
    for x in range(n):
        ok = True
        for y in range(n):
            if y == x or adj[x][y] == 1:
                continue
            found = False
            for z in range(n):
                if adj[x][z] == 1 and adj[z][y] == 1:
                    found = True
                    break
            if not found:
                ok = False
                break
        if ok:
            uc.add(x)
    return uc


def check_covering_king_equiv():
    # Exhaustive check on the 4-vertex baseline (8 completions) and 5-vertex partial tournament (32 completions)
    checked = 0
    for n, fixed_edges, unfixed_pairs in [
        (4, [(0, 3), (2, 0), (2, 1)], [(0, 1), (1, 3), (2, 3)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], [(0, 2), (0, 3), (1, 3), (1, 4), (2, 4)]),
    ]:
        for bits in iter_bits(len(unfixed_pairs)):
            adj = [[0] * n for _ in range(n)]
            for a, b in fixed_edges:
                adj[a][b] = 1
            for i in range(len(unfixed_pairs)):
                a, b = unfixed_pairs[i]
                if bits[i] == 1:
                    adj[a][b] = 1
                else:
                    adj[b][a] = 1
            for a in range(n):
                require(adj[a][a] == 0, "self loop")
                for b in range(a + 1, n):
                    require(adj[a][b] + adj[b][a] == 1, "not complete tournament")
            u1 = is_uc_by_covering(n, adj)
            u2 = is_uc_by_kings(n, adj)
            require(u1 == u2, "covering != king equivalence failed")
            checked = checked + 1
    return checked


def sat_3sat(n_vars, clauses):
    for a in iter_bits(n_vars):
        ok = True
        for cl in clauses:
            hit = False
            for var, sign in cl:
                val = a[var] if sign == 1 else (1 - a[var])
                if val == 1:
                    hit = True
                    break
            if not hit:
                ok = False
                break
        if ok:
            return a
    return None


def sat_monotone(n_vars, pos_clauses, neg_clauses):
    for a in iter_bits(n_vars):
        ok = True
        for cl in pos_clauses:
            if not any(a[v] == 1 for v in cl):
                ok = False
                break
        if not ok:
            continue
        for cl in neg_clauses:
            if not any(a[v] == 0 for v in cl):
                ok = False
                break
        if ok:
            return a
    return None


def step1_3sat_to_monotone(n_vars, clauses):
    # Remove tautologies and deduplicate literals
    cleaned = []
    for cl in clauses:
        pos_s = set()
        neg_s = set()
        for var, sign in cl:
            if sign == 1:
                pos_s.add(var)
            else:
                neg_s.add(var)
        if pos_s.intersection(neg_s):
            continue
        dedup = []
        seen = set()
        for var, sign in cl:
            if (var, sign) not in seen:
                seen.add((var, sign))
                dedup.append((var, sign))
        if len(dedup) == 0:
            return 0, [()], [()], "UNSAT_TRIV"
        cleaned.append(dedup)
    if len(cleaned) == 0:
        return 0, [], [], "SAT_TRIV"

    neg_used = set()
    for cl in cleaned:
        for var, sign in cl:
            if sign == -1:
                neg_used.add(var)
    bar_map = {}
    nv = n_vars
    pos_clauses = []
    neg_clauses = []
    for v in sorted(neg_used):
        bar_map[v] = nv
        nv = nv + 1
        pos_clauses.append((v, bar_map[v]))
        neg_clauses.append((v, bar_map[v]))
    for cl in cleaned:
        new_cl = []
        for var, sign in cl:
            if sign == 1:
                new_cl.append(var)
            else:
                new_cl.append(bar_map[var])
        pos_clauses.append(tuple(new_cl))
    return nv, pos_clauses, neg_clauses, "OK"


def step2_monotone_to_linear(n_vars, pos_clauses, neg_clauses):
    if len(pos_clauses) == 0 or len(neg_clauses) == 0:
        return 0, [], [], {}
    nv = n_vars
    new_pos = []
    new_neg = list(neg_clauses)
    fresh_info = {}
    for j in range(len(pos_clauses)):
        cl = pos_clauses[j]
        p_prime = []
        for v in cl:
            vp = nv
            wp = nv + 1
            nv = nv + 2
            p_prime.append(vp)
            new_pos.append((v, wp))
            new_neg.append((vp, wp))
            fresh_info[(v, vp, wp)] = j
        new_pos.append(tuple(p_prime))
    # Verify exact linearity |P_j cap N_jp| <= 1 and distinctness within clauses
    for cl in new_pos:
        require(len(cl) >= 1 and len(cl) <= 3 and len(set(cl)) == len(cl), "bad pos clause")
    for cl in new_neg:
        require(len(cl) >= 1 and len(cl) <= 3 and len(set(cl)) == len(cl), "bad neg clause")
    for pcl in new_pos:
        ps = set(pcl)
        for ncl in new_neg:
            require(len(ps.intersection(set(ncl))) <= 1, "linearity violated")
    return nv, new_pos, new_neg, fresh_info


def extend_assignment_step2(n1, alpha1, fresh_info, nv2):
    beta = [0] * nv2
    for v in range(n1):
        beta[v] = alpha1[v]
    for v, vp, wp in fresh_info:
        beta[vp] = alpha1[v]
        beta[wp] = 1 - alpha1[v]
    return tuple(beta)


def check_monotone_assignment(a, pos_clauses, neg_clauses):
    for cl in pos_clauses:
        if not any(a[v] == 1 for v in cl):
            return False
    for cl in neg_clauses:
        if not any(a[w] == 0 for w in cl):
            return False
    return True


def step3_linear_to_pwss_uc(n_vars, pos_clauses, neg_clauses):
    p = len(pos_clauses)
    q = len(neg_clauses)
    require(p >= 1 and q >= 1, "need p, q >= 1")
    for j in range(p):
        require(len(set(pos_clauses[j])) == len(pos_clauses[j]), "dup in P_j")
        for jp in range(q):
            require(len(set(pos_clauses[j]).intersection(set(neg_clauses[jp]))) <= 1, "non-linear")
    for jp in range(q):
        require(len(set(neg_clauses[jp])) == len(neg_clauses[jp]), "dup in N_jp")

    verts = []

    def add_v(name):
        idx = len(verts)
        verts.append(name)
        return idx

    sP = []
    tP = []
    uP = []
    uP_idx = []
    for j in range(p):
        sP.append(add_v("sP" + str(j)))
        tP.append(add_v("tP" + str(j)))
        row = []
        mp = {}
        for v in pos_clauses[j]:
            uid = add_v("uP" + str(j) + "_" + str(v))
            row.append(uid)
            mp[v] = uid
        uP.append(row)
        uP_idx.append(mp)

    sN = []
    tN = []
    uN = []
    uN_idx = []
    for jp in range(q):
        sN.append(add_v("sN" + str(jp)))
        tN.append(add_v("tN" + str(jp)))
        row = []
        mp = {}
        for w in neg_clauses[jp]:
            uid = add_v("uN" + str(jp) + "_" + str(w))
            row.append(uid)
            mp[w] = uid
        uN.append(row)
        uN_idx.append(mp)

    core_n = len(verts)
    fixed = {}
    unfixed = []
    u_set = set()

    def pair_key(a, b):
        return (a, b) if a < b else (b, a)

    def fix(a, b):
        require(a != b, "self-loop fix")
        pk = pair_key(a, b)
        require(pk not in u_set, "fix collides with unfixed: " + verts[a] + "," + verts[b])
        require((b, a) not in fixed, "edge conflict: " + verts[a] + "->" + verts[b])
        fixed[(a, b)] = 1

    def add_u(a, b, meta):
        require(a != b, "self-loop unfixed")
        pk = pair_key(a, b)
        require((a, b) not in fixed and (b, a) not in fixed, "unfixed collides with fixed")
        require(pk not in u_set, "duplicate unfixed")
        unfixed.append((a, b, meta))
        u_set.add(pk)

    # Unfixed edges
    for j in range(p):
        for v in pos_clauses[j]:
            add_u(sP[j], uP_idx[j][v], ("pos", j, v))
    for jp in range(q):
        for w in neg_clauses[jp]:
            add_u(uN_idx[jp][w], tN[jp], ("neg", jp, w))

    # (E1) Inside each positive clause j
    for j in range(p):
        fix(tP[j], sP[j])
        for v in pos_clauses[j]:
            fix(uP_idx[j][v], tP[j])
        row = uP[j]
        for i1 in range(len(row)):
            for i2 in range(i1 + 1, len(row)):
                fix(row[i1], row[i2])

    # (E2) Inside each negative clause jp
    for jp in range(q):
        fix(tN[jp], sN[jp])
        for w in neg_clauses[jp]:
            fix(sN[jp], uN_idx[jp][w])
        row = uN[jp]
        for i1 in range(len(row)):
            for i2 in range(i1 + 1, len(row)):
                fix(row[i1], row[i2])

    # (E3) Between positive clause j and negative clause jp
    B = [[] for _ in range(p)]
    prot = set()
    for j in range(p):
        prot.add((sP[j], tP[j]))
        ps = set(pos_clauses[j])
        for jp in range(q):
            ns = set(neg_clauses[jp])
            fix(sP[j], sN[jp])
            fix(sP[j], tN[jp])
            fix(tP[j], sN[jp])
            fix(tP[j], tN[jp])
            for w in neg_clauses[jp]:
                if w in ps:
                    fix(uN_idx[jp][w], sP[j])
                    fix(uN_idx[jp][w], tP[j])
                else:
                    fix(sP[j], uN_idx[jp][w])
                    fix(tP[j], uN_idx[jp][w])
            for v in pos_clauses[j]:
                fix(uP_idx[j][v], sN[jp])
                if v in ns:
                    fix(tN[jp], uP_idx[j][v])
                else:
                    fix(uP_idx[j][v], tN[jp])
            for v in pos_clauses[j]:
                for w in neg_clauses[jp]:
                    if v == w:
                        fix(uP_idx[j][v], uN_idx[jp][w])
                    else:
                        fix(uN_idx[jp][w], uP_idx[j][v])
            if ps.intersection(ns):
                B[j].append(jp)
                prot.add((tN[jp], sP[j]))
    for jp in range(q):
        prot.add((sN[jp], tN[jp]))

    # (E4) Between distinct positive clauses j != j2
    for j in range(p):
        for j2 in range(p):
            if j == j2:
                continue
            fix(tP[j], sP[j2])
            for u in uP[j2]:
                fix(tP[j], u)
                fix(sP[j], u)
            if j < j2:
                fix(sP[j], sP[j2])
                fix(tP[j], tP[j2])
                for u1 in uP[j]:
                    for u2 in uP[j2]:
                        fix(u1, u2)

    # (E5) Between distinct negative clauses jp != jp2
    for jp in range(q):
        for jp2 in range(q):
            if jp == jp2:
                continue
            fix(tN[jp], sN[jp2])
            for u in uN[jp]:
                fix(u, sN[jp2])
                fix(u, tN[jp2])
            if jp < jp2:
                fix(sN[jp], sN[jp2])
                fix(tN[jp], tN[jp2])
                for u1 in uN[jp]:
                    for u2 in uN[jp2]:
                        fix(u1, u2)

    # (E6) Helper vertices: exactly one K_y per core vertex y, plus J
    all_K = []
    tP_map = {tP[j]: j for j in range(p)}
    sP_map = {sP[j]: j for j in range(p)}
    tN_map = {tN[jp]: jp for jp in range(q)}
    for y in range(core_n):
        ky = add_v("K_" + verts[y])
        all_K.append(ky)
        beats = {y}
        if y in tP_map:
            j = tP_map[y]
            beats.add(sP[j])
            for jp in B[j]:
                beats.add(sN[jp])
                beats.add(tN[jp])
        elif y in sP_map:
            j = sP_map[y]
            for jp in B[j]:
                beats.add(sN[jp])
                beats.add(tN[jp])
        elif y in tN_map:
            jp = tN_map[y]
            beats.add(sN[jp])
        for z in range(core_n):
            if z in beats:
                fix(ky, z)
            else:
                fix(z, ky)
    J = add_v("J")
    for z in range(core_n):
        fix(z, J)
    for k in all_K:
        fix(J, k)
    for i1 in range(len(all_K)):
        for i2 in range(i1 + 1, len(all_K)):
            fix(all_K[i1], all_K[i2])

    n = len(verts)
    require(n == 2 * core_n + 1, "expected |V| = 2|V_core| + 1")
    # Verify exact partition of all unordered pairs (n*(n-1) == 2*(|fixed|+|unfixed|))
    require(2 * (len(fixed) + len(unfixed)) == n * (n - 1), "incomplete or over-fixed pair set")

    X = set(sP).union(sN).union(tN)
    return {
        "verts": verts,
        "X": X,
        "fixed": fixed,
        "unfixed": unfixed,
        "u_set": u_set,
        "prot": prot,
        "sP": sP,
        "tP": tP,
        "uP_idx": uP_idx,
        "sN": sN,
        "tN": tN,
        "uN_idx": uN_idx,
        "B": B,
        "pos": pos_clauses,
        "neg": neg_clauses,
    }


def audit_claims_a_and_b(inst):
    verts = inst["verts"]
    n = len(verts)
    X = inst["X"]
    fixed = inst["fixed"]
    u_set = inst["u_set"]
    prot = inst["prot"]
    sP = inst["sP"]
    tP = inst["tP"]
    uP_idx = inst["uP_idx"]
    sN = inst["sN"]
    tN = inst["tN"]
    uN_idx = inst["uN_idx"]
    pos = inst["pos"]
    neg = inst["neg"]

    def pk(a, b):
        return (a, b) if a < b else (b, a)

    # Claim A: every non-protected (x, y) with x in X, y != x has a fixed 1- or 2-step path
    non_prot_ok = 0
    for x in sorted(X):
        for y in range(n):
            if x == y or (x, y) in prot:
                continue
            if (x, y) in fixed:
                non_prot_ok = non_prot_ok + 1
                continue
            found = False
            for z in range(n):
                if (x, z) in fixed and (z, y) in fixed:
                    found = True
                    break
            require(found, "Claim A failed: " + verts[x] + " -> " + verts[y])
            non_prot_ok = non_prot_ok + 1

    # Claim B: every protected (x, y) has (y, x) fixed and exact allowed intermediate set
    expected_mids = {}
    for j in range(len(pos)):
        expected_mids[(sP[j], tP[j])] = {uP_idx[j][v] for v in pos[j]}
        for jp in inst["B"][j]:
            ov = sorted(set(pos[j]).intersection(set(neg[jp])))
            require(len(ov) == 1, "linearity failed inside audit")
            vstar = ov[0]
            expected_mids[(tN[jp], sP[j])] = {uP_idx[j][vstar], uN_idx[jp][vstar]}
    for jp in range(len(neg)):
        expected_mids[(sN[jp], tN[jp])] = {uN_idx[jp][w] for w in neg[jp]}
    require(set(expected_mids.keys()) == prot, "prot mismatch")

    for x, y in sorted(prot):
        require((y, x) in fixed, "missing reverse edge y->x")
        actual = set()
        for z in range(n):
            if z == x or z == y:
                continue
            e1 = (x, z) in fixed or pk(x, z) in u_set
            e2 = (z, y) in fixed or pk(z, y) in u_set
            if e1 and e2:
                actual.add(z)
        require(actual == expected_mids[(x, y)], "Claim B failed for " + verts[x] + "," + verts[y])
    return non_prot_ok, len(prot)


def build_adj_from_assignment(inst, alpha):
    n = len(inst["verts"])
    adj = [[0] * n for _ in range(n)]
    for a, b in inst["fixed"]:
        adj[a][b] = 1
    for a, b, meta in inst["unfixed"]:
        kind, idx, var = meta
        val = alpha[var] if kind == "pos" else (1 - alpha[var])
        if val == 1:
            adj[a][b] = 1
        else:
            adj[b][a] = 1
    return adj


def extract_assignment_from_adj(inst, n_vars, adj):
    alpha = [0] * n_vars
    for j in range(len(inst["pos"])):
        for v in inst["pos"][j]:
            if adj[inst["sP"][j]][inst["uP_idx"][j][v]] == 1:
                alpha[v] = 1
    return tuple(alpha)


def check_exhaustive_pwss_uc(inst, n_vars):
    n = len(inst["verts"])
    unfixed = inst["unfixed"]
    X = inst["X"]
    base = [[0] * n for _ in range(n)]
    for a, b in inst["fixed"]:
        base[a][b] = 1
    found_adj = None
    for bits in iter_bits(len(unfixed)):
        adj = [list(row) for row in base]
        for i in range(len(unfixed)):
            a, b, _ = unfixed[i]
            if bits[i] == 1:
                adj[a][b] = 1
            else:
                adj[b][a] = 1
        uc = is_uc_by_kings(n, adj)
        if X <= uc:
            require(uc == is_uc_by_covering(n, adj), "UC mismatch on witness")
            found_adj = adj
            break
    if found_adj is not None:
        ext = extract_assignment_from_adj(inst, n_vars, found_adj)
        require(check_monotone_assignment(ext, inst["pos"], inst["neg"]), "extracted assignment invalid")
        return True
    return False


def main():
    nodes, imports, binops = self_audit()
    print("AST_SELF_AUDIT=PASS imports=" + str(imports) + " binops=" + str(binops) + " nodes=" + str(nodes))

    equiv_cnt = check_covering_king_equiv()

    # Suite 2: Exhaustive 2^|U| checks on Linear Monotone 3-SAT instances (|U| <= 12)
    lm_cases = [
        ("UNSAT_unit", 1, [(0,)], [(0,)]),
        ("SAT_disj", 2, [(0,)], [(1,)]),
        ("UNSAT_2cl", 2, [(0, 1)], [(0,), (1,)]),
        ("UNSAT_4cl", 2, [(0,), (1,)], [(0, 1)]),
        ("UNSAT_pair", 3, [(0, 1, 2)], [(0,), (1,), (2,)]),
        ("SAT_lin1", 3, [(0, 1, 2)], [(0,), (1,)]),
        ("UNSAT_lin2", 3, [(0, 1), (2,)], [(0,), (1, 2)]),
        ("SAT_lin_cyc", 4, [(0, 1), (2, 3)], [(0, 2), (1, 3)]),
        ("SAT_lin_3", 4, [(0, 1), (2, 3), (0,)], [(0, 2), (1, 3), (2,)]),
        ("UNSAT_lin_K33", 4, [(0, 1), (2, 3)], [(0, 2), (1, 2), (0, 3), (1, 3)]),
        ("SAT_lin_rand1", 4, [(0, 1), (2, 3)], [(0, 2), (1, 3), (3,)]),
        ("SAT_lin_tri", 6, [(0, 1), (1, 2), (0, 2)], [(0, 3), (1, 4), (2, 5)]),
        ("UNSAT_lin_3core", 3, [(0, 1), (1, 2), (2,)], [(0, 2), (1,), (0,)]),
    ]
    lm_sat = 0
    lm_unsat = 0
    total_nonprot = 0
    total_prot = 0
    for name, nv, pc, nc in lm_cases:
        inst = step3_linear_to_pwss_uc(nv, pc, nc)
        np_ok, pr_ok = audit_claims_a_and_b(inst)
        total_nonprot = total_nonprot + np_ok
        total_prot = total_prot + pr_ok
        alpha = sat_monotone(nv, pc, nc)
        expected = alpha is not None
        actual = check_exhaustive_pwss_uc(inst, nv)
        require(actual == expected, "LM3SAT mismatch on " + name)
        if expected:
            adj_w = build_adj_from_assignment(inst, alpha)
            require(inst["X"] <= is_uc_by_covering(len(inst["verts"]), adj_w), "forward witness failed on " + name)
            lm_sat = lm_sat + 1
        else:
            lm_unsat = lm_unsat + 1

    # Suite 3: End-to-end 3-SAT -> Monotone 3-SAT -> Linear Monotone 3-SAT -> PWSS_UC structural & witness audit
    sat3_cases = [
        ("3sat_all_pos", 3, [[(0, 1), (1, 1), (2, 1)]]),
        ("3sat_mixed_sat", 3, [[(0, 1), (1, -1), (2, 1)], [(0, -1), (1, 1)], [(2, -1), (0, 1)]]),
        ("3sat_taut_dedup", 2, [[(0, 1), (0, -1), (1, 1)], [(0, 1), (0, 1), (1, -1)]]),
        ("3sat_unsat_2var", 2, [[(0, 1), (1, 1)], [(0, 1), (1, -1)], [(0, -1), (1, 1)], [(0, -1), (1, -1)]]),
        ("3sat_unsat_3var_8cl", 3, [
            [(0, s0), (1, s1), (2, s2)]
            for s0 in (1, -1) for s1 in (1, -1) for s2 in (1, -1)
        ]),
        ("3sat_triv_taut", 2, [[(0, 1), (0, -1)]]),
        ("3sat_only_neg", 2, [[(0, -1), (1, -1)]]),
    ]
    sat3_checked = 0
    sat3_max_v = 0
    for name, nv0, cls in sat3_cases:
        a0 = sat_3sat(nv0, cls)
        nv1, pc1, nc1, status = step1_3sat_to_monotone(nv0, cls)
        if status == "SAT_TRIV":
            require(a0 is not None, "bad SAT_TRIV on " + name)
            sat3_checked = sat3_checked + 1
            continue
        require(status == "OK", "unexpected status on " + name)
        a1 = sat_monotone(nv1, pc1, nc1)
        require((a0 is not None) == (a1 is not None), "Step 1 mismatch on " + name)
        if len(pc1) == 0 or len(nc1) == 0:
            require(a1 is not None, "empty P1 or N1 must be SAT")
            sat3_checked = sat3_checked + 1
            continue
        nv2, pc2, nc2, fresh = step2_monotone_to_linear(nv1, pc1, nc1)
        inst = step3_linear_to_pwss_uc(nv2, pc2, nc2)
        np_ok, pr_ok = audit_claims_a_and_b(inst)
        total_nonprot = total_nonprot + np_ok
        total_prot = total_prot + pr_ok
        if len(inst["verts"]) > sat3_max_v:
            sat3_max_v = len(inst["verts"])
        if a1 is not None:
            beta = extend_assignment_step2(nv1, a1, fresh, nv2)
            require(check_monotone_assignment(beta, pc2, nc2), "Step 2 forward failed on " + name)
            adj_w = build_adj_from_assignment(inst, beta)
            require(inst["X"] <= is_uc_by_kings(len(inst["verts"]), adj_w), "3-SAT witness kings failed on " + name)
            require(inst["X"] <= is_uc_by_covering(len(inst["verts"]), adj_w), "3-SAT witness covering failed on " + name)
            ext = extract_assignment_from_adj(inst, nv2, adj_w)
            require(check_monotone_assignment(ext, pc2, nc2), "3-SAT extract failed on " + name)
            require(check_monotone_assignment(ext[:nv1], pc1, nc1), "Step 2 backward failed on " + name)
        sat3_checked = sat3_checked + 1

    print(
        "PWSS_UC_VERIFY_OK equiv_comps=" + str(equiv_cnt)
        + " lm_sat=" + str(lm_sat)
        + " lm_unsat=" + str(lm_unsat)
        + " sat3_cases=" + str(sat3_checked)
        + " sat3_max_v=" + str(sat3_max_v)
        + " non_prot_checked=" + str(total_nonprot)
        + " prot_checked=" + str(total_prot)
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
