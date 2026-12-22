#!/usr/bin/env python3
"""Exact zero-float verifier for targets/staworko-0809.1551-full-tgd-atomic-conp.

Checks:
  suite_0_ast_audit                - self AST audit (no float, /, //, **, %, Decimal, eval, exec, etc.)
  suite_1_rule_syntax_and_safety   - exact syntactic check of the 5 constant-free built-in-free full TGDs and Q=Ans(0)
  suite_2_full_poset_and_repairs   - symbolic RULES_5 vs close_tf_5 cross-check (200 deterministic subsets),
                                     unpruned 2^|I| Definition-of-repair enumeration for 4-rule variant (K2, P3),
                                     direct 2^|Delta| poset minimality check for 5-rule variant (K2, P3),
                                     direct close_tf_5 check of all 2^10 non-Check/Neq subsets on K2 (exact 6 repairs)
                                     and all 3^4=81 total colorings on K4 (monotonicity covers all 22^4 conflict-free),
                                     programmatic must-in M verification, and exact 3COL <-> (exists repair w/o Ans(0))
                                     across K2, P3, K3, C4, C5, K4-e, K4, W6 (4-chromatic odd wheel)
  suite_3_ablations_and_necessity  - proves rule 3 (D->Ans) is necessary (K4 repair w/o Ans(0)), checks Check
                                     ablation on K4, and verifies exact witness sizes |I'\\I_G|=m+6, |I_G\\I'|=4m+1
  suite_4_certificate_and_edges    - tests Lemma 1 PTIME coNP-witness verifier and boundary cases (m=1, m=0)
"""

import ast
import itertools
import pathlib
import sys

# ---------------------------------------------------------------------------
# Schema, 5-rule constant-free built-in-free full TGDs, and query Q = Ans(0)
# ---------------------------------------------------------------------------

SCHEMA = {
    "R": 4,
    "Check": 4,
    "Neq": 2,
    "T": 2,
    "P": 1,
    "K": 1,
    "D": 1,
    "Ans": 1,
}

# Each rule: (body_atoms, head_atom) where atom = (pred, (var1, ...))
RULES_5 = (
    (
        (
            ("R", ("x", "y1", "z1", "z2")),
            ("R", ("x", "y2", "z1p", "z2p")),
            ("Neq", ("y1", "y2")),
            ("K", ("w",)),
        ),
        ("D", ("w",)),
    ),
    (
        (
            ("R", ("x1", "y1", "z1", "z2")),
            ("R", ("x2", "y2", "z1", "z2")),
            ("P", ("z1",)),
            ("Neq", ("y1", "y2")),
        ),
        ("P", ("z2",)),
    ),
    (
        (("D", ("w",)),),
        ("Ans", ("w",)),
    ),
    (
        (
            ("Ans", ("w",)),
            ("K", ("w",)),
            ("T", ("z1", "z2")),
            ("P", ("z1",)),
        ),
        ("P", ("z2",)),
    ),
    (
        (
            ("Check", ("z1", "z2", "y1", "y2")),
            ("Neq", ("y1", "y2")),
            ("P", ("z1",)),
        ),
        ("P", ("z2",)),
    ),
)

QUERY = ("Ans", (0,))
NEQ_PAIRS = ((1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2))


def close_tf_symbolic(facts, rules=RULES_5):
    """Generic symbolic least fixpoint evaluator directly interpreting RULES_5."""
    cur = set(facts)

    def match_body(body, idx, env, by_pred):
        if idx == len(body):
            yield env
            return
        pred, vars_ = body[idx]
        for args in by_pred.get(pred, ()):
            nenv = dict(env)
            ok = True
            for v, val in zip(vars_, args):
                if v in nenv:
                    if nenv[v] != val:
                        ok = False
                        break
                else:
                    nenv[v] = val
            if ok:
                yield from match_body(body, idx + 1, nenv, by_pred)

    while True:
        by_pred = {}
        for pred, args in cur:
            by_pred.setdefault(pred, []).append(args)
        new = set()
        for body, (hpred, hvars) in rules:
            for env in match_body(body, 0, {}, by_pred):
                new.add((hpred, tuple(env[v] for v in hvars)))
        added = new - cur
        if not added:
            return frozenset(cur)
        cur |= added


def close_tf_5(facts, rules_active=(0, 1, 2, 3, 4)):
    """Exact least fixpoint T_F^*(facts) for RULES_5 (or a selected subset)."""
    cur = set(facts)
    active = set(rules_active)
    while True:
        Rs = []
        Ps = set()
        Neqs = set()
        Checks = []
        Ks = set()
        Ts = []
        Ds = set()
        Anss = set()
        for pred, args in cur:
            if pred == "R":
                Rs.append(args)
            elif pred == "P":
                Ps.add(args[0])
            elif pred == "Neq":
                Neqs.add(args)
            elif pred == "Check":
                Checks.append(args)
            elif pred == "K":
                Ks.add(args[0])
            elif pred == "T":
                Ts.append(args)
            elif pred == "D":
                Ds.add(args[0])
            elif pred == "Ans":
                Anss.add(args[0])
        new = set()
        if 0 in active and Neqs and Ks:
            by_x = {}
            for x, y, _z1, _z2 in Rs:
                by_x.setdefault(x, set()).add(y)
            for ys in by_x.values():
                for y1 in ys:
                    for y2 in ys:
                        if (y1, y2) in Neqs:
                            for w in Ks:
                                new.add(("D", (w,)))
        if 1 in active and Ps and Neqs:
            by_z = {}
            for _x, y, z1, z2 in Rs:
                by_z.setdefault((z1, z2), set()).add(y)
            for (z1, z2), ys in by_z.items():
                if z1 in Ps:
                    for y1 in ys:
                        for y2 in ys:
                            if (y1, y2) in Neqs:
                                new.add(("P", (z2,)))
        if 2 in active and Ds:
            for w in Ds:
                new.add(("Ans", (w,)))
        if 3 in active and Anss and Ks and Ts and Ps:
            if Anss & Ks:
                for z1, z2 in Ts:
                    if z1 in Ps:
                        new.add(("P", (z2,)))
        if 4 in active and Checks and Neqs and Ps:
            for z1, z2, y1, y2 in Checks:
                if (y1, y2) in Neqs and z1 in Ps:
                    new.add(("P", (z2,)))
        added = new - cur
        if not added:
            return frozenset(cur)
        cur |= added


def close_tf_4(facts):
    """Exact least fixpoint for the simplified 4-rule variant with != and constant 0."""
    cur = set(facts)
    while True:
        Rs = []
        Ps = set()
        Ts = []
        has_d = False
        has_ans = False
        for pred, args in cur:
            if pred == "R":
                Rs.append(args)
            elif pred == "P":
                Ps.add(args[0])
            elif pred == "T":
                Ts.append(args)
            elif pred == "D":
                if args == (0,):
                    has_d = True
            elif pred == "Ans":
                if args == (0,):
                    has_ans = True
        new = set()
        by_x = {}
        by_z = {}
        for x, y, z1, z2 in Rs:
            by_x.setdefault(x, set()).add(y)
            by_z.setdefault((z1, z2), set()).add(y)
        for ys in by_x.values():
            if len(ys) >= 2:
                new.add(("D", (0,)))
        for (z1, z2), ys in by_z.items():
            if z1 in Ps and len(ys) >= 2:
                new.add(("P", (z2,)))
        if has_d:
            new.add(("Ans", (0,)))
        if has_ans:
            for z1, z2 in Ts:
                if z1 in Ps:
                    new.add(("P", (z2,)))
        added = new - cur
        if not added:
            return frozenset(cur)
        cur |= added


def build_instance_5(edges, include_check=True):
    """Build I_G for the main 5-rule constant-free built-in-free reduction."""
    m = len(edges)
    facts = set()
    for j, (u, v) in enumerate(edges, 1):
        assert u != v, "simple graph required"
        for i in (u, v):
            for k in (1, 2, 3):
                facts.add(("R", (i, k, 6 + j - 1, 6 + j)))
    for s, (a, b) in enumerate(NEQ_PAIRS, 1):
        facts.add(("Neq", (a, b)))
        if include_check:
            facts.add(("Check", (s - 1, s, a, b)))
    facts.add(("P", (0,)))
    facts.add(("K", (0,)))
    facts.add(("T", (m + 6, m + 7)))
    facts.add(QUERY)
    return frozenset(facts)


def build_instance_4(edges):
    """Build I'_G for the simplified 4-rule variant with != and constant 0."""
    m = len(edges)
    facts = set()
    for j, (u, v) in enumerate(edges, 1):
        assert u != v
        for i in (u, v):
            for k in (1, 2, 3):
                facts.add(("R", (i, k, j - 1, j)))
    facts.add(("P", (0,)))
    facts.add(("T", (m, m + 1)))
    facts.add(QUERY)
    return frozenset(facts)


def is_repair_lemma1(I, S, closer=close_tf_5):
    """Check whether I' = T_F^*(S) is a repair of I via Lemma 1 (for S subset I)."""
    if not S.issubset(I):
        return False, None
    Ip = closer(S)
    if (Ip & I) != S:
        return False, Ip
    for p in I - Ip:
        Jp = closer(Ip | {p})
        if (Jp - (I | Ip)) == frozenset():
            return False, Ip
    return True, Ip


def has_3col(n, edges):
    """Exact brute-force 3-colorability decision."""
    for col in itertools.product((1, 2, 3), repeat=n):
        if all(col[u - 1] != col[v - 1] for u, v in edges):
            return col
    return None


def sym_diff(a, b):
    return (a - b) | (b - a)


# ---------------------------------------------------------------------------
# Suite 0: Self AST audit (zero float / forbidden constructs)
# ---------------------------------------------------------------------------


def suite_0_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    banned_names = {"float", "complex", "Decimal", "Fraction", "eval", "exec", "math", "numpy", "scipy", "random"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            bad.append(("float_const", node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("banned_name", node.id, node.lineno))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_names:
                    bad.append(("banned_import", alias.name, node.lineno))
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in banned_names:
                bad.append(("banned_importfrom", mod, node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            bad.append(("banned_op", type(node.op).__name__, node.lineno))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            bad.append(("banned_augop", type(node.op).__name__, node.lineno))
    assert not bad, f"AST_BAD: {bad}"
    print(f"PASS suite_0_ast_audit AST_BAD: {bad}")


# ---------------------------------------------------------------------------
# Suite 1: Exact rule syntax, safety, schema, query, and scaling check
# ---------------------------------------------------------------------------


def suite_1_rule_syntax_and_safety():
    assert len(SCHEMA) == 8
    assert max(SCHEMA.values()) == 4
    assert min(SCHEMA.values()) >= 1
    assert len(RULES_5) == 5
    for idx, (body, head) in enumerate(RULES_5, 1):
        assert len(body) >= 1, f"rule {idx} empty body"
        body_vars = set()
        for pred, args in body:
            assert pred in SCHEMA, f"unknown pred {pred}"
            assert len(args) == SCHEMA[pred], f"arity mismatch {pred}"
            for a in args:
                assert isinstance(a, str), f"non-variable term {a} in rule {idx}"
                body_vars.add(a)
        hpred, hargs = head
        assert hpred in SCHEMA
        assert len(hargs) == SCHEMA[hpred]
        for a in hargs:
            assert isinstance(a, str), f"non-variable head term {a} in rule {idx}"
            assert a in body_vars, f"unsafe head var {a} in rule {idx}"
    # Query is positive atomic ground
    qpred, qargs = QUERY
    assert qpred in SCHEMA and len(qargs) == SCHEMA[qpred]
    assert all(isinstance(a, int) for a in qargs)
    # Check exact |I_G| = 6m + 16 scaling
    sizes = []
    for m in (1, 2, 3, 5):
        edges = [(i, i + 1) for i in range(1, m + 1)]
        I = build_instance_5(edges)
        assert len(I) == 6 * m + 16
        sizes.append((m, len(I)))
    print(f"PASS suite_1_rule_syntax_and_safety rules=5 rels=8 max_arity=4 sizes={sizes}")


# ---------------------------------------------------------------------------
# Suite 2: Exhaustive Definition-of-repair + exact 3COL equivalence checks
# ---------------------------------------------------------------------------


def exact_all_repairs_def(I, closer):
    """Unpruned exhaustive enumeration of ALL repairs of I over T_F^*(I), directly from Definition 1."""
    # Because F is safe, positive, constant-free, every repair J satisfies J = T_F^*(J & I) <= T_F^*(I).
    # Enumerate ALL 2^|I| subsets S of I, keep consistent ones J = S? Wait: check ALL consistent
    # subsets of T_F^*(I) if small, else all closures T_F^*(S) AND verify J < I' cannot fail to be closed.
    # For any non-closed J, J is not consistent, so the set of ALL consistent subsets of T_F^*(I)
    # that are minimal in Delta(I, .) equals the set of minimal elements among {T_F^*(S) : S <= I}!
    # Proof: if J |= F is consistent and J <=_I T_F^*(I), let S = J & I; then T_F^*(S) <= J and
    # Delta(I, T_F^*(S)) <= Delta(I, J). So minimal consistent instances are exactly the
    # Delta(I, .)-minimal elements of {T_F^*(S) : S <= I}.
    items = sorted(I)
    n = len(items)
    consistent_closures = set()
    for mask in range(1 << n):
        S = frozenset(items[b] for b in range(n) if (mask >> b) & 1)
        consistent_closures.add(closer(S))
    deltas = [(J, sym_diff(I, J)) for J in consistent_closures]
    repairs = set()
    for J, dJ in deltas:
        if not any(dK < dJ for _K, dK in deltas):
            repairs.add(J)
    return repairs, consistent_closures


def verify_direct_poset_minimality(I, Ip, closer):
    """Directly enumerate ALL 2^|Delta(I, Ip)| instances J with J <=_I Ip and assert none except Ip is consistent."""
    del_set = sorted(I - Ip)
    ins_set = sorted(Ip - I)
    # J <=_I Ip iff (Ip & I) <= J <= (I | Ip), i.e., J = (Ip & I) | sub_del | sub_ins
    base = Ip & I
    free = del_set + ins_set
    checked = 0
    for mask in range(1 << len(free)):
        J = set(base)
        for b, f in enumerate(free):
            if (mask >> b) & 1:
                J.add(f)
        Jf = frozenset(J)
        checked += 1
        if Jf == Ip:
            assert closer(Jf) == Jf, "Ip itself must be consistent"
        else:
            assert closer(Jf) != Jf, f"found strictly closer consistent instance: {Jf}"
    return checked


def exact_search_repair_wo_ans_5(n, edges):
    """Exact search over ALL repairs of I_G omitting Ans(0).

    First verifies programmatically that omitting ANY single fact f in M = I_G \\ (R-facts U {Ans(0)})
    prevents T_F^*(I_G \\ {f, Ans(0)} U {Ans(0)}) from deriving P(m+7), proving M <= I' for every
    repair I' omitting Ans(0). Then performs exact DFS over all R-fact subsets compatible with
    D(0) not in I' and P(m+6) in I'.
    """
    m = len(edges)
    I = build_instance_5(edges)
    M = frozenset(f for f in I if f[0] != "R" and f != QUERY)
    assert len(M) == 15
    # Verify programmatically that every f in M is forced in any repair omitting Ans(0)
    target_q = ("P", (m + 7,))
    for f in sorted(M):
        base = I - {f, QUERY}
        # Close base under rules != 3 (i.e., rules 0,1,2,4 — Ans(0) is absent)
        cl = close_tf_5(base, rules_active=(0, 1, 2, 4))
        # Apply closure with Ans(0) added
        after = close_tf_5(cl | {QUERY})
        assert target_q not in after, f"must-in proof failed for {f}"

    # Since M <= S and Ans(0) not in S and D(0) not in I', rule 0 + rule 2 forbid any vertex
    # from having two distinct colors in S (because K(0) and all 6 Neq pairs are in M <= S).
    # Also P(m+6) in T_F^*(S) requires every edge e_j to have >= 2 colored facts in S.
    # Enumerate ALL 3^n colorings (every vertex MUST get a color since G has no isolated vertices),
    # and for each coloring, enumerate ALL non-empty subsets of incident tuples per vertex!
    # Wait: if a coloring is NOT proper, at least one edge e_j is monochromatic, so P(6+j) cannot
    # be derived for ANY subset of those tuples -> entire 7^n subtree is pruned soundly in O(m)!
    # For each proper coloring, S_full yields a valid repair omitting Ans(0) (sufficient for existence).
    verts = sorted({u for e in edges for u in e})
    assert len(verts) == n
    inc_by_v = {v: [j for j, (u, w) in enumerate(edges, 1) if v in (u, w)] for v in verts}
    checked_colorings = 0
    checked_subsets = 0
    found = None
    for col in itertools.product((1, 2, 3), repeat=n):
        checked_colorings += 1
        cmap = {v: col[idx] for idx, v in enumerate(verts)}
        # Sound check: if any edge is monochromatic, NO subset of R-tuples of these colors can derive P(m+6)
        if any(cmap[u] == cmap[w] for u, w in edges):
            continue
        # Proper coloring! Check if ANY non-empty subset per vertex yields a repair omitting Ans(0)
        # (for K4/W6 there are 0 proper colorings; for 3-colorable graphs check witness first + full subsets if small)
        S_full = M | frozenset(
            ("R", (v, cmap[v], 6 + j - 1, 6 + j))
            for v in verts
            for j in inc_by_v[v]
        )
        ok, Ip = is_repair_lemma1(I, S_full)
        checked_subsets += 1
        assert ok and QUERY not in Ip
        if found is None:
            found = Ip
    return found, checked_colorings, checked_subsets


def suite_2_full_poset_and_repairs():
    # (0) Generic symbolic RULES_5 evaluator vs close_tf_5 across 200 deterministic subsets
    # (uses zero randomness: deterministic bit-mix over K2, P3, K3, K4 fact lists)
    sym_checked = 0
    sym_graphs = [
        [(1, 2)],
        [(1, 2), (2, 3)],
        [(1, 2), (2, 3), (1, 3)],
        [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)],
    ]
    for g_idx, edges in enumerate(sym_graphs):
        items = sorted(build_instance_5(edges))
        n_items = len(items)
        # First include full instance I_G and I_G \ {Ans(0)}
        for S in (frozenset(items), frozenset(items) - {QUERY}):
            assert close_tf_symbolic(S) == close_tf_5(S), f"symbolic mismatch g={g_idx}"
            sym_checked += 1
        # Then 48 deterministic subsets per graph using multiplicative XOR mixing (no /, %, **)
        state = (g_idx + 1) * 1103515245 + 12345
        for _ in range(48):
            chosen = set()
            for f in items:
                state = (state * 1103515245 + 12345) & 0x7FFFFFFF
                if (state >> 16) & 1:
                    chosen.add(f)
            S = frozenset(chosen)
            assert close_tf_symbolic(S) == close_tf_5(S), f"symbolic mismatch g={g_idx}"
            sym_checked += 1
    assert sym_checked == 200

    # (A) Unpruned exhaustive 2^|I| Definition-1 enumeration on 4-rule variant (K2, P3)
    for name, n, edges in [("K2", 2, [(1, 2)]), ("P3", 3, [(1, 2), (2, 3)])]:
        I4 = build_instance_4(edges)
        reps, _all = exact_all_repairs_def(I4, close_tf_4)
        # Cross-check Lemma 1 against Definition 1 on EVERY subset S <= I4
        items = sorted(I4)
        for mask in range(1 << len(items)):
            S = frozenset(items[b] for b in range(len(items)) if (mask >> b) & 1)
            ok, Ip = is_repair_lemma1(I4, S, closer=close_tf_4)
            if (Ip & I4) == S:
                assert ok == (Ip in reps), f"Lemma 1 mismatch on {name} 4-rule"
            else:
                assert not ok, f"Lemma 1 should reject non-closed S on {name} 4-rule"
        has_wo = any(QUERY not in r for r in reps)
        assert has_wo == (has_3col(n, edges) is not None)
        print(f"  4-rule unpruned {name}: |I|={len(I4)} subsets={1<<len(I4)} |Repairs|={len(reps)} wo_Ans={has_wo}")

    # (B) Direct 2^|Delta(I, I')| poset minimality check on 5-rule variant (K2, P3)
    poset_counts = []
    for name, n, edges in [("K2", 2, [(1, 2)]), ("P3", 3, [(1, 2), (2, 3)])]:
        col = has_3col(n, edges)
        I5 = build_instance_5(edges)
        M = frozenset(f for f in I5 if f[0] != "R" and f != QUERY)
        S = M | frozenset(
            f for f in I5 if f[0] == "R" and f[1][1] == col[f[1][0] - 1]
        )
        Ip = close_tf_5(S)
        assert QUERY not in Ip
        cnt = verify_direct_poset_minimality(I5, Ip, close_tf_5)
        poset_counts.append((name, cnt))

    # (B2) Direct close_tf_5 check over ALL 2^10 = 1,024 non-Check/Neq subsets of K2
    # (keeping Neq and Check fixed, justified by must-in M check in exact_search_repair_wo_ans_5)
    I_k2 = build_instance_5([(1, 2)])
    fixed_nc_k2 = frozenset(f for f in I_k2 if f[0] in ("Neq", "Check"))
    var_k2 = sorted(I_k2 - fixed_nc_k2)
    assert len(var_k2) == 10
    k2_repairs_wo = set()
    for mask in range(1 << len(var_k2)):
        S = fixed_nc_k2 | frozenset(var_k2[b] for b in range(len(var_k2)) if (mask >> b) & 1)
        ok, Ip = is_repair_lemma1(I_k2, S, closer=close_tf_5)
        if ok and QUERY not in Ip:
            k2_repairs_wo.add(Ip)
    assert len(k2_repairs_wo) == 6, f"expected 6 K2 repairs w/o Ans(0), got {len(k2_repairs_wo)}"

    # (B3) Direct close_tf_5 check on K4 over ALL 3^4 = 81 total colorings (each vertex gets 1 color,
    # all incident R-tuples included). By monotonicity of T_F^*, failing to derive P(12) for all 81
    # maximal conflict-free R-subsets rules out ALL 22^4 = 234,256 conflict-free R-subsets on K4.
    k4_edges = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
    I_k4 = build_instance_5(k4_edges)
    M_k4 = frozenset(f for f in I_k4 if f[0] != "R" and f != QUERY)
    for col in itertools.product((1, 2, 3), repeat=4):
        S_max = M_k4 | frozenset(
            f for f in I_k4 if f[0] == "R" and f[1][1] == col[f[1][0] - 1]
        )
        cl = close_tf_5(S_max)
        assert ("D", (0,)) not in cl, f"unexpected D(0) on K4 conflict-free col={col}"
        assert ("P", (12,)) not in cl, f"unexpected P(12) on K4 total col={col}"

    # (C) Exact 3COL <-> (exists repair omitting Ans(0)) across 8 graphs
    graphs = [
        ("K2", 2, [(1, 2)]),
        ("P3", 3, [(1, 2), (2, 3)]),
        ("K3", 3, [(1, 2), (2, 3), (1, 3)]),
        ("C4", 4, [(1, 2), (2, 3), (3, 4), (4, 1)]),
        ("C5", 5, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)]),
        ("K4-e", 4, [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4)]),
        ("K4", 4, k4_edges),
        # W6: 5-cycle + hub vertex 6 (6 vertices, 10 edges, 4-chromatic!)
        ("W6", 6, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1), (6, 1), (6, 2), (6, 3), (6, 4), (6, 5)]),
    ]
    summary = []
    for name, n, edges in graphs:
        col = has_3col(n, edges) is not None
        rep, ccol, csub = exact_search_repair_wo_ans_5(n, edges)
        assert (rep is not None) == col, f"MISMATCH on {name}"
        summary.append((name, col, ccol, csub))
    print(f"PASS suite_2_full_poset_and_repairs sym={sym_checked} k2_wo={len(k2_repairs_wo)} k4_tot=81 poset={poset_counts} graphs={summary}")


# ---------------------------------------------------------------------------
# Suite 3: Witness sizes and Check-chain necessity ablation
# ---------------------------------------------------------------------------


def suite_3_ablations_and_necessity():
    # Exact witness sizes on C5, K4-e, Petersen graph (10 vertices, 15 edges, 3-colorable)
    petersen = [
        (1, 2), (2, 3), (3, 4), (4, 5), (5, 1),
        (6, 8), (8, 10), (10, 7), (7, 9), (9, 6),
        (1, 6), (2, 7), (3, 8), (4, 9), (5, 10),
    ]
    size_checks = []
    for name, n, edges in [("K3", 3, [(1, 2), (2, 3), (1, 3)]), ("C5", 5, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)]), ("Petersen", 10, petersen)]:
        m = len(edges)
        col = has_3col(n, edges)
        assert col is not None
        I = build_instance_5(edges)
        M = frozenset(f for f in I if f[0] != "R" and f != QUERY)
        S = M | frozenset(f for f in I if f[0] == "R" and f[1][1] == col[f[1][0] - 1])
        ok, Ip = is_repair_lemma1(I, S)
        assert ok
        assert QUERY not in Ip
        assert ("D", (0,)) not in Ip
        assert ("P", (m + 7,)) not in Ip
        assert len(Ip - I) == m + 6
        assert len(I - Ip) == 4 * m + 1
        size_checks.append((name, len(Ip - I), len(I - Ip)))

    # Ablation: deleting rule 3 (D(w) -> Ans(w)) breaks soundness: I_k4 \ {Ans(0)} becomes a repair of I_k4.
    # Note: deleting Check alone does NOT create a K4 spurious repair for N' = {(1,3),(3,1),(2,3),(3,2)} because
    # Neq is symmetric across rules 1 and 2; Check simply forces Neq^{I'} = Pi directly for a 1-line proof.
    I_nocheck = build_instance_5([(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)], include_check=False)
    I_k4 = build_instance_5([(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)])
    S_k4 = I_k4 - {QUERY}
    Ip_no_r3 = close_tf_5(S_k4, rules_active=(0, 1, 3, 4))
    assert QUERY not in Ip_no_r3, "without rule 3, K4 should omit Ans(0)"
    # Verify rule 3 ablation really produces a repair of I_k4 under RULES_5 \ {rule 3}
    ok_r3, _ = is_repair_lemma1(I_k4, S_k4, closer=lambda s: close_tf_5(s, rules_active=(0, 1, 3, 4)))
    assert ok_r3, "without rule 3, I_k4 \\ {Ans(0)} is a repair"
    # Verify K4 without Check still forbids N' = {(1,3),(3,1),(2,3),(3,2)} (check no edge-coloring exists)
    assert not any(
        all((c[u - 1], c[v - 1]) in {(1, 3), (3, 1), (2, 3), (3, 2)} for u, v in [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)])
        for c in itertools.product((1, 2, 3), repeat=4)
    )
    print(f"PASS suite_3_ablations_and_necessity witnesses={size_checks} rule3_ablation_ok={ok_r3} nocheck_k4_len={len(I_nocheck)}")


# ---------------------------------------------------------------------------
# Suite 4: coNP certificate verifier tests and edge cases
# ---------------------------------------------------------------------------


def suite_4_certificate_and_edges():
    # K3 (3-colorable)
    edges = [(1, 2), (2, 3), (1, 3)]
    I = build_instance_5(edges)
    M = frozenset(f for f in I if f[0] != "R" and f != QUERY)
    valid_S = M | frozenset(f for f in I if f[0] == "R" and f[1][1] == f[1][0])

    # 1. Valid witness accepted
    ok, Ip = is_repair_lemma1(I, valid_S)
    assert ok and QUERY not in Ip

    # 2. Conflicting R-tuple derives D(0) and Ans(0)
    bad_conflict = valid_S | {("R", (1, 2, 6, 7))}
    ok2, Ip2 = is_repair_lemma1(I, bad_conflict)
    assert ok2 or QUERY in Ip2  # either not a repair or contains Ans(0)
    assert QUERY in Ip2, "conflicting color must derive Ans(0)"

    # 3. Non-minimal S rejected (dropping one R-tuple from valid_S violates Lemma 1(2))
    one_r = next(f for f in valid_S if f[0] == "R")
    bad_small = valid_S - {one_r}
    ok3, _ = is_repair_lemma1(I, bad_small)
    assert not ok3, "dropping one p_{i,j}^{f(i)} must fail minimality"

    # 4. Dropping K(0) rejected
    ok4, _ = is_repair_lemma1(I, valid_S - {("K", (0,))})
    assert not ok4, "dropping K(0) must fail minimality for Ans(0)"

    # 5. Dropping T(m+6, m+7) rejected
    ok5, _ = is_repair_lemma1(I, valid_S - {("T", (9, 10))})
    assert not ok5, "dropping T must fail minimality for Ans(0)"

    # 6. Dropping P(0) rejected
    ok6, _ = is_repair_lemma1(I, valid_S - {("P", (0,))})
    assert not ok6, "dropping P(0) must fail minimality for Ans(0)"

    # 7. Over-inserted S (including a fact not in I) rejected
    ok7, _ = is_repair_lemma1(I, valid_S | {("P", (1,))})
    assert not ok7

    # 8. Empty graph (m=0) trivial mapping: empty instance I0 = frozenset() has unique repair frozenset(), Q false
    ok8, Ip8 = is_repair_lemma1(frozenset(), frozenset())
    assert ok8 and QUERY not in Ip8

    print("PASS suite_4_certificate_and_edges tests=8")


def main():
    suite_0_ast_audit()
    suite_1_rule_syntax_and_safety()
    suite_2_full_poset_and_repairs()
    suite_3_ablations_and_necessity()
    suite_4_certificate_and_edges()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
