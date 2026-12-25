#!/usr/bin/env python3
"""Exact zero-float checker for the counterexample to Lengrand-Dyckhoff-McKinna (arXiv:1012.3372, LMCS 7(1:6) 2011).

Verifies:
1. Both PTSs lambda* and lambda_C_U- (= CoC + Box:Delta + (Delta,Box,Box)) are pure and functional,
   and lambda_C_U- is s:s-free (no sort is its own type).
2. Exact syntax (untyped explicit substitutions <M/x> N, <M/x> l per Definition 1.1, p. 5),
   alpha-equivalence, capture-avoiding substitution, (B, x') reduction rules
   (Figure 1, p. 7 of LMCS 7(1:6):1-35), and the exact PTSC typing rules (Figure 6, p. 13).
3. Ground (B, x')-normal forms M, delta, L1, L2 in PTSC, and normal context Gamma, term t, type q.
4. Full, explicit VoR Figure 6 PTSC derivation DAGs (including Cut_3, Cut_4, and convL targeting
   the exact conclusion stoup <M/x> B) for [] |- loop : Bot and Gamma |- t : q in BOTH lambda* and
   lambda_C_U-, checked by an independent rule-by-rule verifier verify_fig6_tree().
5. Translation B(-) / B_y(-) (Section 2, Figure 3, p. 9) maps loop = M (delta . L1 . L2 . [])
   to a closed PTS term with [] |- B(loop) : Bot in both PTSs, tests B_y(<P/x> l) directly, and
   confirms leftmost-outermost beta-reduction of B(loop) and B(loop q) does not terminate in 40 steps
   (paired with the exact SR + inversion proof in COUNTEREXAMPLE.md that no beta-normal form u
   satisfies (q : *) |- u : q).
6. Exact static AST purity check (no float/complex literals, no float/complex/Decimal/Fraction/eval,
   no '/' or '//' divisions).
"""

import ast
import pathlib

# =============================================================================
# 1. PTS definitions
# =============================================================================

PTS_LAMBDA_STAR = (
    "lambda*",
    {"*"},
    {"*": "*"},
    {("*", "*", "*")},
)

PTS_LAMBDA_C_UMINUS = (
    "lambda_C_U-",
    {"*", "Box", "Delta"},
    {"*": "Box", "Box": "Delta"},
    {
        ("*", "*", "*"),
        ("*", "Box", "Box"),
        ("Box", "*", "*"),
        ("Box", "Box", "Box"),
        ("Delta", "Box", "Box"),
    },
)


def check_pts_properties(pts):
    name, sorts, axioms, rules = pts
    # Pure = functional axioms and functional rules (s1,s2,s3) and (s1,s2,s3') => s3=s3'
    for s, s2 in axioms.items():
        assert s in sorts and s2 in sorts, f"{name}: bad axiom {(s, s2)}"
    rule_map = {}
    for s1, s2, s3 in rules:
        assert s1 in sorts and s2 in sorts and s3 in sorts
        key = (s1, s2)
        assert key not in rule_map or rule_map[key] == s3, f"{name}: non-functional rule {key}"
        rule_map[key] = s3
    if name == "lambda_C_U-":
        for s, s2 in axioms.items():
            assert s != s2, f"{name}: found s:s axiom {(s, s2)}"
    return rule_map


# =============================================================================
# 2. Exact PTSC syntax (ground terms & lists, Def. 1.1 p. 5 & Fig. 1 p. 7 of LMCS 7(1:6))
#    Terms:
#      ("S", s)
#      ("Pi", x, A, B)
#      ("Lam", x, A, M)
#      ("ContV", x, l)       # x l
#      ("ContM", M, l)       # M l
#      ("Subst", M, x, N)    # <M/x> N  (untyped explicit substitution)
#    Lists:
#      ("Nil",)
#      ("Cons", M, l)        # M . l
#      ("AppL", l1, l2)      # l1 @ l2
#      ("SubstL", M, x, l)   # <M/x> l  (untyped explicit substitution)
# =============================================================================

_FRESH_ID = 0


def fresh_var(base="v", avoid=frozenset()):
    global _FRESH_ID
    while True:
        _FRESH_ID += 1
        cand = f"{base}__{_FRESH_ID}"
        if cand not in avoid:
            return cand


def fv(e):
    k = e[0]
    if k in ("S", "Nil"):
        return set()
    if k == "ContV":
        return {e[1]} | fv(e[2])
    if k in ("ContM", "Cons", "AppL"):
        return fv(e[1]) | fv(e[2])
    if k in ("Pi", "Lam"):
        return fv(e[2]) | (fv(e[3]) - {e[1]})
    if k in ("Subst", "SubstL"):
        return fv(e[1]) | (fv(e[3]) - {e[2]})
    raise ValueError(f"Unknown node {k}")


def meta_subst(e, x, rep):
    """Capture-avoiding meta-level substitution rep for free variable x (for alpha-renaming)."""
    k = e[0]
    if k in ("S", "Nil"):
        return e
    if k == "ContV":
        y, l = e[1], meta_subst(e[2], x, rep)
        if y == x:
            assert rep[0] == "ContV" and rep[2][0] == "Nil", "meta_subst var-only"
            return ("ContV", rep[1], l)
        return ("ContV", y, l)
    if k in ("ContM", "Cons", "AppL"):
        return (k, meta_subst(e[1], x, rep), meta_subst(e[2], x, rep))
    if k in ("Pi", "Lam"):
        y, A, B = e[1], meta_subst(e[2], x, rep), e[3]
        if y == x:
            return (k, y, A, B)
        if y in fv(rep):
            z = fresh_var(y, fv(rep) | fv(B) | {x})
            B = meta_subst(B, y, ("ContV", z, ("Nil",)))
            y = z
        return (k, y, A, meta_subst(B, x, rep))
    if k in ("Subst", "SubstL"):
        M, y, body = e[1], e[2], e[3]
        M2 = meta_subst(M, x, rep)
        if y == x:
            return (k, M2, y, body)
        if y in fv(rep):
            z = fresh_var(y, fv(rep) | fv(body) | {x})
            body = meta_subst(body, y, ("ContV", z, ("Nil",)))
            y = z
        return (k, M2, y, meta_subst(body, x, rep))
    raise ValueError(f"Unknown node {k}")


def de_bruijn(e, env=None, depth=0):
    """Canonical alpha-invariant representation."""
    if env is None:
        env = {}
    k = e[0]
    if k == "S":
        return ("S", e[1])
    if k == "Nil":
        return ("Nil",)
    if k == "ContV":
        v = env[e[1]] if e[1] in env else ("free", e[1])
        return ("ContV", v, de_bruijn(e[2], env, depth))
    if k in ("ContM", "Cons", "AppL"):
        return (k, de_bruijn(e[1], env, depth), de_bruijn(e[2], env, depth))
    if k in ("Pi", "Lam"):
        dA = de_bruijn(e[2], env, depth)
        env2 = dict(env)
        env2[e[1]] = ("bnd", depth)
        return (k, dA, de_bruijn(e[3], env2, depth + 1))
    if k in ("Subst", "SubstL"):
        dM = de_bruijn(e[1], env, depth)
        env2 = dict(env)
        env2[e[2]] = ("bnd", depth)
        return (k, dM, de_bruijn(e[3], env2, depth + 1))
    raise ValueError(f"Unknown node {k}")


def alpha_eq(a, b):
    return de_bruijn(a) == de_bruijn(b)


def is_ptsc_normal(e):
    """True iff e contains no (B, x') redex from Fig. 1 of 1012.3372."""
    k = e[0]
    if k in ("S", "Nil"):
        return True
    if k == "ContV":
        return is_ptsc_normal(e[2])
    if k == "ContM":
        M, l = e[1], e[2]
        # B: (Lam x A M) (N . l)
        if M[0] == "Lam" and l[0] == "Cons":
            return False
        # B1: M []
        if l[0] == "Nil":
            return False
        # B2: (x l1) l2; B3: (M l1) l2
        if M[0] in ("ContV", "ContM"):
            return False
        return is_ptsc_normal(M) and is_ptsc_normal(l)
    if k == "Cons":
        return is_ptsc_normal(e[1]) and is_ptsc_normal(e[2])
    if k == "AppL":
        # A1, A2, A3, A4 cover all combinations of (Cons, Nil, AppL) on left or Nil on right
        return False
    if k in ("Pi", "Lam"):
        return is_ptsc_normal(e[2]) and is_ptsc_normal(e[3])
    if k in ("Subst", "SubstL"):
        # Every ground Subst / SubstL is an xsubst' redex (C1-C6, D1-D3)
        return False
    raise ValueError(f"Unknown node {k}")


def is_cut_free_syntax(e):
    k = e[0]
    if k in ("S", "Nil"):
        return True
    if k == "ContV":
        return is_cut_free_syntax(e[2])
    if k == "ContM":
        return is_cut_free_syntax(e[1]) and is_cut_free_syntax(e[2])
    if k in ("Cons", "AppL"):
        return is_cut_free_syntax(e[1]) and is_cut_free_syntax(e[2])
    if k in ("Pi", "Lam"):
        return is_cut_free_syntax(e[2]) and is_cut_free_syntax(e[3])
    if k in ("Subst", "SubstL"):
        return False
    raise ValueError(f"Unknown node {k}")


def step_ptsc(e):
    """One leftmost-outermost step of system (B, x') from Fig. 1 of 1012.3372."""
    k = e[0]
    if k in ("S", "Nil"):
        return None
    if k == "ContM":
        M, l = e[1], e[2]
        if M[0] == "Lam" and l[0] == "Cons":  # B
            _, x, _A, body = M
            _, N, ltail = l
            return ("ContM", ("Subst", N, x, body), ltail)
        if l[0] == "Nil":  # B1
            return M
        if M[0] == "ContV":  # B2
            return ("ContV", M[1], ("AppL", M[2], l))
        if M[0] == "ContM":  # B3
            return ("ContM", M[1], ("AppL", M[2], l))
        s = step_ptsc(M)
        if s is not None:
            return ("ContM", s, l)
        s = step_ptsc(l)
        if s is not None:
            return ("ContM", M, s)
        return None
    if k == "AppL":
        l1, l2 = e[1], e[2]
        if l1[0] == "Cons":  # A1
            return ("Cons", l1[1], ("AppL", l1[2], l2))
        if l1[0] == "Nil":  # A2
            return l2
        if l1[0] == "AppL":  # A3
            return ("AppL", l1[1], ("AppL", l1[2], l2))
        if l2[0] == "Nil":  # A4
            return l1
        s = step_ptsc(l1)
        if s is not None:
            return ("AppL", s, l2)
        s = step_ptsc(l2)
        if s is not None:
            return ("AppL", l1, s)
        return None
    if k == "Subst":
        P, y, N = e[1], e[2], e[3]
        nk = N[0]
        if nk == "Lam":  # C1
            x, A, body = N[1], N[2], N[3]
            if x == y or x in fv(P):
                z = fresh_var(x, fv(P) | fv(body) | {y})
                body = meta_subst(body, x, ("ContV", z, ("Nil",)))
                x = z
            return ("Lam", x, ("Subst", P, y, A), ("Subst", P, y, body))
        if nk == "ContV":
            x, l = N[1], N[2]
            if x == y:  # C2
                return ("ContM", P, ("SubstL", P, y, l))
            return ("ContV", x, ("SubstL", P, y, l))  # C3
        if nk == "ContM":  # C4
            return ("ContM", ("Subst", P, y, N[1]), ("SubstL", P, y, N[2]))
        if nk == "Pi":  # C5
            x, A, B = N[1], N[2], N[3]
            if x == y or x in fv(P):
                z = fresh_var(x, fv(P) | fv(B) | {y})
                B = meta_subst(B, x, ("ContV", z, ("Nil",)))
                x = z
            return ("Pi", x, ("Subst", P, y, A), ("Subst", P, y, B))
        if nk == "S":  # C6
            return N
        s = step_ptsc(N)
        if s is not None:
            return ("Subst", P, y, s)
        return None
    if k == "SubstL":
        P, y, l = e[1], e[2], e[3]
        lk = l[0]
        if lk == "Nil":  # D1
            return ("Nil",)
        if lk == "Cons":  # D2
            return ("Cons", ("Subst", P, y, l[1]), ("SubstL", P, y, l[2]))
        if lk == "AppL":  # D3
            return ("AppL", ("SubstL", P, y, l[1]), ("SubstL", P, y, l[2]))
        s = step_ptsc(l)
        if s is not None:
            return ("SubstL", P, y, s)
        return None
    if k == "ContV":
        s = step_ptsc(e[2])
        return ("ContV", e[1], s) if s is not None else None
    if k in ("Cons",):
        s = step_ptsc(e[1])
        if s is not None:
            return ("Cons", s, e[2])
        s = step_ptsc(e[2])
        return ("Cons", e[1], s) if s is not None else None
    if k in ("Pi", "Lam"):
        s = step_ptsc(e[2])
        if s is not None:
            return (k, e[1], s, e[3])
        s = step_ptsc(e[3])
        return (k, e[1], e[2], s) if s is not None else None
    raise ValueError(f"Unknown node {k}")


def xsubst_nf(e):
    """Computes the unique normal form of system x' (A1-A4, B1-B3, C1-C6, D1-D3) directly."""
    k = e[0]
    if k in ("S", "Nil"):
        return e
    if k == "ContV":
        return ("ContV", e[1], xsubst_nf(e[2]))
    if k == "ContM":
        M = xsubst_nf(e[1])
        l = xsubst_nf(e[2])
        if l[0] == "Nil":  # B1
            return M
        if M[0] == "ContV":  # B2
            return ("ContV", M[1], xsubst_nf(("AppL", M[2], l)))
        if M[0] == "ContM":  # B3
            return ("ContM", M[1], xsubst_nf(("AppL", M[2], l)))
        return ("ContM", M, l)
    if k == "Cons":
        return ("Cons", xsubst_nf(e[1]), xsubst_nf(e[2]))
    if k == "AppL":
        l1 = xsubst_nf(e[1])
        l2 = xsubst_nf(e[2])
        if l1[0] == "Nil":  # A2
            return l2
        if l2[0] == "Nil":  # A4
            return l1
        if l1[0] == "Cons":  # A1
            return ("Cons", l1[1], xsubst_nf(("AppL", l1[2], l2)))
        return ("AppL", l1, l2)
    if k in ("Pi", "Lam"):
        return (k, e[1], xsubst_nf(e[2]), xsubst_nf(e[3]))
    if k == "Subst":
        P, y, N = xsubst_nf(e[1]), e[2], xsubst_nf(e[3])
        nk = N[0]
        if nk == "Lam":  # C1
            x, A, body = N[1], N[2], N[3]
            if x == y or x in fv(P):
                z = fresh_var(x, fv(P) | fv(body) | {y})
                body = meta_subst(body, x, ("ContV", z, ("Nil",)))
                x = z
            return ("Lam", x, xsubst_nf(("Subst", P, y, A)), xsubst_nf(("Subst", P, y, body)))
        if nk == "ContV":
            x, l = N[1], N[2]
            l2 = xsubst_nf(("SubstL", P, y, l))
            if x == y:  # C2
                return xsubst_nf(("ContM", P, l2))
            return ("ContV", x, l2)  # C3
        if nk == "ContM":  # C4
            return xsubst_nf(("ContM", xsubst_nf(("Subst", P, y, N[1])), xsubst_nf(("SubstL", P, y, N[2]))))
        if nk == "Pi":  # C5
            x, A, B = N[1], N[2], N[3]
            if x == y or x in fv(P):
                z = fresh_var(x, fv(P) | fv(B) | {y})
                B = meta_subst(B, x, ("ContV", z, ("Nil",)))
                x = z
            return ("Pi", x, xsubst_nf(("Subst", P, y, A)), xsubst_nf(("Subst", P, y, B)))
        if nk == "S":  # C6
            return N
        return ("Subst", P, y, N)
    if k == "SubstL":
        P, y, l = xsubst_nf(e[1]), e[2], xsubst_nf(e[3])
        lk = l[0]
        if lk == "Nil":  # D1
            return ("Nil",)
        if lk == "Cons":  # D2
            return ("Cons", xsubst_nf(("Subst", P, y, l[1])), xsubst_nf(("SubstL", P, y, l[2])))
        if lk == "AppL":  # D3
            return xsubst_nf(("AppL", xsubst_nf(("SubstL", P, y, l[1])), xsubst_nf(("SubstL", P, y, l[2]))))
        return ("SubstL", P, y, l)
    raise ValueError(f"Unknown node {k}")


def nf_ptsc(e, limit=20000):
    cur = xsubst_nf(e)
    for _ in range(limit):
        if is_ptsc_normal(cur):
            return cur
        nxt = step_ptsc(cur)
        assert nxt is not None
        cur = xsubst_nf(nxt)
    raise RuntimeError("PTSC normalization exceeded step limit")


# =============================================================================
# 3. Exact PTS translation B(-) / B_y(-) (Sec. 2, Figure 3, p. 9) and beta-reduction
#    PTS terms: ("S", s), ("V", x), ("Pi", x, A, B), ("Lam", x, A, M), ("App", M, N)
# =============================================================================

def pts_fv(t):
    k = t[0]
    if k == "S":
        return set()
    if k == "V":
        return {t[1]}
    if k in ("Pi", "Lam"):
        return pts_fv(t[2]) | (pts_fv(t[3]) - {t[1]})
    return pts_fv(t[1]) | pts_fv(t[2])


def pts_subst(t, x, s):
    k = t[0]
    if k == "S":
        return t
    if k == "V":
        return s if t[1] == x else t
    if k in ("Pi", "Lam"):
        y, A, B = t[1], pts_subst(t[2], x, s), t[3]
        if y == x:
            return (k, y, A, B)
        if y in pts_fv(s):
            z = fresh_var(y, pts_fv(s) | pts_fv(B) | {x})
            B = pts_subst(B, y, ("V", z))
            y = z
        return (k, y, A, pts_subst(B, x, s))
    return ("App", pts_subst(t[1], x, s), pts_subst(t[2], x, s))


def B_list(head, l):
    """Exact Figure 3 (p. 9) translation B_head(l) for ground PTSC lists."""
    k = l[0]
    if k == "Nil":
        return head
    if k == "Cons":
        return B_list(("App", head, B_term(l[1])), l[2])
    if k == "AppL":
        return B_list(B_list(head, l[1]), l[2])
    if k == "SubstL":
        # Figure 3: B_y(<P/x> l) = {B(P)/x} B_y(l) for fresh y
        P, x, sub_l = l[1], l[2], l[3]
        y = fresh_var("y", pts_fv(head) | fv(P) | fv(sub_l) | {x})
        body = pts_subst(B_list(("V", y), sub_l), x, B_term(P))
        return pts_subst(body, y, head)
    raise ValueError(f"Unknown list {k}")


def B_term(e):
    """Exact Figure 3 (p. 9) translation B(e) for ground PTSC terms."""
    k = e[0]
    if k == "S":
        return e
    if k == "ContV":
        return B_list(("V", e[1]), e[2])
    if k == "ContM":
        return B_list(B_term(e[1]), e[2])
    if k in ("Pi", "Lam"):
        return (k, e[1], B_term(e[2]), B_term(e[3]))
    if k == "Subst":
        return pts_subst(B_term(e[3]), e[2], B_term(e[1]))
    raise ValueError(f"Unknown term {k}")


def pts_step_lo(t):
    k = t[0]
    if k in ("S", "V"):
        return None
    if k == "App":
        if t[1][0] == "Lam":
            return pts_subst(t[1][3], t[1][1], t[2])
        s = pts_step_lo(t[1])
        if s is not None:
            return ("App", s, t[2])
        s = pts_step_lo(t[2])
        return ("App", t[1], s) if s is not None else None
    s = pts_step_lo(t[2])
    if s is not None:
        return (k, t[1], s, t[3])
    s = pts_step_lo(t[3])
    return (k, t[1], t[2], s) if s is not None else None


def pts_nf(t, limit=2000):
    cur = t
    for _ in range(limit):
        nxt = pts_step_lo(cur)
        if nxt is None:
            return cur
        cur = nxt
    return None


def pts_de_bruijn(t, env=None, depth=0):
    if env is None:
        env = {}
    k = t[0]
    if k == "S":
        return ("S", t[1])
    if k == "V":
        return ("V", env[t[1]] if t[1] in env else ("free", t[1]))
    if k in ("Pi", "Lam"):
        e2 = dict(env)
        e2[t[1]] = ("bnd", depth)
        return (k, pts_de_bruijn(t[2], env, depth), pts_de_bruijn(t[3], e2, depth + 1))
    return ("App", pts_de_bruijn(t[1], env, depth), pts_de_bruijn(t[2], env, depth))


def pts_conv(a, b):
    na = pts_nf(a)
    nb = pts_nf(b)
    assert na is not None and nb is not None, "pts_conv hit non-normalizing term"
    return pts_de_bruijn(na) == pts_de_bruijn(nb)


def pts_size(t):
    if t[0] in ("S", "V"):
        return 1
    if t[0] == "App":
        return 1 + pts_size(t[1]) + pts_size(t[2])
    return 1 + pts_size(t[2]) + pts_size(t[3])


def pts_is_normal(t):
    k = t[0]
    if k in ("S", "V"):
        return True
    if k == "App":
        return t[1][0] != "Lam" and pts_is_normal(t[1]) and pts_is_normal(t[2])
    return pts_is_normal(t[2]) and pts_is_normal(t[3])


# =============================================================================
# 4. Exact PTSC derivation builder & independent verifier (VoR Figure 6, p. 13)
#    Judgements:
#      ("wf", gamma)
#      ("tm", gamma, M, A)
#      ("ls", gamma, B, l, C)
#    Derivation nodes:
#      (rule, conclusion, premisses_tuple)
#    Rules implemented (all of VoR Figure 6, p. 13 used in our derivations):
#      empty, extend, sorted, Piwf, PiR, Select, axiom, PiL,
#      convR, convR', convL, Cut_3, Cut_4
#    Gamma is a tuple of (x, A) pairs.
# =============================================================================

def env_dom(gamma):
    return [x for x, _ in gamma]


def env_lookup(gamma, x):
    for y, A in gamma:
        if y == x:
            return A
    return None


_XNF_CACHE = {}
_CONV_CACHE = {}


def cached_xsubst_nf(e):
    res = _XNF_CACHE.get(e)
    if res is None:
        res = xsubst_nf(e)
        _XNF_CACHE[e] = res
    return res


def ptsc_conv(a, b):
    """Exact check for A <->*_{B,x'} B:
    1) First checks direct alpha-equivalence and x'-normal-form equality (no B rule —
       decides non-normalizing conversions such as <M/x> B_body <->*_{x'} B_unnorm in O(size)).
    2) Otherwise uses B(-) confluence (Sec. 4.1, Corollary 4.2, p. 15) on normalizing terms.
    """
    if a == b or alpha_eq(a, b):
        return True
    key = (a, b)
    res = _CONV_CACHE.get(key)
    if res is not None:
        return res
    xa = cached_xsubst_nf(a)
    xb = cached_xsubst_nf(b)
    if xa == xb or alpha_eq(xa, xb):
        _CONV_CACHE[key] = True
        return True
    res = pts_conv(B_term(xa), B_term(xb))
    _CONV_CACHE[key] = res
    return res


def build_fig6_derivation(pts, gamma, e, allow_cut=True, expected_type=None, tm_cache=None):
    """Builds an explicit VoR Figure 6 (p. 13) derivation DAG for Gamma |- e : A.

    Returns (node, A_derived), where node = (rule, judgement, premisses).
    Every step is recorded as an explicit rule node with zero skipped stoups,
    including Cut_3, Cut_4, and convL targeting the exact conclusion stoup <M/x> B.
    """
    _, sorts, axioms, rules = pts
    rule_map = {(a, b): c for a, b, c in rules}
    wf_cache = {}
    if tm_cache is None:
        tm_cache = {}

    def node_j(n):
        return n[1]

    def build_wf(g):
        if g in wf_cache:
            return wf_cache[g]
        if g == ():
            n = ("empty", ("wf", ()), ())
        else:
            g_prev, (x, A) = g[:-1], g[-1]
            assert x not in env_dom(g_prev), f"dup var {x}"
            dA, sA = build_tm(g_prev, A)
            dA_s, sA_n = ensure_sort(g_prev, dA, sA)
            assert sA_n[1] in sorts
            n = ("extend", ("wf", g), (dA_s,))
        wf_cache[g] = n
        return n

    def ensure_sort(g, dM, T):
        if T[0] == "S":
            return dM, T
        Tn = nf_ptsc(T)
        assert Tn[0] == "S" and Tn[1] in sorts, f"Expected sort, got {Tn}"
        d_sort = build_tm_exact_sort(g, Tn)
        assert ptsc_conv(T, Tn)
        return ("convR", ("tm", g, node_j(dM)[2], Tn), (dM, d_sort)), Tn

    def build_tm_exact_sort(g, S_term):
        s = S_term[1]
        assert s in axioms, f"Sort {s} has no axiom"
        dwf = build_wf(g)
        return ("sorted", ("tm", g, S_term, ("S", axioms[s])), (dwf,))

    def convert_tm(g, dM, A, B):
        if A == B:
            return dM
        dB, sB = build_tm(g, B)
        dB_s, _ = ensure_sort(g, dB, sB)
        assert ptsc_conv(A, B), f"convR mismatch: {A} vs {B}"
        return ("convR", ("tm", g, node_j(dM)[2], B), (dM, dB_s))

    def convert_ls_right(g, dl, A, B):
        if A == B:
            return dl
        dB, sB = build_tm(g, B)
        dB_s, _ = ensure_sort(g, dB, sB)
        assert ptsc_conv(A, B), f"convR' mismatch: {A} vs {B}"
        _, gg, D, _, _ = node_j(dl)
        assert gg == g
        return ("convR'", ("ls", g, D, node_j(dl)[3], B), (dl, dB_s))

    def convert_ls_left(g, dl, A_stoup, B_stoup):
        # VoR Fig. 6 convL: from g; A |- l : C and g |- B : s (with A <->* B), derive g; B |- l : C.
        if A_stoup == B_stoup:
            return dl
        dB, sB = build_tm(g, B_stoup)
        dB_s, _ = ensure_sort(g, dB, sB)
        assert ptsc_conv(A_stoup, B_stoup), f"convL mismatch: {A_stoup} vs {B_stoup}"
        _, gg, _, l, C = node_j(dl)
        assert gg == g
        return ("convL", ("ls", g, B_stoup, l, C), (dl, dB_s))

    def alpha_rename_binder(g, kind, x, A, body):
        if x not in env_dom(g):
            return x, body
        z = fresh_var(x, set(env_dom(g)) | fv(body) | {x})
        return z, meta_subst(body, x, ("ContV", z, ("Nil",)))

    def build_tm(g, M):
        key = (g, M)
        if key in tm_cache:
            return tm_cache[key]
        k = M[0]
        if k == "S":
            n = build_tm_exact_sort(g, M)
            res = (n, ("S", axioms[M[1]]))
        elif k == "Pi":
            x, A, B = M[1], M[2], M[3]
            z, B_z = alpha_rename_binder(g, "Pi", x, A, B)
            dA, sA = build_tm(g, A)
            dA_s, s1 = ensure_sort(g, dA, sA)
            A_used = node_j(dA_s)[2]
            g2 = g + ((z, A_used),)
            dB, sB = build_tm(g2, B_z)
            dB_s, s2 = ensure_sort(g2, dB, sB)
            B_used = node_j(dB_s)[2]
            assert (s1[1], s2[1]) in rule_map, f"Missing rule {(s1[1], s2[1])}"
            s3 = ("S", rule_map[(s1[1], s2[1])])
            M_used = ("Pi", z, A_used, B_used)
            n = ("Piwf", ("tm", g, M_used, s3), (dA_s, dB_s))
            res = (n, s3)
        elif k == "Lam":
            x, A, body = M[1], M[2], M[3]
            z, body_z = alpha_rename_binder(g, "Lam", x, A, body)
            dA, sA = build_tm(g, A)
            dA_s, s1 = ensure_sort(g, dA, sA)
            A_used = node_j(dA_s)[2]
            g2 = g + ((z, A_used),)
            dbody, B_z = build_tm(g2, body_z)
            body_used = node_j(dbody)[2]
            dB, sB = build_tm(g2, B_z)
            dB_s, s2 = ensure_sort(g2, dB, sB)
            B_used = node_j(dB_s)[2]
            dbody_f = convert_tm(g2, dbody, B_z, B_used)
            assert (s1[1], s2[1]) in rule_map, f"Missing rule {(s1[1], s2[1])}"
            s3 = ("S", rule_map[(s1[1], s2[1])])
            pi_ty = ("Pi", z, A_used, B_used)
            d_pi = ("Piwf", ("tm", g, pi_ty, s3), (dA_s, dB_s))
            M_used = ("Lam", z, A_used, body_used)
            n = ("PiR", ("tm", g, M_used, pi_ty), (d_pi, dbody_f))
            res = (n, pi_ty)
        elif k == "ContV":
            x, l = M[1], M[2]
            A = env_lookup(g, x)
            assert A is not None, f"Unbound var {x}"
            dl, l_used, C = build_list(g, A, l)
            M_used = ("ContV", x, l_used)
            n = ("Select", ("tm", g, M_used, C), (dl,))
            res = (n, C)
        elif k == "ContM":
            assert allow_cut, "Cut_3 disallowed"
            M1, l = M[1], M[2]
            dM1, A = build_tm(g, M1)
            dl, l_used, C = build_list(g, A, l)
            M_used = ("ContM", node_j(dM1)[2], l_used)
            n = ("Cut_3", ("tm", g, M_used, C), (dM1, dl))
            res = (n, C)
        elif k == "Subst":
            # VoR Fig. 6 Cut_4 (with Delta = empty, Delta' = g):
            # from g |- P : A, g, (y:A) |- N : C, and g wf derive g |- <P/y> N : C',
            # where either (C' = C in S) or (C not in S and C' = <P/y> C).
            assert allow_cut, "Cut_4 disallowed"
            P, y, N = M[1], M[2], M[3]
            dP, A = build_tm(g, P)
            P_used = node_j(dP)[2]
            z, N_z = alpha_rename_binder(g, "Subst", y, A, N)
            g2 = g + ((z, A),)
            dN, C = build_tm(g2, N_z)
            N_used = node_j(dN)[2]
            dwf = build_wf(g)
            subst_tm = ("Subst", P_used, z, N_used)
            subst_ty = C if C[0] == "S" else ("Subst", P_used, z, C)
            n = ("Cut_4", ("tm", g, subst_tm, subst_ty), (dP, dN, dwf))
            res = (n, subst_ty)
        else:
            raise ValueError(f"Unexpected term node {k}")
        tm_cache[key] = res
        return res

    def build_list(g, B_stoup, l, target_stoups=None):
        """Derives g; B_stoup |- l_used : C.
        If target_stoups is a list [B_next_0, B_next_1, ...], uses B_next_i as the
        reduced stoup after the i-th Cons argument (avoiding normalization of
        non-normalizing terms such as <M/x> B_body).
        """
        if l[0] == "Nil":
            dB, sB = build_tm(g, B_stoup)
            dB_s, _ = ensure_sort(g, dB, sB)
            B_used = node_j(dB_s)[2]
            n = ("axiom", ("ls", g, B_used, ("Nil",), B_used), (dB_s,))
            if B_used != B_stoup:
                n = convert_ls_left(g, n, B_used, B_stoup)
            return n, ("Nil",), B_used
        if l[0] == "Cons":
            M, ltail = l[1], l[2]
            B_pi = B_stoup if B_stoup[0] == "Pi" else nf_ptsc(B_stoup)
            assert B_pi[0] == "Pi", f"stoup not Pi: {B_pi}"
            dB_pi, sB = build_tm(g, B_pi)
            dB_pi_s, _ = ensure_sort(g, dB_pi, sB)
            B_pi_used = node_j(dB_pi_s)[2]
            _, x, A, B_body = B_pi_used
            dM, tM = build_tm(g, M)
            dM_A = convert_tm(g, dM, tM, A)
            M_used = node_j(dM_A)[2]
            sub_term = ("Subst", M_used, x, B_body)
            assert allow_cut or is_cut_free_syntax(sub_term)
            if target_stoups is not None:
                B_next = target_stoups[0]
                rest_targets = target_stoups[1:]
            else:
                B_next = nf_ptsc(sub_term)
                rest_targets = None
            dl_next, ltail_used, C = build_list(g, B_next, ltail, rest_targets)
            # VoR Fig. 6 convL: from g; B_next |- ltail : C and g |- <M/x> B_body : s (via Cut_4!)
            # derive g; <M/x> B_body |- ltail : C.
            dl_sub = convert_ls_left(g, dl_next, node_j(dl_next)[2], sub_term)
            l_used = ("Cons", M_used, ltail_used)
            n_pil = ("PiL", ("ls", g, B_pi_used, l_used, C), (dB_pi_s, dM_A, dl_sub))
            n_out = convert_ls_left(g, n_pil, B_pi_used, B_stoup)
            return n_out, l_used, C
        raise ValueError(f"Unsupported list in builder: {l[0]}")

    build_wf(gamma)
    d, A = build_tm(gamma, e)
    if expected_type is not None:
        d = convert_tm(gamma, d, A, expected_type)
        A = expected_type
    return d, A


def verify_fig6_tree(pts, root):
    """Independent memoized rule-by-rule verifier for VoR Figure 6 (p. 13) derivation DAGs.

    Checks every single node's rule name, conclusion shape, premisses, side conditions,
    and conversion equations from scratch without trusting build_fig6_derivation().
    Returns a dict of rule application counts.
    """
    _, sorts, axioms, rules = pts
    rule_map = {(a, b): c for a, b, c in rules}
    seen = {}
    counts = {}

    db_cache = {}
    env_cache = {}

    def fast_db(e):
        res = db_cache.get(e)
        if res is None:
            res = de_bruijn(e)
            db_cache[e] = res
        return res

    def fast_env(g):
        res = env_cache.get(g)
        if res is None:
            res = tuple((x, fast_db(a)) for x, a in g)
            env_cache[g] = res
        return res

    def eq_tm(a, b):
        return a == b or fast_db(a) == fast_db(b)

    def eq_env(g1, g2):
        return g1 == g2 or fast_env(g1) == fast_env(g2)

    def eq_j_tm(j, g, M, T):
        return j[0] == "tm" and eq_env(j[1], g) and eq_tm(j[2], M) and eq_tm(j[3], T)

    def eq_j_ls(j, g, B, l, C):
        return j[0] == "ls" and eq_env(j[1], g) and eq_tm(j[2], B) and eq_tm(j[3], l) and eq_tm(j[4], C)

    def chk(node):
        nid = id(node)
        if nid in seen:
            return seen[nid]
        rule, j, prems = node
        counts[rule] = counts.get(rule, 0) + 1
        pjs = tuple(chk(p) for p in prems)

        if rule == "empty":
            assert j == ("wf", ()) and len(pjs) == 0
        elif rule == "extend":
            assert j[0] == "wf" and len(j[1]) >= 1 and len(pjs) == 1
            g = j[1]
            g_prev, (x, A) = g[:-1], g[-1]
            assert x not in env_dom(g_prev), f"extend dup var {x}"
            assert pjs[0][0] == "tm" and eq_env(pjs[0][1], g_prev) and eq_tm(pjs[0][2], A)
            assert pjs[0][3][0] == "S" and pjs[0][3][1] in sorts
        elif rule == "sorted":
            assert j[0] == "tm" and len(pjs) == 1
            _, g, s1, s2 = j
            assert s1[0] == "S" and s2[0] == "S" and axioms.get(s1[1]) == s2[1]
            assert pjs[0][0] == "wf" and eq_env(pjs[0][1], g)
        elif rule == "Piwf":
            assert j[0] == "tm" and len(pjs) == 2
            _, g, M, s3 = j
            assert M[0] == "Pi" and s3[0] == "S"
            _, x, A, B = M
            assert x not in env_dom(g), f"Piwf shadows {x}"
            assert pjs[0][0] == "tm" and eq_env(pjs[0][1], g) and eq_tm(pjs[0][2], A) and pjs[0][3][0] == "S"
            assert pjs[1][0] == "tm" and eq_env(pjs[1][1], g + ((x, A),)) and eq_tm(pjs[1][2], B) and pjs[1][3][0] == "S"
            s1, s2 = pjs[0][3][1], pjs[1][3][1]
            assert rule_map.get((s1, s2)) == s3[1]
        elif rule == "PiR":
            assert j[0] == "tm" and len(pjs) == 2
            _, g, M, T = j
            assert M[0] == "Lam" and T[0] == "Pi"
            _, x, A, body = M
            _, x2, A2, B = T
            assert x == x2 and eq_tm(A, A2) and x not in env_dom(g), f"PiR mismatch/shadow {x}"
            assert pjs[0][0] == "tm" and eq_env(pjs[0][1], g) and eq_tm(pjs[0][2], T) and pjs[0][3][0] == "S"
            assert eq_j_tm(pjs[1], g + ((x, A),), body, B)
        elif rule == "Select":
            assert j[0] == "tm" and len(pjs) == 1
            _, g, M, C = j
            assert M[0] == "ContV"
            _, x, l = M
            A = env_lookup(g, x)
            assert A is not None, f"Select unbound {x}"
            assert eq_j_ls(pjs[0], g, A, l, C)
        elif rule == "axiom":
            assert j[0] == "ls" and len(pjs) == 1
            _, g, A, l, C = j
            assert l == ("Nil",) and eq_tm(A, C)
            assert pjs[0][0] == "tm" and eq_env(pjs[0][1], g) and eq_tm(pjs[0][2], A)
            assert pjs[0][3][0] == "S" and pjs[0][3][1] in sorts
        elif rule == "PiL":
            assert j[0] == "ls" and len(pjs) == 3
            _, g, B_pi, l, C = j
            assert B_pi[0] == "Pi" and l[0] == "Cons"
            _, x, A, B_body = B_pi
            _, M, ltail = l
            assert pjs[0][0] == "tm" and eq_env(pjs[0][1], g) and eq_tm(pjs[0][2], B_pi)
            assert pjs[0][3][0] == "S" and pjs[0][3][1] in sorts
            assert eq_j_tm(pjs[1], g, M, A)
            assert eq_j_ls(pjs[2], g, ("Subst", M, x, B_body), ltail, C)
        elif rule == "convR":
            assert j[0] == "tm" and len(pjs) == 2
            _, g, M, B = j
            assert pjs[0][0] == "tm" and eq_env(pjs[0][1], g) and eq_tm(pjs[0][2], M)
            A = pjs[0][3]
            assert pjs[1][0] == "tm" and eq_env(pjs[1][1], g) and eq_tm(pjs[1][2], B)
            assert pjs[1][3][0] == "S" and pjs[1][3][1] in sorts
            assert ptsc_conv(A, B), f"convR non-convertible: {A} vs {B}"
        elif rule == "convR'":
            assert j[0] == "ls" and len(pjs) == 2
            _, g, D, l, B = j
            assert pjs[0][0] == "ls" and eq_env(pjs[0][1], g) and eq_tm(pjs[0][2], D) and eq_tm(pjs[0][3], l)
            A = pjs[0][4]
            assert pjs[1][0] == "tm" and eq_env(pjs[1][1], g) and eq_tm(pjs[1][2], B)
            assert pjs[1][3][0] == "S" and pjs[1][3][1] in sorts
            assert ptsc_conv(A, B), f"convR' non-convertible: {A} vs {B}"
        elif rule == "convL":
            # VoR Fig. 6 convL: premiss 0 types A; l : C, premiss 1 types TARGET stoup B : s!
            assert j[0] == "ls" and len(pjs) == 2
            _, g, B, l, C = j
            assert pjs[0][0] == "ls" and eq_env(pjs[0][1], g) and eq_tm(pjs[0][3], l) and eq_tm(pjs[0][4], C)
            A = pjs[0][2]
            assert pjs[1][0] == "tm" and eq_env(pjs[1][1], g) and eq_tm(pjs[1][2], B)
            assert pjs[1][3][0] == "S" and pjs[1][3][1] in sorts
            assert ptsc_conv(A, B), f"convL non-convertible: {A} vs {B}"
        elif rule == "Cut_3":
            assert j[0] == "tm" and len(pjs) == 2
            _, g, M, C = j
            assert M[0] == "ContM"
            _, M1, l = M
            assert pjs[0][0] == "tm" and eq_env(pjs[0][1], g) and eq_tm(pjs[0][2], M1)
            A = pjs[0][3]
            assert eq_j_ls(pjs[1], g, A, l, C)
        elif rule == "Cut_4":
            # VoR Fig. 6 Cut_4 (with Delta = empty, Delta' = g):
            # from g |- P : A, g, (y:A) |- N : C, and g wf derive g |- <P/y> N : C',
            # where either (C' = C in S) or (C not in S and C' = <P/y> C).
            assert j[0] == "tm" and len(pjs) == 3
            _, g, M, T = j
            assert M[0] == "Subst"
            _, P, y, N = M
            assert y not in env_dom(g), f"Cut_4 shadows {y}"
            assert pjs[0][0] == "tm" and eq_env(pjs[0][1], g) and eq_tm(pjs[0][2], P)
            A = pjs[0][3]
            assert pjs[2][0] == "wf" and eq_env(pjs[2][1], g)
            if T[0] == "S":
                assert T[1] in sorts
                assert eq_j_tm(pjs[1], g + ((y, A),), N, T)
            else:
                assert T[0] == "Subst"
                assert eq_tm(P, T[1]) and y == T[2]
                assert T[3][0] != "S", "Cut_4 must use C' = C when C in S"
                assert eq_j_tm(pjs[1], g + ((y, A),), N, T[3])
        else:
            raise ValueError(f"Unknown Figure 6 rule: {rule}")

        seen[nid] = j
        return j

    chk(root)
    return counts


# =============================================================================
# 5. Construct Hurkens' paradox components in pure PTSC normal form
# =============================================================================

def mk_var(x):
    return ("ContV", x, ("Nil",))


def mk_app(head, *args):
    lst = ("Nil",)
    for a in reversed(args):
        lst = ("Cons", a, lst)
    if head[0] == "ContV" and head[2][0] == "Nil":
        return ("ContV", head[1], lst)
    return ("ContM", head, lst)


def mk_pi(x, A, B):
    return ("Pi", x, A, B)


def mk_arr(A, B):
    u = fresh_var("u", fv(B))
    return ("Pi", u, A, B)


def mk_lam(x, A, M):
    return ("Lam", x, A, M)


def build_hurkens_ptsc(kind_sort):
    """Builds normal-form M, delta, L1, L2 in PTSC.
    kind_sort = '*' for lambda*, or 'Box' for lambda_C_U-.
    """
    Star = ("S", "*")
    K = ("S", kind_sort)
    Bot = mk_pi("p", Star, mk_var("p"))

    def Not(A):
        return mk_arr(A, Bot)

    def Pow(A):
        return mk_arr(A, Star)

    U = mk_pi("X", K, mk_arr(mk_arr(Pow(Pow(mk_var("X"))), mk_var("X")), Pow(Pow(mk_var("X")))))
    tau = mk_lam(
        "t",
        Pow(Pow(U)),
        mk_lam(
            "X",
            K,
            mk_lam(
                "f",
                mk_arr(Pow(Pow(mk_var("X"))), mk_var("X")),
                mk_lam(
                    "p",
                    Pow(mk_var("X")),
                    mk_app(
                        mk_var("t"),
                        mk_lam(
                            "x",
                            U,
                            mk_app(
                                mk_var("p"),
                                mk_app(mk_var("f"), mk_app(mk_var("x"), mk_var("X"), mk_var("f"))),
                            ),
                        ),
                    ),
                ),
            ),
        ),
    )
    sigma = mk_lam("s", U, mk_app(mk_var("s"), U, tau))
    delta = nf_ptsc(
        mk_lam(
            "y",
            U,
            Not(
                mk_pi(
                    "p",
                    Pow(U),
                    mk_arr(
                        mk_app(sigma, mk_var("y"), mk_var("p")),
                        mk_app(mk_var("p"), mk_app(tau, mk_app(sigma, mk_var("y")))),
                    ),
                )
            ),
        )
    )
    Omega = nf_ptsc(
        mk_app(
            tau,
            mk_lam(
                "p",
                Pow(U),
                mk_pi(
                    "x",
                    U,
                    mk_arr(mk_app(sigma, mk_var("x"), mk_var("p")), mk_app(mk_var("p"), mk_var("x"))),
                ),
            ),
        )
    )
    M = nf_ptsc(
        mk_lam(
            "p",
            Pow(U),
            mk_lam(
                "h",
                mk_pi(
                    "x",
                    U,
                    mk_arr(mk_app(sigma, mk_var("x"), mk_var("p")), mk_app(mk_var("p"), mk_var("x"))),
                ),
                mk_app(
                    mk_var("h"),
                    Omega,
                    mk_lam("x", U, mk_app(mk_var("h"), mk_app(tau, mk_app(sigma, mk_var("x"))))),
                ),
            ),
        )
    )
    L1 = nf_ptsc(
        mk_lam(
            "x",
            U,
            mk_lam(
                "h2",
                mk_app(sigma, mk_var("x"), delta),
                mk_lam(
                    "h3",
                    mk_pi(
                        "p",
                        Pow(U),
                        mk_arr(
                            mk_app(sigma, mk_var("x"), mk_var("p")),
                            mk_app(mk_var("p"), mk_app(tau, mk_app(sigma, mk_var("x")))),
                        ),
                    ),
                    mk_app(
                        mk_var("h3"),
                        delta,
                        mk_var("h2"),
                        mk_lam(
                            "p",
                            Pow(U),
                            mk_app(
                                mk_var("h3"),
                                mk_lam(
                                    "y",
                                    U,
                                    mk_app(mk_var("p"), mk_app(tau, mk_app(sigma, mk_var("y")))),
                                ),
                            ),
                        ),
                    ),
                ),
            ),
        )
    )
    L2 = nf_ptsc(
        mk_lam(
            "p",
            Pow(U),
            mk_lam(
                "h4",
                mk_app(sigma, Omega, mk_var("p")),
                mk_app(
                    mk_var("h4"),
                    Omega,
                    mk_lam("x", U, mk_app(mk_var("h4"), mk_app(tau, mk_app(sigma, mk_var("x"))))),
                ),
            ),
        )
    )
    return Star, Bot, U, tau, sigma, delta, Omega, M, L1, L2


def verify_pts_case(pts, kind_sort):
    name = pts[0]
    check_pts_properties(pts)
    Star, Bot, U, tau, sigma, delta, Omega, M, L1, L2 = build_hurkens_ptsc(kind_sort)

    # All components are closed, cut-free, (B, x')-normal forms
    for nm, tm in [("U", U), ("tau", tau), ("sigma", sigma), ("delta", delta), ("Omega", Omega), ("M", M), ("L1", L1), ("L2", L2)]:
        assert fv(tm) == set(), f"{name}: {nm} not closed"
        assert is_ptsc_normal(tm), f"{name}: {nm} not normal"
        assert is_cut_free_syntax(tm), f"{name}: {nm} has cut syntax"

    # Build and independently verify explicit VoR Fig. 6 derivations for M, delta, L1, L2, and loop
    cache = {}
    d_M, T_M_raw = build_fig6_derivation(pts, (), M, allow_cut=True, tm_cache=cache)
    verify_fig6_tree(pts, d_M)
    T_M = nf_ptsc(T_M_raw)
    d_delta, T_delta_raw = build_fig6_derivation(pts, (), delta, allow_cut=True, tm_cache=cache)
    verify_fig6_tree(pts, d_delta)
    T_delta = nf_ptsc(T_delta_raw)
    d_L1, T_L1_raw = build_fig6_derivation(pts, (), L1, allow_cut=True, tm_cache=cache)
    verify_fig6_tree(pts, d_L1)
    T_L1 = nf_ptsc(T_L1_raw)
    d_L2, T_L2_raw = build_fig6_derivation(pts, (), L2, allow_cut=True, tm_cache=cache)
    verify_fig6_tree(pts, d_L2)
    T_L2 = nf_ptsc(T_L2_raw)
    assert is_ptsc_normal(T_M) and is_cut_free_syntax(T_M)
    assert is_ptsc_normal(T_delta) and is_cut_free_syntax(T_delta)
    assert is_ptsc_normal(T_L1) and is_cut_free_syntax(T_L1)
    assert is_ptsc_normal(T_L2) and is_cut_free_syntax(T_L2)

    # Confirm explicit VoR Fig. 6 derivation DAG for [] |- loop : Bot
    loop = mk_app(M, delta, L1, L2)
    assert fv(loop) == set()
    d_loop, T_loop = build_fig6_derivation(pts, (), loop, allow_cut=True, expected_type=Bot, tm_cache=cache)
    loop_counts = verify_fig6_tree(pts, d_loop)
    assert d_loop[1][0] == "tm" and d_loop[1][1] == ()
    assert alpha_eq(d_loop[1][2], loop) and alpha_eq(T_loop, Bot), f"{name}: loop type mismatch"
    assert loop_counts.get("Cut_3", 0) >= 1 and loop_counts.get("Cut_4", 0) >= 1
    assert pts_is_normal(B_term(M)) and pts_is_normal(B_term(delta))
    assert pts_is_normal(B_term(L1)) and pts_is_normal(B_term(L2))

    # Build counterexample normal context Gamma, normal term t, normal return type C = q:
    #   Gamma = (
    #     q : *,
    #     P : q -> *,
    #     c : Pi x:T_M. P (x delta L1 L2 q) -> q,
    #     h : Pi x:T_M. (P (x delta L1 L2 q) -> q) -> q
    #   )
    #   t = h (M . (c (M . [])) . [])
    #   C = q
    q = mk_var("q")
    P = mk_var("P")
    x_app = mk_app(mk_var("x"), delta, L1, L2, q)
    Px = mk_app(P, x_app)
    T_c = mk_pi("x", T_M, mk_arr(Px, q))
    T_h = mk_pi("x", T_M, mk_arr(mk_arr(Px, q), q))
    gamma = (
        ("q", Star),
        ("P", mk_arr(q, Star)),
        ("c", T_c),
        ("h", T_h),
    )
    t = mk_app(mk_var("h"), M, mk_app(mk_var("c"), M))
    C = q

    # Verify Gamma, t, C are ALL cut-free and (B, x')-normal!
    for vn, ty in gamma:
        assert is_ptsc_normal(ty) and is_cut_free_syntax(ty), f"{name}: Gamma[{vn}] not normal"
    assert is_ptsc_normal(t) and is_cut_free_syntax(t), f"{name}: t not normal"
    assert is_ptsc_normal(C) and is_cut_free_syntax(C), f"{name}: C not normal"

    # Assemble ONE complete explicit VoR Fig. 6 derivation DAG for Gamma |- t : q (Steps 1-7):
    #   1) Gamma wf, Gamma |- T_h : *, Gamma |- T_c : *, Gamma |- q : *, Gamma |- M : T_M
    #   2) Gamma |- loop_q : q (Cut_3), hence Gamma |- c_unnorm : * and Gamma |- B_unnorm : *
    #   3) axiom(c_unnorm) + convL(to <M/x> (Px -> q), typed via Cut_4!) + PiL + Select_c
    #      ==> Gamma |- c (M . []) : c_unnorm
    #   4) axiom(q) + convL(to <c(M . [])/y> q, typed via Cut_4!) + PiL(B_unnorm)
    #      ==> Gamma; B_unnorm |- c (M . []) . [] : q
    #   5) convL(to <M/x> B_body, typed via Cut_4!)
    #      ==> Gamma; <M/x> B_body |- c (M . []) . [] : q
    #   6) PiL(T_h, M) ==> Gamma; T_h |- M . (c (M . [])) . [] : q
    #   7) Select_h    ==> Gamma |- t : q
    d_Th, s_Th = build_fig6_derivation(pts, gamma, T_h, allow_cut=True, expected_type=Star, tm_cache=cache)
    d_Tc, s_Tc = build_fig6_derivation(pts, gamma, T_c, allow_cut=True, expected_type=Star, tm_cache=cache)
    d_q, s_q = build_fig6_derivation(pts, gamma, q, allow_cut=True, expected_type=Star, tm_cache=cache)
    d_M_g, t_M_g = build_fig6_derivation(pts, gamma, M, allow_cut=True, expected_type=T_M, tm_cache=cache)
    assert alpha_eq(s_Th, Star) and alpha_eq(s_Tc, Star) and alpha_eq(s_q, Star) and alpha_eq(t_M_g, T_M)
    M_used = d_M_g[1][2]

    loop_q = mk_app(M_used, delta, L1, L2, q)
    P_loop_q = mk_app(P, loop_q)
    c_unnorm = mk_arr(P_loop_q, q)
    B_unnorm = mk_arr(c_unnorm, q)
    B_body = T_h[3]

    # Verify x' reductions (NO B rule!)
    B_subst = ("Subst", M_used, "x", B_body)
    c_subst = ("Subst", M_used, "x", T_c[3])
    assert alpha_eq(xsubst_nf(B_subst), B_unnorm), "xsubst_nf(B_subst) != B_unnorm"
    assert alpha_eq(xsubst_nf(c_subst), c_unnorm), "xsubst_nf(c_subst) != c_unnorm"
    y_unused = fresh_var("y", fv(q))
    c_M_term = mk_app(mk_var("c"), M_used)
    q_subst = ("Subst", c_M_term, y_unused, q)
    assert alpha_eq(xsubst_nf(q_subst), q)

    # Step 2: Gamma |- c_unnorm : * and Gamma |- B_unnorm : * (both use Cut_3 for loop_q)
    d_cun, _ = build_fig6_derivation(pts, gamma, c_unnorm, allow_cut=True, expected_type=Star, tm_cache=cache)
    d_Bun, _ = build_fig6_derivation(pts, gamma, B_unnorm, allow_cut=True, expected_type=Star, tm_cache=cache)
    c_unnorm_used = d_cun[1][2]
    B_unnorm_used = d_Bun[1][2]

    # Step 3: derive Gamma |- c (M . []) : c_unnorm via axiom + convL(Cut_4) + PiL + Select_c
    #   3a) Cut_4 (C' = C = * in S, 3rd premiss dwf_g): derive Gamma |- <M_used/x> T_c[3] : * directly
    d_Star_g, _ = build_fig6_derivation(pts, gamma, Star, allow_cut=True, tm_cache=cache)
    dwf_g = d_Star_g[2][0]
    d_c_ax = ("axiom", ("ls", gamma, c_unnorm_used, ("Nil",), c_unnorm_used), (d_cun,))
    g_x = gamma + (("x", T_M),)
    d_Tc_body, _ = build_fig6_derivation(pts, g_x, T_c[3], allow_cut=True, expected_type=Star, tm_cache=cache)
    Tc_body_used = d_Tc_body[1][2]
    c_subst_used = ("Subst", M_used, "x", Tc_body_used)
    d_c_sub_sort = ("Cut_4", ("tm", gamma, c_subst_used, Star), (d_M_g, d_Tc_body, dwf_g))
    d_c_convL = ("convL", ("ls", gamma, c_subst_used, ("Nil",), c_unnorm_used), (d_c_ax, d_c_sub_sort))
    T_c_used = ("Pi", "x", T_M, Tc_body_used)
    d_Tc_used, _ = build_fig6_derivation(pts, gamma, T_c_used, allow_cut=True, expected_type=Star, tm_cache=cache)
    d_c_pil = ("PiL", ("ls", gamma, T_c_used, ("Cons", M_used, ("Nil",)), c_unnorm_used), (d_Tc_used, d_M_g, d_c_convL))
    assert alpha_eq(T_c_used, T_c)
    d_cM = ("Select", ("tm", gamma, c_M_term, c_unnorm_used), (d_c_pil,))

    # Step 4: derive Gamma; B_unnorm_used |- c (M . []) . [] : q via axiom(q) + convL(Cut_4) + PiL
    d_q_ax = ("axiom", ("ls", gamma, q, ("Nil",), q), (d_q,))
    y_b = B_unnorm_used[1]
    assert y_b not in env_dom(gamma) and y_b not in fv(B_unnorm_used[3])
    d_q_ext, _ = build_fig6_derivation(pts, gamma + ((y_b, c_unnorm_used),), q, allow_cut=True, expected_type=Star, tm_cache=cache)
    q_sub_used = ("Subst", c_M_term, y_b, q)
    d_q_sub_sort = ("Cut_4", ("tm", gamma, q_sub_used, Star), (d_cM, d_q_ext, dwf_g))
    d_q_convL = ("convL", ("ls", gamma, q_sub_used, ("Nil",), q), (d_q_ax, d_q_sub_sort))
    assert alpha_eq(B_unnorm_used[2], c_unnorm_used) and alpha_eq(B_unnorm_used[3], q)
    d_B_pil = ("PiL", ("ls", gamma, B_unnorm_used, ("Cons", c_M_term, ("Nil",)), q), (d_Bun, d_cM, d_q_convL))

    # Step 5: derive Gamma; <M_used/x> B_body |- c (M . []) . [] : q via convL(Cut_4)
    d_Bbody, _ = build_fig6_derivation(pts, g_x, B_body, allow_cut=True, expected_type=Star, tm_cache=cache)
    Bbody_used = d_Bbody[1][2]
    assert alpha_eq(Bbody_used, B_body)
    B_subst_used = ("Subst", M_used, "x", Bbody_used)
    d_B_sub_sort = ("Cut_4", ("tm", gamma, B_subst_used, Star), (d_M_g, d_Bbody, dwf_g))
    d_B_convL = ("convL", ("ls", gamma, B_subst_used, ("Cons", c_M_term, ("Nil",)), q), (d_B_pil, d_B_sub_sort))

    # Step 6: PiL(T_h, M_used) ==> Gamma; T_h |- M_used . (c (M_used . [])) . [] : q
    l_t = ("Cons", M_used, ("Cons", c_M_term, ("Nil",)))
    d_h_pil = ("PiL", ("ls", gamma, T_h, l_t, q), (d_Th, d_M_g, d_B_convL))

    # Step 7: Select_h ==> Gamma |- h (M_used . (c (M_used . [])) . []) : q
    t_used = ("ContV", "h", l_t)
    d_t = ("Select", ("tm", gamma, t_used, q), (d_h_pil,))

    # Independently verify the ENTIRE Figure 6 derivation DAG from root d_t!
    t_counts = verify_fig6_tree(pts, d_t)
    assert d_t[1][0] == "tm" and d_t[1][1] == gamma
    assert alpha_eq(d_t[1][2], t) and d_t[1][3] == q
    assert t_counts.get("Cut_3", 0) >= 1 and t_counts.get("Cut_4", 0) >= 3

    # Also verify non-termination of leftmost-outermost beta-reduction of B(loop) and B(loop_q)
    # (sanity check accompanying the exact mathematical proof via SR + normal-form inversion!)
    B_loop = B_term(loop)
    B_loop_q = B_term(loop_q)
    assert pts_fv(B_loop) == set()
    assert pts_fv(B_loop_q) == {"q"}
    c_loop = B_loop
    c_loop_q = B_loop_q
    for _ in range(40):
        n1 = pts_step_lo(c_loop)
        n2 = pts_step_lo(c_loop_q)
        assert n1 is not None and n2 is not None, "Unexpectedly normalized!"
        c_loop = n1
        c_loop_q = n2

    # Verify inversion step: check that B_body matches shape Pi u. ((P (x delta L1 L2 q) -> q) -> q)
    assert T_h[0] == "Pi" and T_h[1] == "x" and alpha_eq(T_h[2], T_M)
    assert B_body[0] == "Pi" and B_body[3] == q
    assert B_body[2][0] == "Pi" and B_body[2][3] == q
    assert B_body[2][2][0] == "ContV" and B_body[2][2][1] == "P"

    print(
        f"[PASS] {name}: |T_M|={pts_size(B_term(T_M))}, |B(loop)|={pts_size(B_loop)}, "
        f"|B(loop)^40|={pts_size(c_loop)}, |B(loop q)^40|={pts_size(c_loop_q)}, "
        f"explicit Fig. 6 trees verified (loop: Cut_3={loop_counts['Cut_3']}, Cut_4={loop_counts['Cut_4']}; "
        f"t: Cut_3={t_counts['Cut_3']}, Cut_4={t_counts['Cut_4']})."
    )


def verify_B_list_substl_regression():
    """Regression test for VoR Figure 3 (p. 9): B_y(<P/x> l) = {B(P)/x} B_y(l) (incl. capture)."""
    head = ("V", "y")
    P = ("ContV", "y", ("Nil",))  # free var 'y' matches head to test capture avoidance!
    l = ("Cons", ("ContV", "x", ("Nil",)), ("Cons", ("ContV", "y", ("Nil",)), ("Nil",)))
    sub_term = ("ContV", "h", ("SubstL", P, "x", l))
    got = B_term(sub_term)
    exp = B_term(xsubst_nf(sub_term))
    assert pts_de_bruijn(got) == pts_de_bruijn(exp), f"B_list SubstL mismatch: {got} vs {exp}"
    # Also test directly with head containing 'x' free (must not be captured by substitution on x)
    head_x = ("V", "x")
    got2 = B_list(head_x, ("SubstL", ("ContV", "z", ("Nil",)), "x", l))
    exp2 = ("App", ("App", ("V", "x"), ("V", "z")), ("V", "y"))
    assert pts_de_bruijn(got2) == pts_de_bruijn(exp2), f"B_list SubstL head-x mismatch: {got2} vs {exp2}"
    # And with head = V("y") directly colliding with fresh variable base "y"
    got3 = B_list(head, ("SubstL", P, "x", l))
    exp3 = ("App", ("App", ("V", "y"), ("V", "y")), ("V", "y"))
    assert pts_de_bruijn(got3) == pts_de_bruijn(exp3), f"B_list SubstL head-y mismatch: {got3} vs {exp3}"
    print("[PASS] B_list(SubstL) Figure 3 regression: capture-avoiding translation verified.")


def verify_ast_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_names = {"fl" + "oat", "comp" + "lex", "Deci" + "mal", "Frac" + "tion", "ev" + "al", "ex" + "ec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("fl" + "oat", "comp" + "lex"):
            raise AssertionError(f"Non-exact numeric literal found: {node.value!r}")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"Forbidden identifier found: {node.id}")
        if isinstance(node, ast.Attribute) and node.attr in forbidden_names:
            raise AssertionError(f"Forbidden attribute found: {node.attr}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Division operator '/' or '//' found")
    print("[PASS] AST purity check: 0 float/complex literals, 0 forbidden identifiers, 0 '/' or '//' divisions.")


def main():
    verify_B_list_substl_regression()
    verify_pts_case(PTS_LAMBDA_STAR, "*")
    verify_pts_case(PTS_LAMBDA_C_UMINUS, "Box")
    verify_ast_purity()


if __name__ == "__main__":
    main()
