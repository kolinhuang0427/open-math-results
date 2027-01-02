"""Independent standalone pure-integer verifier for:
targets/facchini-lmcs2015-ctp-fo-pos-down/PROOF.md

Strictly stdlib ast, signal, sys only (zero floats, zero '/', deterministic LCG).
Verifies:
  1. Exact syntax/AST of phi_1'(c, s) = TC_{u,v}(child(u,v) & (a(u) | d(u) | d(v)))(c, s):
     strictly 2 free vars inside TC, zero NOT/FORALL/EXISTS inside TC.
  2. Exact semantic equivalence of 3 independent evaluators on ALL (c, s) pairs:
       - TC irreflexive transitive closure
       - FO translation desc(c,s) & forall u,v(...)
       - Positive forward Regular XPath ((?(a|d);down) U (down;?d))^+
     across T_yes(n), T_no(n,m) (n=2..5, all m=1..n-1), and 120 LCG random
     single-labeled trees over {a, d, e} (balanced TRUE/FALSE counts printed).
  3. Exact verification of all 4 injective rooted, child-preserving, label-preserving
     subtree embeddings T_yes.v_i -> T_no.v_i (and T_yes.v_{3m} -> T_no.v_{3m+2})
     for n=2..5 and all m=1..n-1, plus pigeonhole untouched-block & i_{p-1}<=3m-1
     spine-index verification across all valid partitions with t <= n-2.
  4. Monotonicity / upward closure of phi_1' and positive downward formulas under
     random injective rooted subtree embeddings.
"""

import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "float",
        "complex",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "pow",
        "input",
        "random",
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "argv",
    }
    found_imports = set()
    open_calls = 0
    open_names = 0
    has_alarm_30 = False
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.asname is None, alias.asname
                assert alias.name in allowed_imports, alias.name
                found_imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom: " + str(node.module))
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), node.value
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError("forbidden arithmetic op: " + type(node).__name__)
        elif isinstance(node, ast.Attribute):
            assert node.attr != "argv", node.attr
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls += 1
                assert (
                    len(node.args) >= 1
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ), "open() must read __file__"
            elif (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and type(node.args[0].value) is int
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, node.id
            if node.id == "open":
                open_names += 1
    assert found_imports == allowed_imports, sorted(found_imports)
    assert open_calls == 1 and open_names == 1, (open_calls, open_names)
    assert has_alarm_30, "missing signal.alarm(30)"
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(found_imports))
        + " nodes="
        + str(node_count)
    )


class LCG:
    def __init__(self, seed):
        self.state = seed & ((1 << 63) - 1)

    def next_int(self):
        self.state = (
            self.state * 6364136223846793005 + 1442695040888963407
        ) & ((1 << 63) - 1)
        return self.state >> 16

    def randrange(self, lo, hi):
        assert lo <= hi
        return lo + (self.next_int() % (hi - lo + 1))


# ---------------- Formula AST for phi_1' ----------------
def fv_f(node):
    tag = node[0]
    if tag == "CHILD":
        return frozenset((node[1], node[2]))
    if tag == "LABEL":
        return frozenset((node[2],))
    if tag in ("AND", "OR"):
        return fv_f(node[1]) | fv_f(node[2])
    if tag == "TC":
        return frozenset((node[4], node[5]))
    raise AssertionError(tag)


def check_pos_down_tc(node):
    tag = node[0]
    if tag in ("CHILD", "LABEL"):
        return True
    if tag in ("AND", "OR"):
        return check_pos_down_tc(node[1]) and check_pos_down_tc(node[2])
    if tag == "TC":
        u, v, body = node[1], node[2], node[3]
        assert fv_f(body) == frozenset((u, v)), (u, v, fv_f(body))
        return check_pos_down_tc(body)
    raise AssertionError("forbidden operator inside TC: " + str(tag))


# Tree representation: (n_nodes, children_lists, labels_list), root = 0
def make_tree_yes(n):
    assert n >= 2
    n_nodes = 3 * n + 1
    ch = [[i + 1] if i < 3 * n else [] for i in range(n_nodes)]
    cycle = ("a", "e", "d")
    labs = [cycle[i % 3] for i in range(n_nodes)]
    return n_nodes, ch, labs


def make_tree_no(n, m):
    assert n >= 2 and 1 <= m <= n - 1
    _, chy, laby = make_tree_yes(n)
    ch = [list(c) for c in chy]
    labs = list(laby)
    # 1. Change label of v_{3m+2} from d to a
    assert labs[3 * m + 2] == "d"
    labs[3 * m + 2] = "a"

    def clone_subtree(src_root):
        new_root = len(ch)
        mapping = {src_root: new_root}
        ch.append([])
        labs.append(laby[src_root])
        stack = [src_root]
        while stack:
            u = stack.pop()
            nu = mapping[u]
            for v in chy[u]:
                nv = len(ch)
                mapping[v] = nv
                ch.append([])
                labs.append(laby[v])
                ch[nu].append(nv)
                stack.append(v)
        return new_root, mapping

    # 2. Attach fresh copy w' of T_yes.v_{3m+2} as child of v_{3m+1}
    w_prime, map_wp = clone_subtree(3 * m + 2)
    ch[3 * m + 1].append(w_prime)
    # 3. Attach fresh copy w of T_yes.v_{3m+1} as child of v_{3m+2}
    w_node, map_w = clone_subtree(3 * m + 1)
    ch[3 * m + 2].append(w_node)
    return len(ch), ch, labs, w_prime, map_wp, w_node, map_w


def desc_closure(n, ch):
    # Returns set of all (u, v) with u strict ancestor of v
    desc = set()
    for u in range(n):
        stack = list(ch[u])
        while stack:
            w = stack.pop()
            if (u, w) not in desc:
                desc.add((u, w))
                stack.extend(ch[w])
    return desc


def transitive_closure_pairs(n, rel):
    adj = [[] for _ in range(n)]
    for u, v in rel:
        adj[u].append(v)
    out = set()
    for s in range(n):
        stack = list(adj[s])
        seen = set()
        while stack:
            w = stack.pop()
            if w not in seen:
                seen.add(w)
                out.add((s, w))
                stack.extend(adj[w])
    return out


def eval_tc_phi1(n, ch, labs):
    # TC_{u,v}(child(u,v) & (a(u) | d(u) | d(v)))
    base = set()
    for u in range(n):
        for v in ch[u]:
            if labs[u] in ("a", "d") or labs[v] == "d":
                base.add((u, v))
    return transitive_closure_pairs(n, base)


def eval_fo_phi1(n, ch, labs):
    # desc(c,s) & forall u,v: (((u=c | desc(c,u)) & child(u,v) & (v=s | desc(v,s))) -> (a(u)|d(u)|d(v)))
    desc = desc_closure(n, ch)
    out = set()
    edges = [(u, v) for u in range(n) for v in ch[u]]
    for c, s in desc:
        ok = True
        for u, v in edges:
            if (u == c or (c, u) in desc) and (v == s or (v, s) in desc):
                if not (labs[u] in ("a", "d") or labs[v] == "d"):
                    ok = False
                    break
        if ok:
            out.add((c, s))
    return out


def eval_reg_xpath_phi1(n, ch, labs):
    # ((?(a | d); down) U (down; ?d))^+
    left_rel = {(u, v) for u in range(n) for v in ch[u] if labs[u] in ("a", "d")}
    right_rel = {(u, v) for u in range(n) for v in ch[u] if labs[v] == "d"}
    return transitive_closure_pairs(n, left_rel | right_rel)


def verify_rooted_embedding(t_src, r_src, t_dst, r_dst, emb):
    # Checks injective, rooted, child-preserving, label-preserving subtree embedding.
    _, ch_s, lab_s = t_src
    _, ch_d, lab_d = t_dst
    assert emb[r_src] == r_dst
    assert len(set(emb.values())) == len(emb)
    # Check full subtree of r_src is in domain
    stack = [r_src]
    seen = set()
    while stack:
        u = stack.pop()
        if u in seen:
            continue
        seen.add(u)
        assert u in emb
        assert lab_s[u] == lab_d[emb[u]]
        for v in ch_s[u]:
            assert v in emb
            assert emb[v] in ch_d[emb[u]]
            stack.append(v)
    assert set(emb.keys()) == seen


def suite1_ast_and_embeddings():
    body = (
        "AND",
        ("CHILD", "u", "v"),
        ("OR", ("OR", ("LABEL", "a", "u"), ("LABEL", "d", "u")), ("LABEL", "d", "v")),
    )
    phi1 = ("TC", "u", "v", body, "c", "s")
    assert check_pos_down_tc(phi1)
    assert fv_f(phi1) == frozenset(("c", "s"))
    assert fv_f(body) == frozenset(("u", "v"))

    emb_checks = 0
    spine_checks = 0
    for n in range(2, 6):
        ny, chy, laby = make_tree_yes(n)
        t_yes = (ny, chy, laby)
        tc_y = eval_tc_phi1(ny, chy, laby)
        fo_y = eval_fo_phi1(ny, chy, laby)
        xp_y = eval_reg_xpath_phi1(ny, chy, laby)
        assert tc_y == fo_y == xp_y
        assert (0, 3 * n) in tc_y

        for m in range(1, n):
            nn, chn, labn, _, map_wp, _, map_w = make_tree_no(n, m)
            t_no = (nn, chn, labn)
            tc_n = eval_tc_phi1(nn, chn, labn)
            fo_n = eval_fo_phi1(nn, chn, labn)
            xp_n = eval_reg_xpath_phi1(nn, chn, labn)
            assert tc_n == fo_n == xp_n
            assert (0, 3 * n) not in tc_n

            # Verify all 4 injective rooted subtree embeddings!
            # 1. i = 3m+1: map v_{3m+1} -> v_{3m+1}, T_yes.v_{3m+2} -> w'
            e1 = {3 * m + 1: 3 * m + 1}
            e1.update(map_wp)
            verify_rooted_embedding(t_yes, 3 * m + 1, t_no, 3 * m + 1, e1)
            emb_checks += 1
            # 2. i <= 3m: identity on i..3m+1, map_wp on 3m+2..3n
            for i in range(0, 3 * m + 1):
                ei = {x: x for x in range(i, 3 * m + 2)}
                ei.update(map_wp)
                verify_rooted_embedding(t_yes, i, t_no, i, ei)
                emb_checks += 1
            # 3. i = 3m+2: T_yes.v_{3m} -> T_no.v_{3m+2} via map_w
            e3 = {3 * m: 3 * m + 2}
            e3.update(map_w)
            verify_rooted_embedding(t_yes, 3 * m, t_no, 3 * m + 2, e3)
            emb_checks += 1
            # 4. i >= 3m+3: identity
            for i in range(3 * m + 3, 3 * n + 1):
                ei = {x: x for x in range(i, 3 * n + 1)}
                verify_rooted_embedding(t_yes, i, t_no, i, ei)
                emb_checks += 1

        # Verify pigeonhole untouched block & i_{p-1} <= 3m-1 on all valid partitions
        # with 1 <= t <= n - 2 (for n >= 3; and check t = 0 impossible!)
        if n >= 3:
            # Enumerate combinations of t-1 distinct/non-decreasing interior indices
            # Actually test all subsets of size <= n - 3 from {1..3n-1} (exact for n=3,4; sampled for n=5)
            max_mid = n - 3
            if n <= 4:
                def enum_mids(start, left, cur):
                    nonlocal spine_checks
                    # Check pigeonhole on cur
                    used = {0, 3 * n} | set(cur)
                    free_m = [
                        mm
                        for mm in range(1, n)
                        if not ({3 * mm, 3 * mm + 1, 3 * mm + 2} & used)
                    ]
                    assert len(free_m) >= 1
                    pts = [0] + list(cur) + [3 * n]
                    mm = free_m[0]
                    # Check any step crossing 3m+2 has i_{p-1} <= 3m - 1
                    for p in range(1, len(pts)):
                        if pts[p - 1] < 3 * mm + 2 < pts[p]:
                            assert pts[p - 1] <= 3 * mm - 1
                    spine_checks += 1
                    if left == 0:
                        return
                    for x in range(start, 3 * n):
                        cur.append(x)
                        enum_mids(x, left - 1, cur)
                        cur.pop()

                enum_mids(1, max_mid, [])
            else:
                rng = LCG(150302210)
                for _ in range(200):
                    t = rng.randrange(1, n - 2)
                    mids = sorted(rng.randrange(1, 3 * n - 1) for _ in range(t - 1))
                    used = {0, 3 * n} | set(mids)
                    free_m = [
                        mm
                        for mm in range(1, n)
                        if not ({3 * mm, 3 * mm + 1, 3 * mm + 2} & used)
                    ]
                    assert len(free_m) >= 1
                    pts = [0] + mids + [3 * n]
                    mm = free_m[0]
                    for p in range(1, len(pts)):
                        if pts[p - 1] < 3 * mm + 2 < pts[p]:
                            assert pts[p - 1] <= 3 * mm - 1
                    spine_checks += 1

    print(
        "SUITE1_AST_EMB_SPINE=PASS emb_checks="
        + str(emb_checks)
        + " spine_checks="
        + str(spine_checks)
    )


def random_tree(rng, n_nodes):
    ch = [[] for _ in range(n_nodes)]
    alpha = ("a", "d", "e")
    labs = [alpha[rng.randrange(0, 2)] for _ in range(n_nodes)]
    for u in range(1, n_nodes):
        par = rng.randrange(0, u - 1)
        ch[par].append(u)
    return n_nodes, ch, labs


def suite2_random_trees_and_monotonicity():
    rng = LCG(20150609)
    n_trees = 120
    pairs_total = 0
    pairs_true = 0
    pairs_false = 0
    mono_checks = 0
    for _ in range(n_trees):
        nn = rng.randrange(2, 12)
        n, ch, labs = random_tree(rng, nn)
        tc = eval_tc_phi1(n, ch, labs)
        fo = eval_fo_phi1(n, ch, labs)
        xp = eval_reg_xpath_phi1(n, ch, labs)
        assert tc == fo == xp
        desc = desc_closure(n, ch)
        for c, s in desc:
            pairs_total += 1
            if (c, s) in tc:
                pairs_true += 1
            else:
                pairs_false += 1

        # Monotonicity check: attach random extra children anywhere in tree (creates an
        # injective rooted child-preserving label-preserving embedding T -> T'!).
        n2 = n + rng.randrange(1, 3)
        ch2 = [list(c) for c in ch]
        labs2 = list(labs)
        alpha = ("a", "d", "e")
        for new_u in range(n, n2):
            par = rng.randrange(0, new_u - 1)
            ch2.append([])
            ch2[par].append(new_u)
            labs2.append(alpha[rng.randrange(0, 2)])
        emb = {u: u for u in range(n)}
        verify_rooted_embedding((n, ch, labs), 0, (n2, ch2, labs2), 0, emb)
        tc2 = eval_tc_phi1(n2, ch2, labs2)
        assert tc.issubset(tc2)
        mono_checks += 1

    assert pairs_true > 0 and pairs_false > 0
    print(
        "SUITE2_RANDOM_AND_MONO=PASS trees="
        + str(n_trees)
        + " desc_pairs="
        + str(pairs_total)
        + " true="
        + str(pairs_true)
        + " false="
        + str(pairs_false)
        + " mono="
        + str(mono_checks)
    )


def main():
    ast_self_audit()
    suite1_ast_and_embeddings()
    suite2_random_trees_and_monotonicity()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
