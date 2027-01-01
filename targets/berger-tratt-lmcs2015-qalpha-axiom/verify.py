"""Independent standalone pure-integer verifier for:
targets/berger-tratt-lmcs2015-qalpha-axiom/PROOF.md

Strictly stdlib ast, signal, sys only (zero floats, zero '/').
Verifies:
  1. Exact syntactic proof-checker kernel for FOL+equality, (q1)-(q5),
     (q6_sound), (q6_res), (term_q), bound-anchor alpha-renaming, and definitional
     exists := ~forall ~ (Lemma 1 uses zero ax6_sound calls).
  2. Complete machine-checked derivations of:
       - Lemma 1: (q5_exists) <x>_m{exists a. phi} -> exists a. <x>_m{phi}
       - Theorem 1: (q_alpha) both directions (<=, => Case 1 n=m, => Case 2 n!=m)
         for multiple formulas A (incl. extra free variables and modal x)
       - Remark Sec 4: (e_alpha) via (e1)-(e5), (e6_sound), (term_e)
  3. Negative controls: violating m not in FV(A,B) on (q6_res), m not in FV(A)
     on (q4), a in {x,m} on (q5), n=x or n in FV(A) on alpha-rename, capture
     check on subst, unsound literal printed (q6) countermodel, and (term_q)
     failure model with divergent code value outside domain alpha.
  4. Finite quasi-quote semantic models (incl. alpha-equivalent code terms)
     checking soundness of (q1)-(q5), (q6_sound), (term_q), and (q_alpha).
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
        "pow",
        "input",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    found_imports = set()
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name.split(".")[0])
                assert alias.name in allowed_imports, alias.name
        elif isinstance(node, ast.ImportFrom):
            mod = node.module.split(".")[0] if node.module else ""
            assert mod in allowed_imports, node.module
            found_imports.add(mod)
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), node.value
        elif isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        elif isinstance(node, ast.Attribute):
            assert node.attr != "argv", "forbidden sys.argv access"
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, node.id
    assert found_imports == allowed_imports, sorted(found_imports)
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(found_imports))
        + " nodes="
        + str(node_count)
    )


# ---------------- Formula AST ----------------
# ("TOP",) | ("BOT",) | ("PRED", name, (v1,...)) | ("EQ", x, y)
# ("NOT", a) | ("AND", a, b) | ("OR", a, b) | ("IMP", a, b) | ("IFF", a, b)
# ("FORALL", v, body) | ("EXISTS", v, body)
# ("MODAL", kind, subj_tuple, anchor, body)   kind in ("Q", "E")
TOP = ("TOP",)
BOT = ("BOT",)


def pred(name, *args):
    return ("PRED", name, tuple(args))


def eq(x, y):
    return ("EQ", x, y)


def f_not(a):
    return ("NOT", a)


def f_and(a, b):
    return ("AND", a, b)


def f_or(a, b):
    return ("OR", a, b)


def f_imp(a, b):
    return ("IMP", a, b)


def f_iff(a, b):
    return ("IFF", a, b)


def f_forall(v, body):
    return ("FORALL", v, body)


def f_exists(v, body):
    # Definitional in Berger-Tratt (main.tex:633-635, VoR p. 8): exists v. body := ~forall v. ~body
    return f_not(f_forall(v, f_not(body)))


def quote(x, m, body):
    return ("MODAL", "Q", (x,), m, body)


def app_m(x, y, m, body):
    return ("MODAL", "E", (x, y), m, body)


def modal(kind, subj, m, body):
    return ("MODAL", kind, tuple(subj), m, body)


def fv(f):
    tag = f[0]
    if tag in ("TOP", "BOT"):
        return frozenset()
    if tag == "PRED":
        return frozenset(f[2])
    if tag == "EQ":
        return frozenset((f[1], f[2]))
    if tag == "NOT":
        return fv(f[1])
    if tag in ("AND", "OR", "IMP", "IFF"):
        return fv(f[1]) | fv(f[2])
    if tag in ("FORALL", "EXISTS"):
        return fv(f[2]) - frozenset((f[1],))
    if tag == "MODAL":
        return (fv(f[4]) - frozenset((f[3],))) | frozenset(f[2])
    raise AssertionError(tag)


def all_vars(f):
    tag = f[0]
    if tag in ("TOP", "BOT"):
        return frozenset()
    if tag == "PRED":
        return frozenset(f[2])
    if tag == "EQ":
        return frozenset((f[1], f[2]))
    if tag == "NOT":
        return all_vars(f[1])
    if tag in ("AND", "OR", "IMP", "IFF"):
        return all_vars(f[1]) | all_vars(f[2])
    if tag in ("FORALL", "EXISTS"):
        return frozenset((f[1],)) | all_vars(f[2])
    if tag == "MODAL":
        return frozenset(f[2]) | frozenset((f[3],)) | all_vars(f[4])
    raise AssertionError(tag)


def fresh_var(avoid, prefix="_v"):
    i = 0
    while True:
        c = prefix + str(i)
        if c not in avoid:
            return c
        i += 1


def subst(f, old, new):
    if old == new:
        return f
    tag = f[0]
    if tag in ("TOP", "BOT"):
        return f
    if tag == "PRED":
        return ("PRED", f[1], tuple(new if v == old else v for v in f[2]))
    if tag == "EQ":
        return eq(new if f[1] == old else f[1], new if f[2] == old else f[2])
    if tag == "NOT":
        return f_not(subst(f[1], old, new))
    if tag in ("AND", "OR", "IMP", "IFF"):
        return (tag, subst(f[1], old, new), subst(f[2], old, new))
    if tag in ("FORALL", "EXISTS"):
        v, body = f[1], f[2]
        if v == old:
            return f
        if v == new:
            nv = fresh_var(all_vars(body) | {old, new}, "_b")
            body = subst(body, v, nv)
            v = nv
        return (tag, v, subst(body, old, new))
    if tag == "MODAL":
        kind, subj, m, body = f[1], f[2], f[3], f[4]
        nsub = tuple(new if v == old else v for v in subj)
        if m == old:
            return modal(kind, nsub, m, body)
        if m == new and old in fv(body):
            nm = fresh_var(all_vars(body) | set(nsub) | {old, new}, "_m")
            body = subst(body, m, nm)
            m = nm
        return modal(kind, nsub, m, subst(body, old, new))
    raise AssertionError(tag)


def alpha_eq(f1, f2):
    if f1 == f2:
        return True
    if f1[0] != f2[0]:
        return False
    tag = f1[0]
    if tag in ("TOP", "BOT", "PRED", "EQ"):
        return f1 == f2
    if tag == "NOT":
        return alpha_eq(f1[1], f2[1])
    if tag in ("AND", "OR", "IMP", "IFF"):
        return alpha_eq(f1[1], f2[1]) and alpha_eq(f1[2], f2[2])
    if tag in ("FORALL", "EXISTS"):
        v1, b1 = f1[1], f1[2]
        v2, b2 = f2[1], f2[2]
        fv_v = fresh_var(all_vars(f1) | all_vars(f2), "_x")
        return alpha_eq(subst(b1, v1, fv_v), subst(b2, v2, fv_v))
    if tag == "MODAL":
        if f1[1] != f2[1] or f1[2] != f2[2]:
            return False
        fv_m = fresh_var(all_vars(f1) | all_vars(f2), "_m")
        return alpha_eq(subst(f1[4], f1[3], fv_m), subst(f2[4], f2[3], fv_m))
    raise AssertionError(tag)


def is_prop_taut(f):
    # Checks whether f is a propositional tautology treating non-Boolean nodes as atoms.
    atoms = []

    def collect(g):
        tag = g[0]
        if tag in ("TOP", "BOT"):
            return
        if tag == "NOT":
            collect(g[1])
        elif tag in ("AND", "OR", "IMP", "IFF"):
            collect(g[1])
            collect(g[2])
        else:
            for a in atoms:
                if alpha_eq(a, g):
                    return
            atoms.append(g)

    def ev(g, assign):
        tag = g[0]
        if tag == "TOP":
            return True
        if tag == "BOT":
            return False
        if tag == "NOT":
            return not ev(g[1], assign)
        if tag == "AND":
            return ev(g[1], assign) and ev(g[2], assign)
        if tag == "OR":
            return ev(g[1], assign) or ev(g[2], assign)
        if tag == "IMP":
            return (not ev(g[1], assign)) or ev(g[2], assign)
        if tag == "IFF":
            return ev(g[1], assign) == ev(g[2], assign)
        for i, a in enumerate(atoms):
            if alpha_eq(a, g):
                return assign[i]
        raise AssertionError(g)

    collect(f)
    assert len(atoms) <= 10
    for mask in range(1 << len(atoms)):
        assign = [(mask >> i) & 1 == 1 for i in range(len(atoms))]
        if not ev(f, assign):
            return False
    return True


# ---------------- Proof Kernel ----------------
# Each theorem is a sequent (hyps_tuple, concl) stored as derived facts.
class Kernel:
    def __init__(self):
        self.steps = 0
        self.ax6_sound_calls = 0

    def _rec(self, hyps, concl):
        self.steps += 1
        return (tuple(hyps), concl)

    def _in(self, f, pool):
        return any(alpha_eq(f, g) for g in pool)

    def _hyp_union(self, h1, h2):
        out = list(h1)
        for f in h2:
            if not self._in(f, out):
                out.append(f)
        return tuple(out)

    def assume(self, f):
        return self._rec((f,), f)

    def prop_taut(self, f):
        assert is_prop_taut(f), ("not prop taut", f)
        return self._rec((), f)

    def mp(self, t_imp, t_ant):
        h1, imp = t_imp
        h2, ant = t_ant
        assert imp[0] == "IMP" and alpha_eq(imp[1], ant), (imp, ant)
        return self._rec(self._hyp_union(h1, h2), imp[2])

    def imp_intro(self, hyp, t):
        h, concl = t
        rem = [x for x in h if not alpha_eq(x, hyp)]
        return self._rec(rem, f_imp(hyp, concl))

    def and_intro(self, t1, t2):
        return self._rec(self._hyp_union(t1[0], t2[0]), f_and(t1[1], t2[1]))

    def and_eliml(self, t):
        assert t[1][0] == "AND"
        return self._rec(t[0], t[1][1])

    def and_elimr(self, t):
        assert t[1][0] == "AND"
        return self._rec(t[0], t[1][2])

    def iff_intro(self, t_lr, t_rl):
        assert t_lr[1][0] == "IMP" and t_rl[1][0] == "IMP"
        assert alpha_eq(t_lr[1][1], t_rl[1][2]) and alpha_eq(t_lr[1][2], t_rl[1][1])
        return self._rec(
            self._hyp_union(t_lr[0], t_rl[0]), f_iff(t_lr[1][1], t_lr[1][2])
        )

    def iff_mp(self, t_iff, t_l):
        assert t_iff[1][0] == "IFF" and alpha_eq(t_iff[1][1], t_l[1])
        return self._rec(self._hyp_union(t_iff[0], t_l[0]), t_iff[1][2])

    def iff_mpr(self, t_iff, t_r):
        assert t_iff[1][0] == "IFF" and alpha_eq(t_iff[1][2], t_r[1])
        return self._rec(self._hyp_union(t_iff[0], t_r[0]), t_iff[1][1])

    def ug(self, v, t):
        for h in t[0]:
            assert v not in fv(h), ("ug capture", v, h)
        return self._rec(t[0], f_forall(v, t[1]))

    def ui(self, t, term_v):
        assert t[1][0] == "FORALL"
        return self._rec(t[0], subst(t[1][2], t[1][1], term_v))

    def dm_exists(self, a, phi):
        return self._rec((), f_iff(f_exists(a, phi), f_not(f_forall(a, f_not(phi)))))

    def ex_intro(self, a, phi, witness):
        # From phi[witness/a] deduce exists a. phi
        inst = subst(phi, a, witness)
        return self._rec((inst,), f_exists(a, phi))

    def ex_elim(self, t_ex, eigen, t_body):
        # From hyps |- ~forall a. ~phi and hyps', phi[eigen/a] |- C (eigen fresh), deduce C
        assert (
            t_ex[1][0] == "NOT"
            and t_ex[1][1][0] == "FORALL"
            and t_ex[1][1][2][0] == "NOT"
        ), t_ex[1]
        a, phi = t_ex[1][1][1], t_ex[1][1][2][1]
        inst = subst(phi, a, eigen)
        concl = t_body[1]
        assert eigen not in fv(concl), ("ex_elim eigen in concl", eigen, concl)
        rem = [h for h in t_body[0] if not alpha_eq(h, inst)]
        assert len(rem) < len(t_body[0]), ("ex_elim missing eigen hypothesis", inst)
        for h in self._hyp_union(t_ex[0], rem):
            assert eigen not in fv(h), ("ex_elim eigen in hyp", eigen, h)
        return self._rec(self._hyp_union(t_ex[0], rem), concl)

    def eq_refl(self, m):
        return self._rec((), eq(m, m))

    def eq_sym_trans(self, m, a, n):
        return self._rec((), f_imp(f_and(eq(m, a), eq(n, a)), eq(m, n)))

    # Modal axioms (parameterized by kind in {"Q", "E"})
    def ax1(self, kind, subj, m, A, B):
        return self._rec(
            (),
            f_iff(
                f_and(modal(kind, subj, m, A), modal(kind, subj, m, B)),
                modal(kind, subj, m, f_and(A, B)),
            ),
        )

    def ax2(self, kind, subj, m, A):
        return self._rec(
            (),
            f_imp(modal(kind, subj, m, f_not(A)), f_not(modal(kind, subj, m, A))),
        )

    def ax3(self, kind, subj, m, A, B):
        return self._rec(
            (),
            f_iff(
                f_and(modal(kind, subj, m, A), f_not(modal(kind, subj, m, B))),
                modal(kind, subj, m, f_and(A, f_not(B))),
            ),
        )

    def ax4(self, kind, subj, m, A, B):
        assert m not in fv(A), ("ax4 violation: m in FV(A)", m, A)
        return self._rec(
            (),
            f_iff(
                modal(kind, subj, m, f_and(A, B)),
                f_and(A, modal(kind, subj, m, B)),
            ),
        )

    def ax5(self, kind, subj, m, a, A):
        assert a not in subj and a != m, ("ax5 violation", a, subj, m)
        return self._rec(
            (),
            f_iff(
                modal(kind, subj, m, f_forall(a, A)),
                f_forall(a, modal(kind, subj, m, A)),
            ),
        )

    def ax6_sound(self, kind, subj, m, A, B):
        self.ax6_sound_calls += 1
        return self._rec(
            (),
            f_imp(
                f_and(f_forall(m, f_imp(A, B)), modal(kind, subj, m, A)),
                modal(kind, subj, m, B),
            ),
        )

    def ax6_res(self, kind, subj, m, A, B):
        assert m not in fv(A) and m not in fv(B), ("ax6_res violation", m, A, B)
        return self._rec(
            (),
            f_imp(
                f_and(f_imp(A, B), modal(kind, subj, m, A)),
                modal(kind, subj, m, B),
            ),
        )

    def ax_term(self, kind, subj, m, A):
        w = fresh_var(all_vars(A) | set(subj) | {m}, "_t")
        conv_m = f_exists(w, eq(m, w))
        return self._rec(
            (),
            f_iff(modal(kind, subj, m, A), modal(kind, subj, m, f_and(A, conv_m))),
        )

    def ax_alpha_rename(self, kind, subj, m, n, A):
        assert n not in subj and n not in fv(A), ("alpha_rename violation", n, subj, A)
        return self._rec(
            (), f_iff(modal(kind, subj, m, A), modal(kind, subj, n, subst(A, m, n)))
        )

    def weaken_modal(self, kind, subj, m, t_forall_imp, t_mod_a):
        # Derived convenience: from |- forall m.(A -> B) and H |- M_m{A}, get H |- M_m{B}
        assert t_forall_imp[1][0] == "FORALL"
        mv = t_forall_imp[1][1]
        imp = t_forall_imp[1][2]
        assert mv == m and imp[0] == "IMP"
        ax = self.ax6_sound(kind, subj, m, imp[1], imp[2])
        return self.mp(ax, self.and_intro(t_forall_imp, t_mod_a))


def derive_lemma1_q5_exists(K, kind, subj, m, a, phi):
    # Lemma 1: M_m{exists a. phi} -> exists a. M_m{phi}  (a not in subj U {m})
    # Uses ONLY (q1), (q2), (q3), (q5), and definitional exists := ~forall ~ (ZERO ax6_sound calls!).
    ax6_before = K.ax6_sound_calls
    ex_phi = f_exists(a, phi)  # ~forall a. ~phi
    fa_nf = f_forall(a, f_not(phi))
    h1 = K.assume(modal(kind, subj, m, ex_phi))
    h2 = K.assume(f_not(f_exists(a, modal(kind, subj, m, phi))))
    # Step 1: forall a. ~M_m{phi} (by prop taut on definitional ~~forall a. ~M_m{phi})
    fa_not_m = K.mp(
        K.prop_taut(
            f_imp(
                f_not(f_exists(a, modal(kind, subj, m, phi))),
                f_forall(a, f_not(modal(kind, subj, m, phi))),
            )
        ),
        h2,
    )
    # Step 2: instantiate at a
    not_m_phi = K.ui(fa_not_m, a)
    # Step 3: q3 -> M_m{(exists a. phi) & ~phi}
    c12 = K.and_intro(h1, not_m_phi)
    m_conj = K.iff_mp(K.ax3(kind, subj, m, ex_phi, phi), c12)
    # Step 4: q1 -> M_m{~phi}
    m_not_phi = K.and_elimr(K.iff_mpr(K.ax1(kind, subj, m, ex_phi, f_not(phi)), m_conj))
    # Step 5: UG on a (a not in FV(h1), a not in FV(h2))
    fa_m_not_phi = K.ug(a, m_not_phi)
    # Step 6: q5 -> M_m{forall a. ~phi}
    m_fa_not_phi = K.iff_mpr(K.ax5(kind, subj, m, a, f_not(phi)), fa_m_not_phi)
    # Step 7: apply (q2) directly to h1 = M_m{~forall a. ~phi} with A := forall a. ~phi
    #         to get ~M_m{forall a. ~phi}, directly contradicting Step 6!
    not_m_fa_not_phi = K.mp(K.ax2(kind, subj, m, fa_nf), h1)
    bot = K.mp(
        K.prop_taut(
            f_imp(
                f_and(m_fa_not_phi[1], not_m_fa_not_phi[1]),
                f_exists(a, modal(kind, subj, m, phi)),
            )
        ),
        K.and_intro(m_fa_not_phi, not_m_fa_not_phi),
    )
    # Discharge h2 by RAA: (~X -> X) -> X
    imp_h2 = K.imp_intro(h2[1], bot)
    res = K.mp(
        K.prop_taut(
            f_imp(
                imp_h2[1],
                f_exists(a, modal(kind, subj, m, phi)),
            )
        ),
        imp_h2,
    )
    thm = K.imp_intro(h1[1], res)
    assert len(thm[0]) == 0
    assert K.ax6_sound_calls == ax6_before, "Lemma 1 must NOT use ax6_sound!"
    return thm


def derive_theorem1_alpha(K, kind, subj, m, n, A):
    # Theorem 1: M_m{A} <-> M_n{M_m{A & m = n}}
    # Side conditions: n not in subj, and (n in FV(A) => n == m)
    assert n not in subj
    assert (n not in fv(A)) or (n == m)

    lhs = modal(kind, subj, m, A)
    rhs = modal(kind, subj, n, modal(kind, subj, m, f_and(A, eq(m, n))))

    # -------- Direction (<=) --------
    h_rhs = K.assume(rhs)
    imp_drop = K.ug(m, K.prop_taut(f_imp(f_and(A, eq(m, n)), A)))
    h_inner = K.assume(modal(kind, subj, m, f_and(A, eq(m, n))))
    s1 = K.weaken_modal(kind, subj, m, imp_drop, h_inner)
    s1_imp = K.ug(n, K.imp_intro(h_inner[1], s1))
    s2 = K.weaken_modal(kind, subj, n, s1_imp, h_rhs)
    # n not in FV(lhs)
    assert n not in fv(lhs)
    t_to_top = K.ug(n, K.prop_taut(f_imp(lhs, f_and(lhs, TOP))))
    s3_pre = K.weaken_modal(kind, subj, n, t_to_top, s2)
    s3 = K.and_eliml(K.iff_mp(K.ax4(kind, subj, n, lhs, TOP), s3_pre))
    dir_rl = K.imp_intro(h_rhs[1], s3)
    assert len(dir_rl[0]) == 0

    # -------- Direction (=>) --------
    h_lhs = K.assume(lhs)
    if n == m:
        # Case 1: n == m
        refl_m = K.eq_refl(m)
        imp_c1 = K.ug(
            m,
            K.mp(
                K.prop_taut(f_imp(refl_m[1], f_imp(A, f_and(A, eq(m, m))))),
                refl_m,
            ),
        )
        c1_1 = K.weaken_modal(kind, subj, m, imp_c1, h_lhs)
        c1_2 = K.weaken_modal(kind, subj, m, K.ug(m, K.prop_taut(f_imp(A, TOP))), h_lhs)
        assert m not in fv(c1_1[1])
        c1_3 = K.iff_mpr(K.ax4(kind, subj, m, c1_1[1], TOP), K.and_intro(c1_1, c1_2))
        c1_4 = K.weaken_modal(
            kind, subj, m, K.ug(m, K.prop_taut(f_imp(f_and(c1_1[1], TOP), c1_1[1]))), c1_3
        )
        dir_lr = K.imp_intro(h_lhs[1], c1_4)
    else:
        # Case 2: n != m (hence n not in FV(A))
        assert n not in fv(A)
        a = fresh_var(all_vars(A) | set(subj) | {m, n}, "_a")
        t_term = K.ax_term(kind, subj, m, A)
        c2_1 = K.iff_mp(t_term, h_lhs)
        # Extract witness var used by ax_term (definitional EXISTS: ~forall w. ~eq)
        w_term = t_term[1][2][4][2][1][1]
        # c2_2: both M_m{A} and M_m{exists w. m = w}
        c2_2 = K.and_elimr(
            K.iff_mpr(
                K.ax1(kind, subj, m, A, f_exists(w_term, eq(m, w_term))), c2_1
            )
        )
        # c2_3: exists w. M_m{m = w} via Lemma 1
        lem1 = derive_lemma1_q5_exists(K, kind, subj, m, w_term, eq(m, w_term))
        c2_3 = K.mp(lem1, c2_2)
        # c2_4: assume M_m{m = a}
        h_wit = K.assume(modal(kind, subj, m, eq(m, a)))
        c2_4 = K.iff_mp(K.ax1(kind, subj, m, A, eq(m, a)), K.and_intro(h_lhs, h_wit))
        # c2_5: alpha-rename m -> n in M_m{m = a}
        c2_5 = K.iff_mp(K.ax_alpha_rename(kind, subj, m, n, eq(m, a)), h_wit)
        # c2_6: q4 right-to-left (n not in FV(c2_4))
        assert n not in fv(c2_4[1])
        c2_6 = K.iff_mpr(
            K.ax4(kind, subj, n, c2_4[1], eq(n, a)), K.and_intro(c2_4, c2_5)
        )
        # c2_7: q4 on inner M_m (m not in FV(n = a))
        assert m not in fv(eq(n, a))
        c2_7_iff = K.ax4(kind, subj, m, eq(n, a), f_and(A, eq(m, a)))
        # Note: ax4 gives M_m{(n=a) & (A & m=a)} <-> ((n=a) & M_m{A & m=a}), so align order!
        h_eqna = K.assume(eq(n, a))
        h_c24 = K.assume(c2_4[1])
        pulled = K.iff_mpr(c2_7_iff, K.and_intro(h_eqna, h_c24))
        # Push into exact target inside outer M_n
        st_eq = K.eq_sym_trans(m, a, n)
        inner_imp = K.ug(
            m,
            K.mp(
                K.prop_taut(
                    f_imp(
                        st_eq[1],
                        f_imp(
                            f_and(eq(n, a), f_and(A, eq(m, a))),
                            f_and(A, eq(m, n)),
                        ),
                    )
                ),
                st_eq,
            ),
        )
        pushed = K.weaken_modal(kind, subj, m, inner_imp, pulled)
        body_imp = K.imp_intro(
            f_and(c2_4[1], eq(n, a)),
            K.mp(
                K.imp_intro(
                    c2_4[1],
                    K.mp(
                        K.imp_intro(eq(n, a), pushed),
                        K.and_elimr(K.assume(f_and(c2_4[1], eq(n, a)))),
                    ),
                ),
                K.and_eliml(K.assume(f_and(c2_4[1], eq(n, a)))),
            ),
        )
        c2_9 = K.weaken_modal(kind, subj, n, K.ug(n, body_imp), c2_6)
        # Exists-elimination on c2_3 with eigenvar a
        dir_lr = K.imp_intro(h_lhs[1], K.ex_elim(c2_3, a, c2_9))
    assert len(dir_lr[0]) == 0
    return K.iff_intro(dir_lr, dir_rl)


def expect_fail(fn):
    try:
        fn()
    except AssertionError:
        return True
    raise AssertionError("negative control unexpectedly passed!")


def suite1_kernel_derivations():
    K = Kernel()
    # Derive (q_alpha) for multiple A shapes (Case 1 n=m, Case 2 n!=m, extra free var k, modal x)
    q_cases = [
        (("x",), "m", "m", pred("P", "m")),
        (("x",), "m", "n", pred("P", "m")),
        (("x",), "m", "n", f_and(pred("P", "m"), pred("Q", "k"))),
        (("x",), "m", "n", f_and(pred("P", "m"), pred("R", "x"))),
        (("x",), "m", "n", TOP),
    ]
    for subj, m, n, A in q_cases:
        thm = derive_theorem1_alpha(K, "Q", subj, m, n, A)
        assert len(thm[0]) == 0 and thm[1][0] == "IFF"
        assert alpha_eq(thm[1][1], quote(subj[0], m, A))
        assert alpha_eq(thm[1][2], quote(subj[0], n, quote(subj[0], m, f_and(A, eq(m, n)))))

    # Derive (e_alpha) via (e1)-(e5), (e6_sound), (term_e) for App^t line 8!
    thm_e = derive_theorem1_alpha(
        K, "E", ("m", "n"), "u", "z", f_and(pred("B1"), pred("B2"))
    )
    assert len(thm_e[0]) == 0 and thm_e[1][0] == "IFF"
    assert alpha_eq(thm_e[1][1], app_m("m", "n", "u", f_and(pred("B1"), pred("B2"))))
    assert alpha_eq(
        thm_e[1][2],
        app_m(
            "m",
            "n",
            "z",
            app_m("m", "n", "u", f_and(f_and(pred("B1"), pred("B2")), eq("u", "z"))),
        ),
    )
    print(
        "SUITE1_KERNEL_DERIVATIONS=PASS q_cases="
        + str(len(q_cases))
        + " e_alpha=OK steps="
        + str(K.steps)
    )


def suite2_negative_controls():
    K = Kernel()
    # 1. Violating m not in FV(A, B) on (q6_res)
    assert expect_fail(lambda: K.ax6_res("Q", ("x",), "m", eq("m", "c5"), eq("m", "c6")))
    assert expect_fail(lambda: K.ax6_res("Q", ("x",), "m", pred("P", "k"), eq("m", "c6")))
    # 2. Violating m not in FV(A) on (q4)
    assert expect_fail(lambda: K.ax4("Q", ("x",), "m", eq("m", "c5"), TOP))
    # 3. Violating a not in subj or a != m on (q5)
    assert expect_fail(lambda: K.ax5("Q", ("x",), "m", "m", pred("P", "m")))
    assert expect_fail(lambda: K.ax5("Q", ("x",), "m", "x", pred("P", "x")))
    # 4. Violating n != x or n in FV(A) on bound-anchor alpha-rename
    assert expect_fail(lambda: K.ax_alpha_rename("Q", ("x",), "m", "x", pred("P", "m")))
    assert expect_fail(lambda: K.ax_alpha_rename("Q", ("x",), "m", "n", pred("P", "n")))
    # 5. Capture-avoiding subst test (definitional exists: ("NOT", ("FORALL", v, ("NOT", eq))))
    f_cap = f_exists("y", eq("x", "y"))
    f_sub = subst(f_cap, "x", "y")
    assert f_sub[1][1] != "y" and f_sub[1][2][1][1] == "y" and f_sub[1][2][1][2] == f_sub[1][1]
    # 6. Countermodel to literal printed (q6): x = <5>, A = (m=5), B = (m=6), env(m)=0
    #    env(m)=0 => A is False => A->B is True; <x>_m{A} evaluates at V=5 => True;
    #    <x>_m{B} evaluates at V=5 => False! Meanwhile forall m.(A->B) is False!
    dom = (0, 1, 2)  # values in alpha; code 5 -> val 1, code 6 -> val 2

    def eval_f(f, env, q_eval):
        tag = f[0]
        if tag == "TOP":
            return True
        if tag == "BOT":
            return False
        if tag == "EQ":
            return env[f[1]] == env[f[2]]
        if tag == "NOT":
            return not eval_f(f[1], env, q_eval)
        if tag == "AND":
            return eval_f(f[1], env, q_eval) and eval_f(f[2], env, q_eval)
        if tag == "IMP":
            return (not eval_f(f[1], env, q_eval)) or eval_f(f[2], env, q_eval)
        if tag == "FORALL":
            v, body = f[1], f[2]
            return all(eval_f(body, dict(env, **{v: d}), q_eval) for d in dom)
        if tag == "EXISTS":
            v, body = f[1], f[2]
            return any(eval_f(body, dict(env, **{v: d}), q_eval) for d in dom)
        if tag == "MODAL":
            val = q_eval(env[f[2][0]])
            if val is None:
                return False
            return eval_f(f[4], dict(env, **{f[3]: val}), q_eval)
        raise AssertionError(tag)

    q_std = lambda c: c  # code c evaluates to value c in dom
    env0 = {"x": 1, "m": 0, "c5": 1, "c6": 2}
    A_bad = eq("m", "c5")
    B_bad = eq("m", "c6")
    # Literal printed (q6) FAILS:
    assert eval_f(f_imp(A_bad, B_bad), env0, q_std)
    assert eval_f(quote("x", "m", A_bad), env0, q_std)
    assert not eval_f(quote("x", "m", B_bad), env0, q_std)
    # Sound (q6_sound) HOLDS (antecedent forall m.(A->B) is False!):
    assert not eval_f(f_forall("m", f_imp(A_bad, B_bad)), env0, q_std)
    # 7. Without term_q: a divergent code value bot = 99 outside dom=(0,1,2)
    #    falsifies (term_q) <x>_m{True} <-> <x>_m{exists w. m=w}!
    q_div = lambda c: 99 if c == 99 else c
    env_div = {"x": 99, "m": 0}
    assert eval_f(quote("x", "m", TOP), env_div, q_div)
    assert not eval_f(quote("x", "m", f_exists("w", eq("m", "w"))), env_div, q_div)
    print("SUITE2_NEGATIVE_CONTROLS=PASS controls=7")


def suite3_finite_semantic_models():
    # Finite model with alpha-equivalent code terms mapping to the same value,
    # plus a diverging code (None -> returns False for <x>_m{A}, satisfying term_q!).
    dom = (0, 1, 2)
    # Code IDs: 10=("lam y. y"), 11=("lam z. z", alpha-equiv to 10!) -> val 1;
    #           20 -> val 2; 30 -> diverges (None).
    eval_tbl = {0: 0, 1: 1, 2: 2, 10: 1, 11: 1, 20: 2, 30: None}
    codes = (0, 1, 2, 10, 11, 20, 30)

    def ev(f, env):
        tag = f[0]
        if tag == "TOP":
            return True
        if tag == "BOT":
            return False
        if tag == "PRED":
            if f[1] == "P":
                return env[f[2][0]] in (0, 1)
            return env[f[2][0]] == 2
        if tag == "EQ":
            return env[f[1]] == env[f[2]]
        if tag == "NOT":
            return not ev(f[1], env)
        if tag == "AND":
            return ev(f[1], env) and ev(f[2], env)
        if tag == "OR":
            return ev(f[1], env) or ev(f[2], env)
        if tag == "IMP":
            return (not ev(f[1], env)) or ev(f[2], env)
        if tag == "IFF":
            return ev(f[1], env) == ev(f[2], env)
        if tag == "FORALL":
            v, body = f[1], f[2]
            return all(ev(body, dict(env, **{v: d})) for d in dom)
        if tag == "EXISTS":
            v, body = f[1], f[2]
            return any(ev(body, dict(env, **{v: d})) for d in dom)
        if tag == "MODAL":
            val = eval_tbl[env[f[2][0]]]
            if val is None:
                return False
            return ev(f[4], dict(env, **{f[3]: val}))
        raise AssertionError(tag)

    # Check (q1)-(q5), (q6_sound), (term_q), and (q_alpha) on ALL environments
    # incl. alpha-equivalent code terms 10 and 11!
    checked = 0
    A_list = [pred("P", "m"), eq("m", "k"), f_and(pred("P", "m"), pred("Q", "k"))]
    B_list = [pred("Q", "m"), TOP, pred("P", "k")]
    for xv in codes:
        for mv in dom:
            for nv in dom:
                for kv in dom:
                    env = {"x": xv, "m": mv, "n": nv, "k": kv}
                    for A in A_list:
                        # (term_q)
                        assert ev(quote("x", "m", A), env) == ev(
                            quote("x", "m", f_and(A, f_exists("w", eq("m", "w")))), env
                        )
                        # (q_alpha) for n != m
                        lhs = ev(quote("x", "m", A), env)
                        rhs = ev(quote("x", "n", quote("x", "m", f_and(A, eq("m", "n")))), env)
                        assert lhs == rhs
                        # (q_alpha) for n == m
                        rhs_same = ev(quote("x", "m", quote("x", "m", f_and(A, eq("m", "m")))), env)
                        assert lhs == rhs_same
                        # (q2)
                        if ev(quote("x", "m", f_not(A)), env):
                            assert not ev(quote("x", "m", A), env)
                        for B in B_list:
                            # (q1)
                            assert (ev(quote("x", "m", A), env) and ev(quote("x", "m", B), env)) == ev(
                                quote("x", "m", f_and(A, B)), env
                            )
                            # (q3)
                            assert (ev(quote("x", "m", A), env) and not ev(quote("x", "m", B), env)) == ev(
                                quote("x", "m", f_and(A, f_not(B))), env
                            )
                            # (q6_sound)
                            if ev(f_forall("m", f_imp(A, B)), env) and ev(quote("x", "m", A), env):
                                assert ev(quote("x", "m", B), env)
                            checked += 1
                    # (q4) with m not in FV(pred("P", "k"))
                    assert ev(quote("x", "m", f_and(pred("P", "k"), pred("Q", "m"))), env) == (
                        ev(pred("P", "k"), env) and ev(quote("x", "m", pred("Q", "m")), env)
                    )
                    # (q5)
                    assert ev(quote("x", "m", f_forall("a", f_or(pred("P", "a"), eq("m", "a")))), env) == ev(
                        f_forall("a", quote("x", "m", f_or(pred("P", "a"), eq("m", "a")))), env
                    )
        # Alpha-equiv codes 10 and 11 agree on q_alpha and all formulas
    for A in A_list:
        assert ev(quote("x", "m", A), {"x": 10, "m": 0, "k": 1}) == ev(
            quote("x", "m", A), {"x": 11, "m": 0, "k": 1}
        )
    print("SUITE3_FINITE_MODELS=PASS checks=" + str(checked) + " codes=" + str(len(codes)))


def main():
    ast_self_audit()
    suite1_kernel_derivations()
    suite2_negative_controls()
    suite3_finite_semantic_models()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
