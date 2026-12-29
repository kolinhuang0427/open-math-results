"""Pure-integer, AST-audited verification for PW2(d*, C') on maximin.

Verifies Lemmas 1-3 and Theorem 1 from PROOF.md for arXiv:1106.5448v1
(Conitzer, Walsh, Xia, AAAI-11): PW2(d*, C') with partial orders for maximin
is in P (O(n m^3) time, O(n m^2) decision time after transitive closure).

Strict constraints enforced by internal AST audit:
- imports == {'ast', 'sys'}
- zero float/complex literals or calls
- only Add/Sub/Mult in ast.BinOp and ast.AugAssign
- zero bitwise/division/modulo/power operators, zero Invert
"""

import ast
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    count = 0
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom: " + str(node.module))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("forbidden AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("forbidden Invert")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in (
                "float",
                "complex",
                "eval",
                "exec",
                "compile",
                "__import__",
            ):
                raise AssertionError("forbidden call: " + node.func.id)
    assert imports == {"ast", "sys"}, "unexpected imports: " + str(sorted(imports))
    print("AST_AUDIT_OK nodes=" + str(count) + " imports=" + str(sorted(imports)))


# ---------------------------------------------------------------------------
# Strict partial order utilities (represented as frozenset of (x, y) pairs
# meaning x > y, on vertex set {0, 1, ..., m - 1})
# ---------------------------------------------------------------------------


def transitive_closure(m, edges):
    reach = []
    for i in range(m):
        row = [False] * m
        reach.append(row)
    for x, y in edges:
        reach[x][y] = True
    for k in range(m):
        rk = reach[k]
        for i in range(m):
            if reach[i][k]:
                ri = reach[i]
                for j in range(m):
                    if rk[j]:
                        ri[j] = True
    out = set()
    for i in range(m):
        for j in range(m):
            if reach[i][j]:
                out.add((i, j))
    return frozenset(out)


def is_strict_poset(m, rel):
    for x in range(m):
        if (x, x) in rel:
            return False
    for x, y in rel:
        if (y, x) in rel:
            return False
        for z in range(m):
            if (y, z) in rel and (x, z) not in rel:
                return False
    return True


def all_permutations(items):
    if len(items) == 0:
        return [()]
    result = []
    for idx in range(len(items)):
        head = items[idx]
        rest = items[:idx] + items[idx + 1 :]
        for tail in all_permutations(rest):
            result.append((head,) + tail)
    return result


def linear_extensions(m, rel, perms_cache):
    exts = []
    for perm in perms_cache[m]:
        pos = [0] * m
        for idx in range(m):
            pos[perm[idx]] = idx
        ok = True
        for x, y in rel:
            if pos[x] > pos[y]:
                ok = False
                break
        if ok:
            exts.append(perm)
    return exts


def perm_to_rel(perm):
    m = len(perm)
    pairs = set()
    for i in range(m):
        for j in range(i + 1, m):
            pairs.add((perm[i], perm[j]))
    return frozenset(pairs)


def margin_single(perm, x, y):
    for item in perm:
        if item == x:
            return 1
        if item == y:
            return -1
    raise AssertionError("elements not found in permutation")


def compute_margins(m, profile):
    mat = []
    for i in range(m):
        mat.append([0] * m)
    for perm in profile:
        for i in range(m):
            xi = perm[i]
            for j in range(i + 1, m):
                xj = perm[j]
                mat[xi][xj] = mat[xi][xj] + 1
                mat[xj][xi] = mat[xj][xi] - 1
    return mat


def maximin_winner_from_margins(m, mat, tie_order):
    best_x = None
    best_score = None
    for x in tie_order:
        sc = None
        for y in range(m):
            if y != x:
                val = mat[x][y]
                if sc is None or val < sc:
                    sc = val
        if best_score is None or sc > best_score:
            best_score = sc
            best_x = x
    return best_x, best_score


def add_gc_prime(m, mat, c, c_prime):
    new_mat = []
    for i in range(m):
        new_mat.append(list(mat[i]))
    for cp in c_prime:
        new_mat[cp][c] = new_mat[cp][c] + 2
        new_mat[c][cp] = new_mat[c][cp] - 2
    return new_mat


# ---------------------------------------------------------------------------
# Generate ALL labeled strict partial orders on {0, ..., m - 1}
# ---------------------------------------------------------------------------


def enumerate_labeled_posets(m):
    pairs = []
    for i in range(m):
        for j in range(m):
            if i != j:
                pairs.append((i, j))
    # Backtrack over transitive closed acyclic orientations using reach matrix
    results = []
    reach = []
    for i in range(m):
        reach.append([False] * m)

    # Order unordered pairs {i, j} with i < j; choose one of: none, i->j, j->i
    upairs = []
    for i in range(m):
        for j in range(i + 1, m):
            upairs.append((i, j))

    seen = set()

    def copy_reach(r):
        out = []
        for row in r:
            out.append(list(row))
        return out

    def add_edge_closed(r, u, v):
        if u == v or r[v][u]:
            return None
        if r[u][v]:
            return r
        nr = copy_reach(r)
        # All x with x == u or x -> u, and all y with y == v or v -> y
        xs = [u]
        ys = [v]
        for k in range(m):
            if nr[k][u]:
                xs.append(k)
            if nr[v][k]:
                ys.append(k)
        for x in xs:
            for y in ys:
                if x == y or nr[y][x]:
                    return None
                nr[x][y] = True
        return nr

    def reach_to_key(r):
        out = set()
        for i in range(m):
            for j in range(m):
                if r[i][j]:
                    out.add((i, j))
        return frozenset(out)

    def backtrack(idx, r):
        if idx == len(upairs):
            key = reach_to_key(r)
            if key not in seen:
                seen.add(key)
                results.append(key)
            return
        u, v = upairs[idx]
        # Branch 1: already forced u->v or v->u
        if r[u][v] or r[v][u]:
            backtrack(idx + 1, r)
            return
        # Branch 2: leave incomparable
        backtrack(idx + 1, r)
        # Branch 3: orient u -> v
        nr1 = add_edge_closed(r, u, v)
        if nr1 is not None:
            backtrack(idx + 1, nr1)
        # Branch 4: orient v -> u
        nr2 = add_edge_closed(r, v, u)
        if nr2 is not None:
            backtrack(idx + 1, nr2)

    backtrack(0, reach)
    return results


# ---------------------------------------------------------------------------
# Lemmas 1, 2, 3 and Algorithm A (exact implementation from PROOF.md)
# ---------------------------------------------------------------------------


def topo_sort_subset(rel, nodes):
    node_set = set(nodes)
    indeg = {}
    for x in nodes:
        indeg[x] = 0
    for x, y in rel:
        if x in node_set and y in node_set:
            indeg[y] = indeg[y] + 1
    remaining = list(nodes)
    order = []
    while len(remaining) > 0:
        picked = None
        for x in remaining:
            if indeg[x] == 0:
                picked = x
                break
        assert picked is not None, "cycle detected in subset"
        order.append(picked)
        remaining.remove(picked)
        for y in remaining:
            if (picked, y) in rel:
                indeg[y] = indeg[y] - 1
    return order


def upward_push(m, rel, c):
    upper = []
    lower = []
    for a in range(m):
        if a == c:
            continue
        if (a, c) in rel:
            upper.append(a)
        else:
            lower.append(a)
    lu = topo_sort_subset(rel, upper)
    lw = topo_sort_subset(rel, lower)
    return tuple(lu + [c] + lw)


def lemma2_o0(m, rel, b, dstar):
    assert b != dstar and (dstar, b) not in rel
    a_set = {b}
    b_set = {dstar}
    for x in range(m):
        if (x, b) in rel:
            a_set.add(x)
        if (dstar, x) in rel:
            b_set.add(x)
    assert len(a_set.intersection(b_set)) == 0
    new_pairs = set(rel)
    for x in a_set:
        for y in b_set:
            new_pairs.add((x, y))
    return frozenset(new_pairs)


def canonical_extension(m, rel, c, dstar, b):
    if b == c:
        return upward_push(m, rel, c)
    if (dstar, b) in rel:
        return upward_push(m, rel, c)
    o0 = lemma2_o0(m, rel, b, dstar)
    return upward_push(m, o0, c)


def algorithm_a(m, tie_order, poset_profile, c, dstar):
    pos_c = tie_order.index(c)
    pos_d = tie_order.index(dstar)
    delta = 1 if pos_d < pos_c else 0
    closed_profile = []
    for rel in poset_profile:
        closed_profile.append(transitive_closure(m, rel))
    # Also verify shortcut formula agrees with explicit witness margins!
    for b in range(m):
        if b == dstar:
            continue
        witness = []
        shortcut_diff = {}
        for a in range(m):
            if a != c:
                shortcut_diff[a] = 0
        for rel in closed_profile:
            lstar = canonical_extension(m, rel, c, dstar, b)
            witness.append(lstar)
            # Shortcut formula from Section 3
            if b == c:
                u_set = set()
                for x in range(m):
                    if x != c and (x, c) in rel:
                        u_set.add(x)
                zd = 0 if dstar in u_set else 1
                d_db = 1 - 2 * zd
                for a in range(m):
                    if a != c:
                        za = 0 if a in u_set else 1
                        shortcut_diff[a] = shortcut_diff[a] + (2 * za - 1 - d_db)
            elif (dstar, b) in rel:
                u_set = set()
                for x in range(m):
                    if x != c and (x, c) in rel:
                        u_set.add(x)
                for a in range(m):
                    if a != c:
                        za = 0 if a in u_set else 1
                        shortcut_diff[a] = shortcut_diff[a] + (2 * za - 2)
            else:
                u_set = set()
                for x in range(m):
                    if x != c and (x, c) in rel:
                        u_set.add(x)
                if (dstar, c) in rel:
                    u_set.add(b)
                    for x in range(m):
                        if (x, b) in rel:
                            u_set.add(x)
                for a in range(m):
                    if a != c:
                        za = 0 if a in u_set else 1
                        shortcut_diff[a] = shortcut_diff[a] + (2 * za)
        mat = compute_margins(m, witness)
        ok = True
        for a in range(m):
            if a != c:
                explicit_diff = mat[c][a] - mat[dstar][b]
                assert explicit_diff == shortcut_diff[a], "shortcut mismatch"
                if explicit_diff < delta:
                    ok = False
        if ok:
            # Verify witness really extends every partial order
            for idx in range(len(closed_profile)):
                w_rel = perm_to_rel(witness[idx])
                assert closed_profile[idx].issubset(w_rel)
            return True, witness
    return False, None


# ---------------------------------------------------------------------------
# Verification suites
# ---------------------------------------------------------------------------


def verify_lemmas_exhaustive(m, perms_cache):
    posets = enumerate_labeled_posets(m)
    if m == 3:
        assert len(posets) == 19, "expected 19 labeled posets for m=3, got " + str(len(posets))
    elif m == 4:
        assert len(posets) == 219, "expected 219 labeled posets for m=4, got " + str(len(posets))

    l2_checks = 0
    l3_checks = 0
    for rel in posets:
        assert is_strict_poset(m, rel)
        exts = linear_extensions(m, rel, perms_cache)
        assert len(exts) >= 1
        for c in range(m):
            for dstar in range(m):
                if c == dstar:
                    continue
                for b in range(m):
                    if b == dstar:
                        continue
                    # Check Lemma 2 explicitly when b != c and (d*, b) not in rel
                    if b != c and (dstar, b) not in rel:
                        o0 = lemma2_o0(m, rel, b, dstar)
                        tc_o0 = transitive_closure(m, rel.union({(b, dstar)}))
                        assert o0 == tc_o0
                        assert is_strict_poset(m, o0)
                        assert (b, dstar) in o0
                        u_o0 = set()
                        u_o = set()
                        for x in range(m):
                            if x != c and (x, c) in o0:
                                u_o0.add(x)
                            if x != c and (x, c) in rel:
                                u_o.add(x)
                        expected_u = set(u_o)
                        if (dstar, c) in rel:
                            expected_u.add(b)
                            for x in range(m):
                                if (x, b) in rel:
                                    expected_u.add(x)
                        assert u_o0 == expected_u
                        # Check linear extension equivalence in Lemma 2(1)
                        exts_o0 = set(linear_extensions(m, o0, perms_cache))
                        exts_filt = set()
                        for ext in exts:
                            if margin_single(ext, b, dstar) == 1:
                                exts_filt.add(ext)
                        assert exts_o0 == exts_filt
                        l2_checks = l2_checks + 1

                    # Check Lemma 3
                    lstar = canonical_extension(m, rel, c, dstar, b)
                    assert rel.issubset(perm_to_rel(lstar))
                    if b != c and (dstar, b) not in rel:
                        assert margin_single(lstar, b, dstar) == 1
                    dstar_b_star = margin_single(lstar, dstar, b)
                    for ext in exts:
                        dstar_b = margin_single(ext, dstar, b)
                        for a in range(m):
                            if a == c:
                                continue
                            lhs = margin_single(lstar, c, a) - dstar_b_star
                            rhs = margin_single(ext, c, a) - dstar_b
                            assert lhs >= rhs
                            l3_checks = l3_checks + 1
    print(
        "EXHAUSTIVE_LEMMAS_OK m="
        + str(m)
        + " posets="
        + str(len(posets))
        + " l2_checks="
        + str(l2_checks)
        + " l3_checks="
        + str(l3_checks)
    )


def mcgarvey_pair(m, x, y):
    rest = []
    for z in range(m):
        if z != x and z != y:
            rest.append(z)
    rev_rest = list(reversed(rest))
    return [tuple([x, y] + rest), tuple(rev_rest + [x, y])]


def verify_pw2_instance(name, m, tie_order, poset_profile, c, dstar, c_prime, expected_rc, expected_rd, perms_cache):
    # Verify PW2(d*, C') conditions (1), (2), (3) over ALL extensions
    ext_lists = []
    for rel in poset_profile:
        closed = transitive_closure(m, rel)
        exts = linear_extensions(m, closed, perms_cache)
        assert len(exts) >= 1
        ext_lists.append(exts)

    def iter_profiles(idx, acc):
        if idx == len(ext_lists):
            yield acc
            return
        for ext in ext_lists[idx]:
            acc.append(ext)
            for p in iter_profiles(idx + 1, acc):
                yield p
            acc.pop()

    rc_count = 0
    rd_count = 0
    total = 0
    for prof in iter_profiles(0, []):
        total = total + 1
        mat = compute_margins(m, prof)
        w, _ = maximin_winner_from_margins(m, mat, tie_order)
        mat2 = add_gc_prime(m, mat, c, c_prime)
        w2, _ = maximin_winner_from_margins(m, mat2, tie_order)
        # Condition (3): only c and d* may win
        assert w == c or w == dstar, name + ": forbidden winner " + str(w)
        if w == c:
            rc_count = rc_count + 1
            # Condition (1): adding G_{C'} flips winner to d*
            assert w2 == dstar, name + ": cond (1) failed, w2=" + str(w2)
        else:
            rd_count = rd_count + 1
            # Condition (2): adding G_{C'} preserves winner
            assert w2 == w, name + ": cond (2) failed, w2=" + str(w2)

    assert (rc_count > 0) == expected_rc, name + ": rc mismatch"
    assert (rd_count > 0) == expected_rd, name + ": rd mismatch"
    ans, witness = algorithm_a(m, tie_order, poset_profile, c, dstar)
    assert ans == expected_rc, name + ": algorithm_a mismatch"
    if ans:
        mat_w = compute_margins(m, witness)
        ww, _ = maximin_winner_from_margins(m, mat_w, tie_order)
        assert ww == c, name + ": witness does not elect c"
    print(
        "PW2_INSTANCE_OK name="
        + name
        + " exts="
        + str(total)
        + " rc="
        + str(rc_count)
        + " rd="
        + str(rd_count)
        + " alg="
        + str(ans)
    )


def verify_twowinner_profile_suite(perms_cache):
    # Verify Algorithm A against brute force on diverse 2-vote and 3-vote
    # m=4 partial-order profiles (with ties broken both ways) where we first
    # add dummy sink votes or directly filter to instances satisfying R_x = empty
    # for x not in {c, d*}. Also test directly against the equivalence:
    # "exists P: s_P(c) >= s_P(d*) + delta".
    m = 4
    c = 1
    dstar = 0
    # Rich hand-picked posets featuring transitive cascades across {c, d*, 2, 3}
    p_empty = frozenset()
    p_dc = frozenset({(0, 1)})
    p_dc_ab = frozenset({(0, 1), (2, 3)})
    p_cascade1 = transitive_closure(m, {(0, 1), (3, 2)})  # if 2>0 then 3>1
    p_cascade2 = transitive_closure(m, {(0, 1), (2, 3)})  # if 3>0 then 2>1
    p_chain_bd = transitive_closure(m, {(2, 0), (0, 1)})
    p_chain_db = transitive_closure(m, {(0, 2), (1, 3)})
    p_fork = transitive_closure(m, {(2, 0), (3, 0)})
    p_mix1 = transitive_closure(m, {(1, 2), (2, 0)})
    p_mix2 = transitive_closure(m, {(3, 1), (0, 2)})
    p_top_u = transitive_closure(m, {(2, 1), (2, 3)})
    pool = [
        p_empty,
        p_dc,
        p_dc_ab,
        p_cascade1,
        p_cascade2,
        p_chain_bd,
        p_chain_db,
        p_fork,
        p_mix1,
        p_mix2,
        p_top_u,
    ]
    checked = 0
    yes_cnt = 0
    no_cnt = 0
    for i in range(len(pool)):
        for j in range(i, len(pool)):
            prof_po = [pool[i], pool[j]]
            ext0 = linear_extensions(m, pool[i], perms_cache)
            ext1 = linear_extensions(m, pool[j], perms_cache)
            for tie_order in [(0, 1, 2, 3), (1, 0, 2, 3)]:
                delta = 1 if tie_order.index(dstar) < tie_order.index(c) else 0
                brute = False
                for l0 in ext0:
                    for l1 in ext1:
                        mat = compute_margins(m, [l0, l1])
                        sc = min([mat[c][a] for a in range(m) if a != c])
                        sd = min([mat[dstar][b] for b in range(m) if b != dstar])
                        if sc >= sd + delta:
                            brute = True
                            break
                    if brute:
                        break
                ans, witness = algorithm_a(m, tie_order, prof_po, c, dstar)
                assert ans == brute, "mismatch on pair (" + str(i) + "," + str(j) + ")"
                if ans:
                    mat_w = compute_margins(m, witness)
                    sc_w = min([mat_w[c][a] for a in range(m) if a != c])
                    sd_w = min([mat_w[dstar][b] for b in range(m) if b != dstar])
                    assert sc_w >= sd_w + delta
                    yes_cnt = yes_cnt + 1
                else:
                    no_cnt = no_cnt + 1
                checked = checked + 1

    # Also test 3-vote profiles (diverse triples)
    triples = [
        [p_cascade1, p_cascade2, p_dc],
        [p_cascade1, p_cascade2, p_mix2],
        [p_chain_bd, p_mix1, p_fork],
        [p_dc_ab, p_cascade1, p_top_u],
        [p_mix1, p_mix2, p_chain_db],
        [p_cascade1, p_cascade1, p_cascade2],
        [p_empty, p_cascade1, p_mix2],
        [p_top_u, p_fork, p_dc],
    ]
    for tidx in range(len(triples)):
        prof_po = triples[tidx]
        e0 = linear_extensions(m, prof_po[0], perms_cache)
        e1 = linear_extensions(m, prof_po[1], perms_cache)
        e2 = linear_extensions(m, prof_po[2], perms_cache)
        for tie_order in [(0, 1, 2, 3), (1, 0, 2, 3)]:
            delta = 1 if tie_order.index(dstar) < tie_order.index(c) else 0
            brute = False
            for l0 in e0:
                for l1 in e1:
                    for l2 in e2:
                        mat = compute_margins(m, [l0, l1, l2])
                        sc = min([mat[c][a] for a in range(m) if a != c])
                        sd = min([mat[dstar][b] for b in range(m) if b != dstar])
                        if sc >= sd + delta:
                            brute = True
                            break
                    if brute:
                        break
                if brute:
                    break
            ans, witness = algorithm_a(m, tie_order, prof_po, c, dstar)
            assert ans == brute, "mismatch on triple " + str(tidx)
            if ans:
                mat_w = compute_margins(m, witness)
                sc_w = min([mat_w[c][a] for a in range(m) if a != c])
                sd_w = min([mat_w[dstar][b] for b in range(m) if b != dstar])
                assert sc_w >= sd_w + delta
                yes_cnt = yes_cnt + 1
            else:
                no_cnt = no_cnt + 1
            checked = checked + 1

    print(
        "TWOWINNER_SUITE_OK checked="
        + str(checked)
        + " yes="
        + str(yes_cnt)
        + " no="
        + str(no_cnt)
    )


def verify_examples():
    m = 4
    # Candidates: 0=d*, 1=c, 2=u, 3=z; C'={2}
    dstar, c, u, z = 0, 1, 2, 3
    perms_cache = {m: all_permutations([0, 1, 2, 3])}

    # Example A: d* >_T c >_T u >_T z (YES, both R_c and R_{d*} nonempty)
    o1 = frozenset({(dstar, u), (dstar, z), (c, u), (c, z), (u, z)})
    p2_a = (
        mcgarvey_pair(m, c, z) * 4
        + mcgarvey_pair(m, dstar, z) * 4
        + mcgarvey_pair(m, z, u) * 4
        + mcgarvey_pair(m, u, dstar) * 1
    )
    assert len(p2_a) == 26
    prof_a = [o1] + [perm_to_rel(v) for v in p2_a]
    verify_pw2_instance("ExampleA_YES", m, (0, 1, 2, 3), prof_a, c, dstar, [u], True, True, perms_cache)

    # Example A': NO-instance (fix d* > c in O1)
    prof_ap = [perm_to_rel((dstar, c, u, z))] + [perm_to_rel(v) for v in p2_a]
    verify_pw2_instance("ExampleAp_NO", m, (0, 1, 2, 3), prof_ap, c, dstar, [u], False, True, perms_cache)

    # Example B: c >_T d* >_T u >_T z (YES, both R_c and R_{d*} nonempty)
    p2_b = (
        [(dstar, c, u, z)]
        + mcgarvey_pair(m, c, z) * 3
        + mcgarvey_pair(m, dstar, z) * 3
        + mcgarvey_pair(m, z, u) * 5
        + mcgarvey_pair(m, u, c) * 1
        + mcgarvey_pair(m, u, dstar) * 1
    )
    assert len(p2_b) == 27
    prof_b = [o1] + [perm_to_rel(v) for v in p2_b]
    verify_pw2_instance("ExampleB_YES", m, (1, 0, 2, 3), prof_b, c, dstar, [u], True, True, perms_cache)

    # Example B': NO-instance with c >_T d*
    prof_bp = [perm_to_rel((dstar, c, u, z))] + [perm_to_rel(v) for v in p2_b]
    verify_pw2_instance("ExampleBp_NO", m, (1, 0, 2, 3), prof_bp, c, dstar, [u], False, True, perms_cache)

    # Example C: 3 partial votes inside PW2(d*, {u}) (8 extensions; c wins on 1, d* on 7)
    o_d1 = transitive_closure(m, {(c, z), (dstar, z), (u, z), (c, u), (dstar, u)})
    o_d2 = transitive_closure(m, {(c, z), (dstar, z), (u, z), (c, u), (dstar, u)})
    o_d3 = transitive_closure(m, {(c, z), (dstar, z), (u, z), (c, u), (dstar, u)})
    p2_d = (
        mcgarvey_pair(m, c, z) * 6
        + mcgarvey_pair(m, dstar, z) * 6
        + mcgarvey_pair(m, z, u) * 7
        + mcgarvey_pair(m, u, dstar) * 1
        + mcgarvey_pair(m, dstar, c) * 1
    )
    # 3 partial votes: D(c,u)=3, D(d*,u)=1, D(c,d*) in {-5, -3, -1, +1}
    # At D(c,d*)=+1: s(c)=min(3,1)=1, s(d*)=min(1,-1)=-1 -> c wins; +G_{u}: D'(c,u)=1, s'(c)=1!
    # Wait: need D(c,u)=1 (so subtract 2 via (u,c)) -> then at D(c,d*)=+1, s(c)=1, +G_{u}: D'(c,u)=-1 = s'(d*)!
    p2_d = p2_d + mcgarvey_pair(m, u, c) * 1
    prof_d = [o_d1, o_d2, o_d3] + [perm_to_rel(v) for v in p2_d]
    verify_pw2_instance("ExampleC_3partial_YES", m, (0, 1, 2, 3), prof_d, c, dstar, [u], True, True, perms_cache)


def main():
    ast_audit(sys.argv[0])
    perms_cache = {
        3: all_permutations([0, 1, 2]),
        4: all_permutations([0, 1, 2, 3]),
    }
    verify_lemmas_exhaustive(3, perms_cache)
    verify_lemmas_exhaustive(4, perms_cache)
    verify_twowinner_profile_suite(perms_cache)
    verify_examples()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
