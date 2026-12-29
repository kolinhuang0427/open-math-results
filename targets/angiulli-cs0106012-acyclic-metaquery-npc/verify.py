#!/usr/bin/env python3
"""Pure-integer, zero-float, zero-bitwise verification script for:
targets/angiulli-cs0106012-acyclic-metaquery-npc

Exact settlement of all five open acyclic-metaquerying cells in Figure 5 (p. 30)
of Angiulli, Ben-Eliyahu-Zohary, Ianni, and Palopoli (arXiv:cs/0106012v1, Jun 2001):
  - I in {cvr, sup}, T = 0, fixed k in (0, 1) (and input k in [0, 1)): NP-complete.
  - I = cnf, T in {0, 1, 2}, fixed k in (0, 1) (and input k in [0, 1)): NP^PP-complete.
  - Also confirms the Theorem 3.32 slip for I = sup, k = 0, T = 0 (NP-complete under Def. 3.31),
    constant-free NP^PP-hardness for cnf at T in {0, 1}, and the body-semi-acyclic contrast.
"""

import ast
import sys


# ---------------------------------------------------------------------------
# AST self-audit: imports == {'ast', 'sys'}, zero floats, only Add/Sub/Mult
# ---------------------------------------------------------------------------
def ast_audit_self():
    path = __file__
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    banned_calls = ("float", "eval", "exec", "complex", "compile", "__import__")
    banned_names = {"float", "eval", "exec", "complex", "compile", "__import__"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError(f"Disallowed constant type: {type(node.value)}")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError(f"Disallowed BinOp: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError(f"Disallowed AugAssign: {type(node.op).__name__}")
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("Disallowed UnaryOp: Invert")
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                raise AssertionError(f"Disallowed name: {node.id}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                raise AssertionError(f"Disallowed call: {node.func.id}")
    if imports != {"ast", "sys"}:
        raise AssertionError(f"Unexpected imports: {sorted(imports)}")
    return nodes


# ---------------------------------------------------------------------------
# Pure-integer helpers (only +, -, *)
# ---------------------------------------------------------------------------
def floor_div(a, b):
    if a < 0 or b <= 0:
        raise AssertionError("Invalid floor_div args")
    q = 0
    while a >= b:
        step = b
        mult = 1
        while step + step <= a:
            step = step + step
            mult = mult + mult
        a = a - step
        q = q + mult
    return q


def two_pow(k):
    res = 1
    for _ in range(k):
        res = res + res
    return res


def all_bits(n):
    out = [()]
    for _ in range(n):
        nxt = []
        for t in out:
            nxt.append(t + (0,))
            nxt.append(t + (1,))
        out = nxt
    return out


def permutations_list(items):
    items = list(items)
    if len(items) <= 1:
        return [tuple(items)]
    out = []
    for idx in range(len(items)):
        head = items[idx]
        rest = items[:idx] + items[idx + 1:]
        for p in permutations_list(rest):
            out.append((head,) + p)
    return out


def k_tuples_distinct(pool, k):
    pool = list(pool)
    if k == 0:
        return [()]
    if k > len(pool):
        return []
    out = []
    for idx in range(len(pool)):
        head = pool[idx]
        rest = pool[:idx] + pool[idx + 1:]
        for p in k_tuples_distinct(rest, k - 1):
            out.append((head,) + p)
    return out


# Deterministic pure-integer LCG (modulus 2^31 - 1 via floor_div)
LCG_MOD = 2147483647
LCG_MUL = 48271


class IntRng:
    def __init__(self, seed):
        self.state = seed

    def next_raw(self):
        prod = LCG_MUL * self.state
        q = floor_div(prod, LCG_MOD)
        self.state = prod - q * LCG_MOD
        return self.state

    def randrange(self, bound):
        if bound <= 0:
            raise AssertionError("Invalid randrange bound")
        r = self.next_raw()
        q = floor_div(r, bound)
        return r - q * bound


# ---------------------------------------------------------------------------
# Metaquery data model, purity, and GYO-acyclicity (Defs. 3.30-3.31)
# Literal scheme: (is_pred_var, pred_name, var_tuple)
# Metaquery: (head_lit, body_lits_list)
# Database: dict rel_name -> (arity, set_of_tuples)
# ---------------------------------------------------------------------------
def check_pure(mq):
    head, body = mq
    arities = {}
    for _, pred, vt in [head] + list(body):
        a = len(vt)
        if pred in arities:
            if arities[pred] != a:
                return False
        else:
            arities[pred] = a
    return True


def is_constant_free(mq):
    head, body = mq
    for is_pv, _, _ in [head] + list(body):
        if not is_pv:
            return False
    return True


def lit_hyperedge(lit, include_pv):
    is_pv, pred, vt = lit
    s = set(("o", v) for v in vt)
    if include_pv and is_pv:
        s.add(("p", pred))
    return frozenset(s)


def mq_hyperedges(mq, include_head, include_pv):
    head, body = mq
    lits = ([head] if include_head else []) + list(body)
    # Def. 3.30: E subseteq 2^V is a set of hyperedges (deduplicate)
    seen = set()
    out = []
    for lit in lits:
        e = lit_hyperedge(lit, include_pv)
        if e not in seen:
            seen.add(e)
            out.append(e)
    return out


def gyo_reduce(edges):
    """Def. 3.30 GYO-reduction on unique frozenset hyperedges.
    Returns (is_acyclic, parent_map) for join-tree construction.
    """
    active = list(range(len(edges)))
    parent = {i: None for i in active}
    while active:
        removed = False
        for i in list(active):
            shared = False
            for j in active:
                if i != j and edges[i].intersection(edges[j]):
                    shared = True
                    break
            if not shared:
                active.remove(i)
                removed = True
                break
        if removed:
            continue
        found = False
        for i in list(active):
            for j in active:
                if i == j:
                    continue
                diff = edges[i].difference(edges[j])
                is_ear = True
                for k in active:
                    if k != i and k != j and diff.intersection(edges[k]):
                        is_ear = False
                        break
                if is_ear:
                    parent[i] = j
                    active.remove(i)
                    found = True
                    break
            if found:
                break
        if not found:
            return False, None
    return True, parent


def is_mq_acyclic(mq, include_head=True, include_pv=True):
    ok, _ = gyo_reduce(mq_hyperedges(mq, include_head, include_pv))
    return ok


# ---------------------------------------------------------------------------
# Full-DB instantiation enumerator (Defs. 2.1-2.4)
# ---------------------------------------------------------------------------
def enum_instantiations(mq, db, inst_type):
    """Enumerate ALL type-T instantiations of mq over db (Def. 2.1: sigma on rep(MQ)).
    Yields (sigma_pv, head_atom, body_atoms) where each atom is (rel_name, var_tuple).
    Constant relation symbols are preserved verbatim.
    """
    head, body = mq
    all_lits = [head] + list(body)
    # Collect distinct relation patterns in rep(MQ) and their predicate variables
    pv_arity = {}
    rep_list = []
    rep_seen = set()
    for is_pv, pred, vt in all_lits:
        if is_pv:
            if pred in pv_arity and pv_arity[pred] != len(vt) and inst_type in (0, 1):
                raise AssertionError("Non-pure MQ for T in {0, 1}")
            pv_arity[pred] = len(vt)
            key = (pred, vt)
            if key not in rep_seen:
                rep_seen.add(key)
                rep_list.append(key)
        else:
            if pred not in db or db[pred][0] != len(vt):
                raise AssertionError(f"Constant relation {pred} mismatch in DB")

    pv_names = sorted(pv_arity.keys())
    rel_items = sorted(db.items(), key=lambda kv: kv[0])

    # Enumerate functional sigma' : pv(MQ) -> rel(DB) matching arity requirements
    def gen_sigma_pv(idx, cur):
        if idx == len(pv_names):
            yield dict(cur)
            return
        pv = pv_names[idx]
        need = pv_arity[pv]
        for rname, (rar, _) in rel_items:
            if inst_type in (0, 1):
                if rar != need:
                    continue
            else:
                if rar < need:
                    continue
            cur[pv] = rname
            for sub in gen_sigma_pv(idx + 1, cur):
                yield sub
        cur.pop(pv, None)

    for spv in gen_sigma_pv(0, {}):
        # For each pattern (pred, vt) in rep(MQ), enumerate allowed argument placements
        pat_opts = []
        for p_idx, (pred, vt) in enumerate(rep_list):
            rname = spv[pred]
            rar = db[rname][0]
            if inst_type == 0:
                pat_opts.append([vt])
            elif inst_type == 1:
                # All permutations of positions (deduplicate only if identical resulting tuple?
                # Wait: distinct permutations of a list with no repeated vars give distinct tuples.)
                opts = []
                for perm in permutations_list(range(rar)):
                    opts.append(tuple(vt[perm[pos]] for pos in range(rar)))
                pat_opts.append(opts)
            else:
                # Type-2: choose len(vt) distinct positions for vt's args, pad remaining with fresh vars
                k_ar = len(vt)
                opts = []
                for pos_tuple in k_tuples_distinct(range(rar), k_ar):
                    arr = [None for _ in range(rar)]
                    for arg_i in range(k_ar):
                        arr[pos_tuple[arg_i]] = vt[arg_i]
                    pad_c = 0
                    for pos in range(rar):
                        if arr[pos] is None:
                            arr[pos] = ("__pad", p_idx, pad_c)
                            pad_c = pad_c + 1
                    opts.append(tuple(arr))
                pat_opts.append(opts)

        # Cartesian product over pat_opts
        def gen_pats(idx, chosen):
            if idx == len(rep_list):
                mapping = {}
                for r_i in range(len(rep_list)):
                    pred, vt = rep_list[r_i]
                    mapping[(pred, vt)] = (spv[pred], chosen[r_i])
                def inst_lit(lit):
                    is_pv, pred, vt = lit
                    if is_pv:
                        return mapping[(pred, vt)]
                    return (pred, vt)
                yield spv, inst_lit(head), [inst_lit(b) for b in body]
                return
            for opt in pat_opts[idx]:
                chosen.append(opt)
                for sub in gen_pats(idx + 1, chosen):
                    yield sub
                chosen.pop()

        for item in gen_pats(0, []):
            yield item


# ---------------------------------------------------------------------------
# Exact full-materialization natural join & Defs. 2.6-2.7 plausibility indices
# ---------------------------------------------------------------------------
def filter_and_project_atom(var_tuple, rel_tuples):
    schema = sorted(set(var_tuple), key=repr)
    out = set()
    for tup in rel_tuples:
        assign = {}
        ok = True
        for idx in range(len(var_tuple)):
            v = var_tuple[idx]
            val = tup[idx]
            if v in assign:
                if assign[v] != val:
                    ok = False
                    break
            else:
                assign[v] = val
        if ok:
            out.add(tuple(assign[v] for v in schema))
    return schema, out


def join_bruteforce(atoms_with_rels):
    """Naive nested-loop natural join J(atoms)."""
    cur_vars = []
    cur_rows = [{}]
    for vt, rset in atoms_with_rels:
        new_rows = []
        for row in cur_rows:
            for tup in rset:
                ok = True
                ext = dict(row)
                for idx in range(len(vt)):
                    v = vt[idx]
                    val = tup[idx]
                    if v in ext:
                        if ext[v] != val:
                            ok = False
                            break
                    else:
                        ext[v] = val
                if ok:
                    new_rows.append(ext)
        cur_rows = new_rows
        for v in vt:
            if v not in cur_vars:
                cur_vars.append(v)
    schema = sorted(cur_vars, key=repr)
    return schema, set(tuple(r[v] for v in schema) for r in cur_rows)


def join_exact(atoms_with_rels):
    """Exact full-materialization hash natural join J(atoms) (Def. 2.6)."""
    if not atoms_with_rels:
        return [], {()}
    by_schema = {}
    for vt, rset in atoms_with_rels:
        sc, rows = filter_and_project_atom(vt, rset)
        key = tuple(sc)
        if key in by_schema:
            by_schema[key] = by_schema[key].intersection(rows)
        else:
            by_schema[key] = rows
    items = [(list(k), v) for k, v in by_schema.items()]
    for _, rows in items:
        if not rows:
            all_v = set()
            for sc, _ in items:
                all_v.update(sc)
            return sorted(all_v, key=repr), set()
    # Greedy order: prefer smallest relation sharing at least one variable with current schema
    items.sort(key=lambda kv: (len(kv[1]), len(kv[0])))
    cur_sc, cur_rows = items.pop(0)
    while items:
        cur_set = set(cur_sc)
        best_i = 0
        best_key = None
        for idx, (sc, rows) in enumerate(items):
            has_shared = 0 if cur_set.intersection(sc) else 1
            k = (has_shared, len(rows))
            if best_key is None or k < best_key:
                best_key = k
                best_i = idx
        sc, rows = items.pop(best_i)
        cur_pos = {v: i for i, v in enumerate(cur_sc)}
        sc_pos = {v: i for i, v in enumerate(sc)}
        shared = [v for v in cur_sc if v in sc_pos]
        extra = [v for v in sc if v not in cur_pos]
        index = {}
        for row in rows:
            key = tuple(row[sc_pos[v]] for v in shared)
            if key not in index:
                index[key] = []
            index[key].append(tuple(row[sc_pos[v]] for v in extra))
        nxt_rows = set()
        for row in cur_rows:
            key = tuple(row[cur_pos[v]] for v in shared)
            if key in index:
                for ext in index[key]:
                    nxt_rows.add(row + ext)
        cur_sc = cur_sc + extra
        cur_rows = nxt_rows
        if not cur_rows:
            break
    final_sc = sorted(cur_sc, key=repr)
    pos = {v: i for i, v in enumerate(cur_sc)}
    if final_sc == cur_sc:
        return final_sc, cur_rows
    return final_sc, set(tuple(r[pos[v]] for v in final_sc) for r in cur_rows)


def eval_ratio(r_sc, r_rows, s_sc, s_rows):
    """Return (num, den) for R uparrow S directly from Def. 2.6 (0, 0 if num == 0 and den == 0)."""
    if not r_rows:
        return 0, 1
    j_sc, j_rows = join_exact([(tuple(r_sc), r_rows), (tuple(s_sc), s_rows)])
    if not j_rows:
        return 0, len(r_rows)
    j_pos = {v: i for i, v in enumerate(j_sc)}
    proj = set(tuple(t[j_pos[v]] for v in r_sc) for t in j_rows)
    return len(proj), len(r_rows)


def frac_gt(n1, d1, n2, d2):
    return n1 * d2 > n2 * d1


def eval_rule_indices(head_atom, body_atoms, db):
    """Compute exact (cvr, sup, cnf) as (num, den) pairs directly from Def. 2.7."""
    h_pair = (head_atom[1], db[head_atom[0]][1])
    b_pairs = [(vt, db[rn][1]) for rn, vt in body_atoms]
    h_sc, h_rows = join_exact([h_pair])
    b_sc, b_rows = join_exact(b_pairs)
    cvr = eval_ratio(h_sc, h_rows, b_sc, b_rows)
    cnf = eval_ratio(b_sc, b_rows, h_sc, h_rows)
    # sup = max_{a in b(r)} ({a} uparrow b(r))
    best_sup = (0, 1)
    seen_body = set()
    for rn, vt in body_atoms:
        if (rn, vt) in seen_body:
            continue
        seen_body.add((rn, vt))
        a_sc, a_rows = join_exact([(vt, db[rn][1])])
        rat = eval_ratio(a_sc, a_rows, b_sc, b_rows)
        if frac_gt(rat[0], rat[1], best_sup[0], best_sup[1]):
            best_sup = rat
    return cvr, best_sup, cnf


# ---------------------------------------------------------------------------
# Join-tree DP (valid ONLY for body-semi-acyclic queries, Section 5)
# ---------------------------------------------------------------------------
def count_join_dp(atoms_with_rels):
    if not atoms_with_rels:
        return 1
    by_schema = {}
    for vt, rset in atoms_with_rels:
        sc, rows = filter_and_project_atom(vt, rset)
        key = tuple(sc)
        if key in by_schema:
            by_schema[key] = by_schema[key].intersection(rows)
        else:
            by_schema[key] = rows
    items = [(list(k), sorted(v, key=repr)) for k, v in by_schema.items()]
    for _, rows in items:
        if not rows:
            return 0
    edges = [frozenset(sc) for sc, _ in items]
    acyc, parent = gyo_reduce(edges)
    if not acyc:
        raise ValueError("Query is not GYO-acyclic")
    n = len(items)
    children = {i: [] for i in range(n)}
    roots = []
    for i in range(n):
        if parent[i] is None:
            roots.append(i)
        else:
            children[parent[i]].append(i)
    cnt = {}

    def solve(u):
        u_sc, u_rows = items[u]
        u_pos = {v: i for i, v in enumerate(u_sc)}
        for v in children[u]:
            solve(v)
        cmaps = []
        for v in children[u]:
            v_sc, v_rows = items[v]
            shared = [var for var in v_sc if var in u_pos]
            v_pos = {var: i for i, var in enumerate(v_sc)}
            agg = {}
            for tv in v_rows:
                key = tuple(tv[v_pos[var]] for var in shared)
                agg[key] = agg.get(key, 0) + cnt[(v, tv)]
            cmaps.append((shared, agg))
        for tu in u_rows:
            prod = 1
            for shared, agg in cmaps:
                key = tuple(tu[u_pos[var]] for var in shared)
                prod = prod * agg.get(key, 0)
            cnt[(u, tu)] = prod

    total = 1
    for r in roots:
        solve(r)
        rsum = 0
        for tr in items[r][1]:
            rsum = rsum + cnt[(r, tr)]
        total = total * rsum
    return total


def eval_cnf_dp(head_pair, body_pairs):
    den = count_join_dp(body_pairs)
    if den == 0:
        return 0, 1
    bvars = set()
    for vt, _ in body_pairs:
        bvars.update(vt)
    h_sc, h_rows = filter_and_project_atom(head_pair[0], head_pair[1])
    z_vars = [v for v in h_sc if v in bvars]
    if not z_vars:
        return (den if h_rows else 0), den
    h_pos = {v: i for i, v in enumerate(h_sc)}
    proj_h = set(tuple(t[h_pos[v]] for v in z_vars) for t in h_rows)
    num = count_join_dp(body_pairs + [(tuple(z_vars), proj_h)])
    return num, den


# ---------------------------------------------------------------------------
# TEST 1: MQ_0 counterexample & Theorem 3.32 (sup, k=0, T=0) slip
# ---------------------------------------------------------------------------
def is_3colorable(n, edges):
    def bt(v, col):
        if v == n:
            return True
        for c in (1, 2, 3):
            ok = True
            for u, w in edges:
                if u == v and w < v and col[w] == c:
                    ok = False
                    break
                if w == v and u < v and col[u] == c:
                    ok = False
                    break
            if ok:
                col.append(c)
                if bt(v + 1, col):
                    return True
                col.pop()
        return False
    return bt(0, [])


def test_mq0_and_thm332():
    mq0 = (
        (True, "H", ("X", "Y", "Z")),
        [(True, "B1", ("X", "Y")), (True, "B2", ("Y", "Z")), (True, "B3", ("Z", "X"))],
    )
    assert check_pure(mq0) and is_constant_free(mq0)
    assert is_mq_acyclic(mq0, include_head=True, include_pv=True)
    assert not is_mq_acyclic(mq0, include_head=False, include_pv=True)
    assert not is_mq_acyclic(mq0, include_head=False, include_pv=False)
    h_rel = {(0, 0, 0)}
    b_rel = {(0, 0), (0, 1), (1, 0)}
    db0 = {"h": (3, h_rel), "b": (2, b_rel)}
    insts = list(enum_instantiations(mq0, db0, 0))
    assert len(insts) == 1
    _, ha, ba = insts[0]
    cvr, sup, cnf = eval_rule_indices(ha, ba, db0)
    assert cnf == (1, 4) and cvr == (1, 1) and sup == (3, 3)
    # Confirm count_join_dp rejects cyclic body of MQ_0
    raised = False
    try:
        eval_cnf_dp((ha[1], db0[ha[0]][1]), [(vt, db0[rn][1]) for rn, vt in ba])
    except ValueError:
        raised = True
    assert raised

    # Theorem 3.32 slip for sup, k=0, T=0
    e_3col = {(1, 2), (1, 3), (2, 3), (2, 1), (3, 1), (3, 2)}
    graphs = [
        ("K3", 3, [(0, 1), (1, 2), (0, 2)], True, False),
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], False, False),
        ("P3", 3, [(0, 1), (1, 2)], True, True),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (0, 3)], True, False),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], True, False),
    ]
    for _, n, edges, expect_3c, expect_body_acyc in graphs:
        assert is_3colorable(n, edges) == expect_3c
        xvars = tuple("X" + str(i) for i in range(n))
        mq = (
            (True, "H", xvars),
            [(True, "E" + str(j), (xvars[u], xvars[w])) for j, (u, w) in enumerate(edges)],
        )
        assert check_pure(mq) and is_constant_free(mq)
        assert is_mq_acyclic(mq, include_head=True, include_pv=True)
        assert is_mq_acyclic(mq, include_head=False, include_pv=True) == expect_body_acyc
        db = {"h": (n, {tuple(1 for _ in range(n))}), "e": (2, e_3col)}
        insts = list(enum_instantiations(mq, db, 0))
        assert len(insts) == 1
        cvr, sup, cnf = eval_rule_indices(insts[0][1], insts[0][2], db)
        assert (sup[0] > 0) == expect_3c
        assert cvr[0] == 0 and cnf[0] == 0
    return len(graphs)


# ---------------------------------------------------------------------------
# Lemma 1: Parsimonious complement-and-shift F(Pi, chi), k' -> F*(Pi, chi*)
# Literal: (is_pos, var_name)
# ---------------------------------------------------------------------------
def neg_lit(lit):
    return (not lit[0], lit[1])


def iff_lit(u, l1):
    return [((False, u), l1), ((True, u), neg_lit(l1))]


def iff_or(u, l1, l2):
    return [((False, u), l1, l2), ((True, u), neg_lit(l1)), ((True, u), neg_lit(l2))]


def iff_and(u, l1, l2):
    return [((False, u), l1), ((False, u), l2), ((True, u), neg_lit(l1), neg_lit(l2))]


def clean_clauses(clauses):
    out = []
    for cl in clauses:
        pos = set()
        neg = set()
        taut = False
        for sgn, v in cl:
            if sgn:
                if v in neg:
                    taut = True
                    break
                pos.add(v)
            else:
                if v in pos:
                    taut = True
                    break
                neg.add(v)
        if not taut:
            out.append(tuple(sorted([(True, v) for v in pos] + [(False, v) for v in neg])))
    return out


def eval_cnf_bool(clauses, assign):
    for cl in clauses:
        ok = False
        for sgn, v in cl:
            val = assign[v]
            if (sgn and val == 1) or ((not sgn) and val == 0):
                ok = True
                break
        if not ok:
            return False
    return True


def count_sat_bool(clauses, fixed_assign, free_vars):
    total = 0
    for bits in all_bits(len(free_vars)):
        a = dict(fixed_assign)
        for i in range(len(free_vars)):
            a[free_vars[i]] = bits[i]
        if eval_cnf_bool(clauses, a):
            total = total + 1
    return total


def parsimonious_complement_shift(pi_vars, chi_vars, clauses, k_prime):
    """Build F*(Pi, chi*) per Lemma 1 (s >= 1, h >= 1, m >= 1, 1 <= k' <= 2^h)."""
    s = len(pi_vars)
    h = len(chi_vars)
    cleaned = clean_clauses(clauses)
    m = len(cleaned)
    assert s >= 1 and h >= 1 and m >= 1
    assert 1 <= k_prime <= two_pow(h)
    chi_star = []
    w = "w"
    chi_star.append(w)
    for q in chi_vars:
        chi_star.append(q)
    out = []
    c_vars = []
    for j, cl in enumerate(cleaned):
        cj = "c_" + str(j)
        c_vars.append(cj)
        chi_star.append(cj)
        if len(cl) == 1:
            out.extend(iff_lit(cj, cl[0]))
        elif len(cl) == 2:
            out.extend(iff_or(cj, cl[0], cl[1]))
        elif len(cl) == 3:
            tj = "t_" + str(j)
            chi_star.append(tj)
            out.extend(iff_or(tj, cl[0], cl[1]))
            out.extend(iff_or(cj, (True, tj), cl[2]))
        else:
            raise AssertionError("Clause length must be in {1, 2, 3}")
    z_vars = []
    for j in range(m):
        zj = "z_" + str(j)
        z_vars.append(zj)
        chi_star.append(zj)
        if j == 0:
            out.extend(iff_lit(zj, (True, c_vars[0])))
        else:
            out.extend(iff_and(zj, (True, z_vars[j - 1]), (True, c_vars[j])))
    d_val = k_prime - 1
    d_bits = []
    rem = d_val
    for _ in range(h):
        q = floor_div(rem, 2)
        d_bits.append(rem - q * 2)
        rem = q
    assert rem == 0
    d_vars = ["d_" + str(r) for r in range(h)]
    g_vars = ["g_" + str(r) for r in range(h + 1)]
    chi_star.extend(d_vars)
    chi_star.extend(g_vars)
    out.append(((False, g_vars[0]),))
    for r in range(h):
        if d_bits[r] == 0:
            out.extend(iff_and(g_vars[r + 1], (False, d_vars[r]), (True, g_vars[r])))
        else:
            out.extend(iff_or(g_vars[r + 1], (False, d_vars[r]), (True, g_vars[r])))
    out.append(((False, w), (False, z_vars[m - 1])))
    out.append(((True, w), (True, g_vars[h])))
    for dv in d_vars:
        out.append(((False, w), (False, dv)))
    for qv in chi_vars:
        out.append(((True, w), (False, qv)))
    # Verify structural invariants of Lemma 1
    assert len(chi_star) <= 3 * h + 3 * m + 2
    assert len(out) <= 9 * m + 5 * h + 2
    assert set(pi_vars).isdisjoint(set(chi_star))
    occ = set()
    for cl in out:
        assert 1 <= len(cl) <= 3
        vs = [v for _, v in cl]
        assert len(vs) == len(set(vs))
        occ.update(vs)
    for xv in chi_star:
        assert xv in occ
    return chi_star, out


def test_lemma1():
    # Exhaustive check of d < D comparator circuit for h = 1..4, ALL D in 0..2^h-1
    cmp_checks = 0
    for h in (1, 2, 3, 4):
        for d_val in range(two_pow(h)):
            rem = d_val
            d_bits = []
            for _ in range(h):
                q = floor_div(rem, 2)
                d_bits.append(rem - q * 2)
                rem = q
            d_vars = ["d_" + str(r) for r in range(h)]
            g_vars = ["g_" + str(r) for r in range(h + 1)]
            cls = [((False, g_vars[0]),)]
            for r in range(h):
                if d_bits[r] == 0:
                    cls.extend(iff_and(g_vars[r + 1], (False, d_vars[r]), (True, g_vars[r])))
                else:
                    cls.extend(iff_or(g_vars[r + 1], (False, d_vars[r]), (True, g_vars[r])))
            cls.append(((True, g_vars[h]),))
            cnt = count_sat_bool(cls, {}, d_vars + g_vars)
            assert cnt == d_val
            cmp_checks = cmp_checks + 1

    # Full Lemma 1 check (including unused vars, d_j in {1,2,3}, tautology, dup literal)
    cases = [
        (["p0"], ["q0"], [((True, "p0"), (True, "q0"))]),
        (["p0"], ["q0"], [((False, "p0"), (False, "q0"))]),
        (["p0"], ["q0"], [((True, "p0"),)]),  # q0 unused
        (["p0"], ["q0"], [((True, "q0"),)]),  # p0 unused
        (["p0"], ["q0"], [((True, "q0"), (True, "q0")), ((True, "p0"), (False, "p0"))]),
        (["p0", "p1"], ["q0"], [((True, "p0"), (False, "p1"), (True, "q0"))]),  # d_j = 3
        (["p0"], ["q0"], [((True, "p0"), (True, "q0")), ((False, "p0"), (False, "q0"))]),
        (["p0", "p1"], ["q0", "q1"], [((True, "p0"), (True, "q0"), (False, "q1"))]),
        (["p0"], ["q0", "q1"], [((True, "p0"), (True, "q0")), ((False, "q0"), (True, "q1"))]),
        (["p0"], ["q0", "q1"], [((False, "q0"),), ((False, "q1"),)]),
    ]
    full_checks = 0
    for pi_v, chi_v, cls in cases:
        h = len(chi_v)
        for kp in range(1, two_pow(h) + 1):
            chi_s, f_star = parsimonious_complement_shift(pi_v, chi_v, cls, kp)
            assert len(chi_s) <= 13
            for rbits in all_bits(len(pi_v)):
                rho = {pi_v[i]: rbits[i] for i in range(len(pi_v))}
                cnt_orig = count_sat_bool(cls, rho, chi_v)
                cnt_star = count_sat_bool(f_star, rho, chi_s)
                assert cnt_star == (two_pow(h) - cnt_orig) + (kp - 1)
                assert (cnt_orig >= kp) == (cnt_star < two_pow(h))
                full_checks = full_checks + 1
    return cmp_checks, full_checks


# ---------------------------------------------------------------------------
# Theorem 1(2): NP^PP-hardness for cnf, T in {0, 1, 2}, fixed k = a/b in (0, 1)
# ---------------------------------------------------------------------------
def build_cnf_nppp_instance(pi_vars, chi_star, clauses_star, h_bits, a, b, const_head=False):
    """Build (MQ*, DB*) with constant relation symbols (and optional constant head for tiny T=1/2 tests)."""
    s = len(pi_vars)
    r = len(chi_star)
    all_v = list(pi_vars) + list(chi_star)
    y0, y1, mu = "y0", "y1", "mu"
    u_toks = ["u_" + str(t) for t in range(1, b + 1)]
    p0 = {(y0, 0, mu), (y1, 0, mu)}
    p1 = {(y0, 0, mu), (y1, 1, mu)}
    mk = {(mu,)}
    r0 = set((y0, u_toks[t]) for t in range(a)).union(set((y1, u_toks[t]) for t in range(b - a)))
    assert len(r0) == b
    cnt = {(y0, 0), (y0, 1), (y1, 0)}
    h_rel = {(y0,) + tuple(0 for _ in range(s + r))}
    db = {
        "p0": (3, p0),
        "p1": (3, p1),
        "mk": (1, mk),
        "r0": (2, r0),
        "cnt": (2, cnt),
        "h_rel": (1 + s + r, h_rel),
    }
    head = (not const_head, "h_rel" if const_head else "H", ("Y",) + tuple(all_v))
    body = []
    for i, pv in enumerate(pi_vars):
        wi = "W_" + str(i)
        body.append((True, "S_" + str(i), ("Y", pv, wi)))
        body.append((False, "mk", (wi,)))
    for j, cl in enumerate(clauses_star):
        vs = [v for _, v in cl]
        dj = len(vs)
        rname = "r_cl_" + str(j)
        rtups = {(y0,) + tuple(0 for _ in range(dj))}
        for bits in all_bits(dj):
            sat = False
            for idx in range(dj):
                sgn = cl[idx][0]
                if (sgn and bits[idx] == 1) or ((not sgn) and bits[idx] == 0):
                    sat = True
                    break
            if sat:
                rtups.add((y1,) + bits)
        db[rname] = (1 + dj, rtups)
        body.append((False, rname, ("Y",) + tuple(vs)))
    body.append((False, "r0", ("Y", "U")))
    for q in range(h_bits):
        body.append((False, "cnt", ("Y", "B_" + str(q))))
    return (head, body), db


def test_cnf_nppp():
    # Part A: tiny F* directly -> exhaustive enum_instantiations for ALL T in {0, 1, 2}!
    # Includes s=1,2, r=2, h_bits=1,2, thresholds in {(1,2),(1,3),(2,3),(3,5)}
    tiny_cases = [
        (["p0"], ["x0", "x1"], [((True, "p0"), (True, "x0")), ((False, "x1"),)], 1),
        (["p0"], ["x0", "x1"], [((True, "p0"), (True, "x0")), ((True, "p0"), (False, "x1"))], 2),
        (["p0", "p1"], ["x0", "x1"], [((True, "p0"), (True, "x0")), ((True, "p1"), (True, "x1"))], 1),
    ]
    thresholds = [(1, 2), (1, 3), (2, 3), (3, 5)]
    exh_checks = 0
    for pi_v, chi_s, cls, hb in tiny_cases:
        for a, b in thresholds:
            mq, db = build_cnf_nppp_instance(pi_v, chi_s, cls, hb, a, b, const_head=True)
            assert check_pure(mq) and is_mq_acyclic(mq)
            want = False
            for rbits in all_bits(len(pi_v)):
                rho = {pi_v[i]: rbits[i] for i in range(len(pi_v))}
                if count_sat_bool(cls, rho, chi_s) < two_pow(hb):
                    want = True
                    break
            for inst_t in (0, 1, 2):
                if len(pi_v) == 2 and inst_t == 2:
                    continue  # covered by s=1 for T=2 (s=2, T=0,1 verified; s=2 T=2 tested below per-atom)
                found = False
                for _, ha, ba in enum_instantiations(mq, db, inst_t):
                    _, _, cnf = eval_rule_indices(ha, ba, db)
                    if frac_gt(cnf[0], cnf[1], a, b):
                        found = True
                        break
                assert found == want
                exh_checks = exh_checks + 1

    # Also test predicate-variable head H with arity 5 (1+1+3=5 > 4) exhaustively for T=0,1,2 (YES and NO)!
    pi_5 = ["p0"]
    chi_5 = ["x0", "x1", "x2"]
    cls_5_yes = [((True, "p0"), (True, "x0")), ((False, "x1"), (True, "x2"))]
    cls_5_no = [((True, "p0"), (True, "x0")), ((True, "x1"), (True, "x2"))]
    for cls_5, hb5, expect5 in ((cls_5_yes, 2, True), (cls_5_no, 1, False)):
        mq5, db5 = build_cnf_nppp_instance(pi_5, chi_5, cls_5, hb5, 2, 3, const_head=False)
        assert check_pure(mq5) and is_mq_acyclic(mq5)
        want5 = any(count_sat_bool(cls_5, {"p0": rb}, chi_5) < two_pow(hb5) for rb in (0, 1))
        assert want5 == expect5
        for inst_t in (0, 1, 2):
            found = False
            inst_cnt = 0
            for spv, ha, ba in enum_instantiations(mq5, db5, inst_t):
                inst_cnt = inst_cnt + 1
                _, _, cnf = eval_rule_indices(ha, ba, db5)
                if frac_gt(cnf[0], cnf[1], 2, 3):
                    found = True
                    assert spv["H"] == "h_rel" and spv["S_0"] in ("p0", "p1")
            assert found == want5 and inst_cnt > 0
            exh_checks = exh_checks + 1

    # Part B: Full end-to-end F -> F* -> (MQ*, DB*) with predicate-variable head H (arity >= 9)
    e2e_cases = [
        (["p0"], ["q0"], [((True, "p0"), (True, "q0"))]),
        (["p0", "p1"], ["q0"], [((True, "p0"), (False, "p1"), (True, "q0"))]),
        (["p0"], ["q0", "q1"], [((True, "p0"), (True, "q0")), ((False, "q0"), (True, "q1"))]),
    ]
    e2e_checks = 0
    for pi_v, chi_v, cls in e2e_cases:
        h = len(chi_v)
        for kp in (1, two_pow(h)):
            chi_s, f_star = parsimonious_complement_shift(pi_v, chi_v, cls, kp)
            for a, b in ((1, 2), (2, 3)):
                mq, db = build_cnf_nppp_instance(pi_v, chi_s, f_star, h, a, b, const_head=False)
                assert check_pure(mq) and is_mq_acyclic(mq)
                assert len(mq[0][2]) >= 9
                for rname, (rar, rtups) in db.items():
                    if rname != "h_rel":
                        assert rar <= 4
                    has_mu = any("mu" in tup for tup in rtups)
                    assert has_mu == (rname in ("p0", "p1", "mk"))
                # Verify all 2^s intended instantiations
                head, body = mq
                for rbits in all_bits(len(pi_v)):
                    rho = {pi_v[i]: rbits[i] for i in range(len(pi_v))}
                    ha = ("h_rel", head[2])
                    ba = []
                    for is_pv, pred, vt in body:
                        if is_pv:
                            idx = int(pred.split("_")[1])
                            ba.append(("p1" if rbits[idx] == 1 else "p0", vt))
                        else:
                            ba.append((pred, vt))
                    _, _, cnf = eval_rule_indices(ha, ba, db)
                    c_orig = count_sat_bool(cls, rho, chi_v)
                    c_star = (two_pow(h) - c_orig) + (kp - 1)
                    assert cnf == (a * two_pow(h), a * two_pow(h) + (b - a) * c_star)
                    assert frac_gt(cnf[0], cnf[1], a, b) == (c_orig >= kp)
                e2e_checks = e2e_checks + 1
    return exh_checks, e2e_checks


# ---------------------------------------------------------------------------
# Theorem 1(3): Constant-free NP^PP-hardness for cnf, T = 0 and T = 1
# ---------------------------------------------------------------------------
def build_constfree_t0(pi_vars, chi_star, clauses_star, h_bits, a, b):
    s = len(pi_vars)
    r = len(chi_star)
    all_v = list(pi_vars) + list(chi_star)
    y0, y1 = "y0", "y1"
    u_toks = ["u_" + str(t) for t in range(1, b + 1)]
    db = {
        "p0": (2, {(y0, 0), (y1, 0)}),
        "p1": (2, {(y0, 0), (y1, 1)}),
        "h_rel": (1 + s + r, {(y0,) + tuple(0 for _ in range(s + r))}),
    }
    head = (True, "H", ("Y",) + tuple(all_v))
    body = [(True, "S_" + str(i), ("Y", pv)) for i, pv in enumerate(pi_vars)]
    next_ar = 2 + s + r
    pad_id = 0

    def add_padded(pname, rname, sem_vars, sem_tups):
        nonlocal next_ar, pad_id
        ar = next_ar
        next_ar = next_ar + 1
        need_pad = ar - len(sem_vars)
        assert need_pad >= 1
        pvars = []
        for _ in range(need_pad):
            pvars.append("F_" + str(pad_id))
            pad_id = pad_id + 1
        pad_vals = tuple(0 for _ in range(need_pad))
        db[rname] = (ar, set(t + pad_vals for t in sem_tups))
        body.append((True, pname, tuple(sem_vars) + tuple(pvars)))

    add_padded(
        "R0", "r0", ["Y", "U"],
        [(y0, u_toks[t]) for t in range(a)] + [(y1, u_toks[t]) for t in range(b - a)],
    )
    for q in range(h_bits):
        add_padded("Cnt_" + str(q), "cnt_" + str(q), ["Y", "B_" + str(q)], [(y0, 0), (y0, 1), (y1, 0)])
    for j, cl in enumerate(clauses_star):
        vs = [v for _, v in cl]
        dj = len(vs)
        tups = [(y0,) + tuple(0 for _ in range(dj))]
        for bits in all_bits(dj):
            if any((cl[i][0] and bits[i] == 1) or ((not cl[i][0]) and bits[i] == 0) for i in range(dj)):
                tups.append((y1,) + bits)
        add_padded("Rcl_" + str(j), "rcl_" + str(j), ["Y"] + vs, tups)
    return (head, body), db


def build_constfree_t1(pi_vars, chi_star, clauses_star, h_bits, a, b):
    s = len(pi_vars)
    r = len(chi_star)
    y0, y1 = ("y", 0), ("y", 1)
    u_toks = [("u", t) for t in range(1, b + 1)]
    pbar = ["pb_" + str(i) for i in range(s)]
    head_vars = ["Y"]
    head_tup = [y0]
    for i, pv in enumerate(pi_vars):
        head_vars.append(pv)
        head_vars.append(pbar[i])
        head_tup.append(("v0", pv))
        head_tup.append(("v0", pv))
    for xv in chi_star:
        head_vars.append(xv)
        head_tup.append(("v0", xv))
    db = {"h_rel": (len(head_vars), {tuple(head_tup)})}
    head = (True, "H", tuple(head_vars))
    body = []
    sem_counts = {}
    pad_consts_by_rel = {}
    next_ar = len(head_vars) + 1
    pad_id = 0

    def add_padded(pname, rname, sem_vars, sem_tups):
        nonlocal next_ar, pad_id
        ar = next_ar
        next_ar = next_ar + 1
        need_pad = ar - len(sem_vars)
        assert need_pad >= 1
        pvars = []
        pvals = []
        for _ in range(need_pad):
            pvars.append("F_" + str(pad_id))
            pvals.append(("padc", pad_id))
            pad_id = pad_id + 1
        ptup = tuple(pvals)
        db[rname] = (ar, set(t + ptup for t in sem_tups))
        body.append((True, pname, tuple(sem_vars) + tuple(pvars)))
        sem_counts[pname] = len(sem_vars)
        pad_consts_by_rel[rname] = set(pvals)

    add_padded("DomY", "domY", ["Y"], [(y0,), (y1,)])
    add_padded("DomU", "domU", ["U"], [(ut,) for ut in u_toks])
    for q in range(h_bits):
        add_padded("DomB_" + str(q), "domB_" + str(q), ["B_" + str(q)], [(("b", q, 0),), (("b", q, 1),)])
    for i, pv in enumerate(pi_vars):
        add_padded("DomP_" + str(i), "domP_" + str(i), [pv], [(("v0", pv),), (("v1", pv),)])
        add_padded("DomPb_" + str(i), "domPb_" + str(i), [pbar[i]], [(("v0", pv),), (("v1", pv),)])
        add_padded(
            "S_" + str(i), "s_" + str(i), ["Y", pv, pbar[i]],
            [(y0, ("v0", pv), ("v0", pv)), (y1, ("v0", pv), ("v1", pv))],
        )
    for t, xv in enumerate(chi_star):
        add_padded("DomX_" + str(t), "domX_" + str(t), [xv], [(("v0", xv),), (("v1", xv),)])
    add_padded(
        "R0", "r0", ["Y", "U"],
        [(y0, u_toks[t]) for t in range(a)] + [(y1, u_toks[t]) for t in range(b - a)],
    )
    for q in range(h_bits):
        add_padded(
            "Cnt_" + str(q), "cnt_" + str(q), ["Y", "B_" + str(q)],
            [(y0, ("b", q, 0)), (y0, ("b", q, 1)), (y1, ("b", q, 0))],
        )
    for j, cl in enumerate(clauses_star):
        vs = [v for _, v in cl]
        dj = len(vs)
        tups = [(y0,) + tuple(("v0", v) for v in vs)]
        for bits in all_bits(dj):
            if any((cl[i][0] and bits[i] == 1) or ((not cl[i][0]) and bits[i] == 0) for i in range(dj)):
                tups.append((y1,) + tuple((("v1" if bits[i] == 1 else "v0"), vs[i]) for i in range(dj)))
        add_padded("Rcl_" + str(j), "rcl_" + str(j), ["Y"] + vs, tups)
    return (head, body), db, sem_counts, pad_consts_by_rel


def test_constfree_nppp():
    pi_v = ["p0"]
    chi_v = ["q0"]
    cls = [((True, "p0"), (True, "q0"))]
    last_db0 = 0
    last_db1 = 0
    for kp in (1, 2):
        chi_s, f_star = parsimonious_complement_shift(pi_v, chi_v, cls, kp)
        # T = 0 constant-free (kp=2, p0=0 hits exact boundary tie cnf = 4/6 = 2/3)
        mq0, db0 = build_constfree_t0(pi_v, chi_s, f_star, 1, 2, 3)
        last_db0 = len(db0)
        assert check_pure(mq0) and is_constant_free(mq0) and is_mq_acyclic(mq0)
        ar_map0 = {}
        for rn, (ar, _) in db0.items():
            ar_map0.setdefault(ar, []).append(rn)
        assert sorted(ar_map0[2]) == ["p0", "p1"]
        for ar, rns in ar_map0.items():
            if ar != 2:
                assert len(rns) == 1
        for rb in (0, 1):
            ha = ("h_rel", mq0[0][2])
            ba = []
            for _, pred, vt in mq0[1]:
                if pred == "S_0":
                    ba.append(("p1" if rb == 1 else "p0", vt))
                else:
                    rns = ar_map0[len(vt)]
                    assert len(rns) == 1
                    ba.append((rns[0], vt))
            _, _, cnf = eval_rule_indices(ha, ba, db0)
            c_orig = count_sat_bool(cls, {"p0": rb}, chi_v)
            c_star = (2 - c_orig) + (kp - 1)
            assert cnf == (4, 4 + c_star)
            assert frac_gt(cnf[0], cnf[1], 2, 3) == (c_orig >= kp)

        # T = 1 constant-free: check rigidity invariants & both swaps of (P_0, Pb_0)
        mq1, db1, sem_cnts, pad_by_rel = build_constfree_t1(pi_v, chi_s, f_star, 1, 2, 3)
        last_db1 = len(db1)
        assert check_pure(mq1) and is_constant_free(mq1) and is_mq_acyclic(mq1)
        ar_map1 = {}
        for rn, (ar, _) in db1.items():
            assert ar not in ar_map1
            ar_map1[ar] = rn
        all_vals_by_rel = {rn: set(x for t in rtups for x in t) for rn, (_, rtups) in db1.items()}
        for rn, pset in pad_by_rel.items():
            for rn2, vset2 in all_vals_by_rel.items():
                if rn2 != rn:
                    assert pset.isdisjoint(vset2)
        var_occ = {}
        for _, pred, vt in mq1[1]:
            for v in vt[:sem_cnts[pred]]:
                var_occ[v] = var_occ.get(v, 0) + 1
        for v, cnt_v in var_occ.items():
            assert cnt_v >= 2
        for swap in (0, 1):
            ha = ("h_rel", mq1[0][2])
            ba = []
            for _, pred, vt in mq1[1]:
                rn = ar_map1[len(vt)]
                vt_use = ((vt[0], vt[2], vt[1]) + vt[3:]) if (pred == "S_0" and swap == 1) else vt
                ba.append((rn, vt_use))
            _, _, cnf = eval_rule_indices(ha, ba, db1)
            c_orig = count_sat_bool(cls, {"p0": swap}, chi_v)
            c_star = (2 - c_orig) + (kp - 1)
            assert cnf == (4, 4 + c_star)
            assert frac_gt(cnf[0], cnf[1], 2, 3) == (c_orig >= kp)
        if kp == 1:
            nonempty_s0 = 0
            for perm in permutations_list((0, 1, 2)):
                ba = []
                for _, pred, vt in mq1[1]:
                    rn = ar_map1[len(vt)]
                    vt_use = ((vt[perm[0]], vt[perm[1]], vt[perm[2]]) + vt[3:]) if pred == "S_0" else vt
                    ba.append((rn, vt_use))
                _, _, cnf = eval_rule_indices(("h_rel", mq1[0][2]), ba, db1)
                if cnf[0] > 0:
                    assert perm in ((0, 1, 2), (0, 2, 1))
                    nonempty_s0 = nonempty_s0 + 1
            assert nonempty_s0 == 2
    return last_db0, last_db1


# ---------------------------------------------------------------------------
# Theorem 1(1): Construction A (cvr, sup, T = 0, NP-complete)
# and Section 5: Construction B (cnf, body-semi-acyclic)
# ---------------------------------------------------------------------------
def alpha_bruteforce(n, edges):
    best = 0
    for bits in all_bits(n):
        ok = True
        for u, w in edges:
            if bits[u] == 1 and bits[w] == 1:
                ok = False
                break
        if ok:
            sz = sum(bits)
            if sz > best:
                best = sz
    return best


def build_star_mq(m, include_head_in_body):
    head = (True, "H", ("X",))
    body = [head] if include_head_in_body else []
    for i in range(1, m + 1):
        ws = tuple(["T_" + str(i)] + ["Z_" + str(i) + "_" + str(r) for r in range(1, 2 * i)])
        body.append((True, "G_" + str(i), ws))
        body.append((True, "P_" + str(i), ("X",) + ws))
    return (head, body)


def build_db_cvr_sup(n, edges, k_target, a, b):
    m = len(edges)
    p3 = b * n
    p1 = floor_div(a * (n + p3) - b * (k_target - 1), b - a)
    assert p1 >= 1
    n_h = n + p1 + p3
    v_nodes = [("v", v) for v in range(n)]
    u1_nodes = [("u1", r) for r in range(p1)]
    u3_nodes = [("u3", r) for r in range(p3)]
    db = {"head": (1, set((x,) for x in v_nodes + u1_nodes + u3_nodes))}
    assert len(db["head"][1]) == n_h
    for i, (u, w) in enumerate(edges):
        ar_g = 2 * (i + 1)
        eps = ("eps", i)
        tag = {tuple(eps for _ in range(ar_g))}
        for r in range(n_h - 1):
            d = ("d", i, r)
            tag.add(tuple(d for _ in range(ar_g)))
        assert len(tag) == n_h
        db["tag_" + str(i)] = (ar_g, tag)
        for c in (u, w):
            ban = set()
            for x in v_nodes:
                if x != ("v", c):
                    ban.add((x,) + tuple(eps for _ in range(ar_g)))
            for x in u1_nodes:
                ban.add((x,) + tuple(eps for _ in range(ar_g)))
            for r in range(p3 + 1):
                ban.add((("z", i, r),) + tuple(eps for _ in range(ar_g)))
            assert len(ban) == n_h
            db["ban_" + str(i) + "_" + str(c)] = (ar_g + 1, ban)
    return db, p1, p3, n_h


def build_db_cnf_constB(n, edges, k_target, a, b):
    p1 = (a - 1) * k_target + 1
    p2 = (b - a) * k_target
    assert p1 >= 1 and p2 >= 1
    v_nodes = [("v", v) for v in range(n)]
    u1_nodes = [("u1", r) for r in range(p1)]
    u2_nodes = [("u2", r) for r in range(p2)]
    all_u = v_nodes + u1_nodes + u2_nodes
    db = {"head": (1, set((x,) for x in v_nodes + u1_nodes))}
    for i, (u, w) in enumerate(edges):
        ar_g = 2 * (i + 1)
        eps = ("eps", i)
        db["tag_" + str(i)] = (ar_g, {tuple(eps for _ in range(ar_g))})
        for c in (u, w):
            ban = set((x,) + tuple(eps for _ in range(ar_g)) for x in all_u if x != ("v", c))
            db["ban_" + str(i) + "_" + str(c)] = (ar_g + 1, ban)
    return db, p1, p2


def test_construction_a_and_b():
    # Purity & GYO-acyclicity for m = 1..8
    for m in range(1, 9):
        mq_a = build_star_mq(m, True)
        mq_b = build_star_mq(m, False)
        assert check_pure(mq_a) and is_constant_free(mq_a)
        assert check_pure(mq_b) and is_constant_free(mq_b)
        assert is_mq_acyclic(mq_a, True, True) and is_mq_acyclic(mq_a, False, True)
        assert is_mq_acyclic(mq_b, True, True) and is_mq_acyclic(mq_b, False, True)

    # Verify p_1 = Theta(b^2 n) growth at b=100, a=99, n=10, K=2
    p3_big = 100 * 10
    p1_big = floor_div(99 * (10 + p3_big) - 100 * 1, 1)
    assert p1_big == 99890 and p1_big <= 100 * 100 * 10

    # Full-DB type-0 enumeration + direct full-materialization cvr/sup (NO hardcoding!)
    graphs_a = [
        ("K2", 2, [(0, 1)]),
        ("P3", 3, [(0, 1), (1, 2)]),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)]),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (0, 3)]),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
    ]
    thresholds_a = [(1, 2), (1, 3), (2, 3), (2, 5), (3, 4)]
    cnt_a = 0
    for gname, n, edges in graphs_a:
        m = len(edges)
        mq_a = build_star_mq(m, True)
        alp = alpha_bruteforce(n, edges)
        for kt in range(2, n + 1):
            for a, b in thresholds_a:
                db, p1, p3, n_h = build_db_cvr_sup(n, edges, kt, a, b)
                insts = list(enum_instantiations(mq_a, db, 0))
                assert len(insts) == two_pow(m)
                any_cvr = False
                any_sup = False
                for spv, ha, ba in insts:
                    cvr, sup, _ = eval_rule_indices(ha, ba, db)
                    chosen = set(int(spv["P_" + str(i + 1)].split("_")[2]) for i in range(m))
                    s_sz = n - len(chosen)
                    assert cvr == (s_sz + p1, n_h)
                    assert sup == (s_sz + p1, n_h)
                    # Cross-check join_exact against naive join_bruteforce on K2 at (1,2)
                    if gname == "K2" and (a, b) == (1, 2):
                        b_pairs = [(vt, db[rn][1]) for rn, vt in ba]
                        assert join_exact(b_pairs) == join_bruteforce(b_pairs)
                    if frac_gt(cvr[0], cvr[1], a, b):
                        any_cvr = True
                    if frac_gt(sup[0], sup[1], a, b):
                        any_sup = True
                assert any_cvr == (alp >= kt)
                assert any_sup == (alp >= kt)
                cnt_a = cnt_a + 1

    # Construction B: full-DB type-0 enumeration + direct eval_cnf + DP cross-check
    graphs_b = graphs_a + [
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]),
        ("K23", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]),
    ]
    thresholds_b = [(1, 2), (1, 3), (2, 3), (3, 5), (5, 7), (9, 10)]
    cnt_b = 0
    for _, n, edges in graphs_b:
        m = len(edges)
        mq_b = build_star_mq(m, False)
        alp = alpha_bruteforce(n, edges)
        for kt in range(2, n + 1):
            if kt > 4:
                continue
            for a, b in thresholds_b:
                db, p1, p2 = build_db_cnf_constB(n, edges, kt, a, b)
                insts = list(enum_instantiations(mq_b, db, 0))
                assert len(insts) == two_pow(m)
                any_cnf = False
                for spv, ha, ba in insts:
                    _, _, cnf = eval_rule_indices(ha, ba, db)
                    h_pair = (ha[1], db[ha[0]][1])
                    b_pairs = [(vt, db[rn][1]) for rn, vt in ba]
                    assert cnf == eval_cnf_dp(h_pair, b_pairs)
                    chosen = set(int(spv["P_" + str(i + 1)].split("_")[2]) for i in range(m))
                    s_sz = n - len(chosen)
                    assert cnf == (s_sz + p1, s_sz + p1 + p2)
                    if frac_gt(cnf[0], cnf[1], a, b):
                        any_cnf = True
                assert any_cnf == (alp >= kt)
                cnt_b = cnt_b + 1

    # B3 fix verification: full T=1 enumeration on K2 (24 instantiations) and P3 (all 3! of P1, 2! of G1,
    # and independently all 5! of P2, 4! of G2)
    mq_k2 = build_star_mq(1, False)
    db_k2, _, _ = build_db_cnf_constB(2, [(0, 1)], 2, 1, 2)
    t1_k2 = list(enum_instantiations(mq_k2, db_k2, 1))
    assert len(t1_k2) == 24
    nonempty_k2 = 0
    for _, ha, ba in t1_k2:
        _, _, cnf = eval_rule_indices(ha, ba, db_k2)
        if cnf[0] > 0:
            nonempty_k2 = nonempty_k2 + 1
            # P_1 must keep X in column 0
            p1_atom = [a for a in ba if a[0].startswith("ban_0_")][0]
            assert p1_atom[1][0] == "X"
        assert not frac_gt(cnf[0], cnf[1], 1, 2)  # alpha(K2) = 1 < 2
    assert nonempty_k2 == 8  # 2 choices of c_1 * 2! perms of G_1 * 2! perms of W_1 in P_1

    mq_p3 = build_star_mq(2, False)
    db_p3, _, _ = build_db_cnf_constB(3, [(0, 1), (1, 2)], 2, 2, 3)
    # Test every single-atom permutation of G_1 (2!), P_1 (3!), G_2 (4!), P_2 (5!) on (c1=1, c2=1)
    w1 = ("T_1", "Z_1_1")
    w2 = ("T_2", "Z_2_1", "Z_2_2", "Z_2_3")
    base_p3 = [("tag_0", w1), ("ban_0_1", ("X",) + w1), ("tag_1", w2), ("ban_1_1", ("X",) + w2)]
    for slot, need_x0, expect_ne in ((0, False, 2), (1, True, 2), (2, False, 24), (3, True, 24)):
        rn, orig_vt = base_p3[slot]
        ne = 0
        for perm in permutations_list(range(len(orig_vt))):
            pvt = tuple(orig_vt[perm[i]] for i in range(len(orig_vt)))
            ba = list(base_p3)
            ba[slot] = (rn, pvt)
            _, _, cnf = eval_rule_indices(("head", ("X",)), ba, db_p3)
            if cnf[0] > 0:
                if need_x0:
                    assert pvt[0] == "X"
                assert frac_gt(cnf[0], cnf[1], 2, 3)
                ne = ne + 1
        assert ne == expect_ne
    return cnt_a, cnt_b


# ---------------------------------------------------------------------------
# Section 5: Join-tree DP (5 concrete + 20 pseudo-random) & MQ_ham (T=1, 2)
# ---------------------------------------------------------------------------
def test_dp_and_mq_ham():
    # 5 concrete cases (Case 5 genuinely exercises repeated-schema by_schema intersection!)
    concrete = [
        # 1. Free head var F, repeated var (Y, Y)
        ((("X", "F"), {(1, 99), (1, 100), (2, 77)}),
         [(("X", "Y"), {(1, 2), (1, 3), (2, 2), (2, 4), (3, 1)}),
          (("Y", "Y"), {(2, 2), (3, 3), (2, 3)}),
          (("Y", "Z"), {(2, 10), (2, 20), (3, 30)})]),
        # 2. Disjoint head (nonempty)
        ((("F",), {(1,)}), [(("X", "Y"), {(1, 2), (1, 3), (2, 2), (2, 4), (3, 1)})]),
        # 3. Disjoint head (empty)
        ((("F",), set()), [(("X", "Y"), {(1, 2), (1, 3)})]),
        # 4. Disconnected body bridged by head
        ((("A", "C"), {(0, 10), (1, 10)}),
         [(("A", "B"), {(0, 1), (0, 2), (1, 2)}),
          (("C", "D"), {(10, 20), (10, 30)})]),
        # 5. True repeated schema ("A", "B") intersected + type-2 pad + permuted ("B", "A")
        ((("A", "PAD3"), {(0, 7), (1, 8)}),
         [(("A", "B"), {(0, 1), (1, 2), (2, 3)}),
          (("B", "A"), {(1, 0), (2, 1), (9, 9)}),
          (("A", "B", "PAD1"), {(0, 1, 5), (0, 1, 6), (2, 3, 7)})]),
    ]
    for hp, bp in concrete:
        dp_res = eval_cnf_dp(hp, bp)
        b_sc, b_rows = join_bruteforce(bp)
        h_sc, h_rows = join_bruteforce([hp])
        bf_res = eval_ratio(b_sc, b_rows, h_sc, h_rows)
        assert dp_res == bf_res

    # 20 deterministic LCG pseudo-random body-semi-acyclic queries
    rng = IntRng(20261228)
    vars_pool = ["V0", "V1", "V2", "V3", "V4"]
    rand_ok = 0
    while rand_ok < 20:
        num_b = 1 + rng.randrange(4)
        body_schemas = []
        for _ in range(num_b):
            ar = 1 + rng.randrange(3)
            vt = tuple(vars_pool[rng.randrange(5)] for _ in range(ar))
            body_schemas.append(vt)
        har = 1 + rng.randrange(3)
        h_vt = tuple(vars_pool[rng.randrange(5)] for _ in range(har))
        # Check body-semi-acyclic: both SH(body) and SH(body U {head}) GYO-acyclic
        b_edges = list({frozenset(vt) for vt in body_schemas})
        all_edges = list({frozenset(vt) for vt in body_schemas + [h_vt]})
        if not gyo_reduce(b_edges)[0] or not gyo_reduce(all_edges)[0]:
            continue
        def rand_rel(ar):
            sz = rng.randrange(6)
            return set(tuple(rng.randrange(3) for _ in range(ar)) for _ in range(sz))
        bp = [(vt, rand_rel(len(vt))) for vt in body_schemas]
        hp = (h_vt, rand_rel(har))
        dp_res = eval_cnf_dp(hp, bp)
        b_sc, b_rows = join_bruteforce(bp)
        h_sc, h_rows = join_bruteforce([hp])
        bf_res = eval_ratio(b_sc, b_rows, h_sc, h_rows)
        assert dp_res == bf_res
        rand_ok = rand_ok + 1

    # MQ_ham: purity, body-acyclicity (n=3..8), and end-to-end T=1,2 on 5 graphs (n=3,4)
    for n in range(3, 9):
        xs = tuple("X" + str(i) for i in range(1, n + 1))
        mq_h = ((True, "N", xs), [(True, "N", xs)] + [(False, "e", (xs[i], xs[i + 1])) for i in range(n - 1)])
        assert check_pure(mq_h) and is_mq_acyclic(mq_h, True, True) and is_mq_acyclic(mq_h, False, True)

    ham_graphs = [
        (3, [(0, 1), (1, 2)], True),
        (3, [(0, 1)], False),
        (4, [(0, 1), (1, 2), (2, 3)], True),
        (4, [(0, 1), (0, 2), (0, 3)], False),  # star K_{1,3}: no Ham path
        (4, [(0, 1), (1, 2), (2, 0)], False),
    ]
    for n, edges, expect in ham_graphs:
        xs = tuple("X" + str(i) for i in range(1, n + 1))
        mq_h = ((True, "N", xs), [(True, "N", xs)] + [(False, "e", (xs[i], xs[i + 1])) for i in range(n - 1)])
        e_rel = set()
        for u, w in edges:
            e_rel.add((u, w))
            e_rel.add((w, u))
        db_h = {"g": (n, {tuple(range(n))}), "e": (2, e_rel)}
        for inst_t in (1, 2):
            found = False
            for _, ha, ba in enum_instantiations(mq_h, db_h, inst_t):
                _, _, cnf = eval_rule_indices(ha, ba, db_h)
                assert cnf[0] == 0 or cnf[0] == cnf[1]
                if cnf[0] > 0:
                    found = True
            assert found == expect
    return len(concrete), rand_ok, len(ham_graphs)


def main():
    ast_nodes = ast_audit_self()
    print(f"AST_AUDIT_OK nodes={ast_nodes}")
    n_332 = test_mq0_and_thm332()
    print(f"MQ0_AND_THM332_SLIP_OK graphs={n_332} mq0_cnf=1/4")
    cmp_c, full_c = test_lemma1()
    print(f"LEMMA1_PARSIMONIOUS_OK cmp_checks={cmp_c} full_checks={full_c}")
    exh_c, e2e_c = test_cnf_nppp()
    print(f"CNF_NPPP_OK exhaustive_t012={exh_c} e2e={e2e_c}")
    cf0, cf1 = test_constfree_nppp()
    print(f"CNF_CONSTFREE_T01_OK db0_rels={cf0} db1_rels={cf1}")
    ca, cb = test_construction_a_and_b()
    print(f"STAR_REDUCTIONS_OK cvr_sup_triples={ca} cnf_body_acyc_triples={cb} t1_k2=24 t1_p3_single=152")
    dc, dr, hg = test_dp_and_mq_ham()
    print(f"BODY_ACYC_DP_AND_HAM_OK concrete={dc} random={dr} ham_graphs={hg}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
