"""Independent pure-integer verifier for Brunet & Pous (MFCS 2016, LIPIcs 58:22).

Scope: targets/brunet-pous-mfcs2016-nka-literate/PROOF.md (Question 1, p. 22:12).
Verifies (pure integer/symbolic, stdlib {ast, signal} only, zero float/div/pow):
  1. SUITE1_ORBIT_PHI: finite-orbit stabilizer-sum encoding phi(r_i) across
     6 orbits (k=0, k=1, k=2 id, k=2 S_2, k=3 C_3, k=3 S_3): exact freshness
     preservation FV(phi(e)) == FV(e), equivariance mod (6a)+ACI under H_i,
     witness independence, odd-perm negative control for C_3, and push().
  2. SUITE2_AL_DECODE_DISJOINT: exact FinPerm(B)-canonicalized AL_O and atomic
     AL evaluators, Theorem 3 block decoder dec(AL(phi(e))) == AL_O(e),
     pairwise disjointness across distinct classes, nu(a.a^3) vs (nu a.a)^3
     and malformed-block negative controls, AL_O axioms (5b)/(6a)/(6e), and
     failure of nu a.(R.S) <= (nu a.R).(nu a.S) in AL_O.
  3. SUITE3_RIGIDIFY: Lemma 3 expand/collapse mod H_i, exact equality
     AL_{O_rig}(expand(e)) == q^{-1}(AL_O(e)) (incl. nested nu), incomplete
     stabilizer-sum negative controls, and collapse(expand(e)) reduction.
  4. SUITE4_CANON_SCOPES: Lemma 5 Claim 5B canon_scopes total order
     (first_idx, pos), least fixed point close, nesting depth, disjoint
     maximal-depth spans, build_canon_expr idempotence, reverse-pos negative
     control, and non-rigid ambiguity check.
  5. SUITE5_ATOMS_AND_STRIP: Theorem 2 support-refined Boolean atoms G_j & L_S,
     exact strip_k(AL_{O_rig}(e)) == AL_{O'_rig}(e'), sigma recovery, and
     Lemma 4 signature-expansion identity over bounded regular languages.
  6. SUITE6_EXTRACT_AND_LEMMA1: extract normalization vs AL_O equality on
     0-containing expressions (incl. e.0 = 0, nu a.0 = 0, 0* = 1).
"""

import ast
import signal


def ast_audit(path):
    """Self-audit enforcing pure-integer, stdlib-minimal, no-CLI contract."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "signal"}
    forbidden_calls = {
        "pow", "eval", "exec", "compile", "input", "__import__",
        "float", "complex", "round",
    }
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden from-import: {node.module}")
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden true division operator '/'")
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden power operator '**'")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"forbidden float/complex literal: {node.value!r}")
        elif isinstance(node, ast.Attribute):
            if (
                isinstance(node.value, ast.Name)
                and node.value.id == "sys"
                and node.attr == "argv"
            ):
                raise AssertionError("forbidden sys.argv access")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in forbidden_calls, f"forbidden call: {node.func.id}"
                if node.func.id == "open":
                    assert len(node.args) >= 1
                    arg0 = node.args[0]
                    assert isinstance(arg0, ast.Name) and arg0.id in ("__file__", "path")
    return nodes


# ---------------------------------------------------------------------------
# Finite nominal orbits & group actions
# Orbits: 1=(k=0, id), 2=(k=1, id), 3=(k=2, id), 4=(k=2, S2),
#         5=(k=3, C3), 6=(k=3, S3).
# ---------------------------------------------------------------------------

ORBIT_SPEC = {
    1: (0, ((),)),
    2: (1, ((0,),)),
    3: (2, ((0, 1),)),
    4: (2, ((0, 1), (1, 0))),
    5: (3, ((0, 1, 2), (1, 2, 0), (2, 0, 1))),
    6: (3, ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0))),
}


def canon_lit_letter(orbit_id, args, spec=ORBIT_SPEC):
    """Canonical representative of [(orbit_id, args)]_{H_i}."""
    k, stab = spec[orbit_id]
    assert len(args) == k and len(set(args)) == k
    best = min(tuple(args[p] for p in perm) for perm in stab)
    return (orbit_id, best)


def apply_perm_atom(atom, perm):
    return perm.get(atom, atom)


def apply_perm_tuple(tup, perm):
    return tuple(apply_perm_atom(a, perm) for a in tup)


def compose_perm(p1, p2):
    """Composition p1 o p2 as finite-support dict."""
    keys = set(p1.keys()) | set(p2.keys())
    out = {}
    for k in keys:
        v = p1.get(p2.get(k, k), p2.get(k, k))
        if v != k:
            out[k] = v
    return out


def swap_perm(a, b):
    if a == b:
        return {}
    return {a: b, b: a}


def fresh_atom(avoid):
    n = 0
    while n in avoid:
        n += 1
    return n


# ---------------------------------------------------------------------------
# Clean expressions:
#   ("0",), ("1",), ("var", a), ("lit", orbit_id, args_tuple),
#   ("rig", orbit_id, args_tuple), ("+", e1, e2), (".", e1, e2),
#   ("*", e1), ("nu", a, e1), ("perm", perm_items, e1) [for Lemma 1 push()]
# ---------------------------------------------------------------------------

def e_zero():
    return ("0",)


def e_one():
    return ("1",)


def e_var(a):
    return ("var", a)


def e_lit(oid, args):
    return ("lit", oid, tuple(args))


def e_rig(oid, args):
    return ("rig", oid, tuple(args))


def e_add(a, b):
    return ("+", a, b)


def e_sum(items):
    assert len(items) >= 1
    acc = items[0]
    for it in items[1:]:
        acc = e_add(acc, it)
    return acc


def e_mul(a, b):
    return (".", a, b)


def e_prod(items):
    if not items:
        return e_one()
    acc = items[0]
    for it in items[1:]:
        acc = e_mul(acc, it)
    return acc


def e_star(a):
    return ("*", a)


def e_nu(a, body):
    return ("nu", a, body)


def e_perm(perm_dict, body):
    items = tuple(sorted((k, v) for k, v in perm_dict.items() if k != v))
    return ("perm", items, body)


def expr_fv(e, spec=ORBIT_SPEC):
    tag = e[0]
    if tag in ("0", "1"):
        return frozenset()
    if tag == "var":
        return frozenset((e[1],))
    if tag in ("lit", "rig"):
        return frozenset(e[2])
    if tag in ("+", "."):
        return expr_fv(e[1], spec) | expr_fv(e[2], spec)
    if tag == "*":
        return expr_fv(e[1], spec)
    if tag == "nu":
        return expr_fv(e[2], spec) - frozenset((e[1],))
    if tag == "perm":
        pm = dict(e[1])
        return frozenset(apply_perm_atom(a, pm) for a in expr_fv(e[2], spec))
    raise AssertionError(f"unknown tag: {tag}")


def expr_perm(e, perm, spec=ORBIT_SPEC):
    """Meta-level permutation action pi & e."""
    tag = e[0]
    if tag in ("0", "1"):
        return e
    if tag == "var":
        return e_var(apply_perm_atom(e[1], perm))
    if tag == "lit":
        return e_lit(e[1], apply_perm_tuple(e[2], perm))
    if tag == "rig":
        return e_rig(e[1], apply_perm_tuple(e[2], perm))
    if tag in ("+", "."):
        return (tag, expr_perm(e[1], perm, spec), expr_perm(e[2], perm, spec))
    if tag == "*":
        return e_star(expr_perm(e[1], perm, spec))
    if tag == "nu":
        return e_nu(apply_perm_atom(e[1], perm), expr_perm(e[2], perm, spec))
    raise AssertionError(f"unexpected tag in expr_perm: {tag}")


def push_perm(e, spec=ORBIT_SPEC):
    """Lemma 1 push(): eliminate explicit <pi> constructors."""
    tag = e[0]
    if tag in ("0", "1", "var", "lit", "rig"):
        return e
    if tag in ("+", "."):
        return (tag, push_perm(e[1], spec), push_perm(e[2], spec))
    if tag == "*":
        return e_star(push_perm(e[1], spec))
    if tag == "nu":
        return e_nu(e[1], push_perm(e[2], spec))
    if tag == "perm":
        return expr_perm(push_perm(e[2], spec), dict(e[1]), spec)
    raise AssertionError(f"unknown tag in push_perm: {tag}")


def flatten_add(e):
    if e[0] == "+":
        return flatten_add(e[1]) + flatten_add(e[2])
    return (e,)


def alpha_canon(e, env=None, next_b=0):
    """Canonical representation modulo (6a) bound renaming and +-ACI."""
    if env is None:
        env = {}
    tag = e[0]
    if tag in ("0", "1"):
        return (tag,)
    if tag == "var":
        a = e[1]
        return ("var", env[a]) if a in env else ("var", ("F", a))
    if tag == "lit":
        mapped = tuple(env[a] if a in env else ("F", a) for a in e[2])
        _, stab = ORBIT_SPEC[e[1]]
        best = min(tuple(mapped[p] for p in perm) for perm in stab)
        return ("lit", e[1], best)
    if tag == "rig":
        return ("rig", e[1], tuple(env[a] if a in env else ("F", a) for a in e[2]))
    if tag == "+":
        terms = frozenset(alpha_canon(t, env, next_b) for t in flatten_add(e))
        if len(terms) == 1:
            return next(iter(terms))
        return ("+", tuple(sorted(terms, key=repr)))
    if tag == ".":
        return (".", alpha_canon(e[1], env, next_b), alpha_canon(e[2], env, next_b))
    if tag == "*":
        return ("*", alpha_canon(e[1], env, next_b))
    if tag == "nu":
        new_env = dict(env)
        new_env[e[1]] = ("B", next_b)
        return ("nu", next_b, alpha_canon(e[2], new_env, next_b + 1))
    raise AssertionError(f"unknown tag in alpha_canon: {tag}")


def phi_rep(oid, rep_args, spec=ORBIT_SPEC):
    """Stabilizer-sum delimiter encoding phi(r_i) from Theorem 3."""
    k, stab = spec[oid]
    assert len(rep_args) == k and len(set(rep_args)) == k
    d = fresh_atom(set(rep_args))
    if k == 0:
        return e_nu(d, e_prod([e_var(d)] * (oid + 2)))
    summands = []
    for perm in stab:
        factors = [e_var(d)] * (oid + 2)
        for idx in perm:
            factors.append(e_var(rep_args[idx]))
            factors.append(e_var(d))
        summands.append(e_nu(d, e_prod(factors)))
    return e_sum(summands)


def witness_perm(rep_args, target_args):
    """Construct FinPerm mapping rep_args[t] -> target_args[t]."""
    assert len(rep_args) == len(target_args)
    assert len(set(rep_args)) == len(rep_args)
    assert len(set(target_args)) == len(target_args)
    # Build bijection on rep_args U target_args
    src = list(rep_args)
    dst = list(target_args)
    pm = {}
    for a, b in zip(src, dst):
        pm[a] = b
    used_src = set(src)
    used_dst = set(dst)
    left_src = sorted(used_dst - used_src)
    left_dst = sorted(used_src - used_dst)
    for a, b in zip(left_src, left_dst):
        pm[a] = b
    return {k: v for k, v in pm.items() if k != v}


def phi_encode(e, spec=ORBIT_SPEC):
    """Homomorphic encoding phi: NKAnmpu[O] -> NKAnspu."""
    tag = e[0]
    if tag in ("0", "1"):
        return e
    if tag == "lit":
        oid, args = e[1], e[2]
        k, _ = spec[oid]
        assert len(args) == k and len(set(args)) == k
        rep = tuple(range(k))
        wp = witness_perm(rep, args)
        return expr_perm(phi_rep(oid, rep, spec), wp, spec)
    if tag in ("+", "."):
        return (tag, phi_encode(e[1], spec), phi_encode(e[2], spec))
    if tag == "*":
        return e_star(phi_encode(e[1], spec))
    if tag == "nu":
        return e_nu(e[1], phi_encode(e[2], spec))
    raise AssertionError(f"unexpected tag in phi_encode: {tag}")


def expand_rig(e, spec=ORBIT_SPEC):
    """Lemma 3 expand(): literate expression -> rigid expression."""
    tag = e[0]
    if tag in ("0", "1"):
        return e
    if tag == "lit":
        oid, args = e[1], e[2]
        _, stab = spec[oid]
        summands = [e_rig(oid, tuple(args[p] for p in perm)) for perm in stab]
        return e_sum(summands)
    if tag in ("+", "."):
        return (tag, expand_rig(e[1], spec), expand_rig(e[2], spec))
    if tag == "*":
        return e_star(expand_rig(e[1], spec))
    if tag == "nu":
        return e_nu(e[1], expand_rig(e[2], spec))
    raise AssertionError(f"unexpected tag in expand_rig: {tag}")


def collapse_rig(e, spec=ORBIT_SPEC):
    """Lemma 3 collapse(): rigid expression -> literate expression."""
    tag = e[0]
    if tag in ("0", "1"):
        return e
    if tag == "rig":
        oid, args = canon_lit_letter(e[1], e[2], spec)
        return e_lit(oid, args)
    if tag in ("+", "."):
        return (tag, collapse_rig(e[1], spec), collapse_rig(e[2], spec))
    if tag == "*":
        return e_star(collapse_rig(e[1], spec))
    if tag == "nu":
        return e_nu(e[1], collapse_rig(e[2], spec))
    raise AssertionError(f"unexpected tag in collapse_rig: {tag}")


def extract_zero(e):
    """Definition 14 / Lemma 1 confluent extract() normalizing 0."""
    tag = e[0]
    if tag in ("0", "1", "var", "lit", "rig"):
        return e
    if tag == "+":
        l = extract_zero(e[1])
        r = extract_zero(e[2])
        if l[0] == "0":
            return r
        if r[0] == "0":
            return l
        return e_add(l, r)
    if tag == ".":
        l = extract_zero(e[1])
        r = extract_zero(e[2])
        if l[0] == "0" or r[0] == "0":
            return e_zero()
        if l[0] == "1":
            return r
        if r[0] == "1":
            return l
        return e_mul(l, r)
    if tag == "*":
        b = extract_zero(e[1])
        if b[0] == "0" or b[0] == "1":
            return e_one()
        return e_star(b)
    if tag == "nu":
        b = extract_zero(e[2])
        if b[0] == "0":
            return e_zero()
        if b[0] == "1":
            return e_one()
        return e_nu(e[1], b)
    raise AssertionError(f"unexpected tag in extract_zero: {tag}")


# ---------------------------------------------------------------------------
# Exact FinPerm(B)-canonicalized AL_O / AL_{O_rig} / AL evaluators
# Semantic atoms: (0, idx) in A (expression vars), (1, idx) in B (bound).
# Words are tuples of symbols (for atomic AL) or letters (oid, tuple_of_satoms).
# Canonical B-numbering: first appearance in the word maps to (1,0), (1,1), ...
# ---------------------------------------------------------------------------

def sym_fv(sym, mode):
    if mode == "atom":
        return (sym,)
    return sym[1]


def _canon_b_only(w, mode):
    """First-appearance canonical renumbering of B-atoms."""
    bmap = {}
    nxt = 0
    if mode == "atom":
        out = []
        for s in w:
            if s[0] == 1:
                if s[1] not in bmap:
                    bmap[s[1]] = nxt
                    nxt += 1
                out.append((1, bmap[s[1]]))
            else:
                out.append(s)
        return tuple(out)
    out = []
    for oid, args in w:
        na = []
        for s in args:
            if s[0] == 1:
                if s[1] not in bmap:
                    bmap[s[1]] = nxt
                    nxt += 1
                na.append((1, bmap[s[1]]))
            else:
                na.append(s)
        out.append((oid, tuple(na)))
    return tuple(out)


def canon_word(w, mode, spec=ORBIT_SPEC):
    """Unique representative modulo FinPerm(B) (and per-letter H_i for mode='lit')."""
    if mode != "lit":
        return _canon_b_only(w, mode)
    # Enumerate all H_i representative choices so symmetric letters with shared
    # B-atoms (e.g. (r_4(b0,b1), r_2(b0)) ~ (r_4(b0,b1), r_2(b1))) share one key.
    choices = [()]
    for oid, args in w:
        _, stab = spec[oid]
        nxt = []
        for pref in choices:
            for perm in stab:
                nxt.append(pref + ((oid, tuple(args[p] for p in perm)),))
        choices = nxt
    return min(_canon_b_only(cw, "lit") for cw in choices)


def max_b_count(w, mode):
    """For a canonical word w, returns 1 + max B-index (or 0 if no B-atoms)."""
    mx = -1
    for sym in w:
        for s in sym_fv(sym, mode):
            if s[0] == 1 and s[1] > mx:
                mx = s[1]
    return mx + 1


def shift_b(w, offset, mode):
    if offset == 0:
        return w
    if mode == "atom":
        return tuple((1, s[1] + offset) if s[0] == 1 else s for s in w)
    out = []
    for oid, args in w:
        out.append((oid, tuple((1, s[1] + offset) if s[0] == 1 else s for s in args)))
    return tuple(out)


def word_has_a(w, a, mode):
    target = (0, a)
    for sym in w:
        if target in sym_fv(sym, mode):
            return True
    return False


def word_subst_a_to_b(w, a, b_idx, mode):
    target = (0, a)
    repl = (1, b_idx)
    if mode == "atom":
        return tuple(repl if s == target else s for s in w)
    out = []
    for oid, args in w:
        out.append((oid, tuple(repl if s == target else s for s in args)))
    return tuple(out)


def al_prod(lang1, lang2, max_len, mode):
    """Exact FinPerm(B)-orbit product up to max_len."""
    res = set()
    for u in lang1:
        lu = len(u)
        off = max_b_count(u, mode)
        for v in lang2:
            if lu + len(v) <= max_len:
                res.add(canon_word(u + shift_b(v, off, mode), mode))
    return res


def al_star(lang, max_len, mode):
    """Exact FinPerm(B)-orbit Kleene star up to max_len."""
    res = {()}
    cur = {()}
    nonempty = {w for w in lang if len(w) > 0}
    while cur:
        nxt = al_prod(cur, nonempty, max_len, mode) - res
        res |= nxt
        cur = nxt
    return res


def al_nu(a, lang, mode):
    """Exact FinPerm(B)-orbit restriction nu a. lang."""
    res = set()
    for w in lang:
        if word_has_a(w, a, mode):
            b_idx = max_b_count(w, mode)
            res.add(canon_word(word_subst_a_to_b(w, a, b_idx, mode), mode))
        else:
            res.add(w)
    return res


def eval_al(e, max_len, mode, spec=ORBIT_SPEC):
    """Evaluate e in AL (mode='atom'), AL_O (mode='lit'), or AL_{O_rig} (mode='rig')."""
    tag = e[0]
    if tag == "0":
        return set()
    if tag == "1":
        return {()}
    if tag == "var":
        assert mode == "atom"
        return {((0, e[1]),)} if max_len >= 1 else set()
    if tag == "lit":
        assert mode == "lit"
        if max_len < 1:
            return set()
        sat = tuple((0, a) for a in e[2])
        return {(canon_lit_letter(e[1], sat, spec),)}
    if tag == "rig":
        assert mode == "rig"
        if max_len < 1:
            return set()
        sat = tuple((0, a) for a in e[2])
        return {((e[1], sat),)}
    if tag == "+":
        return eval_al(e[1], max_len, mode, spec) | eval_al(e[2], max_len, mode, spec)
    if tag == ".":
        return al_prod(
            eval_al(e[1], max_len, mode, spec),
            eval_al(e[2], max_len, mode, spec),
            max_len,
            mode,
        )
    if tag == "*":
        return al_star(eval_al(e[1], max_len, mode, spec), max_len, mode)
    if tag == "nu":
        return al_nu(e[1], eval_al(e[2], max_len, mode, spec), mode)
    raise AssertionError(f"unexpected tag in eval_al: {tag}")


def dec_atomic_word(w, spec=ORBIT_SPEC):
    """Theorem 3 left-to-right partial block decoder dec: (A U B)* -> (O^{A U B})*."""
    n = len(w)
    p = 0
    used_d = set()
    used_u = set()
    out = []
    while p < n:
        delta = w[p]
        if delta[0] != 1 or delta in used_d or delta in used_u:
            return None
        r = 1
        while p + r < n and w[p + r] == delta:
            r += 1
        oid = r - 2
        if oid not in spec:
            return None
        k, _ = spec[oid]
        p += r
        if k == 0:
            out.append((oid, ()))
            used_d.add(delta)
        else:
            if p + 2 * k > n:
                return None
            args = []
            seen_args = set()
            for t in range(k):
                u_t = w[p + 2 * t]
                sep = w[p + 2 * t + 1]
                if sep != delta:
                    return None
                if u_t == delta or u_t in used_d or u_t in seen_args:
                    return None
                seen_args.add(u_t)
                args.append(u_t)
            out.append(canon_lit_letter(oid, tuple(args), spec))
            used_d.add(delta)
            used_u.update(seen_args)
            p += 2 * k
    return canon_word(tuple(out), "lit")


def dec_atomic_lang(lang, spec=ORBIT_SPEC):
    out = set()
    for w in lang:
        dw = dec_atomic_word(w, spec)
        assert dw is not None, f"dec failed on {w}"
        out.add(dw)
    return out


def q_preimage(lit_lang, spec=ORBIT_SPEC):
    """Lemma 3 exact preimage q^{-1}(A) for a literate canonical language A."""
    res = set()
    for w in lit_lang:
        partials = [()]
        for oid, args in w:
            _, stab = spec[oid]
            nxt = []
            for pref in partials:
                for perm in stab:
                    nxt.append(pref + ((oid, tuple(args[p] for p in perm)),))
            partials = nxt
        for rw in partials:
            res.add(canon_word(rw, "rig"))
    return res


def q_project(rig_lang, spec=ORBIT_SPEC):
    """Lemma 3 projection q(A) from rigid canonical language to literate."""
    res = set()
    for w in rig_lang:
        lw = tuple(canon_lit_letter(oid, args, spec) for oid, args in w)
        res.add(canon_word(lw, "lit"))
    return res


# ---------------------------------------------------------------------------
# Suite 1: Stabilizer-sum encoding phi(r_i), equivariance, freshness, push()
# ---------------------------------------------------------------------------

def suite1_orbit_phi():
    eqv_checks = 0
    fresh_checks = 0
    wit_checks = 0

    for oid, (k, stab) in ORBIT_SPEC.items():
        rep = tuple(range(k))
        pr = phi_rep(oid, rep)
        # Freshness on representative: FV(phi(r_i)) == support(r_i)
        assert expr_fv(pr) == frozenset(rep)
        fresh_checks += 1

        # Stabilizer invariance mod (6a)+ACI, including perms colliding with d
        d_atom = fresh_atom(set(rep))
        for perm in stab:
            pm = {t: perm[t] for t in range(k) if perm[t] != t}
            assert alpha_canon(expr_perm(pr, pm)) == alpha_canon(pr)
            eqv_checks += 1
            if k >= 1:
                # Also swap d_atom with rep[0] after applying stabilizer element
                pm_d = compose_perm(swap_perm(d_atom, rep[0]), pm)
                # Verify (tau o swap) acts via phi equivariance:
                swapped_l = e_lit(oid, apply_perm_tuple(rep, pm_d))
                assert alpha_canon(expr_perm(pr, pm_d)) == alpha_canon(phi_encode(swapped_l))
                eqv_checks += 1

        # Witness independence: two distinct witnesses for the same letter
        if k >= 1:
            target = tuple(10 + t * 2 for t in range(k))
            w1 = witness_perm(rep, target)
            for perm in stab:
                alt_target = tuple(target[p] for p in perm)
                w2 = witness_perm(rep, alt_target)
                assert alpha_canon(expr_perm(pr, w1)) == alpha_canon(expr_perm(pr, w2))
                wit_checks += 1

        # General equivariance pi & phi(l) == phi(pi(l)) on concrete targets
        if k >= 1:
            targs = tuple(20 + t for t in range(k))
            l_expr = e_lit(oid, targs)
            pi = swap_perm(targs[0], 99)
            if k >= 2:
                pi = compose_perm(pi, swap_perm(targs[1], targs[0]))
            lhs = expr_perm(phi_encode(l_expr), pi)
            rhs = phi_encode(expr_perm(l_expr, pi))
            assert alpha_canon(lhs) == alpha_canon(rhs)
            eqv_checks += 1

    # Negative control for C_3 (oid=5): odd transposition (0, 1) is NOT in H_5
    rep3 = (0, 1, 2)
    pr_c3 = phi_rep(5, rep3)
    assert alpha_canon(expr_perm(pr_c3, swap_perm(0, 1))) != alpha_canon(pr_c3)
    # Positive contrast for S_3 (oid=6): odd transposition (0, 1) IS in H_6
    pr_s3 = phi_rep(6, rep3)
    assert alpha_canon(expr_perm(pr_s3, swap_perm(0, 1))) == alpha_canon(pr_s3)

    # Freshness preservation a # e <=> a # phi(e) on compound expressions
    samples = [
        e_one(),
        e_lit(1, ()),
        e_nu(0, e_mul(e_lit(3, (0, 1)), e_star(e_lit(4, (1, 2))))),
        e_add(e_nu(1, e_lit(5, (0, 1, 2))), e_lit(6, (3, 4, 5))),
        e_nu(2, e_prod([e_lit(1, ()), e_lit(2, (2,)), e_lit(3, (2, 0))])),
    ]
    for expr in samples:
        ph = phi_encode(expr)
        assert expr_fv(ph) == expr_fv(expr)
        fresh_checks += 1

    # Lemma 1 push() check: explicit permutations commute with nu and compose
    p1 = swap_perm(0, 1)
    p2 = swap_perm(1, 2)
    ep = e_perm(p1, e_perm(p2, e_nu(0, e_mul(e_lit(3, (0, 1)), e_lit(2, (2,))))))
    pushed = push_perm(ep)
    expected = expr_perm(e_nu(0, e_mul(e_lit(3, (0, 1)), e_lit(2, (2,)))), compose_perm(p1, p2))
    assert alpha_canon(pushed) == alpha_canon(expected)
    assert expr_fv(pushed) == expr_fv(ep)

    return (
        f"SUITE1_ORBIT_PHI=PASS eqv={eqv_checks} fresh={fresh_checks} "
        f"wit={wit_checks} c3_neg=OK push=OK"
    )


# ---------------------------------------------------------------------------
# Suite 2: AL / AL_O exactness, dec(AL(phi(e))) == AL_O(e), disjointness
# ---------------------------------------------------------------------------

def suite2_al_decode_disjoint():
    # (expr, max_len_lit, max_len_atom)
    cases = [
        (e_one(), 2, 10),
        (e_lit(1, ()), 2, 6),
        (e_mul(e_lit(1, ()), e_lit(1, ())), 2, 6),
        (e_mul(e_lit(1, ()), e_lit(2, (0,))), 2, 9),
        (e_star(e_lit(1, ())), 2, 6),
        (e_lit(2, (0,)), 2, 8),
        (e_nu(0, e_lit(2, (0,))), 2, 8),
        (e_mul(e_nu(0, e_lit(2, (0,))), e_nu(0, e_lit(2, (0,)))), 2, 12),
        (e_nu(0, e_mul(e_lit(2, (0,)), e_lit(2, (0,)))), 2, 12),
        (e_lit(3, (0, 1)), 1, 9),
        (e_lit(3, (1, 0)), 1, 9),
        (e_lit(4, (0, 1)), 1, 10),
        (e_lit(4, (1, 0)), 1, 10),
        (e_lit(5, (0, 1, 2)), 1, 13),
        (e_lit(5, (1, 2, 0)), 1, 13),
        (e_lit(5, (1, 0, 2)), 1, 13),
        (e_lit(6, (2, 0, 1)), 1, 14),
        (e_nu(0, e_mul(e_lit(3, (0, 1)), e_nu(1, e_lit(3, (1, 0))))), 2, 18),
        (e_nu(0, e_nu(1, e_mul(e_lit(4, (0, 1)), e_lit(2, (0,))))), 2, 16),
    ]

    lit_langs = []
    atom_langs = []
    for expr, ml_lit, ml_at in cases:
        lo = eval_al(expr, ml_lit, "lit")
        la = eval_al(phi_encode(expr), ml_at, "atom")
        assert len(lo) >= 1 and len(la) >= 1
        assert dec_atomic_lang(la) == lo
        lit_langs.append(lo)
        atom_langs.append(la)

    # Check exact equivalence: AL(phi(e_p)) == AL(phi(e_q)) <=> AL_O(e_p) == AL_O(e_q)
    # and disjointness whenever AL_O sets are disjoint.
    eq_pairs = 0
    disj_pairs = 0
    for i in range(len(cases)):
        for j in range(i + 1, len(cases)):
            lo_eq = lit_langs[i] == lit_langs[j]
            la_eq = atom_langs[i] == atom_langs[j]
            assert lo_eq == la_eq
            if lo_eq:
                eq_pairs += 1
            if lit_langs[i].isdisjoint(lit_langs[j]):
                assert atom_langs[i].isdisjoint(atom_langs[j])
                disj_pairs += 1

    # Explicitly confirm expected symmetry/asymmetry witnesses
    # 9: r3(0,1) vs 10: r3(1,0) disjoint
    assert lit_langs[9].isdisjoint(lit_langs[10])
    # 11: r4(0,1) == 12: r4(1,0)
    assert lit_langs[11] == lit_langs[12] and atom_langs[11] == atom_langs[12]
    # 13: r5(0,1,2) == 14: r5(1,2,0) (C3) vs 15: r5(1,0,2) (odd, disjoint)
    assert lit_langs[13] == lit_langs[14] and lit_langs[13].isdisjoint(lit_langs[15])
    # 7: (nu a. r2(a))^2 vs 8: nu a. (r2(a)^2) disjoint (Q2 remark: fails in AL_O)
    assert lit_langs[7].isdisjoint(lit_langs[8]) and atom_langs[7].isdisjoint(atom_langs[8])

    # nu a. a^3 vs (nu a. a)^3: disjoint, former decodes to r_1, latter rejected
    l_nu_a3 = eval_al(e_nu(0, e_prod([e_var(0), e_var(0), e_var(0)])), 4, "atom")
    l_nua_3 = eval_al(e_prod([e_nu(0, e_var(0))] * 3), 4, "atom")
    assert l_nu_a3.isdisjoint(l_nua_3)
    assert dec_atomic_lang(l_nu_a3) == {((1, ()),)}
    for w in l_nua_3:
        assert dec_atomic_word(w) is None

    # Negative controls rejected by dec_atomic_word
    bad_words = [
        ((1, 0), (1, 0), (1, 0), (1, 0), (1, 0), (1, 0)),  # reused delimiter d^3 d^3
        ((1, 0), (1, 0), (1, 0), (1, 0), (1, 0), (1, 0), (1, 0)),  # run len 7
        ((1, 0), (1, 0)),  # run len 2 (oid=0 invalid)
        (((1, 0),) * 9),  # run len 9 (oid=7 invalid)
        (((0, 0),) * 3),  # free A-atom delimiter
        (((1, 0),) * 4) + ((1, 0), (1, 0)),  # arg == delimiter
        (((1, 0),) * 4) + ((0, 0), (1, 1)),  # wrong separator
        (((1, 0),) * 5) + ((0, 0), (1, 0), (0, 0), (1, 0)),  # duplicate arg
        (((1, 0),) * 3) + ((0, 0),),  # trailing junk
    ]
    for bw in bad_words:
        assert dec_atomic_word(bw) is None, f"expected reject: {bw}"

    # Proposition 1 AL_O axiom checks: (5b), (6a), (6e)
    e_a = e_lit(3, (0, 1))
    e_b = e_lit(4, (1, 2))
    # (5b) additivity and commutativity of nu
    assert eval_al(e_nu(1, e_add(e_a, e_b)), 2, "lit") == eval_al(
        e_add(e_nu(1, e_a), e_nu(1, e_b)), 2, "lit"
    )
    assert eval_al(e_nu(0, e_nu(1, e_mul(e_a, e_b))), 2, "lit") == eval_al(
        e_nu(1, e_nu(0, e_mul(e_a, e_b))), 2, "lit"
    )
    # (6a) alpha-conversion: 5 # e_a => nu 0. e_a == nu 5. ((5 0) & e_a)
    assert 5 not in expr_fv(e_a)
    assert eval_al(e_nu(0, e_a), 2, "lit") == eval_al(
        e_nu(5, expr_perm(e_a, swap_perm(5, 0))), 2, "lit"
    )
    # (6e) freshness and extrusion: 2 # e_a
    assert 2 not in expr_fv(e_a)
    assert eval_al(e_nu(2, e_a), 2, "lit") == eval_al(e_a, 2, "lit")
    assert eval_al(e_mul(e_nu(2, e_b), e_a), 2, "lit") == eval_al(
        e_nu(2, e_mul(e_b, e_a)), 2, "lit"
    )
    assert eval_al(e_mul(e_a, e_nu(2, e_b)), 2, "lit") == eval_al(
        e_nu(2, e_mul(e_a, e_b)), 2, "lit"
    )

    return (
        f"SUITE2_AL_DECODE_DISJOINT=PASS cases={len(cases)} eq_pairs={eq_pairs} "
        f"disj_pairs={disj_pairs} bad_dec={len(bad_words)} axioms=OK"
    )


# ---------------------------------------------------------------------------
# Suite 3: Lemma 3 rigidification expand / collapse
# ---------------------------------------------------------------------------

def suite3_rigidify():
    samples = [
        (e_lit(1, ()), 2),
        (e_lit(2, (0,)), 2),
        (e_lit(3, (0, 1)), 2),
        (e_lit(4, (0, 1)), 2),
        (e_lit(5, (0, 1, 2)), 1),
        (e_lit(6, (0, 1, 2)), 1),
        (e_nu(0, e_mul(e_lit(4, (0, 1)), e_lit(5, (0, 1, 2)))), 2),
        (e_nu(0, e_mul(e_lit(5, (0, 1, 2)), e_lit(2, (0,)))), 2),
        (e_nu(0, e_nu(1, e_lit(4, (0, 1)))), 2),
        (e_mul(e_nu(0, e_lit(4, (0, 1))), e_nu(1, e_lit(4, (1, 0)))), 2),
        (e_star(e_lit(4, (0, 1))), 2),
        # Also test nu x. A where x is NOT free in some summands
        (e_nu(0, e_add(e_lit(4, (0, 1)), e_lit(1, ()))), 2),
    ]
    checked = 0
    for expr, ml in samples:
        lit_l = eval_al(expr, ml, "lit")
        rig_e = expand_rig(expr)
        rig_l = eval_al(rig_e, ml, "rig")
        pre = q_preimage(lit_l)
        assert rig_l == pre, f"mismatch on {expr}"
        assert q_project(rig_l) == lit_l
        # collapse(expand(e)) matches e modulo +-idempotence and semantically
        col = collapse_rig(rig_e)
        assert alpha_canon(col) == alpha_canon(expr)
        assert eval_al(col, ml, "lit") == lit_l
        checked += 1

    # Negative controls: dropping any element from H_i breaks q^{-1}(AL_O(e))
    partial_c3 = e_sum([
        e_rig(5, (0, 1, 2)),
        e_rig(5, (1, 2, 0)),
    ])
    assert eval_al(partial_c3, 1, "rig") != q_preimage(eval_al(e_lit(5, (0, 1, 2)), 1, "lit"))
    partial_s3 = e_sum([
        e_rig(6, (0, 1, 2)),
        e_rig(6, (1, 2, 0)),
        e_rig(6, (2, 0, 1)),
    ])
    assert eval_al(partial_s3, 1, "rig") != q_preimage(eval_al(e_lit(6, (0, 1, 2)), 1, "lit"))

    # Equivalence reflection check: r4(0,1) and r4(1,0) expand to identical AL_{O_rig}
    assert eval_al(expand_rig(e_lit(4, (0, 1))), 1, "rig") == eval_al(
        expand_rig(e_lit(4, (1, 0))), 1, "rig"
    )
    # Asymmetric r3(0,1) and r3(1,0) expand to disjoint AL_{O_rig}
    assert eval_al(expand_rig(e_lit(3, (0, 1))), 1, "rig").isdisjoint(
        eval_al(expand_rig(e_lit(3, (1, 0))), 1, "rig")
    )

    return f"SUITE3_RIGIDIFY=PASS checked={checked} neg_stab=OK"


# ---------------------------------------------------------------------------
# Suite 4: Lemma 5 Claim 5B canon_scopes
# ---------------------------------------------------------------------------

def canon_scopes(w, use_pos=True):
    """Claim 5B exact scope computation on a rigid word w."""
    first = {}
    pos = {}
    last = {}
    for j, (_, args) in enumerate(w):
        for p_idx, sym in enumerate(args):
            if sym[0] == 1:
                b = sym[1]
                if b not in first:
                    first[b] = j
                    pos[b] = p_idx
                last[b] = j
    b_atoms = sorted(first.keys())
    if use_pos:
        keys = {b: (first[b], pos[b]) for b in b_atoms}
    else:
        # Wrong tie-break (reversing pos) for negative control
        keys = {b: (first[b], -pos[b]) for b in b_atoms}
    assert len(set(keys.values())) == len(b_atoms), "non-unique (first, pos) keys"
    order = sorted(b_atoms, key=lambda b: keys[b])
    rank = {b: idx for idx, b in enumerate(order)}

    close = {b: last[b] for b in b_atoms}
    changed = True
    while changed:
        changed = False
        for b in b_atoms:
            for g in b_atoms:
                if rank[b] < rank[g] and first[g] <= close[b] and close[g] > close[b]:
                    close[b] = close[g]
                    changed = True

    depth = {}
    for b in b_atoms:
        d = 1
        for a in b_atoms:
            if rank[a] < rank[b] and close[a] >= close[b]:
                d += 1
        depth[b] = d

    return order, first, last, close, depth


def build_canon_expr(w, f0_limit=100):
    """Reconstruct the unique canonically scoped nu-string for rigid word w.

    Stack variables are allocated at f0_limit + (depth - 1), disjoint from
    free A-atoms < f0_limit.
    """
    order, first, _, close, depth = canon_scopes(w)
    opens = {}
    closes = {}
    b_to_var = {}
    for b in order:
        opens.setdefault(first[b], []).append(b)
        closes.setdefault(close[b], []).append(b)
        b_to_var[b] = f0_limit + (depth[b] - 1)

    # Recursive interval builder over [lo, hi] for a list of letters
    def map_letter(j):
        oid, args = w[j]
        na = tuple(b_to_var[s[1]] if s[0] == 1 else s[1] for s in args)
        return e_rig(oid, na)

    n = len(w)
    stack = [[]]  # list of factor lists per open binder
    open_binders = []
    for j in range(n):
        for b in opens.get(j, ()):
            open_binders.append(b)
            stack.append([])
        stack[-1].append(map_letter(j))
        # Close binders ending at j in LIFO order
        ending = set(closes.get(j, ()))
        while open_binders and open_binders[-1] in ending:
            b = open_binders.pop()
            body = e_prod(stack.pop())
            stack[-1].append(e_nu(b_to_var[b], body))
    assert not open_binders and len(stack) == 1
    return e_prod(stack[0])


def suite4_canon_scopes():
    # Rich multi-atom rigid words covering simultaneous opens, crossing spans,
    # 3-way cascades, disjoint depth-K spans, mixed A/B, and k=0 letters.
    words = [
        # Simultaneous open in 3-ary letter (all 6 permutations of positions)
        ((6, ((1, 0), (1, 1), (1, 2))), (3, ((1, 0), (1, 2))), (2, ((1, 1),))),
        ((6, ((1, 0), (1, 1), (1, 2))), (2, ((1, 2),)), (2, ((1, 1),))),
        ((6, ((1, 0), (1, 1), (1, 2))), (2, ((1, 1),)), (2, ((1, 0),))),
        # Crossing lifetimes: b0 at 0,2; b1 at 1,3 => close(b0)=3
        ((2, ((1, 0),)), (2, ((1, 1),)), (2, ((1, 0),)), (2, ((1, 1),))),
        # 3-way cascade: b0 at 0,2; b1 at 1,4; b2 at 3,5 => all close at 5
        (
            (2, ((1, 0),)), (2, ((1, 1),)), (2, ((1, 0),)),
            (2, ((1, 2),)), (2, ((1, 1),)), (2, ((1, 2),)),
        ),
        # Two disjoint depth-2 spans nested inside one depth-1 span
        (
            (3, ((1, 0), (0, 0))),
            (2, ((1, 1),)), (1, ()), (2, ((1, 1),)),
            (2, ((1, 2),)), (2, ((1, 2),)),
            (2, ((1, 0),)),
        ),
        # Mixed A and B with k=0 letters interspersed
        ((1, ()), (3, ((0, 2), (1, 0))), (1, ()), (3, ((1, 0), (0, 3)))),
    ]

    checked = 0
    for raw_w in words:
        w = canon_word(raw_w, "rig")
        order, first, last, close, depth = canon_scopes(w)
        rank = {b: i for i, b in enumerate(order)}

        # Check well-nestedness: no crossing spans
        for a in order:
            for b in order:
                if rank[a] < rank[b]:
                    disjoint = close[a] < first[b]
                    nested = close[b] <= close[a]
                    assert disjoint or nested, f"crossing spans on {w}"

        # Check maximal-depth spans are pairwise disjoint, close==last, no inner opens
        if order:
            max_d = max(depth.values())
            max_atoms = [b for b in order if depth[b] == max_d]
            for b in max_atoms:
                assert close[b] == last[b]
                for g in order:
                    if g != b and first[b] <= first[g] <= last[b]:
                        # Only an enclosing binder g << b sharing first[b] may lie here.
                        assert rank[g] < rank[b] and first[g] == first[b] and close[g] >= close[b]
            for i in range(len(max_atoms)):
                for j in range(i + 1, len(max_atoms)):
                    a, b = max_atoms[i], max_atoms[j]
                    assert close[a] < first[b] or close[b] < first[a]

        # Reconstruct canonical expression and verify round-trip AL & idempotence
        ce = build_canon_expr(w)
        al_ce = eval_al(ce, len(w), "rig")
        assert al_ce == {w}, f"round-trip failed: {al_ce} vs {w}"
        w_rt = next(iter(al_ce))
        assert canon_scopes(w_rt) == (order, first, last, close, depth)
        checked += 1

    # Negative control: reversing pos breaks nesting on simultaneous-open word
    w_sim = ((3, ((1, 0), (1, 1))), (2, ((1, 0),)))
    ord_ok, _, _, cls_ok, dep_ok = canon_scopes(w_sim, use_pos=True)
    ord_bad, _, _, cls_bad, dep_bad = canon_scopes(w_sim, use_pos=False)
    assert ord_ok == [0, 1] and cls_ok == {0: 1, 1: 0} and dep_ok == {0: 1, 1: 2}
    assert ord_bad == [1, 0] and cls_bad == {0: 1, 1: 1} and dep_bad == {1: 1, 0: 2}

    # Negative control: non-rigid letter (S_2, oid=4) lacks unique pos across reps
    l_sym = (4, ((1, 0), (1, 1)))
    rep_a = (4, ((1, 0), (1, 1)))
    rep_b = (4, ((1, 1), (1, 0)))
    assert canon_lit_letter(l_sym[0], l_sym[1]) == canon_lit_letter(rep_b[0], rep_b[1])
    assert rep_a[1].index((1, 0)) != rep_b[1].index((1, 0))

    return f"SUITE4_CANON_SCOPES=PASS words={checked} neg_pos=OK nonrigid_ambig=OK"


# ---------------------------------------------------------------------------
# Suite 5: Theorem 2 support-refined Boolean atoms + strip_k + sigma + Lemma 4
# ---------------------------------------------------------------------------

def word_fv_all(w):
    fv = set()
    for _, args in w:
        fv.update(args)
    return frozenset(fv)


def eval_nu_free_gamma(e, max_len):
    """Ordinary regular language evaluation over rig letters (all atoms in A)."""
    res = eval_al(e, max_len, "rig")
    # Every atom in nu-free expression is in A
    for w in res:
        assert max_b_count(w, "rig") == 0
    return res


def strip_k_word(w, k_depth, f0, stack_vars, atom_list, fresh_oid_base):
    """Exact Theorem 2 strip_k on a single rigid canonical word w."""
    order, first, last, close, depth = canon_scopes(w)
    rank = {b: i for i, b in enumerate(order)}
    target_atoms = [b for b in order if depth[b] == k_depth]
    if not target_atoms:
        return w

    # Map span start -> (end, new_letter)
    repl = {}
    for g in target_atoms:
        assert close[g] == last[g]
        # Find enclosing chain of depths 1..k_depth-1
        chain = [
            a for a in order
            if rank[a] < rank[g] and close[a] >= last[g] and depth[a] < k_depth
        ]
        chain.sort(key=lambda a: depth[a])
        assert [depth[a] for a in chain] == list(range(1, k_depth))
        b_to_var = {g: stack_vars[k_depth - 1]}
        var_to_b = {stack_vars[k_depth - 1]: (1, g)}
        for r_idx, anc in enumerate(chain):
            b_to_var[anc] = stack_vars[r_idx]
            var_to_b[stack_vars[r_idx]] = (1, anc)

        sub = w[first[g]:last[g] + 1]
        u_letters = []
        for oid, args in sub:
            ua = []
            for s in args:
                if s[0] == 1:
                    if s[1] not in b_to_var:
                        return None
                    ua.append((0, b_to_var[s[1]]))
                else:
                    if s[1] not in f0:
                        return None
                    ua.append(s)
            u_letters.append((oid, tuple(ua)))
        u_word = tuple(u_letters)

        hits = [j for j, (gj, _) in enumerate(atom_list) if u_word in gj]
        if len(hits) != 1:
            return None
        j = hits[0]
        _, sj_rest = atom_list[j]
        v_args = []
        for s_var in sj_rest:
            if s_var in var_to_b:
                v_args.append(var_to_b[s_var])
            else:
                assert s_var in f0
                v_args.append((0, s_var))
        repl[first[g]] = (last[g], (fresh_oid_base + j, tuple(v_args)))

    out = []
    idx = 0
    while idx < len(w):
        if idx in repl:
            end_idx, new_let = repl[idx]
            out.append(new_let)
            idx = end_idx + 1
        else:
            out.append(w[idx])
            idx += 1
    return canon_word(tuple(out), "rig")


def lemma4_signatures(n):
    """All words over {0..n-1} where each letter appears at most twice."""
    sigs = [()]
    cur = [((), [0] * n)]
    while cur:
        nxt = []
        for s, cnts in cur:
            for i in range(n):
                if cnts[i] < 2:
                    nc = list(cnts)
                    nc[i] += 1
                    ns = s + (i,)
                    sigs.append(ns)
                    nxt.append((ns, nc))
        cur = nxt
    return sigs


def eval_signature_term(sig, langs, max_len, mode):
    """Evaluate T(s) = x_{s_1} B_1(s)* x_{s_2} ... B_{r-1}(s)* x_{s_r}."""
    r = len(sig)
    if r == 0:
        return {()}
    acc = langs[sig[0]]
    for j in range(r - 1):
        # Gap between sig[j] and sig[j+1]
        gap = set()
        for i in range(len(langs)):
            left_has = i in sig[:j + 1]
            right_has = i in sig[j + 1:]
            if left_has and right_has:
                gap |= langs[i]
        if gap:
            acc = al_prod(acc, al_star(gap, max_len, mode), max_len, mode)
        acc = al_prod(acc, langs[sig[j + 1]], max_len, mode)
    return acc


def suite5_atoms_and_strip():
    # Part A: Support-refined Boolean atoms & strip_k (Theorem 2)
    f0 = frozenset((0,))
    a0, a1 = 1, 2
    stack_vars = (a0, a1)
    f_all = f0 | frozenset(stack_vars)
    # Use rig letters over oid=2 (unary)
    f1 = e_prod([e_rig(2, (a1,)), e_star(e_add(e_rig(2, (0,)), e_rig(2, (a0,)))), e_rig(2, (a1,))])
    f2 = e_prod([e_rig(2, (a1,)), e_star(e_rig(2, (a0,))), e_rig(2, (a1,))])
    ml_f = 4
    i_f1 = eval_nu_free_gamma(f1, ml_f)
    i_f2 = eval_nu_free_gamma(f2, ml_f)
    union_f = i_f1 | i_f2

    # Build L_S partition over all 8 subsets S of {0, 1, 2}
    f_list = sorted(f_all)
    subsets = []
    for mask in range(1 << len(f_list)):
        subsets.append(frozenset(f_list[b] for b in range(len(f_list)) if (mask >> b) & 1))

    # Build nonempty Boolean atoms G_j = cell(b1, b2) & L_S
    atom_list = []  # list of (G_j, sorted tuple of S_j \ {a1})
    j_sets = {1: [], 2: []}
    for b1 in (False, True):
        for b2 in (False, True):
            if not (b1 or b2):
                continue
            cell = (i_f1 if b1 else (union_f - i_f1)) & (i_f2 if b2 else (union_f - i_f2))
            if not cell:
                continue
            for s in subsets:
                expected_fv = frozenset((0, v) for v in s)
                g_j = {w for w in cell if word_fv_all(w) == expected_fv}
                if g_j:
                    assert a1 in s
                    for u in g_j:
                        assert (0, a1) in u[0][1] and (0, a1) in u[-1][1]
                    idx = len(atom_list)
                    atom_list.append((g_j, tuple(sorted(s - frozenset((a1,))))))
                    if b1:
                        j_sets[1].append(idx)
                    if b2:
                        j_sets[2].append(idx)

    # Verify pairwise disjointness and exact union coverage
    for p in range(len(atom_list)):
        for q in range(p + 1, len(atom_list)):
            assert atom_list[p][0].isdisjoint(atom_list[q][0])
    u1 = set()
    for j in j_sets[1]:
        u1 |= atom_list[j][0]
    u2 = set()
    for j in j_sets[2]:
        u2 |= atom_list[j][0]
    assert u1 == i_f1 and u2 == i_f2

    # Build fresh rigid spec & stripped expressions e_i'
    fresh_base = 100
    ext_spec = dict(ORBIT_SPEC)
    for j, (_, sj_rest) in enumerate(atom_list):
        d_j = len(sj_rest)
        # Rigid orbit: trivial stabilizer (tuple(range(d_j)),)
        ext_spec[fresh_base + j] = (d_j, (tuple(range(d_j)),))

    def y_sum(indices):
        return e_sum([e_rig(fresh_base + j, atom_list[j][1]) for j in indices])

    # Wrap nu a1. f_i inside canonically scoped nu a0. (l2(a0) . (...) . l2(a0)).
    e1 = e_nu(a0, e_prod([e_rig(2, (a0,)), e_nu(a1, f1), e_rig(2, (a0,))]))
    e2 = e_nu(a0, e_prod([e_rig(2, (a0,)), e_nu(a1, f2), e_rig(2, (a0,))]))
    e3 = e_nu(a0, e_prod([e_rig(2, (a0,)), e_add(e_nu(a1, f1), e_nu(a1, f2)), e_rig(2, (a0,))]))
    e4 = e_nu(a0, e_prod([e_rig(2, (a0,)), e_nu(a1, e_add(f1, f2)), e_rig(2, (a0,))]))

    ep1 = e_nu(a0, e_prod([e_rig(2, (a0,)), y_sum(j_sets[1]), e_rig(2, (a0,))]))
    ep2 = e_nu(a0, e_prod([e_rig(2, (a0,)), y_sum(j_sets[2]), e_rig(2, (a0,))]))
    ep3 = e_nu(
        a0,
        e_prod([e_rig(2, (a0,)), e_add(y_sum(j_sets[1]), y_sum(j_sets[2])), e_rig(2, (a0,))]),
    )
    ep4 = e_nu(
        a0,
        e_prod([e_rig(2, (a0,)), y_sum(sorted(set(j_sets[1]) | set(j_sets[2]))), e_rig(2, (a0,))]),
    )

    # All 4 support remainders S_j \ {a1} in {{}, {0}, {a0}, {0, a0}} should occur.
    assert {sj_rest for _, sj_rest in atom_list} == {(), (0,), (a0,), (0, a0)}

    ml_orig = ml_f + 2
    for orig, stripped in ((e1, ep1), (e2, ep2), (e3, ep3), (e4, ep4)):
        al_orig = eval_al(orig, ml_orig, "rig", ext_spec)
        assert len(al_orig) >= 1
        al_strip = set()
        for w in al_orig:
            sw = strip_k_word(w, 2, f0, stack_vars, atom_list, fresh_base)
            assert sw is not None, f"strip_k failed on {w}"
            al_strip.add(sw)
        al_ep = eval_al(stripped, 3, "rig", ext_spec)
        assert al_strip == al_ep, f"strip_k mismatch: {al_strip} vs {al_ep}"

    # Verify strip_k distinguishes e1 vs e2 and equates e3 vs e4
    assert eval_al(ep1, 3, "rig", ext_spec) != eval_al(ep2, 3, "rig", ext_spec)
    assert eval_al(ep3, 3, "rig", ext_spec) == eval_al(ep4, 3, "rig", ext_spec)

    # Check sigma recovery: AL_{O_rig}(sigma(y_j(z))) == AL_{O_rig}(nu a1. (pi & g_j))
    sigma_checks = 0
    for j, (g_j, sj_rest) in enumerate(atom_list):
        # Build explicit expression g_j as sum of words in G_j
        gj_expr = e_sum([e_prod([e_rig(oid, tuple(a for _, a in args)) for oid, args in w]) for w in sorted(g_j)])
        # Test at two concrete target tuples z (one equal to sj_rest, one permuted/fresh)
        targets = [sj_rest, tuple(10 + t for t in range(len(sj_rest)))]
        for z in targets:
            c = fresh_atom(set(z))
            pi = witness_perm(sj_rest + (a1,), z + (c,))
            sigma_y = e_nu(c, expr_perm(gj_expr, pi))
            assert expr_fv(sigma_y) == frozenset(z)
            # Compare with nu a1. (pi_a1 & g_j) where pi_a1 maps sj_rest -> z and fixes a1 (when a1 not in z)
            if a1 not in z:
                pi_a1 = witness_perm(sj_rest + (a1,), z + (a1,))
                direct = e_nu(a1, expr_perm(gj_expr, pi_a1))
                assert eval_al(sigma_y, ml_f, "rig") == eval_al(direct, ml_f, "rig")
            sigma_checks += 1

    # Part B: Lemma 4 signature expansion identity (n=2 and n=3)
    sig_checks = 0
    for n, x_langs, ml_s, mode in (
        (2, [{((0, 0),)}, {((0, 1),)}], 5, "atom"),
        (3, [{((0, 0),)}, {((0, 1),)}, {((0, 2),)}], 4, "atom"),
        # Multi-atom rig letters with shared atoms
        (2, [{((3, ((0, 0), (0, 1))),)}, {((3, ((0, 1), (0, 2))),)}], 4, "rig"),
    ):
        union_x = set()
        for xl in x_langs:
            union_x |= xl
        lhs = al_star(union_x, ml_s, mode)
        sigs = lemma4_signatures(n)
        rhs = set()
        for s in sigs:
            rhs |= eval_signature_term(s, x_langs, ml_s, mode)
        assert lhs == rhs, f"Lemma 4 mismatch for n={n}"
        sig_checks += len(sigs)

    return (
        f"SUITE5_ATOMS_AND_STRIP=PASS atoms={len(atom_list)} sigma={sigma_checks} "
        f"lem4_sigs={sig_checks}"
    )


# ---------------------------------------------------------------------------
# Suite 6: extract() normalization vs AL_O (Lemma 1 / Section 1)
# ---------------------------------------------------------------------------

def suite6_extract_and_lemma1():
    z = e_zero()
    o = e_one()
    l1 = e_lit(1, ())
    l2 = e_lit(2, (0,))
    l3 = e_lit(3, (0, 1))
    samples = [
        z,
        e_add(z, l2),
        e_add(l2, z),
        e_mul(l2, z),
        e_mul(z, l2),
        e_nu(0, z),
        e_nu(0, o),
        e_star(z),
        e_star(o),
        e_mul(e_add(l2, z), e_mul(e_star(z), l3)),
        e_add(e_mul(l1, z), e_nu(0, e_add(z, l2))),
        e_star(e_add(z, e_mul(z, l3))),
    ]
    checked = 0
    for expr in samples:
        nf = extract_zero(expr)
        assert nf == z or nf_is_positive(nf)
        assert eval_al(expr, 3, "lit") == eval_al(nf, 3, "lit")
        checked += 1
    return f"SUITE6_EXTRACT_AND_LEMMA1=PASS checked={checked}"


def nf_is_positive(e):
    tag = e[0]
    if tag == "0":
        return False
    if tag in ("1", "var", "lit", "rig"):
        return True
    if tag in ("+", "."):
        return nf_is_positive(e[1]) and nf_is_positive(e[2])
    if tag == "*":
        return nf_is_positive(e[1])
    if tag == "nu":
        return nf_is_positive(e[2])
    raise AssertionError(f"unexpected tag: {tag}")


def main():
    signal.alarm(30)
    nodes = ast_audit(__file__)
    print(f"AST_AUDIT=PASS nodes={nodes}")
    print(suite1_orbit_phi())
    print(suite2_al_decode_disjoint())
    print(suite3_rigidify())
    print(suite4_canon_scopes())
    print(suite5_atoms_and_strip())
    print(suite6_extract_and_lemma1())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
