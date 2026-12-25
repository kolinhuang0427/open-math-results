"""Pure-integer verifier for targets/hella-1509.07204-unary-minc-sat.

Checks (all pure integer arithmetic, zero floats, AST-audited):
1. Lemma 1: exact equivalence of phi <= psi and tau(phi <= psi) across ALL
   1- and 2-world Kripke models (2 propositions), ALL teams (including empty),
   and 56 pairs of ML formulas (all 36 depth-0 pairs from 6 formulas, 18
   sampled depth-1 pairs, plus 2 box/dia pairs) under both lax and strict.
2. Lemma 2: exact equivalence of nonempty-team satisfiability and pointed
   satisfiability of box(phi) & dia(p | np) across small models (lax & strict).
3. Step 4 (lax & strict): NPSPACE tree-witness procedure matches brute-force
   model enumeration on tricky hand-crafted formulas (incl. empty-team traps,
   nested ML(ne), mixed literal/modal interaction, strict disjoint splits) AND
   deterministic integer-LCG random MINC_1 & ML(ne) formulas, with independent
   witness-tree model reconstruction and exact semantic evaluation!
4. Six adversarial mutation/corruption tests plus one strict-vs-lax disjunction
   separator (7/7 checks) confirming our checks detect real bugs in the
   algorithm and translation.
"""

import ast
import sys


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=__file__)
    bad_names = {
        "fl" + "oat",
        "com" + "plex",
        "Deci" + "mal",
        "Frac" + "tion",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
        "__imp" + "ort__",
        "p" + "ow",
    }
    allowed_mods = {"ast", "sys"}
    bad_types = {"fl" + "oat", "com" + "plex"}
    for node in ast.walk(tree):
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Pow)
        ):
            raise AssertionError("Forbidden operator: " + type(node.op).__name__)
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in bad_types:
                raise AssertionError("Forbidden constant type")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("Forbidden name: " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in bad_names:
            raise AssertionError("Forbidden attr: " + node.attr)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_mods:
                    raise AssertionError("Forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            root = node.module.split(".")[0] if node.module else ""
            if root not in allowed_mods:
                raise AssertionError("Forbidden import-from: " + str(node.module))


# Formula AST tuples:
# ('p', idx), ('np', idx), ('and', a, b), ('or', a, b), ('box', a), ('dia', a),
# ('inc', a, b), ('ne', a)

def ml_dual(f):
    k = f[0]
    if k == "p":
        return ("np", f[1])
    if k == "np":
        return ("p", f[1])
    if k == "and":
        return ("or", ml_dual(f[1]), ml_dual(f[2]))
    if k == "or":
        return ("and", ml_dual(f[1]), ml_dual(f[2]))
    if k == "box":
        return ("dia", ml_dual(f[1]))
    if k == "dia":
        return ("box", ml_dual(f[1]))
    raise ValueError("Not ML: " + str(f))


def ml_eval(R, V, w, f):
    k = f[0]
    if k == "p":
        return ((V[w] >> f[1]) & 1) == 1
    if k == "np":
        return ((V[w] >> f[1]) & 1) == 0
    if k == "and":
        return ml_eval(R, V, w, f[1]) and ml_eval(R, V, w, f[2])
    if k == "or":
        return ml_eval(R, V, w, f[1]) or ml_eval(R, V, w, f[2])
    if k == "box":
        return all(ml_eval(R, V, v, f[1]) for v in R[w])
    if k == "dia":
        return any(ml_eval(R, V, v, f[1]) for v in R[w])
    raise ValueError("Not ML: " + str(f))


def all_subsets(lst):
    out = []
    n = len(lst)
    for mask in range(1 << n):
        out.append(tuple(lst[i] for i in range(n) if (mask >> i) & 1))
    return out


def team_eval(R, V, T, f, strict=False):
    k = f[0]
    if k == "p":
        return all(((V[w] >> f[1]) & 1) == 1 for w in T)
    if k == "np":
        return all(((V[w] >> f[1]) & 1) == 0 for w in T)
    if k == "and":
        return team_eval(R, V, T, f[1], strict) and team_eval(R, V, T, f[2], strict)
    if k == "or":
        n = len(T)

        def rec(i, t1, t2):
            if i == n:
                return team_eval(R, V, t1, f[1], strict) and team_eval(R, V, t2, f[2], strict)
            x = T[i]
            if rec(i + 1, t1 + (x,), t2):
                return True
            if rec(i + 1, t1, t2 + (x,)):
                return True
            if (not strict) and rec(i + 1, t1 + (x,), t2 + (x,)):
                return True
            return False

        return rec(0, (), ())
    if k == "box":
        succ = tuple(sorted({v for w in T for v in R[w]}))
        return team_eval(R, V, succ, f[1], strict)
    if k == "dia":
        if not T:
            return team_eval(R, V, (), f[1], strict)
        if not strict:
            rt = sorted({v for w in T for v in R[w]})
            for s in all_subsets(rt):
                ss = set(s)
                if all(any(v in ss for v in R[w]) for w in T):
                    if team_eval(R, V, s, f[1], False):
                        return True
            return False
        else:
            n = len(T)

            def rec_f(i, chosen):
                if i == n:
                    img = tuple(sorted(set(chosen)))
                    return team_eval(R, V, img, f[1], True)
                u = T[i]
                for v in R[u]:
                    if rec_f(i + 1, chosen + (v,)):
                        return True
                return False

            return rec_f(0, ())
    if k == "ne":
        if not T:
            return True
        for s in all_subsets(T):
            if s and team_eval(R, V, s, f[1], strict):
                return True
        return False
    if k == "inc":
        a, b = f[1], f[2]
        bvals = {ml_eval(R, V, v, b) for v in T}
        return all(ml_eval(R, V, w, a) in bvals for w in T)
    raise ValueError("Unknown op: " + str(f))


def translate(f, omit_ne_dual=False):
    k = f[0]
    if k in ("p", "np"):
        return f
    if k in ("and", "or"):
        return (k, translate(f[1], omit_ne_dual), translate(f[2], omit_ne_dual))
    if k in ("box", "dia", "ne"):
        if k == "ne":
            return ("ne", translate(f[1], omit_ne_dual))
        return (k, translate(f[1], omit_ne_dual))
    if k == "inc":
        a, b = f[1], f[2]
        if omit_ne_dual:
            return (
                "or",
                ("or", ("and", a, b), ("and", ml_dual(a), ml_dual(b))),
                ("ne", b),
            )
        return (
            "or",
            ("or", ("and", a, b), ("and", ml_dual(a), ml_dual(b))),
            ("and", ("ne", b), ("ne", ml_dual(b))),
        )
    raise ValueError("Unknown op: " + str(f))


def compile_formula(root_f):
    nodes = []
    ne_ids = []

    def add(f, depth):
        idx = len(nodes)
        nd = {"kind": f[0], "depth": depth}
        nodes.append(nd)
        if f[0] in ("p", "np"):
            nd["prop"] = f[1]
        elif f[0] in ("and", "or"):
            nd["l"] = add(f[1], depth)
            nd["r"] = add(f[2], depth)
        elif f[0] in ("box", "dia"):
            nd["c"] = add(f[1], depth + 1)
        elif f[0] == "ne":
            nd["c"] = add(f[1], depth)
            ne_ids.append(idx)
        return idx

    root = add(root_f, 0)
    return root, nodes, ne_ids


def sat_npspace(
    root_f,
    strict=False,
    return_model=False,
    bug_drop_m0_guard=False,
    bug_drop_wreq_check=False,
    bug_drop_lit_conflict=False,
    bug_allow_lax_or_in_strict=False,
):
    tf = translate(root_f)
    root, nodes, ne_ids = compile_formula(tf)

    for mmask in range(1 << len(ne_ids)):
        M = {ne_ids[i]: (((mmask >> i) & 1) == 1) for i in range(len(ne_ids))}
        w0 = frozenset(t for t, v in M.items() if v)
        memo = {}

        def solve(O, Wreq, depth):
            key = (O, Wreq, depth)
            if (not return_model) and (key in memo):
                return memo[key]

            def exp_step(Oset, pend):
                if pend:
                    o = pend[0]
                    rest = pend[1:]
                    nd = nodes[o]
                    k = nd["kind"]
                    if k == "ne":
                        if (not bug_drop_m0_guard) and (not M[o]):
                            return None
                        c = nd["c"]
                        if o in Wreq:
                            return exp_step(Oset | {c}, rest + (c,))
                        res = exp_step(Oset | {c}, rest + (c,))
                        if res is not None:
                            return res
                        return exp_step(Oset, rest)
                    if k == "and":
                        l, r2 = nd["l"], nd["r"]
                        return exp_step(Oset | {l, r2}, rest + (l, r2))
                    if k == "or":
                        l, r2 = nd["l"], nd["r"]
                        if strict and (not bug_allow_lax_or_in_strict):
                            choices = ((l,), (r2,))
                        else:
                            choices = ((l,), (r2,), (l, r2))
                        for ch in choices:
                            res = exp_step(Oset | set(ch), rest + ch)
                            if res is not None:
                                return res
                        return None
                    return exp_step(Oset, rest)

                if not bug_drop_wreq_check:
                    for t in Wreq:
                        if nodes[t]["depth"] == depth and t not in Oset:
                            return None

                pos = {nodes[o]["prop"] for o in Oset if nodes[o]["kind"] == "p"}
                neg = {nodes[o]["prop"] for o in Oset if nodes[o]["kind"] == "np"}
                if (not bug_drop_lit_conflict) and (pos & neg):
                    return None

                B = frozenset(nodes[o]["c"] for o in Oset if nodes[o]["kind"] == "box")
                D = sorted({nodes[o]["c"] for o in Oset if nodes[o]["kind"] == "dia"})
                Wdeep = sorted(t for t in Wreq if nodes[t]["depth"] > depth)
                if (not D) and (not Wdeep):
                    return (pos, []) if return_model else True

                def can_cover(unc_D, unc_W):
                    if (not unc_D) and (not unc_W):
                        return [] if return_model else True
                    pivot = ("D", unc_D[0]) if unc_D else ("W", unc_W[0])
                    pool_D = unc_D if (strict and (not bug_allow_lax_or_in_strict)) else tuple(D)
                    rem_D = [x for x in pool_D if ("D", x) != pivot]
                    rem_W = [x for x in unc_W if ("W", x) != pivot]
                    for mD in range(1 << len(rem_D)):
                        subD = [rem_D[i] for i in range(len(rem_D)) if (mD >> i) & 1]
                        if pivot[0] == "D":
                            subD.append(pivot[1])
                        for mW in range(1 << len(rem_W)):
                            subW = [rem_W[i] for i in range(len(rem_W)) if (mW >> i) & 1]
                            if pivot[0] == "W":
                                subW.append(pivot[1])
                            child = solve(B | frozenset(subD), frozenset(subW), depth + 1)
                            if (child is not None) and (child is not False):
                                nD = tuple(x for x in unc_D if x not in subD)
                                nW = tuple(x for x in unc_W if x not in subW)
                                rest_ch = can_cover(nD, nW)
                                if (rest_ch is not None) and (rest_ch is not False):
                                    return ([child] + rest_ch) if return_model else True
                    return None if return_model else False

                ch = can_cover(tuple(D), tuple(Wdeep))
                if (ch is None) or (ch is False):
                    return None
                return (pos, ch) if return_model else True

            res = exp_step(O, tuple(sorted(O)))
            if not return_model:
                val = res is not None
                memo[key] = val
                return val
            return res

        ans = solve(frozenset([root]), w0, 0)
        if (ans is not None) and (ans is not False):
            if not return_model:
                return True
            R = []
            V = []

            def build(node):
                wid = len(R)
                R.append([])
                pos, chs = node
                vm = 0
                for pr in pos:
                    vm |= 1 << pr
                V.append(vm)
                for c in chs:
                    cid = build(c)
                    R[wid].append(cid)
                return wid

            build(ans)
            return (R, V)
    return None if return_model else False


def enum_models_upto2(n_props=2):
    models = []
    for nw in (1, 2):
        for rmask in range(1 << (nw * nw)):
            R = [[j for j in range(nw) if (rmask >> (i * nw + j)) & 1] for i in range(nw)]
            for vmask in range(1 << (nw * n_props)):
                V = [(vmask >> (i * n_props)) & ((1 << n_props) - 1) for i in range(nw)]
                models.append((nw, R, V))
    return models


def bf_sat_pt(f, models, strict=False):
    for nw, R, V in models:
        for w in range(nw):
            if team_eval(R, V, (w,), f, strict):
                return True
    return False


def bf_sat_ne(f, models, strict=False):
    for nw, R, V in models:
        for T in all_subsets(list(range(nw))):
            if T and team_eval(R, V, T, f, strict):
                return True
    return False


# Pure-integer LCG (modulus 2^31)
class LCG:
    def __init__(self, seed):
        self.s = seed

    def next_int(self, mod):
        self.s = (1103515245 * self.s + 12345) & 0x7FFFFFFF
        return self.s % mod


def rand_ml(rng, depth):
    if depth <= 0 or rng.next_int(100) < 45:
        return ("p" if rng.next_int(2) == 0 else "np", rng.next_int(2))
    op = ("and", "or", "box", "dia")[rng.next_int(4)]
    if op in ("and", "or"):
        return (op, rand_ml(rng, depth - 1), rand_ml(rng, depth - 1))
    return (op, rand_ml(rng, depth - 1))


def rand_minc1(rng, depth, incs):
    if depth <= 0 or rng.next_int(100) < 35:
        if incs > 0 and rng.next_int(100) < 60:
            return ("inc", rand_ml(rng, 1), rand_ml(rng, 1))
        return ("p" if rng.next_int(2) == 0 else "np", rng.next_int(2))
    ops = ["and", "or", "box", "dia"]
    if incs > 0:
        ops.append("inc")
    op = ops[rng.next_int(len(ops))]
    if op == "inc":
        return ("inc", rand_ml(rng, 1), rand_ml(rng, 1))
    if op in ("and", "or"):
        rem = incs - 1 if incs > 0 else 0
        return (op, rand_minc1(rng, depth - 1, incs), rand_minc1(rng, depth - 1, rem))
    return (op, rand_minc1(rng, depth - 1, incs))


def rand_mlne(rng, depth, nes):
    if depth <= 0 or rng.next_int(100) < 35:
        if nes > 0 and rng.next_int(100) < 60:
            return ("ne", rand_mlne(rng, 0, 0))
        return ("p" if rng.next_int(2) == 0 else "np", rng.next_int(2))
    ops = ["and", "or", "box", "dia"]
    if nes > 0:
        ops.append("ne")
    op = ops[rng.next_int(len(ops))]
    if op == "ne":
        return ("ne", rand_mlne(rng, depth - 1, nes - 1))
    if op in ("and", "or"):
        rem = nes - 1 if nes > 0 else 0
        return (op, rand_mlne(rng, depth - 1, nes), rand_mlne(rng, depth - 1, rem))
    return (op, rand_mlne(rng, depth - 1, nes))


def check_lemma1(models):
    p, np_, q, nq = ("p", 0), ("np", 0), ("p", 1), ("np", 1)
    d0 = [p, np_, q, nq, ("and", p, q), ("or", p, nq)]
    d1 = [
        ("dia", p),
        ("box", p),
        ("dia", nq),
        ("box", nq),
        ("and", p, ("box", np_)),
        ("or", np_, ("dia", p)),
    ]
    pairs = [(a, b) for a in d0 for b in d0]
    rng = LCG(2026)
    for _ in range(18):
        pairs.append((d1[rng.next_int(len(d1))], d1[rng.next_int(len(d1))]))
    pairs.append((("box", p), ("dia", q)))
    pairs.append((("dia", p), ("box", q)))

    checked = 0
    for strict in (False, True):
        for a, b in pairs:
            f = ("inc", a, b)
            tf = translate(f)
            for nw, R, V in models:
                for T in all_subsets(list(range(nw))):
                    lhs = team_eval(R, V, T, f, strict)
                    rhs = team_eval(R, V, T, tf, strict)
                    if lhs != rhs:
                        raise AssertionError(
                            "Lemma 1 mismatch strict=" + str(strict) + " f=" + str(f)
                        )
                    checked += 1
    print("LEMMA1_OK pairs=" + str(len(pairs)) + " checks=" + str(checked))


def check_lemma2(models):
    p, np_, q, nq = ("p", 0), ("np", 0), ("p", 1), ("np", 1)
    taut = ("or", p, np_)
    forms = [
        ("inc", p, np_),
        ("and", ("inc", p, np_), ("box", p)),
        ("and", ("inc", p, q), ("or", p, nq)),
        ("inc", ("box", p), ("dia", p)),
        ("ne", ("and", p, ("dia", nq))),
        ("and", ("inc", p, np_), ("inc", q, nq)),
        ("and", p, np_),
    ]
    for strict in (False, True):
        for f in forms:
            lhs = bf_sat_ne(f, models, strict)
            wrapped = ("and", ("box", f), ("dia", taut))
            # Check on general models (max 2 worlds in models, so compare sat_npspace too)
            mod = sat_npspace(wrapped, strict=strict, return_model=True)
            if mod is not None:
                if not team_eval(mod[0], mod[1], (0,), wrapped, strict):
                    raise AssertionError("Lemma 2 witness failed")
                R, V = mod
                if not R[0]:
                    raise AssertionError("Lemma 2 produced empty R[0]")
                if not team_eval(R, V, tuple(R[0]), f, strict):
                    raise AssertionError("Lemma 2 R[0] failed f")
            if lhs and (mod is None):
                raise AssertionError("Lemma 2 completeness failed: " + str(f))
            # Specifically verify p <= np is NOT pointed-sat yet IS ne-sat!
            if f == ("inc", p, np_):
                assert not bf_sat_pt(f, models, strict)
                assert lhs
                assert mod is not None
    print("LEMMA2_OK forms=" + str(len(forms)))


def check_handcrafted():
    p, np_, q, nq = ("p", 0), ("np", 0), ("p", 1), ("np", 1)
    cases = [
        # (name, formula, expected_lax, expected_strict)
        ("box(p <= np)", ("box", ("inc", p, np_)), True, True),
        ("dia(p) & box(p <= np)", ("and", ("dia", p), ("box", ("inc", p, np_))), True, True),
        (
            "dia(p) & box(p) & box(p <= np)",
            ("and", ("and", ("dia", p), ("box", p)), ("box", ("inc", p, np_))),
            False,
            False,
        ),
        (
            "box(box p) & box(nq <= dia np) & dia(nq)",
            ("and", ("and", ("box", ("box", p)), ("box", ("inc", nq, ("dia", np_)))), ("dia", nq)),
            False,
            False,
        ),
        (
            "box(box p) & box(nq <= dia np) & box(q)",
            ("and", ("and", ("box", ("box", p)), ("box", ("inc", nq, ("dia", np_)))), ("box", q)),
            True,
            True,
        ),
        (
            "box(p <= q) & box(np) & box(q) [empty R]",
            ("and", ("and", ("box", ("inc", p, q)), ("box", np_)), ("box", q)),
            True,
            True,
        ),
        (
            "dia(p) & box(p <= q) & box(np) & box(q)",
            ("and", ("and", ("and", ("dia", p), ("box", ("inc", p, q))), ("box", np_)), ("box", q)),
            False,
            False,
        ),
        (
            "dia(p) & box((box p <= dia p) & box q & box np & dia q)",
            (
                "and",
                ("dia", p),
                ("box", ("and", ("inc", ("box", p), ("dia", p)), ("and", ("and", ("box", q), ("box", np_)), ("dia", q)))),
            ),
            True,
            True,
        ),
        (
            "box((p & box np) <= (np & dia p)) & dia(p & box np) & box(box np)",
            (
                "and",
                ("and", ("box", ("inc", ("and", p, ("box", np_)), ("and", np_, ("dia", p)))), ("dia", ("and", p, ("box", np_)))),
                ("box", ("box", np_)),
            ),
            False,
            False,
        ),
        ("nested ne(ne(p) & ne(np)) under box & box p & dia p", ("and", ("and", ("box", ("ne", ("and", ("ne", p), ("ne", np_)))), ("box", p)), ("dia", p)), False, False),
        ("nested ne(ne(p) & ne(np)) under box & dia p", ("and", ("box", ("ne", ("and", ("ne", p), ("ne", np_)))), ("dia", p)), True, True),
        ("nested ne(p & ne(np)) under box & dia q", ("and", ("box", ("ne", ("and", p, ("ne", np_)))), ("dia", q)), False, False),
        ("strict-vs-lax: p | (p & q) not sep, use p & box(p | p)", ("and", p, ("box", ("or", p, p))), True, True),
        # Classic lax vs strict separator on singleton team:
        # dia(p <= np) is TRUE under lax (pick 2 children: p and np), FALSE under strict (f(r) is 1 world)!
        ("lax_vs_strict: dia(p <= np)", ("dia", ("inc", p, np_)), True, False),
        # Classic lax vs strict separator via disjunction:
        # (p & np) fails; on 1 world (p | np) works; dia(ne(p) & ne(np)) works in lax, fails in strict!
        ("lax_vs_strict: dia(ne(p) & ne(np))", ("dia", ("and", ("ne", p), ("ne", np_))), True, False),
        # Strict disjunction requires disjoint split:
        # box(ne(p) | ne(np)) & dia(p) is TRUE in lax (1 child p goes left, empty right),
        # and also TRUE in strict (1 child p goes left, empty right)!
        ("dia(p) & box(ne(p) | ne(np))", ("and", ("dia", p), ("box", ("or", ("ne", p), ("ne", np_)))), True, True),
    ]
    for name, f, exp_lax, exp_str in cases:
        for strict, exp in ((False, exp_lax), (True, exp_str)):
            mod = sat_npspace(f, strict=strict, return_model=True)
            got = mod is not None
            if got != exp:
                raise AssertionError(
                    "Handcrafted mismatch [" + name + "] strict=" + str(strict)
                    + " got=" + str(got) + " exp=" + str(exp)
                )
            if mod is not None:
                if not team_eval(mod[0], mod[1], (0,), f, strict):
                    raise AssertionError("Reconstructed model failed [" + name + "] strict=" + str(strict))
    print("HANDCRAFTED_OK cases=" + str(len(cases)) + " (lax+strict)")


def check_fuzz(models):
    p, np_ = ("p", 0), ("np", 0)
    rng = LCG(987654321)
    lax_sat = lax_unsat = str_sat = str_unsat = 0
    for i in range(120):
        f = rand_minc1(rng, 2, 2) if i < 70 else rand_mlne(rng, 2, 2)
        if i % 3 == 0:
            f = ("and", f, ("and", ("box", p), ("dia", np_)))
        for strict in (False, True):
            b = bf_sat_pt(f, models, strict)
            mod = sat_npspace(f, strict=strict, return_model=True)
            got = mod is not None
            if mod is not None:
                if not team_eval(mod[0], mod[1], (0,), f, strict):
                    raise AssertionError("Fuzz soundness fail strict=" + str(strict) + " f=" + str(f))
                if strict:
                    str_sat += 1
                else:
                    lax_sat += 1
            else:
                if strict:
                    str_unsat += 1
                else:
                    lax_unsat += 1
            if b and (not got):
                raise AssertionError("Fuzz completeness fail strict=" + str(strict) + " f=" + str(f))
    print(
        "FUZZ_OK n=120 lax=(" + str(lax_sat) + "S/" + str(lax_unsat) + "U)"
        + " strict=(" + str(str_sat) + "S/" + str(str_unsat) + "U)"
    )


def check_mutations(models):
    p, np_, q, nq = ("p", 0), ("np", 0), ("p", 1), ("np", 1)
    caught = 0

    # M1: omit ne(psi^D) from tau(phi <= psi) -> breaks Lemma 1 on T={w0(p,q), w1(np,q)} for (p <= q)!
    f1 = ("inc", p, q)
    tf1_bad = translate(f1, omit_ne_dual=True)
    R1, V1 = [[], []], [3, 2]  # w0: p=1,q=1; w1: p=0,q=1
    assert team_eval(R1, V1, (0, 1), f1, False) is False
    assert team_eval(R1, V1, (0, 1), tf1_bad, False) is True
    caught += 1

    # M2: drop M[o]==0 guard -> wrongly accepts dia(p) & box(p) & box(p <= np)!
    f2 = ("and", ("and", ("dia", p), ("box", p)), ("box", ("inc", p, np_)))
    assert sat_npspace(f2, strict=False) is False
    assert sat_npspace(f2, strict=False, bug_drop_m0_guard=True) is True
    caught += 1

    # M3: drop W_req depth check -> wrongly accepts box(ne(p & ne(np))) & dia(q)!
    f3 = ("and", ("box", ("ne", ("and", p, ("ne", np_)))), ("dia", q))
    assert sat_npspace(f3, strict=False) is False
    assert sat_npspace(f3, strict=False, bug_drop_wreq_check=True) is True
    caught += 1

    # M4: drop literal conflict check -> wrongly accepts p & np!
    f4 = ("and", p, np_)
    assert sat_npspace(f4, strict=False) is False
    assert sat_npspace(f4, strict=False, bug_drop_lit_conflict=True) is True
    caught += 1

    # M5: drop dia(p | np) in Lemma 2 -> box(p & np) is pointed-sat (via R[r]=empty) though p & np is NOT ne-sat!
    f5 = ("and", p, np_)
    assert bf_sat_ne(f5, models, False) is False
    assert sat_npspace(("box", f5), strict=False) is True
    assert sat_npspace(("and", ("box", f5), ("dia", ("or", p, np_))), strict=False) is False
    caught += 1

    # M6: allow lax dia/or sharing in strict mode -> wrongly accepts dia(p <= np) under strict semantics!
    f6 = ("dia", ("inc", p, np_))
    assert sat_npspace(f6, strict=True) is False
    assert sat_npspace(f6, strict=True, bug_allow_lax_or_in_strict=True) is True
    caught += 1

    # M7: strict vs lax disjunction separator on 3-world team (w0=p&q, w1=p&nq, w2=np&q)
    # (p & (q <= nq)) | (q & (p <= np)) is TRUE in lax ({w0,w1} U {w0,w2}), FALSE in strict!
    f7 = ("or", ("and", p, ("inc", q, nq)), ("and", q, ("inc", p, np_)))
    R7, V7 = [[], [], []], [3, 1, 2]
    assert team_eval(R7, V7, (0, 1, 2), f7, False) is True
    assert team_eval(R7, V7, (0, 1, 2), f7, True) is False
    caught += 1

    assert caught == 7
    print("MUTATION_TESTS_OK caught=" + str(caught) + "/7")


def main():
    ast_self_audit()
    print("AST_SELF_AUDIT_OK")
    models = enum_models_upto2(2)
    print("MODELS_ENUMERATED count=" + str(len(models)))
    check_lemma1(models)
    check_lemma2(models)
    check_handcrafted()
    check_fuzz(models)
    check_mutations(models)
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
