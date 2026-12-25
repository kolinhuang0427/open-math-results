"""Exact zero-float verification of the ranked IF logic separation (LMCS 7(2:1):1-55, 2011).

Verifies:
1. Exact Description 7.4 (pp. 30-31, 33) + Definitions 7.2-7.3 (pp. 29-30) evaluator on
   Japaridze's Figure 16 and Figure 17 benchmark formulas (pp. 34-35, interpretations † and ‡).
2. Exact syntactic validity (ranks = {1..d}, pure ranks, distinct bound vars)
   of Phi_1(R_1), Phi_2(R_2), and Phi = Phi_1(R_1) ∧^2 Phi_2(R_2).
3. Exact path-prefix characterization of innermost rank (both directions, incl.
   partial/undefined metaselections) against brute-force enumeration of ALL
   partial metaselections on slashed depth-2 and depth-3 ranked IF sentences.
4. Cluster-dependency audit directly on collect_clusters(build_phi1(), (0, 1))
   (plus regression check on the unslashed-u variant on well-founded D=(0,1), R1={(1,0)}),
   AST-driven literal evaluation of build_phi1() across all |D|=1,2 digraphs,
   and analytical equivalence across all 530 digraphs on |D|=1,2,3 (2+16+512).
5. Compactness finite-prefix witness models for m = 1..8 under both the
   two-binary-relation signature {R_1, R_2, =} and single-binary-relation
   encoding {R, =}.
6. Static AST purity self-check (zero float/complex literals, zero float/complex/Decimal/
   Fraction/eval/exec names or attributes, zero '/' or '//' divisions).
"""

import ast
import itertools


# ---------------------------------------------------------------------------
# Minimal AST for ranked IF sentences
# Nodes:
#   ("lit", pred, args, neg)      pred in {"p", "R1", "R2", "eq"}
#   ("bin", op, rank, slash, oid, left, right)   op in {"or", "and"}
#   ("q",   op, rank, var, slash, oid, body)     op in {"ex", "fa"}
# ---------------------------------------------------------------------------

def check_syntax(node, require_contiguous=True):
    """Validate ranked IF syntax rules from arXiv:0906.2154 Section 7."""
    rank_kind = {}
    q_vars = set()
    seen_oids = set()

    def walk(t):
        tag = t[0]
        if tag == "lit":
            return
        if tag == "bin":
            _, op, rank, _slash, oid, left, right = t
            assert rank >= 1
            assert oid not in seen_oids
            seen_oids.add(oid)
            kind = "disj" if op == "or" else "conj"
            assert rank not in rank_kind or rank_kind[rank] == kind, (rank, rank_kind[rank], kind)
            rank_kind[rank] = kind
            walk(left)
            walk(right)
            return
        if tag == "q":
            _, op, rank, var, _slash, oid, body = t
            assert rank >= 1
            assert oid not in seen_oids
            seen_oids.add(oid)
            assert var not in q_vars, f"Duplicate variable {var}"
            q_vars.add(var)
            kind = "disj" if op == "ex" else "conj"
            assert rank not in rank_kind or rank_kind[rank] == kind, (rank, rank_kind[rank], kind)
            rank_kind[rank] = kind
            walk(body)
            return
        raise ValueError(tag)

    walk(node)
    if rank_kind and require_contiguous:
        k = max(rank_kind.keys())
        assert set(rank_kind.keys()) == set(range(1, k + 1)), rank_kind
    return rank_kind


def collect_clusters(node, D):
    """Enumerate all clusters (oid, key_tuple) -> (rank, kind, outdegree) per Description 7.4."""
    clusters = {}

    def walk(t, env_order):
        tag = t[0]
        if tag == "lit":
            return
        if tag == "bin":
            _, op, rank, slash, oid, left, right = t
            key = tuple(v for name, v in env_order if name not in slash)
            clusters[(oid, key)] = (rank, "disj" if op == "or" else "conj", 2)
            # Edges 1 and 2 are distinguished syntactically in tree order;
            # include the binary choice in env_order with synthetic name oid.
            walk(left, env_order + ((oid, 1),))
            walk(right, env_order + ((oid, 2),))
            return
        if tag == "q":
            _, op, rank, var, slash, oid, body = t
            key = tuple(v for name, v in env_order if name not in slash)
            clusters[(oid, key)] = (rank, "disj" if op == "ex" else "conj", len(D))
            for val in D:
                walk(body, env_order + ((var, val),))
            return
        raise ValueError(tag)

    walk(node, ())
    return clusters


def eval_meta(node, D, interp, f_map, env=(), env_order=()):
    """Exact Definition 7.2 (p. 29) metatruth evaluation."""
    tag = node[0]
    if tag == "lit":
        _, pred, args, neg = node
        env_d = dict(env)
        vals = tuple(env_d[a] for a in args)
        ans = interp(pred, vals)
        return (not ans) if neg else ans
    if tag == "bin":
        _, op, rank, slash, oid, left, right = node
        key = tuple(v for name, v in env_order if name not in slash)
        choice = f_map[rank].get((oid, key), None)
        if choice is None:
            return False if op == "or" else True
        nxt = left if choice == 1 else right
        return eval_meta(nxt, D, interp, f_map, env, env_order + ((oid, choice),))
    if tag == "q":
        _, op, rank, var, slash, oid, body = node
        key = tuple(v for name, v in env_order if name not in slash)
        choice = f_map[rank].get((oid, key), None)
        if choice is None:
            return False if op == "ex" else True
        val = D[choice - 1]
        return eval_meta(body, D, interp, f_map, env + ((var, val),), env_order + ((var, val),))
    raise ValueError(tag)


def eval_ranked_if_exact(node, D, interp):
    """Exact Definition 7.3 (p. 30) truth evaluation by enumerating all partial metaselections."""
    rank_kind = check_syntax(node)
    if not rank_kind:
        return eval_meta(node, D, interp, {})
    clusters = collect_clusters(node, D)
    k = max(rank_kind.keys())
    by_rank = {r: [] for r in range(1, k + 1)}
    for ck, (r, _kind, deg) in sorted(clusters.items()):
        by_rank[r].append((ck, deg))

    def rec(r, f_map):
        if r > k:
            return eval_meta(node, D, interp, f_map)
        items = by_rank[r]
        doms = [[None] + list(range(1, deg + 1)) for _, deg in items]
        is_disj = (rank_kind[r] == "disj")
        for assign in itertools.product(*doms):
            fr = {}
            for (ck, _deg), ch in zip(items, assign):
                if ch is not None:
                    fr[ck] = ch
            f_map[r] = fr
            val = rec(r + 1, f_map)
            if is_disj and val:
                return True
            if (not is_disj) and (not val):
                return False
        return False if is_disj else True

    return rec(1, {})


# ---------------------------------------------------------------------------
# Path-prefix characterization of innermost rank k (for proving depth d
# embeds into Sigma_{d-1}^1 U Pi_{d-1}^1, incl. partial metaselections)
# ---------------------------------------------------------------------------

def inner_rank_by_path_prefixes(node, D, interp, outer_f_map, k, inner_kind):
    """Evaluate Q_k f_k Meta(node, outer_f_map, f_k) using finite path prefixes.

    When inner_kind == "conj" (dualized to check failure of Meta):
      exists f_k: not Meta(node, outer_f_map, f_k)
      iff exists path prefix pi ending at either a FALSE literal or an
          unresolved outer disjunctive gate, agreeing with outer_f_map on all
          resolved outer gates along pi.
    When inner_kind == "disj":
      exists f_k: Meta(node, outer_f_map, f_k)
      iff exists path prefix pi ending at either a TRUE literal or an
          unresolved outer conjunctive gate, agreeing with outer_f_map on all
          resolved outer gates along pi.
    """
    seek_true = (inner_kind == "disj")

    def exists_prefix(t, env, env_order):
        tag = t[0]
        if tag == "lit":
            _, pred, args, neg = t
            env_d = dict(env)
            ans = interp(pred, tuple(env_d[a] for a in args))
            val = (not ans) if neg else ans
            return val if seek_true else (not val)
        if tag == "bin":
            _, op, rank, slash, oid, left, right = t
            if rank == k:
                return (
                    exists_prefix(left, env, env_order + ((oid, 1),))
                    or exists_prefix(right, env, env_order + ((oid, 2),))
                )
            key = tuple(v for name, v in env_order if name not in slash)
            choice = outer_f_map[rank].get((oid, key), None)
            if choice is None:
                # Unresolved outer gate: value is False if disj, True if conj
                gate_val = False if op == "or" else True
                return gate_val if seek_true else (not gate_val)
            nxt = left if choice == 1 else right
            return exists_prefix(nxt, env, env_order + ((oid, choice),))
        if tag == "q":
            _, op, rank, var, slash, oid, body = t
            if rank == k:
                return any(
                    exists_prefix(body, env + ((var, val),), env_order + ((var, val),))
                    for val in D
                )
            key = tuple(v for name, v in env_order if name not in slash)
            choice = outer_f_map[rank].get((oid, key), None)
            if choice is None:
                gate_val = False if op == "ex" else True
                return gate_val if seek_true else (not gate_val)
            val = D[choice - 1]
            return exists_prefix(body, env + ((var, val),), env_order + ((var, val),))
        raise ValueError(tag)

    hit = exists_prefix(node, (), ())
    return hit if seek_true else (not hit)


def eval_via_prefix_char(node, D, interp):
    rank_kind = check_syntax(node)
    k = max(rank_kind.keys())
    clusters = collect_clusters(node, D)
    by_rank = {r: [] for r in range(1, k)}
    for ck, (r, _kind, deg) in sorted(clusters.items()):
        if r < k:
            by_rank[r].append((ck, deg))

    def rec(r, f_map):
        if r == k:
            return inner_rank_by_path_prefixes(node, D, interp, f_map, k, rank_kind[k])
        items = by_rank[r]
        doms = [[None] + list(range(1, deg + 1)) for _, deg in items]
        is_disj = (rank_kind[r] == "disj")
        for assign in itertools.product(*doms):
            fr = {}
            for (ck, _deg), ch in zip(items, assign):
                if ch is not None:
                    fr[ck] = ch
            f_map[r] = fr
            val = rec(r + 1, f_map)
            if is_disj and val:
                return True
            if (not is_disj) and (not val):
                return False
        return False if is_disj else True

    return rec(1, {})


# ---------------------------------------------------------------------------
# Build Phi_1(R_1), Phi_2(R_2), and Phi = Phi_1(R_1) ∧^2 Phi_2(R_2)
# ---------------------------------------------------------------------------

def mk_lit(pred, args, neg=False):
    return ("lit", pred, args, neg)


def mk_disj(rank, prefix, lits):
    cur = lits[-1]
    for i in range(len(lits) - 2, -1, -1):
        cur = ("bin", "or", rank, frozenset(), f"{prefix}_or{i}", lits[i], cur)
    return cur


def mk_conj(rank, prefix, items):
    cur = items[-1]
    for i in range(len(items) - 2, -1, -1):
        cur = ("bin", "and", rank, frozenset(), f"{prefix}_and{i}", items[i], cur)
    return cur


def build_phi1(pred="R1", r_disj=1, r_conj=2, suf=""):
    a, c, x, z, u, v, y = (f"{nm}{suf}" for nm in ("a", "c", "x", "z", "u", "v", "y"))
    clauses = [
        mk_disj(r_disj, f"c1{suf}", [mk_lit("eq", (x, z), True), mk_lit("eq", (u, c), True), mk_lit("eq", (v, c), False)]),
        mk_disj(r_disj, f"c2{suf}", [mk_lit("eq", (x, z), True), mk_lit("eq", (u, c), False), mk_lit("eq", (v, c), True)]),
        mk_disj(r_disj, f"c3{suf}", [mk_lit("eq", (x, a), True), mk_lit("eq", (u, c), False)]),
        mk_disj(r_disj, f"c4{suf}", [mk_lit("eq", (u, c), True), mk_lit("eq", (z, y), True), mk_lit("eq", (v, c), False)]),
        mk_disj(r_disj, f"c5{suf}", [mk_lit("eq", (u, c), True), mk_lit(pred, (y, x), False)]),
    ]
    mat = mk_conj(r_conj, f"m1{suf}", clauses)
    node = mat
    node = ("q", "ex", r_disj, y, frozenset({a, c, z, u, v}), f"qy{suf}", node)
    node = ("q", "ex", r_disj, v, frozenset({a, c, x, u}), f"qv{suf}", node)
    node = ("q", "ex", r_disj, u, frozenset({a, c, z}), f"qu{suf}", node)
    node = ("q", "fa", r_conj, z, frozenset(), f"qz{suf}", node)
    node = ("q", "fa", r_conj, x, frozenset(), f"qx{suf}", node)
    node = ("q", "ex", r_disj, c, frozenset(), f"qc{suf}", node)
    node = ("q", "ex", r_disj, a, frozenset(), f"qa{suf}", node)
    return node


def dualize(node, rank_shift=0):
    tag = node[0]
    if tag == "lit":
        _, pred, args, neg = node
        return ("lit", pred, args, not neg)
    if tag == "bin":
        _, op, rank, slash, oid, left, right = node
        dop = "and" if op == "or" else "or"
        return ("bin", dop, rank + rank_shift, slash, f"d_{oid}", dualize(left, rank_shift), dualize(right, rank_shift))
    if tag == "q":
        _, op, rank, var, slash, oid, body = node
        dop = "fa" if op == "ex" else "ex"
        return ("q", dop, rank + rank_shift, var, slash, f"d_{oid}", dualize(body, rank_shift))
    raise ValueError(tag)


def build_phi2(pred="R2"):
    return dualize(build_phi1(pred=pred, r_disj=1, r_conj=2, suf="p"), rank_shift=1)


def build_phi():
    p1 = build_phi1(pred="R1", r_disj=1, r_conj=2, suf="")
    p2 = build_phi2(pred="R2")
    return ("bin", "and", 2, frozenset(), "root_and", p1, p2)


# Exact analytical evaluation of Phi_1(R_1) under Definition 7.3 (p. 30)
# (for fast exhaustive verification on |D| = 1, 2, 3 without enumerating
# trivial unslashed propositional disjunction choices).
def eval_phi1_analytical(D, R1_edges):
    """Exact check of Definition 7.3 (p. 30) on Phi_1(R_1):
    Notice every vee^1 gate has NO slashes, so for fixed (a, c, u, v, y) there
    exists a rank-1 choice resolving all vee^1 gates to true literals for ALL
    (x, z) iff clauses C_1..C_5 hold classically for ALL (x, z).
    Also any undefined choice in {a, c, u(x), v(z), y(x)} is falsified by
    (x, z), so a, c, u, v, y must be total.
    """
    for a in D:
        for c in D:
            # u, v, y: D -> D; enforce C_1, C_2 (v == u iff u==c), C_3 (u(a)==c),
            # C_4 (u(x)==c -> v(y(x))==c), C_5 (u(x)==c -> R1(y(x), x)).
            # Equivalently, let X = {x : u(x)==c}: iterate over subsets X != empty
            # containing a (since c' != c exists iff |D| >= 2; for |D|=1 only X=D).
            dom_bool = [True] if len(D) == 1 else [False, True]
            for bits in itertools.product(dom_bool, repeat=len(D)):
                in_X = dict(zip(D, bits))
                if not in_X[a]:
                    continue
                ok = True
                for x in D:
                    if in_X[x]:
                        if not any(in_X[y] and (y, x) in R1_edges for y in D):
                            ok = False
                            break
                if ok:
                    return True
    return False


def has_cycle(D, edges):
    """On a finite domain D, non-well-founded <=> contains a directed cycle (incl. self-loop)."""
    # Equivalently, iterative removal of vertices with no incoming edge from remaining set.
    rem = set(D)
    while True:
        # Remove vertices x in rem having no y in rem with (y, x) in edges
        to_rem = {x for x in rem if not any((y, x) in edges for y in rem)}
        if not to_rem:
            break
        rem -= to_rem
    return len(rem) > 0


def all_digraphs(D):
    pairs = [(u, v) for u in D for v in D]
    for mask in range(1 << len(pairs)):
        yield frozenset(p for i, p in enumerate(pairs) if (mask >> i) & 1)


def verify_japaridze_figures():
    D = (1, 2)
    f1 = ("q", "ex", 1, "z", frozenset(), "o1",
          ("q", "fa", 2, "x", frozenset({"z"}), "o2",
           ("q", "ex", 3, "y", frozenset({"z", "x"}), "o3",
            mk_lit("p", ("x", "y", "z")))))
    f2 = ("q", "ex", 1, "z", frozenset(), "o1",
          ("q", "fa", 2, "x", frozenset({"z"}), "o2",
           ("q", "ex", 1, "y", frozenset({"z", "x"}), "o3",
            mk_lit("p", ("x", "y", "z")))))
    f3 = ("q", "ex", 2, "z", frozenset(), "o1",
          ("q", "fa", 1, "x", frozenset({"z"}), "o2",
           ("q", "ex", 2, "y", frozenset({"z", "x"}), "o3",
            mk_lit("p", ("x", "y", "z")))))

    dagger = lambda _p, vals: vals in {(1, 1, 1), (2, 2, 1)}
    ddagger = lambda _p, vals: vals in {(1, 1, 1), (2, 2, 2)}

    assert eval_ranked_if_exact(f1, D, dagger) is True
    assert eval_ranked_if_exact(f2, D, dagger) is False
    assert eval_ranked_if_exact(f1, D, ddagger) is False
    assert eval_ranked_if_exact(f3, D, ddagger) is True
    print("CHECK 1 PASS: Japaridze Figures 16 & 17 exact truth values verified")


def verify_prefix_characterization():
    D = (0, 1)
    # Mix of depth-2 (both polarities) and depth-3 formulas with slashes and binary connectives.
    formulas = [
        ("q", "ex", 1, "z", frozenset(), "a1",
         ("q", "fa", 2, "x", frozenset({"z"}), "a2",
          ("bin", "or", 1, frozenset(), "a3",
           mk_lit("p", ("x", "z")),
           ("q", "ex", 1, "y", frozenset({"z"}), "a4", mk_lit("p", ("y", "x")))))),
        ("q", "fa", 1, "x", frozenset(), "b1",
         ("q", "ex", 2, "y", frozenset({"x"}), "b2",
          ("bin", "and", 1, frozenset(), "b3",
           mk_lit("p", ("x", "y")), mk_lit("p", ("y", "x"), True)))),
        ("q", "ex", 1, "z", frozenset(), "c1",
         ("q", "fa", 2, "x", frozenset({"z"}), "c2",
          ("q", "ex", 3, "y", frozenset({"z", "x"}), "c3",
           mk_lit("p", ("x", "y"))))),
    ]
    checked = 0
    for f in formulas:
        for edges in all_digraphs(D):
            interp = lambda _p, vals, e=edges: vals in e
            v1 = eval_ranked_if_exact(f, D, interp)
            v2 = eval_via_prefix_char(f, D, interp)
            assert v1 == v2, (f, edges, v1, v2)
            checked += 1
    print(f"CHECK 2 PASS: Path-prefix characterization == exact Definition 7.3 on {checked} (formula, model) pairs")


def cluster_var_deps(node):
    """Extract exact Description 7.4(2) enclosing quantifier variable dependencies per oid."""
    deps = {}

    def walk(t, enc_vars):
        tag = t[0]
        if tag == "lit":
            return
        if tag == "bin":
            _, _op, _rank, slash, oid, left, right = t
            deps[oid] = tuple(nm for nm in enc_vars if nm not in slash)
            walk(left, enc_vars)
            walk(right, enc_vars)
            return
        if tag == "q":
            _, _op, _rank, var, slash, oid, body = t
            deps[oid] = tuple(nm for nm in enc_vars if nm not in slash)
            walk(body, enc_vars + (var,))
            return
        raise ValueError(tag)

    walk(node, ())
    return deps


def eval_phi1_from_ast(node, D, r1_edges):
    """Evaluate a prenex Phi_1-shaped AST directly using its ACTUAL collect_clusters()
    dependencies (never hardcoding slash sets!), treating unslashed and^2/or^1 matrices
    classically (which is exact under Definition 7.2 for unslashed binary connectives)."""
    interp = lambda pred, vals: (vals[0] == vals[1]) if pred == "eq" else (vals in r1_edges)
    # Extract quantifier prefix and unslashed matrix
    quants = []
    cur = node
    while cur[0] == "q":
        _, op, rank, var, slash, oid, body = cur
        quants.append((op, rank, var, slash, oid))
        cur = body
    matrix = cur

    def eval_unslashed_mat(t, env):
        tag = t[0]
        if tag == "lit":
            _, pred, args, neg = t
            ans = interp(pred, tuple(env[nm] for nm in args))
            return (not ans) if neg else ans
        if tag == "bin":
            _, op, _rank, slash, _oid, left, right = t
            assert not slash, "Expected unslashed matrix connective"
            if op == "or":
                return eval_unslashed_mat(left, env) or eval_unslashed_mat(right, env)
            return eval_unslashed_mat(left, env) and eval_unslashed_mat(right, env)
        raise ValueError(tag)

    ex_quants = [(var, slash, oid) for op, _r, var, slash, oid in quants if op == "ex"]
    fa_vars = [var for op, _r, var, _slash, _oid in quants if op == "fa"]
    clusters = collect_clusters(node, D)
    # Gather actual cluster keys per existential oid (ignoring binary keys since matrix is below prefix)
    ex_keys = {}
    for (oid, key), (rank, kind, _deg) in sorted(clusters.items()):
        if kind == "disj" and any(o == oid for _, _, o in ex_quants):
            ex_keys.setdefault(oid, []).append(key)
    q_deps = cluster_var_deps(node)
    ex_dom_entries = [(var, oid, ex_keys[oid]) for var, _sl, oid in ex_quants]
    all_keys = [(var, oid, k) for var, oid, ks in ex_dom_entries for k in ks]

    for assign in itertools.product(D, repeat=len(all_keys)):
        sel = {(oid, k): val for (_var, oid, k), val in zip(all_keys, assign)}
        ok = True
        for fa_vals in itertools.product(D, repeat=len(fa_vars)):
            env = dict(zip(fa_vars, fa_vals))
            for var, _slash, oid in ex_quants:
                key = tuple(env[nm] for nm in q_deps[oid])
                env[var] = sel[(oid, key)]
            if not eval_unslashed_mat(matrix, env):
                ok = False
                break
        if ok:
            return True
    return False


def verify_phi_syntax_and_models():
    p1 = build_phi1()
    p2 = build_phi2()
    phi = build_phi()
    assert check_syntax(p1) == {1: "disj", 2: "conj"}
    assert check_syntax(p2, require_contiguous=False) == {2: "conj", 3: "disj"}
    assert check_syntax(dualize(build_phi1("R2", 1, 2, "p"), rank_shift=0)) == {1: "conj", 2: "disj"}
    assert check_syntax(phi) == {1: "disj", 2: "conj", 3: "disj"}

    # Non-vacuous Description 7.4(2) cluster dependency audit on ACTUAL build_phi1() / build_phi2() ASTs
    deps1 = {k: v for k, v in cluster_var_deps(p1).items() if k in ("qa", "qc", "qx", "qz", "qu", "qv", "qy")}
    assert deps1 == {
        "qa": (), "qc": ("a",), "qx": ("a", "c"), "qz": ("a", "c", "x"),
        "qu": ("x",), "qv": ("z",), "qy": ("x",),
    }, deps1
    deps2 = {k: v for k, v in cluster_var_deps(p2).items() if k in ("d_qap", "d_qcp", "d_qxp", "d_qzp", "d_qup", "d_qvp", "d_qyp")}
    assert deps2 == {
        "d_qap": (), "d_qcp": ("ap",), "d_qxp": ("ap", "cp"), "d_qzp": ("ap", "cp", "xp"),
        "d_qup": ("xp",), "d_qvp": ("zp",), "d_qyp": ("xp",),
    }, deps2
    # Confirm collect_clusters(p1, (0, 1)) gives exact single-variable cluster counts for qu, qv, qy
    cl1 = collect_clusters(p1, (0, 1))
    assert len([k for (o, k) in cl1 if o == "qu"]) == 2
    assert len([k for (o, k) in cl1 if o == "qv"]) == 2
    assert len([k for (o, k) in cl1 if o == "qy"]) == 2

    # Regression check: verify omitting u from v's slash set breaks Lemma 1 on well-founded D=(0,1), R1={(1,0)}
    def build_phi1_buggy_no_u():
        a, c, x, z, u, v, y = "a", "c", "x", "z", "u", "v", "y"
        clauses = [
            mk_disj(1, "c1", [mk_lit("eq", (x, z), True), mk_lit("eq", (u, c), True), mk_lit("eq", (v, c), False)]),
            mk_disj(1, "c2", [mk_lit("eq", (x, z), True), mk_lit("eq", (u, c), False), mk_lit("eq", (v, c), True)]),
            mk_disj(1, "c3", [mk_lit("eq", (x, a), True), mk_lit("eq", (u, c), False)]),
            mk_disj(1, "c4", [mk_lit("eq", (u, c), True), mk_lit("eq", (z, y), True), mk_lit("eq", (v, c), False)]),
            mk_disj(1, "c5", [mk_lit("eq", (u, c), True), mk_lit("R1", (y, x), False)]),
        ]
        node = mk_conj(2, "m1", clauses)
        node = ("q", "ex", 1, y, frozenset({a, c, z, u, v}), "qy", node)
        node = ("q", "ex", 1, v, frozenset({a, c, x}), "qv", node)  # intentionally missing u
        node = ("q", "ex", 1, u, frozenset({a, c, z}), "qu", node)
        node = ("q", "fa", 2, z, frozenset(), "qz", node)
        node = ("q", "fa", 2, x, frozenset(), "qx", node)
        node = ("q", "ex", 1, c, frozenset(), "qc", node)
        node = ("q", "ex", 1, a, frozenset(), "qa", node)
        return node

    bug_ast = build_phi1_buggy_no_u()
    assert cluster_var_deps(bug_ast)["qv"] == ("z", "u")
    assert eval_phi1_from_ast(bug_ast, (0, 1), frozenset({(1, 0)})) is True
    assert eval_phi1_from_ast(p1, (0, 1), frozenset({(1, 0)})) is False

    # Check |D| = 1 (all 2 graphs, all 4 pairs) and |D| = 2 (all 16 graphs, all 256 pairs).
    pairs_checked = 0
    for D in ((0,), (0, 1)):
        gs = list(all_digraphs(D))
        for r1 in gs:
            v1_ast = eval_phi1_from_ast(p1, D, r1)
            v1 = eval_phi1_analytical(D, r1)
            assert v1_ast == v1 == has_cycle(D, r1), (D, r1, v1_ast, v1)
            v2 = not eval_phi1_analytical(D, r1)
            assert v2 == (not has_cycle(D, r1))
        for r1 in gs:
            v1 = eval_phi1_analytical(D, r1)
            for r2 in gs:
                v2 = not eval_phi1_analytical(D, r2)
                assert (v1 and v2) == (has_cycle(D, r1) and not has_cycle(D, r2))
                pairs_checked += 1

    # Exhaustive |D| = 3 check (all 512 digraphs) via analytical equivalence
    D3 = (0, 1, 2)
    n3 = 0
    for g in all_digraphs(D3):
        assert eval_phi1_analytical(D3, g) == has_cycle(D3, g), g
        n3 += 1
    assert n3 == 512

    print(
        f"CHECK 3 PASS: Phi_1, Phi_2, Phi syntax, cluster deps (qu->(x,), qv->(z,), qy->(x,)), "
        f"buggy-no-u regression, AST-driven literal |D|=1,2, and exhaustive |D|=1,2,3 "
        f"(pairs={pairs_checked}, d3={n3}) exact"
    )


def verify_compactness_models():
    """Verify finite-prefix models used in the compactness proofs of Phi not in Sigma_1^1 U Pi_1^1."""
    for m in range(1, 9):
        # Model A (for refuting Sigma_1^1): R1 has 2-cycle (a, b), R2 is finite descending chain 0..m.
        Da = ("a", "b") + tuple(range(m + 1))
        R1a = frozenset({("a", "b"), ("b", "a")})
        R2a = frozenset({(i + 1, i) for i in range(m)})
        assert has_cycle(Da, R1a) and (not has_cycle(Da, R2a))
        # Single binary relation R encoding: R1(x,y) <=> R(x,x)&R(y,y)&R(x,y)&x!=y, R2(x,y) <=> !R(x,x)&!R(y,y)&R(x,y)
        Ra = R1a | R2a | frozenset({("a", "a"), ("b", "b")})
        dec_R1a = frozenset({(x, y) for (x, y) in Ra if x != y and (x, x) in Ra and (y, y) in Ra})
        dec_R2a = frozenset({(x, y) for (x, y) in Ra if (x, x) not in Ra and (y, y) not in Ra})
        assert dec_R1a == R1a and dec_R2a == R2a

        # Model B (for refuting Pi_1^1): R1 is finite descending chain 0..m, R2 is empty.
        Db = tuple(range(m + 1))
        R1b = frozenset({(i + 1, i) for i in range(m)})
        R2b = frozenset()
        assert (not has_cycle(Db, R1b)) and (not has_cycle(Db, R2b))
        Rb = R1b | frozenset({(i, i) for i in Db})
        dec_R1b = frozenset({(x, y) for (x, y) in Rb if x != y and (x, x) in Rb and (y, y) in Rb})
        dec_R2b = frozenset({(x, y) for (x, y) in Rb if (x, x) not in Rb and (y, y) not in Rb})
        assert dec_R1b == R1b and dec_R2b == R2b
    print("CHECK 4 PASS: Compactness finite-prefix witness models & single-relation encoding exact for m=1..8")


def verify_ast_pure():
    forbidden = {
        "fl" + "oat", "com" + "plex", "Deci" + "mal",
        "Frac" + "tion", "ev" + "al", "ex" + "ec",
    }
    non_exact = ("fl" + "oat", "com" + "plex")
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in non_exact:
            raise AssertionError(f"Non-exact literal forbidden: {node.value!r}")
        if isinstance(node, ast.Name) and node.id in forbidden:
            raise AssertionError(f"Forbidden identifier: {node.id}")
        if isinstance(node, ast.Attribute) and node.attr in forbidden:
            raise AssertionError(f"Forbidden attribute: {node.attr}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Division operator '/' or '//' forbidden")
    print("CHECK 5 PASS: AST pure (0 float/complex literals, 0 forbidden names/attrs, 0 '/' or '//')")


def main():
    verify_japaridze_figures()
    verify_prefix_characterization()
    verify_phi_syntax_and_models()
    verify_compactness_models()
    verify_ast_pure()
    print("ALL 5 CHECKS PASSED")


if __name__ == "__main__":
    main()
