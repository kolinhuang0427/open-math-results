"""Pure-integer verification script for Chandran-Lozin-Subramanian (2005) invariants.

Checks:
1. Explicit k-EPT representation of co-C_8 for k = 2..10 (3k+3 vertices, 3k+2 edges).
2. Explicit 1-EPT representation of co-C_6 on K_{1,5}.
3. Explicit k-EPT representation of C_n (n-pie) for k = 1..5, n = 3..9.
4. Exhaustive 3-pie elimination for n = 9, 10, 11, 12 (all k >= 2) plus n = 8 sanity check,
   and gap >= 5 check for n = 13..25.
5. Exhaustive m = 4 laminar 2-cover enumeration for n = 9 Case B (6 families) and exhaustive
   m = 5 bipartition check for even and odd Case B.
6. Exhaustive check of the ultrametric partition hitting lemmas for m = 3 and m = 4.
7. Circular permutation C_{2k} representation for k = 2..12 (exact integer crossing test),
   co-C_4 witness, and non-comparability forcing-chain check for co-C_n, n = 5..12.
"""

import ast
import sys


def self_audit(path):
    """Enforce strict pure-integer AST whitelist."""
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = {"Add", "Sub", "Mult"}
    allowed_unops = {"Not", "USub"}
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    attr_open = 0
    nodes = 0
    banned_names = {"eval", "exec", "pow", "round", "float"}
    dunder_imp = "_" + "_" + "import" + "_" + "_"
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden: " + str(node.module))
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                fconsts = fconsts + 1
        elif isinstance(node, ast.Attribute):
            if node.attr == "open":
                attr_open = attr_open + 1
        elif isinstance(node, ast.Name):
            if node.id == dunder_imp:
                raise AssertionError("Banned name: " + node.id)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls = open_calls + 1
            elif isinstance(node.func, ast.Name) and node.func.id in banned_names:
                raise AssertionError("Banned call: " + node.func.id)
    assert imports == allowed_imports, "Unexpected imports: " + str(sorted(imports))
    assert binops <= allowed_binops, "Unexpected binops: " + str(sorted(binops))
    assert len(augops) == 0, "Unexpected augops: " + str(sorted(augops))
    assert unops <= allowed_unops, "Unexpected unops: " + str(sorted(unops))
    assert fconsts == 0, "Float/complex constants found: " + str(fconsts)
    assert open_calls == 1, "Expected exactly 1 open call, got " + str(open_calls)
    assert attr_open == 0, "Attribute .open forbidden: " + str(attr_open)
    return (
        "AST_SELF_AUDIT=PASS"
        + " imports="
        + str(sorted(imports))
        + " binops="
        + str(sorted(binops))
        + " augops="
        + str(sorted(augops))
        + " unops="
        + str(sorted(unops))
        + " fconsts="
        + str(fconsts)
        + " open_calls="
        + str(open_calls)
        + " nodes="
        + str(nodes)
    )


def int_mod(x, m):
    """Pure add/sub modulus returning value in 0..m-1."""
    r = x
    while r < 0:
        r = r + m
    while r >= m:
        r = r - m
    return r


def verify_cycle_diff(i, j, n):
    """Return True iff i and j are adjacent in C_n (so non-adjacent in co-C_n)."""
    d = j - i
    if d < 0:
        d = -d
    return d == 1 or d == n - 1


def verify_co_c8_k_ept(k):
    """Verify explicit k-EPT representation of co-C_8 on a (3k+3)-vertex tree."""
    nxt = 1
    stems = []
    tips = []
    edges = []
    s = 0
    while s < 3:
        prev = 0
        e_list = []
        step = 0
        while step < k - 1:
            e = (prev, nxt)
            edges.append(e)
            e_list.append(e)
            prev = nxt
            nxt = nxt + 1
            step = step + 1
        stems.append(set(e_list))
        tips.append(prev)
        s = s + 1
    leaf_counts = [2, 1, 2]
    leaves = [[], [], []]
    s = 0
    while s < 3:
        lf = 0
        while lf < leaf_counts[s]:
            e = (tips[s], nxt)
            edges.append(e)
            leaves[s].append(e)
            nxt = nxt + 1
            lf = lf + 1
        s = s + 1
    assert nxt == 3 * k + 3, "Vertex count mismatch"
    assert len(edges) == 3 * k + 2, "Edge count mismatch"

    def make_path(s1, l1, s2, l2):
        assert s1 != s2
        p = set(stems[s1]).union(stems[s2])
        p.add(leaves[s1][l1])
        p.add(leaves[s2][l2])
        return p

    specs = [
        (0, 1, 2, 0),
        (0, 0, 1, 0),
        (0, 1, 2, 1),
        (1, 0, 2, 0),
        (0, 0, 2, 1),
        (0, 1, 1, 0),
        (0, 0, 2, 0),
        (1, 0, 2, 1),
    ]
    paths = [make_path(a, b, c, d) for (a, b, c, d) in specs]
    for p in paths:
        deg = {}
        for u, v in p:
            deg[u] = deg.get(u, 0) + 1
            deg[v] = deg.get(v, 0) + 1
        vals = sorted(deg.values())
        assert vals.count(1) == 2 and vals.count(2) == len(vals) - 2
    i = 0
    while i < 8:
        j = i + 1
        while j < 8:
            inter = len(paths[i].intersection(paths[j]))
            want_adj = not verify_cycle_diff(i, j, 8)
            assert (inter >= k) == want_adj
            if not want_adj:
                assert inter == k - 1
            j = j + 1
        i = i + 1
    return len(edges)


def verify_co_c6_1_ept():
    """Verify explicit 1-EPT representation of co-C_6 on K_{1,5}."""
    paths = [{0, 1}, {2, 3}, {1, 4}, {0, 2}, {1, 3}, {2, 4}]
    i = 0
    while i < 6:
        j = i + 1
        while j < 6:
            inter = len(paths[i].intersection(paths[j]))
            want_adj = not verify_cycle_diff(i, j, 6)
            assert (inter >= 1) == want_adj
            j = j + 1
        i = i + 1
    return True


def verify_cn_k_ept(n, k):
    """Verify n-pie k-EPT representation of C_n on subdivided K_{1,n}."""
    branches = []
    b = 0
    while b < n:
        br = set()
        t = 0
        while t < k:
            br.add((b, t))
            t = t + 1
        branches.append(br)
        b = b + 1
    paths = []
    i = 0
    while i < n:
        nxt_i = i + 1
        if nxt_i == n:
            nxt_i = 0
        paths.append(branches[i].union(branches[nxt_i]))
        i = i + 1
    i = 0
    while i < n:
        j = i + 1
        while j < n:
            inter = len(paths[i].intersection(paths[j]))
            want_adj = verify_cycle_diff(i, j, n)
            assert (inter >= k) == want_adj
            j = j + 1
        i = i + 1
    return True


def build_3pie_states():
    """Build exact 21 abstract states for a 3-pie around hub h (all k >= 2)."""
    states = []
    for bt in ("AB", "BC", "CA"):
        for q0 in (0, 1):
            for q1 in (0, 1):
                qm = ""
                if q0 == 1:
                    qm = qm + bt[0]
                if q1 == 1:
                    qm = qm + bt[1]
                states.append((bt, qm))
    for bt in ("AO", "BO", "CO"):
        states.append((bt, ""))
        states.append((bt, bt[0]))
    for bt in ("subA", "subB", "subC"):
        states.append((bt, ""))
    return states


def three_pie_compat(s1, s2, is_cycle_edge):
    """Return False iff states (s1, s2) are provably incompatible for this pair."""
    b1, q1 = s1
    b2, q2 = s2
    always_hit = False
    for ch in q1:
        if ch in q2:
            always_hit = True
    never_hit = False
    if b1.startswith("sub") and b2.startswith("sub"):
        if b1 != b2:
            never_hit = True
    elif b1.startswith("sub"):
        if b1[3] not in b2:
            never_hit = True
    elif b2.startswith("sub"):
        if b2[3] not in b1:
            never_hit = True
    else:
        common = []
        for ch in b1:
            if ch in b2 and ch not in common:
                common.append(ch)
        if len(common) == 0:
            never_hit = True
        elif len(common) == 1:
            x = common[0]
            if x in ("A", "B", "C"):
                if (x in q1) != (x in q2):
                    never_hit = True
    if is_cycle_edge and always_hit:
        return False
    if (not is_cycle_edge) and never_hit:
        return False
    return True


def check_o_branch_valid(assign, n):
    """Enforce O-branch Q-equivalence for AO/BO/CO paths sharing h."""
    o_verts = []
    i = 0
    while i < n:
        bt, _ = assign[i]
        if len(bt) == 2 and bt[1] == "O":
            o_verts.append(i)
        i = i + 1
    if len(o_verts) < 2:
        return True
    idx_of = {}
    t = 0
    while t < len(o_verts):
        idx_of[o_verts[t]] = t
        t = t + 1
    parent = list(range(len(o_verts)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx = find(x)
        ry = find(y)
        if rx != ry:
            parent[rx] = ry

    for a in o_verts:
        la = assign[a][0][0]
        for b in o_verts:
            if b <= a:
                continue
            lb = assign[b][0][0]
            if la != lb and (not verify_cycle_diff(a, b, n)):
                union(idx_of[a], idx_of[b])
    for a in o_verts:
        la = assign[a][0][0]
        for b in o_verts:
            if b <= a:
                continue
            lb = assign[b][0][0]
            if la != lb and verify_cycle_diff(a, b, n):
                if find(idx_of[a]) == find(idx_of[b]):
                    return False
    return True


def solve_3pie_pattern(n, a, b, c, apply_o_rule):
    """Exact backtracking solver using frozenset domains, forward checking, and 2-Ray pruning."""
    states = build_3pie_states()
    sc = len(states)
    compat = [[None] * 2 for _ in range(sc)]
    s1_i = 0
    while s1_i < sc:
        e_set = set()
        n_set = set()
        s2_i = 0
        while s2_i < sc:
            if three_pie_compat(states[s1_i], states[s2_i], True):
                e_set.add(s2_i)
            if three_pie_compat(states[s1_i], states[s2_i], False):
                n_set.add(s2_i)
            s2_i = s2_i + 1
        compat[s1_i][1] = frozenset(e_set)
        compat[s1_i][0] = frozenset(n_set)
        s1_i = s1_i + 1

    has_q_set = {}
    in_x_set = {}
    no_q_set = {}
    for x in ("A", "B", "C"):
        hq = set()
        ix = set()
        nq = set()
        si = 0
        while si < sc:
            bt, qm = states[si]
            if not bt.startswith("sub"):
                if x in qm:
                    hq.add(si)
                if x in bt:
                    ix.add(si)
                    if x not in qm:
                        nq.add(si)
            si = si + 1
        has_q_set[x] = frozenset(hq)
        in_x_set[x] = frozenset(ix)
        no_q_set[x] = frozenset(nq)

    full_dom = frozenset(range(sc))
    doms = [full_dom] * n
    doms[a] = frozenset([states.index(("AB", "AB"))])
    doms[b] = frozenset([states.index(("BC", "BC"))])
    doms[c] = frozenset([states.index(("CA", "CA"))])

    def check_2ray(cur_doms):
        i = 0
        while i < n:
            d = cur_doms[i]
            if len(d) != 1:
                i = i + 1
                continue
            si = next(iter(d))
            bt, _ = states[si]
            if not bt.startswith("sub"):
                i = i + 1
                continue
            x = bt[3]
            hq = has_q_set[x]
            ix = in_x_set[x]
            nq = no_q_set[x]
            u = 0
            while u < n:
                v = u + 1
                if v >= n:
                    v = v - n
                w = u + 2
                if w >= n:
                    w = w - n
                if i != u and i != v and i != w:
                    if (
                        (not verify_cycle_diff(i, u, n))
                        and (not verify_cycle_diff(i, v, n))
                        and (not verify_cycle_diff(i, w, n))
                    ):
                        du = cur_doms[u]
                        dv = cur_doms[v]
                        dw = cur_doms[w]
                        if du <= ix and dv <= ix and dw <= ix:
                            if du <= hq and dw <= nq:
                                return False
                            if du <= nq and dw <= hq:
                                return False
                u = u + 1
            i = i + 1
        return True

    def propagate(cur_doms):
        changed = True
        while changed:
            changed = False
            i = 0
            while i < n:
                d = cur_doms[i]
                if len(d) == 0:
                    return False
                if len(d) == 1:
                    si = next(iter(d))
                    j = 0
                    while j < n:
                        if j != i:
                            ce = 1 if verify_cycle_diff(i, j, n) else 0
                            nd = cur_doms[j].intersection(compat[si][ce])
                            if len(nd) == 0:
                                return False
                            if len(nd) != len(cur_doms[j]):
                                cur_doms[j] = nd
                                changed = True
                        j = j + 1
                i = i + 1
            if not check_2ray(cur_doms):
                return False
        return True

    def backtrack(cur_doms):
        if not propagate(cur_doms):
            return False
        best_v = -1
        best_sz = sc + 1
        v = 0
        while v < n:
            sz = len(cur_doms[v])
            if sz > 1 and sz < best_sz:
                best_sz = sz
                best_v = v
            v = v + 1
        if best_v == -1:
            if not apply_o_rule:
                return True
            assign = [states[next(iter(cur_doms[v]))] for v in range(n)]
            return check_o_branch_valid(assign, n)
        for choice in sorted(cur_doms[best_v]):
            nxt_doms = list(cur_doms)
            nxt_doms[best_v] = frozenset([choice])
            if backtrack(nxt_doms):
                return True
        return False

    return backtrack(doms)


def verify_gap5_all_n(max_n):
    """For every n >= 13, every independent triple (0, b, c) has a cyclic gap >= 5."""
    n = 13
    while n <= max_n:
        b = 2
        while b <= n - 4:
            c = b + 2
            while c <= n - 2:
                g1 = b
                g2 = c - b
                g3 = n - c
                assert g1 >= 5 or g2 >= 5 or g3 >= 5
                c = c + 1
            b = b + 1
        n = n + 1
    return True


def verify_3pie_all():
    """Verify n=8 allows a 3-pie (sanity) and n=9,10,11,12 allow 0 realizable 3-pies."""
    surv_8 = 0
    b = 2
    while b <= 4:
        c = b + 2
        while c <= 6:
            if solve_3pie_pattern(8, 0, b, c, True):
                surv_8 = surv_8 + 1
            c = c + 1
        b = b + 1
    assert surv_8 > 0

    for n in (9, 10, 11, 12):
        surv = 0
        b = 2
        while b <= n - 4:
            c = b + 2
            while c <= n - 2:
                if solve_3pie_pattern(n, 0, b, c, True):
                    surv = surv + 1
                c = c + 1
            b = b + 1
        assert surv == 0
    verify_gap5_all_n(25)
    return surv_8


def is_laminar(fam):
    i = 0
    while i < len(fam):
        a = fam[i]
        j = i + 1
        while j < len(fam):
            b = fam[j]
            inter = a.intersection(b)
            if len(inter) != 0 and inter != a and inter != b:
                return False
            j = j + 1
        i = i + 1
    return True


def covers_with_at_most_2(target, fam_list):
    if target in fam_list:
        return True
    i = 0
    while i < len(fam_list):
        a = fam_list[i]
        if a <= target:
            b = target - a
            if len(b) != 0 and b in fam_list:
                return True
        i = i + 1
    return False


def all_subsets(items):
    """Return list of all frozenset subsets of items."""
    res = [frozenset()]
    for x in items:
        extra = []
        for s in res:
            extra.append(s.union(frozenset([x])))
        res = res + extra
    return res


def verify_m4_laminar_families():
    """Enumerate ALL laminar families on {0,1,2,3} 2-covering S1,S3,S5,S7,S8 for n=9 Case B."""
    elems = [0, 1, 2, 3]
    singletons = [frozenset([x]) for x in elems]
    nontriv = [s for s in all_subsets(elems) if len(s) >= 2 and len(s) <= 3]
    assert len(nontriv) == 10
    targets = [
        frozenset([2, 3]),
        frozenset([0, 3]),
        frozenset([0, 1]),
        frozenset([0, 1, 2]),
        frozenset([1, 2, 3]),
    ]
    found = []

    def canonical(fam):
        return tuple(sorted(tuple(sorted(s)) for s in fam))

    def rec(idx, cur):
        if idx == len(nontriv):
            fam_full = cur + singletons
            ok = True
            for t in targets:
                if not covers_with_at_most_2(t, fam_full):
                    ok = False
                    break
            if ok:
                found.append(canonical(cur))
            return
        rec(idx + 1, cur)
        cand = nontriv[idx]
        ok_lam = True
        for prev in cur:
            inter = prev.intersection(cand)
            if len(inter) != 0 and inter != prev and inter != cand:
                ok_lam = False
                break
        if ok_lam:
            cur.append(cand)
            rec(idx + 1, cur)
            cur.pop()

    rec(0, [])
    expected = sorted([
        canonical([frozenset([0, 1]), frozenset([2, 3])]),
        canonical([frozenset([1, 2]), frozenset([1, 2, 3])]),
        canonical([frozenset([1, 2])]),
        canonical([frozenset([1, 2]), frozenset([0, 1, 2])]),
        canonical([frozenset([1, 2]), frozenset([0, 3])]),
        canonical([frozenset([0, 2]), frozenset([1, 3])]),
    ])
    assert sorted(found) == expected
    return len(found)


def verify_m5_bipartitions():
    """Verify no nontrivial bipartition of {0,1,2,3,4} allows a laminar 2-cover (even or odd)."""
    full = frozenset([0, 1, 2, 3, 4])
    even_targets = []
    j = 0
    while j < 5:
        j1 = int_mod(j + 1, 5)
        even_targets.append(full - frozenset([j, j1]))
        j = j + 1
    odd_targets = []
    j = 0
    while j < 4:
        odd_targets.append(full - frozenset([j, j + 1]))
        j = j + 1
    odd_targets.append(full - frozenset([4]))
    odd_targets.append(full - frozenset([0]))

    subs = [s for s in all_subsets([0, 1, 2, 3, 4]) if len(s) >= 1 and len(s) <= 4]
    for label, targets in (("even", even_targets), ("odd", odd_targets)):
        for m1 in subs:
            if 0 not in m1:
                continue
            m2 = full - m1
            forced = []
            for t in targets:
                a = t.intersection(m1)
                b = t.intersection(m2)
                if len(a) != 0 and len(b) != 0:
                    forced.append(a)
                    forced.append(b)
            assert not is_laminar(forced), label + " m=5 unexpected bipartition"
    return True


def verify_ultrametric_partition_lemmas():
    """Exhaustively verify the partition hitting lemmas for m=3 and m=4."""
    def gen_partitions(n):
        res = []
        def rec(i, parts):
            if i == n:
                if len(parts) >= 2:
                    res.append([list(p) for p in parts])
                return
            for p in parts:
                p.append(i)
                rec(i + 1, parts)
                p.pop()
            parts.append([i])
            rec(i + 1, parts)
            parts.pop()
        rec(0, [])
        return res

    def part_of(parts, x):
        idx = 0
        while idx < len(parts):
            if x in parts[idx]:
                return idx
            idx = idx + 1
        raise AssertionError("Missing element")

    parts4 = gen_partitions(4)
    for pa in parts4:
        for pb in parts4:
            hit = False
            skip = 0
            while skip < 4:
                ts = [x for x in range(4) if x != skip]
                ac = {part_of(pa, x) for x in ts}
                bc = {part_of(pb, x) for x in ts}
                if len(ac) >= 2 and len(bc) >= 2:
                    hit = True
                    break
                skip = skip + 1
            assert hit

    parts3 = gen_partitions(3)
    for pa in parts3:
        for pb in parts3:
            hit = False
            i = 0
            while i < 3:
                j = i + 1
                while j < 3:
                    if part_of(pa, i) != part_of(pa, j) and part_of(pb, i) != part_of(pb, j):
                        hit = True
                    j = j + 1
                i = i + 1
            assert hit
    return len(parts4)


def cp_cross(oa, da, ob, db, mod_n):
    """Exact integer crossing test in universal cover R x [0,1] mod mod_n (|da-db| < mod_n)."""
    diff = da - db
    if diff < 0:
        diff = -diff
    assert diff < mod_n
    if da == db:
        return False
    if da > db:
        oa, da, ob, db = ob, db, oa, da
    delta = int_mod(oa - ob, mod_n)
    return delta > 0 and delta < (db - da)


def verify_circular_perm_c2k(max_k):
    """Verify explicit C_{2k} circular permutation diagrams for k = 2..max_k."""
    k = 2
    while k <= max_k:
        n = 2 * k
        mod_n = 4 * k
        ords = []
        ds = []
        bots = set()
        tops = set()
        j = 0
        while j < k:
            o_even = 4 * j
            d_even = 0
            ords.append(o_even)
            ds.append(d_even)
            bots.add(o_even)
            tops.add(int_mod(o_even + d_even, mod_n))
            o_odd = int_mod(4 * j - 1, mod_n)
            d_odd = 6
            ords.append(o_odd)
            ds.append(d_odd)
            bots.add(o_odd)
            tops.add(int_mod(o_odd + d_odd, mod_n))
            j = j + 1
        assert len(bots) == n and len(tops) == n
        i = 0
        while i < n:
            j = i + 1
            while j < n:
                got = cp_cross(ords[i], ds[i], ords[j], ds[j], mod_n)
                want = verify_cycle_diff(i, j, n)
                assert got == want
                j = j + 1
            i = i + 1
        k = k + 1
    ords4 = [0, 10, 2, 12]
    ds4 = [3, 3, 0, 0]
    i = 0
    while i < 4:
        j = i + 1
        while j < 4:
            got = cp_cross(ords4[i], ds4[i], ords4[j], ds4[j], 100)
            want = not verify_cycle_diff(i, j, 4)
            assert got == want
            j = j + 1
        i = i + 1
    return max_k - 1


def verify_co_cn_non_comparability(max_n):
    """Verify co-C_n (n=5..max_n) admits no transitive orientation via 2-coloring forcing."""
    n = 5
    while n <= max_n:
        edges = []
        edge_id = {}
        i = 0
        while i < n:
            j = i + 1
            while j < n:
                if not verify_cycle_diff(i, j, n):
                    eid = len(edges)
                    edges.append((i, j))
                    edge_id[(i, j)] = eid
                j = j + 1
            i = i + 1

        def get_var(x, y):
            if x < y:
                return (edge_id[(x, y)], 0)
            return (edge_id[(y, x)], 1)

        adj = [[] for _ in range(len(edges))]
        i = 0
        while i < n:
            nxt = i + 1
            if nxt == n:
                nxt = 0
            y = 0
            while y < n:
                if y != i and y != nxt:
                    if (not verify_cycle_diff(i, y, n)) and (not verify_cycle_diff(nxt, y, n)):
                        e1, f1 = get_var(i, y)
                        e2, f2 = get_var(y, nxt)
                        same = 1 - f1
                        if f2 == 1:
                            same = 1 - same
                        adj[e1].append((e2, same))
                        adj[e2].append((e1, same))
                y = y + 1
            i = i + 1
        color = [-1] * len(edges)
        ok = True
        s = 0
        while s < len(edges) and ok:
            if color[s] == -1:
                color[s] = 0
                stack = [s]
                while len(stack) > 0 and ok:
                    u = stack.pop()
                    for v, par in adj[u]:
                        want = color[u]
                        if par == 1:
                            want = 1 - want
                        if color[v] == -1:
                            color[v] = want
                            stack.append(v)
                        elif color[v] != want:
                            ok = False
                            break
            s = s + 1
        assert not ok
        n = n + 1
    return max_n - 4


def main():
    audit = self_audit(sys.argv[0])
    k = 2
    while k <= 10:
        verify_co_c8_k_ept(k)
        k = k + 1
    verify_co_c6_1_ept()
    pies = 0
    k = 1
    while k <= 5:
        n = 3
        while n <= 9:
            verify_cn_k_ept(n, k)
            pies = pies + 1
            n = n + 1
        k = k + 1
    surv8 = verify_3pie_all()
    m4_fams = verify_m4_laminar_families()
    verify_m5_bipartitions()
    p4_cnt = verify_ultrametric_partition_lemmas()
    c2k_cnt = verify_circular_perm_c2k(12)
    noncomp_cnt = verify_co_cn_non_comparability(12)
    print(audit)
    print(
        "DMTCS343_OK"
        + " co_c8_k=2..10"
        + " co_c6_1ept=1"
        + " cn_pies="
        + str(pies)
        + " pie3_n8="
        + str(surv8)
        + " pie3_n9_12=0"
        + " m4_fams="
        + str(m4_fams)
        + " m5_bip=0"
        + " parts4="
        + str(p4_cnt)
        + " cp_c2k="
        + str(c2k_cnt)
        + " co_cn_noncomp="
        + str(noncomp_cnt)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
