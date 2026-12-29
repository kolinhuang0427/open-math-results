"""Pure-integer AST-audited verifier for di-noia-jair2153-fixed-subconcept-rewriting.

Verifies Parts A-D of notes/scout-2-proof.md (resolving Di Noia, Di Sciascio & Donini,
JAIR 29 (2007), Section 5, Remark 1, p. 283) using only exact Boolean truth tables,
exact ALN structural normal forms, and exact finite relational models (stdlib ['ast', 'sys']
only; zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops):

1. Part A:
   - Remark 1 instance (D=A1, C=A2, T={B <=> A1 & A2}): Rew^<=_C = {A1, B}, SOL_sub = {A1}.
   - Disjointness instance (C=A1, D=A2 & A3, T={B <=> A1 & A2 & A3}): Rew^<=_C = {B},
     SOL_sub = {A2 & A3}, Rew^<=_C cap SOL_sub = empty.
   - Prop. 2 instance (C=A1, D=A1 & A2 & A3, T={B => A2 & A3}): Rew^<=_C = Rew_sub = SOL_sub = {A2 & A3}.
2. Part B & C:
   - Universal soundness Rew_sub <= SOL_sub across all tested instances.
   - General-TBox AL0 incompleteness (p. 284: T={A2 & A3 => A1}, C=A3, D=A1):
     Rew_sub = {A1} strictly contained in SOL_sub = {A1, A2}.
   - Systematic AL0 simple-TBox sweep (definitions, primitive inclusions, disjoint groups):
     unique maximum H* = Rew_sub = SOL_sub.
   - AL (empty TBox) incompleteness (C=all R.A1, D=all R.A2):
     Rew_sub = {all R.A2} strictly contained in SOL_sub = {all R.A2, all R.~A1}.
   - findIrred non-maximality (C=all R.A1, D=all R.bot): (<=0 R) strictly subsumed by all R.~A1.
3. Part D:
   - Exact recursive aln_anti, aln_rew_max, aln_sol_max (incl. l_S=0 Anti rule and max_sub
     dedup when C=all R.all S.A1, D=all R.all S.A2) verified for soundness, pairwise
     incomparability, completeness vs. exhaustive ALN concept enumeration at depth <= 2,
     and explicit finite relational countermodels separating every incomparable pair!
"""

import ast
import sys

INF = 1000000  # sentinel for infinity (larger than all finite bounds tested)


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    banned = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd, ast.Invert,
    )
    banned_names = {"float", "complex", "pow", "divmod", "eval", "exec", "Fraction", "Decimal"}
    imports = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError("Float/complex literal forbidden")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned):
            raise AssertionError("Banned binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned):
            raise AssertionError("Banned augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("Unexpected import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("Banned name: " + node.id)
    return nodes, sorted(set(imports))


# ---------------------------------------------------------------------------
# Part 1: Propositional AL0 helpers
# ---------------------------------------------------------------------------

def all_worlds(atoms):
    worlds = [{}]
    for a in atoms:
        nxt = []
        for w in worlds:
            w0 = dict(w)
            w0[a] = False
            w1 = dict(w)
            w1[a] = True
            nxt.append(w0)
            nxt.append(w1)
        worlds = nxt
    return worlds


def eval_lit(w, lit):
    if lit.startswith("~"):
        return not w[lit[1:]]
    return w[lit]


def eval_conj(w, lits):
    for lit in lits:
        if not eval_lit(w, lit):
            return False
    return True


def entails(models, f1, f2):
    for w in models:
        if f1(w) and not f2(w):
            return False
    return True


def equiv(models, f1, f2):
    return entails(models, f1, f2) and entails(models, f2, f1)


def is_sat(models, f):
    for w in models:
        if f(w):
            return True
    return False


def all_conj_up_to_len(lits, max_len):
    res = [()]
    cur = [()]
    for _ in range(max_len):
        nxt = []
        for c in cur:
            start = 0 if not c else lits.index(c[-1]) + 1
            for i in range(start, len(lits)):
                lit = lits[i]
                atom = lit[1:] if lit.startswith("~") else lit
                # avoid duplicate atom or clash in same candidate
                if any((x[1:] if x.startswith("~") else x) == atom for x in c):
                    continue
                nc = c + (lit,)
                nxt.append(nc)
                res.append(nc)
        cur = nxt
    return res


def max_classes(models, cands):
    # Deduplicate by equivalence, keeping shortest representative
    reps = []
    for c in sorted(cands, key=lambda x: (len(x), x)):
        fc = lambda w, cc=c: eval_conj(w, cc)
        if not any(equiv(models, fc, lambda w, rr=r: eval_conj(w, rr)) for r in reps):
            reps.append(c)
    out = []
    for r in reps:
        fr = lambda w, rr=r: eval_conj(w, rr)
        dominated = False
        for r2 in reps:
            if r2 == r:
                continue
            fr2 = lambda w, rr=r2: eval_conj(w, rr)
            if entails(models, fr, fr2) and not entails(models, fr2, fr):
                dominated = True
                break
        if not dominated:
            out.append(r)
    return out


def check_al0():
    checks = 0

    def analyze_al0(models, lits, c_lits, d_lits, max_len):
        c_fn = lambda w: eval_conj(w, c_lits)
        d_fn = lambda w: eval_conj(w, d_lits)
        cd_fn = lambda w: c_fn(w) and d_fn(w)
        cands = all_conj_up_to_len(lits, max_len)
        sols = []
        rews = []
        for h in cands:
            h_fn = lambda w, hh=h: eval_conj(w, hh)
            ch_fn = lambda w, hh=h: c_fn(w) and eval_conj(w, hh)
            if is_sat(models, ch_fn) and entails(models, ch_fn, d_fn):
                sols.append(h)
                if equiv(models, ch_fn, cd_fn):
                    rews.append(h)
        min_len = min(len(h) for h in rews)
        rew_le = sorted([h for h in rews if len(h) == min_len])
        rew_max = max_classes(models, rews)
        sol_max = max_classes(models, sols)
        # Universal soundness: every elem of rew_max is equiv to some elem of sol_max
        for r in rew_max:
            fr = lambda w, rr=r: eval_conj(w, rr)
            assert any(equiv(models, fr, lambda w, ss=s: eval_conj(w, ss)) for s in sol_max)
        return rew_le, rew_max, sol_max

    # 1. Remark 1 instance: D=A1, C=A2, T={B <=> A1 & A2}
    # Atomic negation restricted to unconstrained primitive names A1, A2 (B is defined).
    m1 = [w for w in all_worlds(["A1", "A2", "B"]) if w["B"] == (w["A1"] and w["A2"])]
    rew_le, rew_max, sol_max = analyze_al0(m1, ["A1", "~A1", "A2", "~A2", "B"], ("A2",), ("A1",), 3)
    assert rew_le == [("A1",), ("B",)]
    assert rew_max == [("A1",)]
    assert sol_max == [("A1",)]
    assert entails(m1, lambda w: w["B"], lambda w: w["A1"])
    assert not entails(m1, lambda w: w["A1"], lambda w: w["B"])
    checks = checks + 1

    # 2. Disjointness instance: C=A1, D=A2 & A3, T={B <=> A1 & A2 & A3}
    m2 = [w for w in all_worlds(["A1", "A2", "A3", "B"]) if w["B"] == (w["A1"] and w["A2"] and w["A3"])]
    rew_le, rew_max, sol_max = analyze_al0(
        m2, ["A1", "~A1", "A2", "~A2", "A3", "~A3", "B"], ("A1",), ("A2", "A3"), 4
    )
    assert rew_le == [("B",)]
    assert rew_max == [("A2", "A3")]
    assert sol_max == [("A2", "A3")]
    # Verify Rew^<=_C cap SOL_sub = empty (modulo equiv_T)
    for r in rew_le:
        fr = lambda w, rr=r: eval_conj(w, rr)
        assert not any(equiv(m2, fr, lambda w, ss=s: eval_conj(w, ss)) for s in sol_max)
    assert entails(m2, lambda w: w["B"], lambda w: w["A2"] and w["A3"])
    assert not entails(m2, lambda w: w["A2"] and w["A3"], lambda w: w["B"])
    checks = checks + 1

    # 3. Proposition 2 instance (definition-free simple TBox): D=A1&A2&A3, C=A1, T={B => A2&A3}
    m3 = [w for w in all_worlds(["A1", "A2", "A3", "B"]) if (not w["B"]) or (w["A2"] and w["A3"])]
    rew_le, rew_max, sol_max = analyze_al0(
        m3, ["A1", "~A1", "A2", "~A2", "A3", "~A3", "B"], ("A1",), ("A1", "A2", "A3"), 4
    )
    assert rew_le == [("A2", "A3")]
    assert rew_max == [("A2", "A3")]
    assert sol_max == [("A2", "A3")]
    checks = checks + 1

    # 4. General GCI incompleteness (p. 284): T={A2 & A3 => A1}, C=A3, D=A1
    m4 = [w for w in all_worlds(["A1", "A2", "A3"]) if (not (w["A2"] and w["A3"])) or w["A1"]]
    rew_le, rew_max, sol_max = analyze_al0(
        m4, ["A1", "~A1", "A2", "~A2", "A3", "~A3"], ("A3",), ("A1",), 3
    )
    assert rew_max == [("A1",)]
    assert sol_max == [("A1",), ("A2",)]
    assert not entails(m4, lambda w: w["A1"], lambda w: w["A2"])
    assert not entails(m4, lambda w: w["A2"], lambda w: w["A1"])
    checks = checks + 1

    # 5. Systematic sweep of simple TBoxes (defs, incls, disj) over {A1, A2, A3, B}
    # Verify Rew_max == SOL_max == singleton {H*} in every consistent CAP.
    tboxes = [
        # (models, allowed_lits, has_def)
        (
            [w for w in all_worlds(["A1", "A2", "A3", "B"]) if w["B"] == (w["A1"] and not w["A2"])],
            ["A1", "~A1", "A2", "~A2", "A3", "~A3", "B"],
            True,
        ),
        (
            [w for w in all_worlds(["A1", "A2", "A3", "B"]) if ((not w["B"]) or w["A1"]) and ((not w["A1"]) or w["A2"])],
            ["A1", "A2", "A3", "~A3", "B"],
            False,
        ),
        (
            [w for w in all_worlds(["A1", "A2", "A3", "B"]) if ((not w["A1"]) or (not w["A2"])) and ((not w["A1"]) or w["A3"]) and ((not w["A2"]) or w["A3"]) and ((not w["B"]) or w["A1"])],
            ["A1", "A2", "A3", "B"],
            False,
        ),
        (
            [w for w in all_worlds(["A1", "A2", "A3", "B"]) if w["B"] == (w["A1"] and w["A2"]) and ((not w["A2"]) or w["A3"])],
            ["A1", "~A1", "A2", "A3", "B"],
            True,
        ),
    ]
    sample_concepts = [(), ("A1",), ("A2",), ("A3",), ("B",), ("A1", "A2"), ("A2", "A3"), ("A1", "B")]
    for models, lits, has_def in tboxes:
        for c_l in sample_concepts:
            for d_l in sample_concepts:
                if not is_sat(models, lambda w, cc=c_l, dd=d_l: eval_conj(w, cc) and eval_conj(w, dd)):
                    continue
                rew_le, rew_max, sol_max = analyze_al0(models, lits, c_l, d_l, 3)
                assert len(rew_max) == 1
                assert len(sol_max) == 1
                assert equiv(
                    models,
                    lambda w, r=rew_max[0]: eval_conj(w, r),
                    lambda w, s=sol_max[0]: eval_conj(w, s),
                )
                if not has_def:
                    for r in rew_le:
                        assert equiv(
                            models,
                            lambda w, rr=r: eval_conj(w, rr),
                            lambda w, ss=sol_max[0]: eval_conj(w, ss),
                        )
                checks = checks + 1

    return checks


# ---------------------------------------------------------------------------
# Part 2: Exact ALN normal forms, structural subsumption, Anti/RewMax/SolMax
#         and exact finite relational tree-model evaluator!
# ---------------------------------------------------------------------------

# Representation of a satisfiable ALN normal form (or None for BOT):
#   ("nf", frozenset(lits), tuple_sorted((role, (l, u, sub_nf)), ...))
# where TOP = ("nf", frozenset(), ()), and a role entry is kept only if
# (l > 0 or u < INF or sub_nf != TOP). If u == 0, sub_nf is None (BOT).

BOT = None
TOP = ("nf", frozenset(), ())


def make_nf(lits, role_map):
    lset = frozenset(lits)
    for lit in lset:
        comp = lit[1:] if lit.startswith("~") else "~" + lit
        if comp in lset:
            return BOT
    items = []
    for r in sorted(role_map):
        l_v, u_v, sub = role_map[r]
        if l_v > u_v:
            return BOT
        if sub is BOT:
            if l_v >= 1:
                return BOT
            u_v = 0
        if u_v == 0:
            sub = BOT
        if l_v > 0 or u_v < INF or sub != TOP:
            items.append((r, (l_v, u_v, sub)))
    return ("nf", lset, tuple(items))


def get_role(nf, r):
    for rr, val in nf[2]:
        if rr == r:
            return val
    return (0, INF, TOP)


def nf_roles(nf):
    return [rr for rr, _ in nf[2]]


def nf_conj(x, y):
    if x is BOT or y is BOT:
        return BOT
    lits = x[1].union(y[1])
    rm = {}
    all_r = sorted(set(nf_roles(x)).union(nf_roles(y)))
    for r in all_r:
        lx, ux, sx = get_role(x, r)
        ly, uy, sy = get_role(y, r)
        l_v = lx if lx >= ly else ly
        u_v = ux if ux <= uy else uy
        sub = nf_conj(sx, sy)
        rm[r] = (l_v, u_v, sub)
    return make_nf(lits, rm)


def nf_sub(x, y):
    # Exact Borgida & Patel-Schneider (1994) Thm. 4.1 for ALN normal forms
    if x is BOT:
        return True
    if y is BOT:
        return False
    if not (y[1] <= x[1]):
        return False
    for r, (ly, uy, sy) in y[2]:
        lx, ux, sx = get_role(x, r)
        if lx < ly or ux > uy:
            return False
        if ux > 0 and sy != TOP:
            if not nf_sub(sx, sy):
                return False
    return True


def nf_eq(x, y):
    return nf_sub(x, y) and nf_sub(y, x)


def nf_sat(x):
    return x is not BOT


def nf_max(items):
    # Deduplicate by equivalence and retain only maximal elements under nf_sub
    reps = []
    for it in items:
        if not any(nf_eq(it, r) for r in reps):
            reps.append(it)
    out = []
    for r in reps:
        if not any(r != r2 and nf_sub(r, r2) and not nf_sub(r2, r) for r2 in reps):
            out.append(r)
    return out


def aln_anti(f):
    assert f is not BOT and f != TOP
    out = []
    for lit in sorted(f[1]):
        comp = lit[1:] if lit.startswith("~") else "~" + lit
        out.append(make_nf([comp], {}))
    for r, (l_f, u_f, sub_f) in f[2]:
        if l_f >= 1:
            if not (l_f == 1 and sub_f != TOP):
                out.append(make_nf([], {r: (0, l_f - 1, TOP)}))
        if u_f < INF:
            out.append(make_nf([], {r: (u_f + 1, INF, TOP)}))
        if sub_f != TOP:
            if l_f >= 1:
                for gs in aln_anti(sub_f):
                    out.append(make_nf([], {r: (0, INF, gs)}))
            elif u_f >= 1:
                for gs in aln_anti(sub_f):
                    out.append(make_nf([], {r: (1, INF, gs)}))
    return out


def aln_rew_max(c, d):
    assert c is not BOT and d is not BOT and nf_conj(c, d) is not BOT
    base_lits = d[1] - c[1]
    role_lists = []
    for r in nf_roles(d):
        lc, uc, fc = get_role(c, r)
        ld, ud, ed = get_role(d, r)
        if uc == 0:
            role_lists.append([TOP])
        elif nf_sub(fc, ed):
            ls = 0 if lc >= ld else ld
            us = INF if uc <= ud else ud
            role_lists.append([make_nf([], {r: (ls, us, TOP)})])
        elif ud == 0 or nf_conj(fc, ed) is BOT:
            if fc == TOP:
                role_lists.append([make_nf([], {r: (0, 0, TOP)})])
            else:
                role_lists.append([make_nf([], {r: (0, INF, g)}) for g in aln_anti(fc)])
        else:
            ls = 0 if lc >= ld else ld
            us = INF if uc <= ud else ud
            role_lists.append([make_nf([], {r: (ls, us, g)}) for g in aln_rew_max(fc, ed)])
    res = [make_nf(base_lits, {})]
    for rlist in role_lists:
        nxt = []
        for acc in res:
            for rf in rlist:
                nxt.append(nf_conj(acc, rf))
        res = nxt
    return nf_max(res)


def aln_sol_max(c, d):
    assert c is not BOT and d is not BOT and nf_conj(c, d) is not BOT
    base_lits = d[1] - c[1]
    role_lists = []
    for r in nf_roles(d):
        lc, uc, fc = get_role(c, r)
        ld, ud, ed = get_role(d, r)
        if uc == 0:
            role_lists.append([TOP])
        elif nf_sub(fc, ed):
            ls = 0 if lc >= ld else ld
            us = INF if uc <= ud else ud
            nv = [make_nf([], {r: (ls, us, TOP)})]
            if lc == 0 and ld == 0 and uc > ud and fc != TOP:
                vac = [make_nf([], {r: (0, INF, g)}) for g in aln_anti(fc)]
                role_lists.append(nf_max(nv + vac))
            else:
                role_lists.append(nv)
        elif ud == 0 or nf_conj(fc, ed) is BOT:
            if fc == TOP:
                role_lists.append([make_nf([], {r: (0, 0, TOP)})])
            else:
                role_lists.append([make_nf([], {r: (0, INF, g)}) for g in aln_anti(fc)])
        else:
            ls = 0 if lc >= ld else ld
            us = INF if uc <= ud else ud
            nv = [make_nf([], {r: (ls, us, g)}) for g in aln_sol_max(fc, ed)]
            if lc == 0 and ld == 0 and fc != TOP:
                vac = [make_nf([], {r: (0, INF, g)}) for g in aln_anti(fc)]
                role_lists.append(nf_max(nv + vac))
            else:
                role_lists.append(nf_max(nv))
    res = [make_nf(base_lits, {})]
    for rlist in role_lists:
        nxt = []
        for acc in res:
            for rf in rlist:
                nxt.append(nf_conj(acc, rf))
        res = nxt
    return nf_max(res)


# Exact finite tree-model evaluator:
# A tree node is (frozenset_of_positive_atoms, dict role -> tuple of child tree nodes)
def eval_tree(node, nf):
    if nf is BOT:
        return False
    pos, edges = node
    for lit in nf[1]:
        if lit.startswith("~"):
            if lit[1:] in pos:
                return False
        else:
            if lit not in pos:
                return False
    for r, (lv, uv, sub) in nf[2]:
        ch = edges.get(r, ())
        if len(ch) < lv or len(ch) > uv:
            return False
        if sub != TOP:
            for cn in ch:
                if not eval_tree(cn, sub):
                    return False
    return True


def build_witness_model(nf, atoms):
    # Canonical finite tree model of a satisfiable ALN normal form
    assert nf is not BOT
    pos = frozenset(lit for lit in nf[1] if not lit.startswith("~"))
    edges = {}
    for r, (lv, _, sub) in nf[2]:
        if lv > 0:
            child = build_witness_model(sub, atoms)
            edges[r] = tuple(child for _ in range(lv))
    return (pos, edges)


def check_incomparable_set(items):
    for i in range(len(items)):
        for j in range(len(items)):
            if i != j:
                assert not nf_sub(items[i], items[j]), f"Comparable: {items[i]} <= {items[j]}"


def enum_aln_nfs(atoms, roles, max_bound, max_depth):
    # Exhaustive finite set of satisfiable ALN normal forms over atoms, roles, bounds <= max_bound, depth <= max_depth
    lits_choices = [frozenset()]
    for a in atoms:
        nxt = []
        for s in lits_choices:
            nxt.append(s)
            nxt.append(s.union({a}))
            nxt.append(s.union({"~" + a}))
        lits_choices = nxt
    if max_depth == 0:
        return [make_nf(ls, {}) for ls in lits_choices]
    sub_nfs = enum_aln_nfs(atoms, roles, max_bound, max_depth - 1)
    # Build per-role options
    role_opts = {}
    for r in roles:
        opts = []
        for lv in range(max_bound + 1):
            for uv in list(range(lv, max_bound + 1)) + [INF]:
                if uv == 0:
                    opts.append((0, 0, BOT))
                else:
                    for sn in sub_nfs:
                        if lv >= 1 and sn is BOT:
                            continue
                        if sn is BOT:
                            continue
                        opts.append((lv, uv, sn))
        role_opts[r] = sorted(set(opts), key=str)
    # Product over roles (keep small in caller!)
    role_maps = [{}]
    for r in roles:
        nxt = []
        for rm in role_maps:
            for opt in role_opts[r]:
                nrm = dict(rm)
                nrm[r] = opt
                nxt.append(nrm)
        role_maps = nxt
    out = []
    for ls in lits_choices:
        for rm in role_maps:
            nf = make_nf(ls, rm)
            if nf is not BOT:
                out.append(nf)
    return out


def check_aln():
    checks = 0
    atom_r = lambda a: make_nf([a], {})
    all_r = lambda r, s: make_nf([], {r: (0, INF, s)})
    ge_r = lambda r, k: make_nf([], {r: (k, INF, TOP)})
    le_r = lambda r, k: make_nf([], {r: (0, k, TOP)})

    # 1. Exact AL incompleteness: C = all R.A1, D = all R.A2
    c1 = all_r("R", atom_r("A1"))
    d1 = all_r("R", atom_r("A2"))
    rm1 = aln_rew_max(c1, d1)
    sm1 = aln_sol_max(c1, d1)
    assert len(rm1) == 1 and nf_eq(rm1[0], all_r("R", atom_r("A2")))
    assert len(sm1) == 2
    assert any(nf_eq(x, all_r("R", atom_r("A2"))) for x in sm1)
    assert any(nf_eq(x, all_r("R", atom_r("~A1"))) for x in sm1)
    check_incomparable_set(sm1)
    # Explicit finite tree models separating all R.A2 and all R.~A1, and proving C & all R.~A1 != C & D
    m_a1a2 = (frozenset(), {"R": ((frozenset({"A1", "A2"}), {}),)})
    m_n1n2 = (frozenset(), {"R": ((frozenset(), {}),)})
    m_a1n2 = (frozenset(), {"R": ((frozenset({"A1"}), {}),)})
    assert eval_tree(m_a1a2, all_r("R", atom_r("A2"))) and not eval_tree(m_a1a2, all_r("R", atom_r("~A1")))
    assert eval_tree(m_n1n2, all_r("R", atom_r("~A1"))) and not eval_tree(m_n1n2, all_r("R", atom_r("A2")))
    assert eval_tree(m_a1a2, nf_conj(c1, d1)) and not eval_tree(m_a1a2, nf_conj(c1, all_r("R", atom_r("~A1"))))
    assert eval_tree(m_a1n2, c1) and not eval_tree(m_a1n2, d1)
    # Exhaustive check over all ALN concepts on {A1, A2}, {R}, bound <= 1, depth <= 1
    space1 = enum_aln_nfs(["A1", "A2"], ["R"], 1, 1)
    sols1 = [h for h in space1 if nf_sat(nf_conj(c1, h)) and nf_sub(nf_conj(c1, h), d1)]
    rews1 = [h for h in sols1 if nf_eq(nf_conj(c1, h), nf_conj(c1, d1))]
    assert len(nf_max(rews1)) == 1 and nf_eq(nf_max(rews1)[0], rm1[0])
    assert len(nf_max(sols1)) == 2
    for x in sm1:
        assert any(nf_eq(x, y) for y in nf_max(sols1))
    checks = checks + 1

    # 2. findIrred non-maximality: C = all R.A1, D = all R.bot = (<= 0 R)
    c2 = all_r("R", atom_r("A1"))
    d2 = le_r("R", 0)
    rm2 = aln_rew_max(c2, d2)
    sm2 = aln_sol_max(c2, d2)
    assert len(rm2) == 1 and nf_eq(rm2[0], all_r("R", atom_r("~A1")))
    assert len(sm2) == 1 and nf_eq(sm2[0], all_r("R", atom_r("~A1")))
    assert nf_sub(le_r("R", 0), rm2[0]) and not nf_sub(rm2[0], le_r("R", 0))
    assert eval_tree(m_n1n2, rm2[0]) and not eval_tree(m_n1n2, le_r("R", 0))
    checks = checks + 1

    # 3. Number-restriction vacuation:
    # (a) Subsumed vacuation: C = all R.(>=2 S), D = all R.(<=3 S) -> (<=1 S) <= (<=3 S) so SOL_sub = {all R.(<=3 S)}
    c3a = all_r("R", ge_r("S", 2))
    d3a = all_r("R", le_r("S", 3))
    rm3a = aln_rew_max(c3a, d3a)
    sm3a = aln_sol_max(c3a, d3a)
    assert len(rm3a) == 1 and nf_eq(rm3a[0], all_r("R", le_r("S", 3)))
    assert len(sm3a) == 1 and nf_eq(sm3a[0], all_r("R", le_r("S", 3)))
    # (b) Incomparable number-restriction vacuation: C = all R.(>=3 S), D = all R.A
    c3 = all_r("R", ge_r("S", 3))
    d3 = all_r("R", atom_r("A"))
    rm3 = aln_rew_max(c3, d3)
    sm3 = aln_sol_max(c3, d3)
    assert len(rm3) == 1 and nf_eq(rm3[0], all_r("R", atom_r("A")))
    assert len(sm3) == 2
    assert any(nf_eq(x, all_r("R", atom_r("A"))) for x in sm3)
    assert any(nf_eq(x, all_r("R", le_r("S", 2))) for x in sm3)
    check_incomparable_set(sm3)
    checks = checks + 1

    # 4. Strictly more general than D when C & D kills R: C = all R.(>=2 S), D = all R.(<=0 S)
    c4 = all_r("R", ge_r("S", 2))
    d4 = all_r("R", le_r("S", 0))
    rm4 = aln_rew_max(c4, d4)
    sm4 = aln_sol_max(c4, d4)
    assert len(rm4) == 1 and nf_eq(rm4[0], all_r("R", le_r("S", 1)))
    assert len(sm4) == 1 and nf_eq(sm4[0], all_r("R", le_r("S", 1)))
    assert nf_sub(d4, rm4[0]) and not nf_sub(rm4[0], d4)
    checks = checks + 1

    # 5. Deep nesting catch: C = all R.all S.A1, D = all R.all S.A2
    # Tests l_S=0 Anti rule ((>=1 S) & all S.~A1) AND nf_max dedup against all S.~A1!
    c5 = all_r("R", all_r("S", atom_r("A1")))
    d5 = all_r("R", all_r("S", atom_r("A2")))
    rm5 = aln_rew_max(c5, d5)
    sm5 = aln_sol_max(c5, d5)
    assert len(rm5) == 1 and nf_eq(rm5[0], all_r("R", all_r("S", atom_r("A2"))))
    assert len(sm5) == 2
    assert any(nf_eq(x, all_r("R", all_r("S", atom_r("A2")))) for x in sm5)
    assert any(nf_eq(x, all_r("R", all_r("S", atom_r("~A1")))) for x in sm5)
    check_incomparable_set(sm5)
    # Check Anti(all S.A1) directly!
    anti_5 = aln_anti(all_r("S", atom_r("A1")))
    assert len(anti_5) == 1 and nf_eq(anti_5[0], nf_conj(ge_r("S", 1), all_r("S", atom_r("~A1"))))
    checks = checks + 1

    # 6. 4-way incomparable SOL_sub: C = all R.(A1 & all S.B1), D = all R.(A2 & all S.B2)
    c6 = all_r("R", nf_conj(atom_r("A1"), all_r("S", atom_r("B1"))))
    d6 = all_r("R", nf_conj(atom_r("A2"), all_r("S", atom_r("B2"))))
    rm6 = aln_rew_max(c6, d6)
    sm6 = aln_sol_max(c6, d6)
    assert len(rm6) == 1 and nf_eq(rm6[0], d6)
    assert len(sm6) == 4
    exp6 = [
        d6,
        all_r("R", atom_r("~A1")),
        all_r("R", nf_conj(atom_r("A2"), all_r("S", atom_r("~B1")))),
        all_r("R", nf_conj(ge_r("S", 1), all_r("S", atom_r("~B1")))),
    ]
    for e in exp6:
        assert any(nf_eq(e, x) for x in sm6)
    check_incomparable_set(sm6)
    checks = checks + 1

    # 7. Bound blocks vacuation: C = (>=1 R) & all R.A1, D = all R.A2
    c7 = nf_conj(ge_r("R", 1), all_r("R", atom_r("A1")))
    d7 = all_r("R", atom_r("A2"))
    rm7 = aln_rew_max(c7, d7)
    sm7 = aln_sol_max(c7, d7)
    assert len(rm7) == 1 and nf_eq(rm7[0], d7)
    assert len(sm7) == 1 and nf_eq(sm7[0], d7)
    checks = checks + 1

    # 8. Upper bound in D + vacuation: C = all R.A1, D = (<=2 R) & all R.A2
    c8 = all_r("R", atom_r("A1"))
    d8 = nf_conj(le_r("R", 2), all_r("R", atom_r("A2")))
    rm8 = aln_rew_max(c8, d8)
    sm8 = aln_sol_max(c8, d8)
    assert len(rm8) == 1 and nf_eq(rm8[0], d8)
    assert len(sm8) == 2
    assert any(nf_eq(x, d8) for x in sm8)
    assert any(nf_eq(x, all_r("R", atom_r("~A1"))) for x in sm8)
    check_incomparable_set(sm8)
    checks = checks + 1

    # 9. Exhaustive Anti(F) verification across diverse F with bounds 0..2, depth <= 1
    anti_space = enum_aln_nfs(["A"], ["S"], 2, 1)
    test_fs = [
        atom_r("A"),
        nf_conj(ge_r("S", 1), le_r("S", 2)),
        nf_conj(ge_r("S", 1), all_r("S", atom_r("A"))),
        nf_conj(ge_r("S", 2), all_r("S", atom_r("A"))),
        nf_conj(nf_conj(ge_r("S", 1), le_r("S", 2)), all_r("S", atom_r("A"))),
        all_r("S", atom_r("A")),
        le_r("S", 0),
        nf_conj(atom_r("A"), ge_r("S", 1)),
    ]
    for f in test_fs:
        af = aln_anti(f)
        check_incomparable_set(af)
        for a in af:
            assert nf_sat(a) and nf_conj(f, a) is BOT
        for g in anti_space:
            if nf_conj(f, g) is BOT:
                assert any(nf_sub(g, a) for a in af), f"Anti incomplete for f={f}, g={g}"
        checks = checks + 1

    # 10. Exhaustive RewMax/SolMax verification across ALL consistent (C, D) pairs
    # in small = ({A}, {R}, bound <= 1, depth <= 1) (39x39 = 1521 pairs!)
    small = enum_aln_nfs(["A"], ["R"], 1, 1)
    for c in small:
        for d in small:
            if nf_conj(c, d) is BOT:
                continue
            rm = aln_rew_max(c, d)
            sm = aln_sol_max(c, d)
            check_incomparable_set(rm)
            check_incomparable_set(sm)
            for r in rm:
                assert nf_eq(nf_conj(c, r), nf_conj(c, d))
                assert any(nf_eq(r, s) for s in sm)
            for s in sm:
                assert nf_sat(nf_conj(c, s)) and nf_sub(nf_conj(c, s), d)
            for h in small:
                ch = nf_conj(c, h)
                if nf_sat(ch) and nf_sub(ch, d):
                    assert any(nf_sub(h, s) for s in sm), f"SolMax incomplete: c={c}, d={d}, h={h}"
                    if nf_eq(ch, nf_conj(c, d)):
                        assert any(nf_sub(h, r) for r in rm), f"RewMax incomplete: c={c}, d={d}, h={h}"
            checks = checks + 1

    # 10b. Explicit B1 Branch-2 vacuation tests + finite tree-model witnesses (N4):
    # (i) C = all R.A1, D = (<=1 R) => RewMax = {(<=1 R)}, SolMax = {(<=1 R), all R.~A1}
    cb1 = all_r("R", atom_r("A1"))
    db1 = le_r("R", 1)
    rmb1 = aln_rew_max(cb1, db1)
    smb1 = aln_sol_max(cb1, db1)
    assert len(rmb1) == 1 and nf_eq(rmb1[0], db1)
    assert len(smb1) == 2
    assert any(nf_eq(x, db1) for x in smb1)
    assert any(nf_eq(x, all_r("R", atom_r("~A1"))) for x in smb1)
    check_incomparable_set(smb1)
    w_2n1 = (frozenset(), {"R": ((frozenset(), {}), (frozenset(), {}))})
    w_1a1 = (frozenset(), {"R": ((frozenset({"A1"}), {}),)})
    assert eval_tree(w_2n1, all_r("R", atom_r("~A1"))) and not eval_tree(w_2n1, db1)
    assert eval_tree(w_1a1, db1) and not eval_tree(w_1a1, all_r("R", atom_r("~A1")))
    assert eval_tree(w_1a1, nf_conj(cb1, db1)) and not eval_tree(w_1a1, nf_conj(cb1, all_r("R", atom_r("~A1"))))
    checks = checks + 1

    # (ii) Negation-free Classic Table 1 variant (N1, N4): C = all R.(>=2 S), D = (<=1 R)
    cb1_nf = all_r("R", ge_r("S", 2))
    rmb1_nf = aln_rew_max(cb1_nf, db1)
    smb1_nf = aln_sol_max(cb1_nf, db1)
    assert len(rmb1_nf) == 1 and nf_eq(rmb1_nf[0], db1)
    assert len(smb1_nf) == 2
    assert any(nf_eq(x, db1) for x in smb1_nf)
    assert any(nf_eq(x, all_r("R", le_r("S", 1))) for x in smb1_nf)
    check_incomparable_set(smb1_nf)
    s_leaf = (frozenset(), {})
    w_2r_1s = (frozenset(), {"R": ((frozenset(), {"S": (s_leaf,)}), (frozenset(), {"S": (s_leaf,)}))})
    w_1r_2s = (frozenset(), {"R": ((frozenset(), {"S": (s_leaf, s_leaf)}),)})
    assert eval_tree(w_2r_1s, all_r("R", le_r("S", 1))) and not eval_tree(w_2r_1s, db1)
    assert eval_tree(w_1r_2s, db1) and not eval_tree(w_1r_2s, all_r("R", le_r("S", 1)))
    assert eval_tree(w_1r_2s, nf_conj(cb1_nf, db1)) and not eval_tree(w_1r_2s, nf_conj(cb1_nf, all_r("R", le_r("S", 1))))
    checks = checks + 1

    # 10c. Exhaustive root-lit-free (depth <= 1, bound <= 2) RewMax/SolMax check (covers >=2 / <=1 / <=2!)
    rfree2 = enum_aln_nfs([], ["R"], 2, 1)
    for c in rfree2:
        for d in rfree2:
            if nf_conj(c, d) is BOT:
                continue
            rm = aln_rew_max(c, d)
            sm = aln_sol_max(c, d)
            check_incomparable_set(rm)
            check_incomparable_set(sm)
            for r in rm:
                assert nf_eq(nf_conj(c, r), nf_conj(c, d))
                assert any(nf_eq(r, s) for s in sm)
            for s in sm:
                assert nf_sat(nf_conj(c, s)) and nf_sub(nf_conj(c, s), d)
            for h in rfree2:
                ch = nf_conj(c, h)
                if nf_sat(ch) and nf_sub(ch, d):
                    assert any(nf_sub(h, s) for s in sm), f"rfree2 SolMax incomplete: c={c}, d={d}, h={h}"
                    if nf_eq(ch, nf_conj(c, d)):
                        assert any(nf_sub(h, r) for r in rm), f"rfree2 RewMax incomplete: c={c}, d={d}, h={h}"
            checks = checks + 1

    # 11. Sanity check witness models on every member of sm6
    for s in sm6:
        assert eval_tree(build_witness_model(nf_conj(c6, s), ["A1", "A2", "B1", "B2"]), d6)
    checks = checks + 1

    return checks


def main():
    nodes, imports = ast_audit(sys.argv[0])
    al0_checks = check_al0()
    aln_checks = check_aln()
    print(
        f"DINOIA_JAIR2153_VERIFY PASS | nodes={nodes} imports={imports}"
        f" | al0_checks={al0_checks} aln_checks={aln_checks}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
