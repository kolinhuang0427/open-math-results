"""Pure-integer verifier for the conditional negative resolution of single-exponential
ETL model checking (Libkin, LMCS 2(3:2):1-31, 2006, §3.1, pp. 9-10).

Uses only ast and sys; strictly integer arithmetic (Add, Mult, Sub; Not only).
Checks:
1. Variant 2 (fixed |Sigma| = 8: root, cl, lit, var, pos, L, R, 1; max out-degree <= 4)
   and Variant 1 (|Sigma| = k + 5; max out-degree <= k + 2): exact literal ETL evaluation
   of Phi_k(r) vs brute-force 3-SAT across 18 SAT/UNSAT instances (N = 2, 3, 4, 5).
2. Full Desc(r) subset quantification vs var-only subset quantification on an N = 2 instance.
3. Binary alphabet (|Sigma| = 2: {"0", "1"}) encoding T_phi^(bin): exact verification of
   isNode, tag decoding, original child step, exact 6x node factor, and full Phi_k^(bin)
   agreement with brute-force 3-SAT on 4 SAT/UNSAT instances (N = 2, 3, 4).
4. Exact token counts for Match_k^(1), Match_k^(2), and NNF-DNF expansion for k = 1..8
   (N = 2..256), plus the 16-assignment De Morgan identity on (a or b) and (c or d).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    binops = []
    augops = []
    unops = []
    fconsts = 0
    open_calls = 0
    bad_attr_open = 0
    bad_names = 0
    banned = [
        "__" + "imp" + "ort" + "__",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
        "get" + "attr",
        "set" + "attr",
        "del" + "attr",
    ]
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.append("FROM:" + str(node.module))
        elif isinstance(node, ast.BinOp):
            name = type(node.op).__name__
            if name not in binops:
                binops.append(name)
        elif isinstance(node, ast.AugAssign):
            name = type(node.op).__name__
            if name not in augops:
                augops.append(name)
        elif isinstance(node, ast.UnaryOp):
            name = type(node.op).__name__
            if name not in unops:
                unops.append(name)
        elif isinstance(node, ast.Constant):
            if not isinstance(node.value, (int, bool, str, type(None))):
                fconsts = fconsts + 1
        elif isinstance(node, ast.Attribute):
            if node.attr == "open":
                bad_attr_open = bad_attr_open + 1
        elif isinstance(node, ast.Name):
            if node.id in banned:
                bad_names = bad_names + 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"], "bad imports: " + str(imports)
    assert sorted(binops) == ["Add", "Mult", "Sub"], "bad binops: " + str(binops)
    assert augops == [], "bad augops: " + str(augops)
    assert sorted(unops) == ["Not"], "bad unops: " + str(unops)
    assert fconsts == 0, "bad constants"
    assert open_calls == 1, "bad open calls"
    assert bad_attr_open == 0, "bad attribute open"
    assert bad_names == 0, "bad banned names"
    nodes = sum(1 for _ in ast.walk(tree))
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(imports))
        + " binops="
        + str(sorted(binops))
        + " augops="
        + str(augops)
        + " unops="
        + str(sorted(unops))
        + " fconsts="
        + str(fconsts)
        + " open_calls="
        + str(open_calls)
        + " bad_attr="
        + str(bad_attr_open)
        + " bad_names="
        + str(bad_names)
        + " nodes="
        + str(nodes)
    )


def pow2(n):
    res = 1
    i = 0
    while i < n:
        res = res * 2
        i = i + 1
    return res


def ceil_log2(n):
    assert n >= 1
    k = 0
    p = 1
    while p < n:
        p = p * 2
        k = k + 1
    return k


def bits_lsb(val, width):
    rem = val
    pos = width - 1
    high = [0] * width
    while pos >= 0:
        wt = pow2(pos)
        if rem >= wt:
            high[pos] = 1
            rem = rem - wt
        pos = pos - 1
    assert rem == 0
    out = []
    i = 0
    while i < width:
        out.append(high[i])
        i = i + 1
    return tuple(out)


def add_node(labels, children, lbl):
    idx = len(labels)
    labels.append(lbl)
    children.append([])
    return idx


def max_out_degree(children):
    m = 0
    for ch in children:
        if len(ch) > m:
            m = len(ch)
    return m


def attach_bit_tree_v2(labels, children, parent_idx, val, k, d):
    val_bits = bits_lsb(val, k)
    if d == 0:
        if val_bits[0] == 1:
            one = add_node(labels, children, "1")
            children[parent_idx].append(one)
        return
    created = {}
    i = 0
    while i < k:
        path = bits_lsb(i, d)
        cur = parent_idx
        prefix = ()
        step = 0
        while step < d:
            b = path[step]
            prefix = prefix + (b,)
            if prefix in created:
                cur = created[prefix]
            else:
                lbl = "L" if b == 0 else "R"
                nxt = add_node(labels, children, lbl)
                children[cur].append(nxt)
                created[prefix] = nxt
                cur = nxt
            step = step + 1
        if val_bits[i] == 1:
            one = add_node(labels, children, "1")
            children[cur].append(one)
        i = i + 1


def build_tree_v2(n_vars, clauses):
    k = ceil_log2(n_vars)
    d = ceil_log2(k)
    labels = []
    children = []
    root = add_node(labels, children, "root")
    prev = root
    for cl in clauses:
        assert len(cl) == 3
        cnode = add_node(labels, children, "cl")
        children[prev].append(cnode)
        prev = cnode
        for (vidx, is_pos) in cl:
            unode = add_node(labels, children, "lit")
            children[prev].append(unode)
            if is_pos:
                pnode = add_node(labels, children, "pos")
                children[unode].append(pnode)
            attach_bit_tree_v2(labels, children, unode, vidx, k, d)
            prev = unode
    j = 0
    while j < n_vars:
        vnode = add_node(labels, children, "var")
        children[prev].append(vnode)
        attach_bit_tree_v2(labels, children, vnode, j, k, d)
        prev = vnode
        j = j + 1
    return labels, children, root, k, d


def build_tree_v1(n_vars, clauses):
    k = ceil_log2(n_vars)
    labels = []
    children = []
    root = add_node(labels, children, "root")
    prev = root
    for cl in clauses:
        assert len(cl) == 3
        cnode = add_node(labels, children, "cl")
        children[prev].append(cnode)
        prev = cnode
        for (vidx, is_pos) in cl:
            unode = add_node(labels, children, "lit")
            children[prev].append(unode)
            if is_pos:
                pnode = add_node(labels, children, "pos")
                children[unode].append(pnode)
            vb = bits_lsb(vidx, k)
            bi = 0
            while bi < k:
                if vb[bi] == 1:
                    bnode = add_node(labels, children, "b" + str(bi))
                    children[unode].append(bnode)
                bi = bi + 1
            prev = unode
    j = 0
    while j < n_vars:
        vnode = add_node(labels, children, "var")
        children[prev].append(vnode)
        vb = bits_lsb(j, k)
        bi = 0
        while bi < k:
            if vb[bi] == 1:
                bnode = add_node(labels, children, "b" + str(bi))
                children[vnode].append(bnode)
            bi = bi + 1
        prev = vnode
        j = j + 1
    return labels, children, root, k


ENC8 = {
    "root": ("0", "0", "0"),
    "cl": ("0", "0", "1"),
    "lit": ("0", "1", "0"),
    "var": ("0", "1", "1"),
    "pos": ("1", "0", "0"),
    "L": ("1", "0", "1"),
    "R": ("1", "1", "0"),
    "1": ("1", "1", "1"),
}


def encode_binary(labels, children, root):
    # Replace each node w by w_0 (label "0") with:
    # - tag(w) (label "0") -> t1 -> t2 -> t3 (3-bit code of lambda(w))
    # - str(w) (label "1") -> {w'_0 : w -> w' in original tree}
    blabels = []
    bchildren = []
    rep = []
    i = 0
    while i < len(labels):
        w0 = add_node(blabels, bchildren, "0")
        rep.append(w0)
        tag = add_node(blabels, bchildren, "0")
        code = ENC8[labels[i]]
        t1 = add_node(blabels, bchildren, code[0])
        t2 = add_node(blabels, bchildren, code[1])
        t3 = add_node(blabels, bchildren, code[2])
        bchildren[w0].append(tag)
        bchildren[tag].append(t1)
        bchildren[t1].append(t2)
        bchildren[t2].append(t3)
        hub = add_node(blabels, bchildren, "1")
        bchildren[w0].append(hub)
        i = i + 1
    i = 0
    while i < len(labels):
        hub = bchildren[rep[i]][1]
        for ch in children[i]:
            bchildren[hub].append(rep[ch])
        i = i + 1
    assert len(blabels) == 6 * len(labels)
    for lb in blabels:
        assert lb == "0" or lb == "1"
    return blabels, bchildren, rep[root]


def bin_is_node(blabels, bchildren, x):
    if blabels[x] != "0":
        return False
    has0 = False
    has1 = False
    for ch in bchildren[x]:
        if blabels[ch] == "0":
            has0 = True
        if blabels[ch] == "1":
            has1 = True
    return has0 and has1


def bin_has_tag(blabels, bchildren, x, tag_name):
    if not bin_is_node(blabels, bchildren, x):
        return False
    code = ENC8[tag_name]
    for z0 in bchildren[x]:
        if blabels[z0] == "0":
            for z1 in bchildren[z0]:
                if blabels[z1] == code[0]:
                    for z2 in bchildren[z1]:
                        if blabels[z2] == code[1]:
                            for z3 in bchildren[z2]:
                                if blabels[z3] == code[2]:
                                    return True
    return False


def bin_orig_children(blabels, bchildren, x):
    out = []
    for z in bchildren[x]:
        if blabels[z] == "1":
            for w in bchildren[z]:
                if bin_is_node(blabels, bchildren, w):
                    out.append(w)
    return out


def bin_eval_path_bit(blabels, bchildren, node, path, step):
    if step == len(path):
        for ch in bin_orig_children(blabels, bchildren, node):
            if bin_has_tag(blabels, bchildren, ch, "1"):
                return True
        return False
    want = "L" if path[step] == 0 else "R"
    for ch in bin_orig_children(blabels, bchildren, node):
        if bin_has_tag(blabels, bchildren, ch, want):
            if bin_eval_path_bit(blabels, bchildren, ch, path, step + 1):
                return True
    return False


def bin_eval_phi(blabels, bchildren, broot, k, d):
    desc_map = {}
    i = 0
    while i < len(blabels):
        desc_map[i] = descendants_strict(bchildren, i)
        i = i + 1
    var_nodes = [v for v in desc_map[broot] if bin_has_tag(blabels, bchildren, v, "var")]
    cl_nodes = [c for c in desc_map[broot] if bin_has_tag(blabels, bchildren, c, "cl")]
    for sub in all_subsets(var_nodes):
        x_set = set(sub)
        bad_clause = False
        for c in cl_nodes:
            cl_ok = False
            for u1 in bin_orig_children(blabels, bchildren, c):
                if bin_has_tag(blabels, bchildren, u1, "lit"):
                    if bin_eval_litsat(blabels, bchildren, desc_map, u1, x_set, k, d):
                        cl_ok = True
                    for u2 in bin_orig_children(blabels, bchildren, u1):
                        if bin_has_tag(blabels, bchildren, u2, "lit"):
                            if bin_eval_litsat(blabels, bchildren, desc_map, u2, x_set, k, d):
                                cl_ok = True
                            for u3 in bin_orig_children(blabels, bchildren, u2):
                                if bin_has_tag(blabels, bchildren, u3, "lit"):
                                    if bin_eval_litsat(blabels, bchildren, desc_map, u3, x_set, k, d):
                                        cl_ok = True
            if not cl_ok:
                bad_clause = True
        if not bad_clause:
            return True
    return False


def bin_eval_litsat(blabels, bchildren, desc_map, u, x_set, k, d):
    pu = False
    for ch in bin_orig_children(blabels, bchildren, u):
        if bin_has_tag(blabels, bchildren, ch, "pos"):
            pu = True
    for y in desc_map[u]:
        if bin_has_tag(blabels, bchildren, y, "var"):
            match = True
            i = 0
            while i < k:
                path = bits_lsb(i, d)
                au = bin_eval_path_bit(blabels, bchildren, u, path, 0)
                ay = bin_eval_path_bit(blabels, bchildren, y, path, 0)
                if not ((au and ay) or ((not au) and (not ay))):
                    match = False
                i = i + 1
            if match:
                xy = y in x_set
                if (pu and xy) or ((not pu) and (not xy)):
                    return True
    return False


def descendants_strict(children, start):
    stack = list(children[start])
    seen = []
    while stack:
        cur = stack.pop()
        seen.append(cur)
        for nxt in children[cur]:
            stack.append(nxt)
    return seen


def eval_path_bit(labels, children, node, path, step):
    if step == len(path):
        for ch in children[node]:
            if labels[ch] == "1":
                return True
        return False
    want = "L" if path[step] == 0 else "R"
    for ch in children[node]:
        if labels[ch] == want:
            if eval_path_bit(labels, children, ch, path, step + 1):
                return True
    return False


def eval_pos(labels, children, node):
    for ch in children[node]:
        if labels[ch] == "pos":
            return True
    return False


def eval_alpha_v1(labels, children, node, bi):
    want = "b" + str(bi)
    for ch in children[node]:
        if labels[ch] == want:
            return True
    return False


def eval_match(labels, children, u, y, k, d, variant):
    i = 0
    while i < k:
        if variant == 2:
            path = bits_lsb(i, d)
            au = eval_path_bit(labels, children, u, path, 0)
            ay = eval_path_bit(labels, children, y, path, 0)
        else:
            au = eval_alpha_v1(labels, children, u, i)
            ay = eval_alpha_v1(labels, children, y, i)
        if not ((au and ay) or ((not au) and (not ay))):
            return False
        i = i + 1
    return True


def eval_litsat(labels, children, desc_map, u, x_set, k, d, variant):
    pu = eval_pos(labels, children, u)
    for y in desc_map[u]:
        if labels[y] == "var":
            if eval_match(labels, children, u, y, k, d, variant):
                xy = y in x_set
                if (pu and xy) or ((not pu) and (not xy)):
                    return True
    return False


def eval_clausesat(labels, children, desc_map, c, x_set, k, d, variant):
    for u1 in children[c]:
        if labels[u1] == "lit":
            if eval_litsat(labels, children, desc_map, u1, x_set, k, d, variant):
                return True
            for u2 in children[u1]:
                if labels[u2] == "lit":
                    if eval_litsat(labels, children, desc_map, u2, x_set, k, d, variant):
                        return True
                    for u3 in children[u2]:
                        if labels[u3] == "lit":
                            if eval_litsat(labels, children, desc_map, u3, x_set, k, d, variant):
                                return True
    return False


def all_subsets(items):
    if not items:
        return [[]]
    head = items[0]
    rest = all_subsets(items[1:])
    out = []
    for r in rest:
        out.append(r)
        out.append([head] + r)
    return out


def eval_phi(labels, children, root, k, d, variant, full_desc=False):
    desc_map = {}
    i = 0
    while i < len(labels):
        desc_map[i] = descendants_strict(children, i)
        i = i + 1
    if full_desc:
        domain = desc_map[root]
    else:
        domain = [v for v in desc_map[root] if labels[v] == "var"]
    cl_nodes = [c for c in desc_map[root] if labels[c] == "cl"]
    for sub in all_subsets(domain):
        x_set = set(sub)
        bad_clause = False
        for c in cl_nodes:
            if not eval_clausesat(labels, children, desc_map, c, x_set, k, d, variant):
                bad_clause = True
        if not bad_clause:
            return True
    return False


def brute_3sat(n_vars, clauses):
    idx = list(range(n_vars))
    for sub in all_subsets(idx):
        asgn = set(sub)
        ok_all = True
        for cl in clauses:
            ok_cl = False
            for (vidx, is_pos) in cl:
                val = vidx in asgn
                if (is_pos and val) or ((not is_pos) and (not val)):
                    ok_cl = True
            if not ok_cl:
                ok_all = False
        if ok_all:
            return True
    return False


def check_instances():
    cases = [
        (2, [[(0, True), (1, True), (0, True)]]),
        (2, [[(0, True), (0, True), (0, True)], [(0, False), (0, False), (0, False)]]),
        (
            2,
            [
                [(0, True), (1, True), (0, True)],
                [(0, True), (1, False), (0, True)],
                [(0, False), (1, True), (0, False)],
                [(0, False), (1, False), (0, False)],
            ],
        ),
        (
            2,
            [
                [(0, True), (1, True), (0, True)],
                [(0, True), (1, False), (0, True)],
                [(0, False), (1, True), (0, False)],
            ],
        ),
        (
            3,
            [
                [(0, True), (0, True), (0, True)],
                [(1, False), (1, False), (1, False)],
                [(0, False), (1, True), (2, True)],
            ],
        ),
        (
            3,
            [
                [(0, True), (0, True), (0, True)],
                [(1, False), (1, False), (1, False)],
                [(0, False), (1, True), (2, True)],
                [(2, False), (2, False), (2, False)],
            ],
        ),
        (
            3,
            [
                [(0, True), (1, True), (2, True)],
                [(0, True), (1, True), (2, False)],
                [(0, True), (1, False), (2, True)],
                [(0, True), (1, False), (2, False)],
                [(0, False), (1, True), (2, True)],
                [(0, False), (1, True), (2, False)],
                [(0, False), (1, False), (2, True)],
                [(0, False), (1, False), (2, False)],
            ],
        ),
        (
            3,
            [
                [(0, True), (1, True), (2, True)],
                [(0, True), (1, True), (2, False)],
                [(0, True), (1, False), (2, True)],
                [(0, True), (1, False), (2, False)],
                [(0, False), (1, True), (2, True)],
                [(0, False), (1, True), (2, False)],
                [(0, False), (1, False), (2, True)],
            ],
        ),
        (
            4,
            [
                [(0, True), (1, True), (2, True)],
                [(0, False), (1, False), (2, True)],
                [(0, False), (1, True), (2, False)],
                [(0, True), (1, False), (2, False)],
                [(1, False), (2, True), (3, True)],
                [(1, True), (2, False), (3, True)],
                [(1, True), (2, True), (3, False)],
                [(1, False), (2, False), (3, False)],
            ],
        ),
        (
            4,
            [
                [(0, True), (1, True), (2, True)],
                [(0, False), (1, False), (2, True)],
                [(0, False), (1, True), (2, False)],
                [(0, True), (1, False), (2, False)],
                [(1, False), (2, True), (3, True)],
                [(1, True), (2, False), (3, True)],
                [(1, True), (2, True), (3, False)],
                [(1, False), (2, False), (3, False)],
                [(0, True), (3, True), (0, True)],
                [(0, False), (3, False), (0, False)],
            ],
        ),
        (
            4,
            [
                [(0, False), (1, True), (1, True)],
                [(1, False), (2, True), (2, True)],
                [(2, False), (3, True), (3, True)],
                [(3, False), (0, True), (0, True)],
            ],
        ),
        (4, [[(0, False), (1, False), (2, False)], [(1, False), (2, False), (3, False)]]),
        (4, [[(0, True), (1, True), (2, True)], [(1, True), (2, True), (3, True)]]),
        (
            4,
            [
                [(0, True), (0, True), (0, True)],
                [(0, False), (1, True), (1, True)],
                [(1, False), (2, True), (2, True)],
                [(2, False), (3, True), (3, True)],
                [(3, False), (0, False), (0, False)],
            ],
        ),
        (
            5,
            [
                [(0, True), (4, True), (4, True)],
                [(0, False), (1, True), (2, True)],
                [(1, False), (3, True), (3, True)],
                [(3, False), (4, False), (4, False)],
                [(2, False), (4, False), (4, False)],
                [(0, True), (0, True), (0, True)],
            ],
        ),
        (
            5,
            [
                [(4, True), (4, True), (4, True)],
                [(0, False), (1, True), (2, True)],
                [(1, False), (3, True), (3, True)],
                [(3, False), (4, False), (4, False)],
                [(2, False), (4, False), (4, False)],
                [(0, True), (0, True), (0, True)],
            ],
        ),
        (
            5,
            [
                [(2, True), (3, False), (4, True)],
                [(2, False), (3, True), (4, False)],
                [(0, True), (1, False), (2, True)],
                [(3, True), (3, True), (3, True)],
                [(4, False), (4, False), (4, False)],
            ],
        ),
        (
            5,
            [
                [(0, True), (1, True), (1, True)],
                [(0, False), (1, False), (1, False)],
                [(1, True), (2, True), (2, True)],
                [(1, False), (2, False), (2, False)],
                [(2, True), (0, True), (0, True)],
                [(2, False), (0, False), (0, False)],
                [(3, True), (4, True), (4, True)],
            ],
        ),
    ]
    sat_cnt = 0
    unsat_cnt = 0
    max_nodes_v2 = 0
    max_deg_v2 = 0
    max_deg_v1 = 0
    for (n_vars, clauses) in cases:
        bf = brute_3sat(n_vars, clauses)
        l2, c2, r2, k2, d2 = build_tree_v2(n_vars, clauses)
        v2 = eval_phi(l2, c2, r2, k2, d2, 2, False)
        l1, c1, r1, k1 = build_tree_v1(n_vars, clauses)
        v1 = eval_phi(l1, c1, r1, k1, 0, 1, False)
        assert v2 == bf, "v2 mismatch"
        assert v1 == bf, "v1 mismatch"
        deg2 = max_out_degree(c2)
        deg1 = max_out_degree(c1)
        assert deg2 <= 4
        assert deg1 <= k1 + 2
        if deg2 > max_deg_v2:
            max_deg_v2 = deg2
        if deg1 > max_deg_v1:
            max_deg_v1 = deg1
        if len(l2) > max_nodes_v2:
            max_nodes_v2 = len(l2)
        if bf:
            sat_cnt = sat_cnt + 1
        else:
            unsat_cnt = unsat_cnt + 1
    assert sat_cnt + unsat_cnt == 18
    # Full Desc(r) subset check on N=2, M=1 (11 descendants => 2048 subsets)
    lf, cf, rf, kf, df = build_tree_v2(cases[0][0], cases[0][1])
    assert len(descendants_strict(cf, rf)) <= 12
    assert eval_phi(lf, cf, rf, kf, df, 2, True) == brute_3sat(cases[0][0], cases[0][1])
    # Binary |Sigma| = 2 encoding check on 4 representative SAT/UNSAT cases (idx 0, 1, 4, 13)
    bin_checked = 0
    bin_max_nodes = 0
    for idx in [0, 1, 4, 13]:
        nv, cls = cases[idx]
        bf = brute_3sat(nv, cls)
        l2, c2, r2, k2, d2 = build_tree_v2(nv, cls)
        bl, bc, br = encode_binary(l2, c2, r2)
        vb = bin_eval_phi(bl, bc, br, k2, d2)
        assert vb == bf, "binary mismatch at idx=" + str(idx)
        if len(bl) > bin_max_nodes:
            bin_max_nodes = len(bl)
        bin_checked = bin_checked + 1
    assert bin_checked == 4
    return len(cases), sat_cnt, unsat_cnt, max_nodes_v2, max_deg_v2, max_deg_v1, bin_checked, bin_max_nodes


def check_size_scaling():
    rows = []
    for k in [1, 2, 3, 4, 5, 6, 7, 8]:
        d = ceil_log2(k)
        s_v1 = k * (4 * 4 + 6) - 1
        s_v2 = k * (4 * (5 * d + 4) + 6) - 1
        dnf_conj = pow2(k)
        dnf_v2 = dnf_conj * (2 * k * (5 * d + 4))
        rows.append((k, d, pow2(k), s_v1, s_v2, dnf_conj, dnf_v2))
    assert rows[7] == (8, 3, 256, 175, 655, 256, 77824)
    return rows


def check_demorgan_etl0():
    ok = 0
    for a in [False, True]:
        for b in [False, True]:
            for c in [False, True]:
                for d in [False, True]:
                    lhs = (a or b) and (c or d)
                    rhs = not ((not (a or b)) or (not (c or d)))
                    assert lhs == rhs
                    ok = ok + 1
    assert ok == 16
    return ok


def main():
    ast_self_audit(sys.argv[0])
    total, sat_cnt, unsat_cnt, max_n, md2, md1, bchk, bmax = check_instances()
    rows = check_size_scaling()
    dm = check_demorgan_etl0()
    print(
        "LIBKIN06_ETL_OK"
        + " cases="
        + str(total)
        + " sat="
        + str(sat_cnt)
        + " unsat="
        + str(unsat_cnt)
        + " max_tree_v2="
        + str(max_n)
        + " max_deg=("
        + str(md2)
        + ","
        + str(md1)
        + ")"
        + " bin=("
        + str(bchk)
        + ","
        + str(bmax)
        + ")"
        + " full_desc=OK"
        + " k8_row="
        + str(rows[7])
        + " demorgan="
        + str(dm)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
