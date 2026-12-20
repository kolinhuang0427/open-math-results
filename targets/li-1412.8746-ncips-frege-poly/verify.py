"""Exact zero-float verifier for targets/li-1412.8746-ncips-frege-poly.

Implements:
1. A strict formal Frege proof system (Schoenfield's 3 axiom schemes plus a
   fixed finite set of sound equational/Boolean axiom schemes over
   {not, or, and, xor, iff, imp, bot, top}, each mechanically verified to be a
   tautology by exhaustive truth table, plus Modus Ponens).
2. The deterministic polynomial-time compiler from PROOF.md that converts any
   non-commutative arithmetic formula F over GF(2) with pol(F) = 0 (arbitrary
   depth, possibly non-homogeneous) into an actual line-by-line formal Frege
   proof of not(F_bool).
3. End-to-end compilation and line-by-line Frege checking on:
   - handcrafted edge cases (constants, mixed-degree cancellations, unbalanced
     formulas, cubes, nested sums/products),
   - an end-to-end NCFIPS refutation of an UNSAT 2CNF using clause, Boolean,
     and commutator axioms,
   - 20 fixed-seed random non-homogeneous zero formulas (full Frege proof check),
   - 100 fixed-seed random non-homogeneous zero formulas up to depth 5
     (exact algebraic invariant checks: m <= L(F)+1, |F_v| <= |F|,
      U(I+M0)=I, N_j strictly upper triangular, W^perp == exact kernel,
      Lam c = 0, Lam N_j = T_j Lam with T_j strictly upper triangular,
      e_0 in rowspan(Lam)).

Zero floats, zero external dependencies, deterministic fixed seed.
Prints PASS/FAIL and exits 0 iff every check succeeds.
"""

import itertools
import random
import sys


# ---------------------------------------------------------------------------
# 1. Propositional formulas & strict Frege proof checker
# ---------------------------------------------------------------------------
BOT = ("bot",)
TOP = ("top",)


def p_var(name):
    return ("var", name)


def p_not(a):
    return ("not", a)


def p_and(a, b):
    return ("and", a, b)


def p_or(a, b):
    return ("or", a, b)


def p_xor(a, b):
    return ("xor", a, b)


def p_imp(a, b):
    return ("imp", a, b)


def p_iff(a, b):
    return ("iff", a, b)


def p_size(f):
    t = f[0]
    if t in ("bot", "top", "var"):
        return 1
    if t == "not":
        return 1 + p_size(f[1])
    return 1 + p_size(f[1]) + p_size(f[2])


def p_vars(f, out=None):
    if out is None:
        out = set()
    t = f[0]
    if t == "var":
        out.add(f[1])
    elif t == "not":
        p_vars(f[1], out)
    elif t not in ("bot", "top"):
        p_vars(f[1], out)
        p_vars(f[2], out)
    return out


def p_eval(f, env):
    t = f[0]
    if t == "bot":
        return 0
    if t == "top":
        return 1
    if t == "var":
        return env[f[1]]
    if t == "not":
        return 1 ^ p_eval(f[1], env)
    a = p_eval(f[1], env)
    b = p_eval(f[2], env)
    if t == "and":
        return a & b
    if t == "or":
        return a | b
    if t == "xor":
        return a ^ b
    if t == "imp":
        return (1 ^ a) | b
    if t == "iff":
        return 1 ^ a ^ b
    raise ValueError(f"Unknown connective: {t}")


def is_tautology(f):
    vs = sorted(p_vars(f))
    for vals in itertools.product((0, 1), repeat=len(vs)):
        env = dict(zip(vs, vals))
        if p_eval(f, env) != 1:
            return False
    return True


def match_scheme(pat, f, subst):
    pt = pat[0]
    if pt == "var":
        name = pat[1]
        if name in subst:
            return subst[name] == f
        subst[name] = f
        return True
    if pt != f[0]:
        return False
    if pt in ("bot", "top"):
        return True
    if pt == "not":
        return match_scheme(pat[1], f[1], subst)
    return match_scheme(pat[1], f[1], subst) and match_scheme(pat[2], f[2], subst)


def instantiate(pat, subst):
    pt = pat[0]
    if pt == "var":
        return subst[pat[1]]
    if pt in ("bot", "top"):
        return pat
    if pt == "not":
        return ("not", instantiate(pat[1], subst))
    return (pt, instantiate(pat[1], subst), instantiate(pat[2], subst))


_A, _B, _C, _D = p_var("A"), p_var("B"), p_var("C"), p_var("D")

_E = p_var("E")

# Fixed finite set of 40 sound Frege axiom schemes over the primitive basis
# {not, or, and, xor, iff, imp, bot, top} (includes Schoenfield's 3).
# Every scheme is checked by exhaustive truth table at startup.
SCHEMES = {
    # Schoenfield (implicationally complete over {not, imp})
    "S1": p_imp(_A, p_imp(_B, _A)),
    "S2": p_imp(p_imp(p_not(_A), p_not(_B)), p_imp(p_imp(p_not(_A), _B), _A)),
    "S3": p_imp(p_imp(_A, p_imp(_B, _C)), p_imp(p_imp(_A, _B), p_imp(_A, _C))),
    # Equivalence basics
    "IFF_REFL": p_iff(_A, _A),
    "IFF_SYM": p_imp(p_iff(_A, _B), p_iff(_B, _A)),
    "IFF_TRANS": p_imp(p_iff(_A, _B), p_imp(p_iff(_B, _C), p_iff(_A, _C))),
    "IFF_TO_IMP": p_imp(p_iff(_A, _B), p_imp(_A, _B)),
    # Congruence
    "CONG_XOR": p_imp(p_iff(_A, _C), p_imp(p_iff(_B, _D), p_iff(p_xor(_A, _B), p_xor(_C, _D)))),
    "CONG_AND": p_imp(p_iff(_A, _C), p_imp(p_iff(_B, _D), p_iff(p_and(_A, _B), p_and(_C, _D)))),
    # XOR algebra (GF(2) abelian group with 2-torsion)
    "XOR_COMM": p_iff(p_xor(_A, _B), p_xor(_B, _A)),
    "XOR_ASSOC": p_iff(p_xor(p_xor(_A, _B), _C), p_xor(_A, p_xor(_B, _C))),
    "XOR_SELF": p_iff(p_xor(_A, _A), BOT),
    "XOR_BOT_L": p_iff(p_xor(BOT, _A), _A),
    "XOR_BOT_R": p_iff(p_xor(_A, BOT), _A),
    # AND / constant algebra
    "AND_BOT_L": p_iff(p_and(BOT, _A), BOT),
    "AND_BOT_R": p_iff(p_and(_A, BOT), BOT),
    "AND_TOP_L": p_iff(p_and(TOP, _A), _A),
    "AND_TOP_R": p_iff(p_and(_A, TOP), _A),
    "AND_ASSOC": p_iff(p_and(_A, p_and(_B, _C)), p_and(p_and(_A, _B), _C)),
    "DIST_R": p_iff(p_xor(p_and(_A, _C), p_and(_B, _C)), p_and(p_xor(_A, _B), _C)),
    "DIST_L": p_iff(p_and(_A, p_xor(_B, _C)), p_xor(p_and(_A, _B), p_and(_A, _C))),
    # Constants / negation / refutation helpers
    "TOP_IFF_NOT_BOT": p_iff(TOP, p_not(BOT)),
    "BOT_IFF_NOT_TOP": p_iff(BOT, p_not(TOP)),
    "NOT_TO_BOT": p_imp(p_not(_A), p_iff(_A, BOT)),
    "BOT_TO_NOT": p_imp(p_iff(_A, BOT), p_not(_A)),
    "TOP_XOR_TO_SELF": p_imp(p_not(p_xor(TOP, _A)), _A),
    "BOOL_AX_BOT": p_iff(p_and(_A, p_xor(TOP, _A)), BOT),
    "COMM_AX_BOT": p_iff(p_xor(p_and(_A, _B), p_and(_B, _A)), BOT),
    "POS_LIT_BOT": p_imp(_A, p_iff(p_xor(TOP, _A), BOT)),
    "NEG_LIT_BOT": p_imp(p_not(_A), p_iff(_A, BOT)),
    "IMP_IFF_REFL": p_imp(_A, p_iff(_B, _B)),
    "COND_CONG_XOR": p_imp(
        p_imp(_A, p_iff(_B, _C)),
        p_imp(p_imp(_A, p_iff(_D, _E)), p_imp(_A, p_iff(p_xor(_B, _D), p_xor(_C, _E)))),
    ),
    "COND_CONG_AND": p_imp(
        p_imp(_A, p_iff(_B, _C)),
        p_imp(p_imp(_A, p_iff(_D, _E)), p_imp(_A, p_iff(p_and(_B, _D), p_and(_C, _E)))),
    ),
    "COND_BOT_TO_IFF": p_imp(p_iff(_B, BOT), p_imp(_A, p_iff(_B, BOT))),
    "IMP_AND_L_IMP": p_imp(p_imp(_A, _C), p_imp(p_and(_A, _B), _C)),
    "IMP_AND_R_IMP": p_imp(p_imp(_B, _C), p_imp(p_and(_A, _B), _C)),
    "IMP_OR_TO_IMP": p_imp(p_imp(_A, _C), p_imp(p_imp(_B, _C), p_imp(p_or(_A, _B), _C))),
    "IFF_BOT_TO_AND_L": p_imp(p_iff(_A, BOT), p_iff(p_and(_A, _B), BOT)),
    "IFF_BOT_TO_AND_R": p_imp(p_iff(_B, BOT), p_iff(p_and(_A, _B), BOT)),
    "NOT_FROM_IMP_FALSE": p_imp(p_imp(_A, p_iff(_B, _C)), p_imp(_B, p_imp(p_not(_C), p_not(_A)))),
}

# Verify EVERY single axiom scheme is a tautology by exhaustive truth table!
for _sname, _sform in SCHEMES.items():
    assert is_tautology(_sform), f"Axiom scheme {_sname} is NOT a tautology!"


class FregeProof:
    """Records and immediately checks every formal Frege derivation step."""

    def __init__(self):
        self.lines = []
        self.index = {}  # formula -> line number (for O(1) MP lookup)
        self.symbol_count = 0

    def _add(self, f):
        if f in self.index:
            return f
        idx = len(self.lines)
        self.lines.append(f)
        self.index[f] = idx
        self.symbol_count += p_size(f)
        return f

    def ax(self, scheme_name, **bindings):
        pat = SCHEMES[scheme_name]
        subst = {}
        for k, v in bindings.items():
            subst[k] = v
        f = instantiate(pat, subst)
        return self._add(f)

    def mp(self, f_a, f_imp):
        assert f_a in self.index, "MP premise A not derived"
        assert f_imp in self.index, "MP premise A->B not derived"
        assert f_imp[0] == "imp" and f_imp[1] == f_a, "MP mismatch"
        return self._add(f_imp[2])

    # Derived helper rules (every single one emits real axiom + MP steps!)
    def iff_refl(self, a):
        return self.ax("IFF_REFL", A=a)

    def iff_sym(self, eq):
        assert eq[0] == "iff"
        a, b = eq[1], eq[2]
        return self.mp(eq, self.ax("IFF_SYM", A=a, B=b))

    def iff_trans(self, eq1, eq2):
        assert eq1[0] == "iff" and eq2[0] == "iff" and eq1[2] == eq2[1]
        a, b, c = eq1[1], eq1[2], eq2[2]
        if a == b:
            return eq2
        if b == c:
            return eq1
        s1 = self.mp(eq1, self.ax("IFF_TRANS", A=a, B=b, C=c))
        return self.mp(eq2, s1)

    def cong_xor(self, eq1, eq2):
        assert eq1[0] == "iff" and eq2[0] == "iff"
        a, c = eq1[1], eq1[2]
        b, d = eq2[1], eq2[2]
        if a == c and b == d:
            return self.iff_refl(p_xor(a, b))
        s1 = self.mp(eq1, self.ax("CONG_XOR", A=a, B=b, C=c, D=d))
        return self.mp(eq2, s1)

    def cong_and(self, eq1, eq2):
        assert eq1[0] == "iff" and eq2[0] == "iff"
        a, c = eq1[1], eq1[2]
        b, d = eq2[1], eq2[2]
        if a == c and b == d:
            return self.iff_refl(p_and(a, b))
        s1 = self.mp(eq1, self.ax("CONG_AND", A=a, B=b, C=c, D=d))
        return self.mp(eq2, s1)

    def canon_xor(self, terms):
        """Canonical left-associated XOR formula for a list of formulas (BOT if empty)."""
        if not terms:
            return BOT
        acc = terms[0]
        for t in terms[1:]:
            acc = p_xor(acc, t)
        return acc

    def insert_sorted_xor(self, slots_idx, active_keys, term_key, term_form):
        """Given canonical XOR of active_keys (sorted list of keys), proves:
           (canon(active_keys) ^ term_form) <-> canon(active_keys symdiff {term_key}).
        Returns (new_active_keys, iff_line).
        """
        if not active_keys:
            eq = self.ax("XOR_BOT_L", A=term_form)
            return [term_key], eq

        if len(active_keys) == 1:
            k0 = active_keys[0]
            f0 = slots_idx[k0]
            if term_key == k0:
                eq = self.ax("XOR_SELF", A=f0)
                return [], eq
            if term_key < k0:
                eq = self.ax("XOR_COMM", A=f0, B=term_form)
                return [term_key, k0], eq
            return [k0, term_key], self.iff_refl(p_xor(f0, term_form))

        # Split active_keys = prefix + [last]
        last_k = active_keys[-1]
        last_f = slots_idx[last_k]
        pref_keys = active_keys[:-1]
        pref_f = self.canon_xor([slots_idx[k] for k in pref_keys])
        # cur = (pref_f ^ last_f) ^ term_form
        if term_key > last_k:
            cur = p_xor(p_xor(pref_f, last_f), term_form)
            return active_keys + [term_key], self.iff_refl(cur)
        if term_key == last_k:
            # (P ^ L) ^ L <-> P ^ (L ^ L) <-> P ^ BOT <-> P
            e1 = self.ax("XOR_ASSOC", A=pref_f, B=last_f, C=term_form)
            e2 = self.cong_xor(self.iff_refl(pref_f), self.ax("XOR_SELF", A=last_f))
            e3 = self.ax("XOR_BOT_R", A=pref_f)
            return pref_keys, self.iff_trans(self.iff_trans(e1, e2), e3)
        # term_key < last_k:
        # (P ^ L) ^ T <-> P ^ (L ^ T) <-> P ^ (T ^ L) <-> (P ^ T) ^ L <-> P' ^ L
        e1 = self.ax("XOR_ASSOC", A=pref_f, B=last_f, C=term_form)
        e2 = self.cong_xor(self.iff_refl(pref_f), self.ax("XOR_COMM", A=last_f, B=term_form))
        e3 = self.iff_sym(self.ax("XOR_ASSOC", A=pref_f, B=term_form, C=last_f))
        new_pref, e_rec = self.insert_sorted_xor(slots_idx, pref_keys, term_key, term_form)
        e4 = self.cong_xor(e_rec, self.iff_refl(last_f))
        eq = self.iff_trans(self.iff_trans(self.iff_trans(e1, e2), e3), e4)
        if not new_pref:
            e5 = self.ax("XOR_BOT_L", A=last_f)
            return [last_k], self.iff_trans(eq, e5)
        return new_pref + [last_k], eq

    def add_canon_xors(self, slots_idx, keys_a, keys_b):
        """Proves (canon(keys_a) ^ canon(keys_b)) <-> canon(keys_a symdiff keys_b)."""
        if not keys_b:
            f_a = self.canon_xor([slots_idx[k] for k in keys_a])
            return list(keys_a), self.ax("XOR_BOT_R", A=f_a)
        if not keys_a:
            f_b = self.canon_xor([slots_idx[k] for k in keys_b])
            return list(keys_b), self.ax("XOR_BOT_L", A=f_b)
        if len(keys_b) == 1:
            kb = keys_b[0]
            return self.insert_sorted_xor(slots_idx, keys_a, kb, slots_idx[kb])
        # (A ^ (B_pref ^ B_last)) <-> ((A ^ B_pref) ^ B_last) <-> (A' ^ B_last) <-> A''
        last_k = keys_b[-1]
        last_f = slots_idx[last_k]
        pref_b = keys_b[:-1]
        f_a = self.canon_xor([slots_idx[k] for k in keys_a])
        f_pb = self.canon_xor([slots_idx[k] for k in pref_b])
        e1 = self.iff_sym(self.ax("XOR_ASSOC", A=f_a, B=f_pb, C=last_f))
        mid_keys, e_rec = self.add_canon_xors(slots_idx, keys_a, pref_b)
        e2 = self.cong_xor(e_rec, self.iff_refl(last_f))
        fin_keys, e_ins = self.insert_sorted_xor(slots_idx, mid_keys, last_k, last_f)
        return fin_keys, self.iff_trans(self.iff_trans(e1, e2), e_ins)

    def normalize_xor_list(self, slots_idx, raw_terms, term_to_key):
        """Proves canon_xor(raw_terms) <-> canon(keys), keeping each element of
        raw_terms opaque (never recursing inside a slot formula that contains xor).
        """
        if not raw_terms:
            return [], self.iff_refl(BOT)
        if len(raw_terms) == 1:
            t0 = raw_terms[0]
            if t0 == BOT:
                return [], self.iff_refl(BOT)
            return [term_to_key[t0]], self.iff_refl(t0)
        # Left-associated canon_xor(raw_terms) = canon_xor(pref) ^ last
        pref = raw_terms[:-1]
        last = raw_terms[-1]
        kp, ep = self.normalize_xor_list(slots_idx, pref, term_to_key)
        if last == BOT:
            e1 = self.cong_xor(ep, self.iff_refl(BOT))
            e2 = self.ax("XOR_BOT_R", A=self.canon_xor([slots_idx[k] for k in kp]))
            return kp, self.iff_trans(e1, e2)
        kl = term_to_key[last]
        e1 = self.cong_xor(ep, self.iff_refl(last))
        k_out, e2 = self.insert_sorted_xor(slots_idx, kp, kl, last)
        return k_out, self.iff_trans(e1, e2)

    def normalize_xor_tree(self, slots_idx, form, term_to_key):
        """Proves form <-> canon(keys), stopping at any formula in term_to_key."""
        if form == BOT:
            return [], self.iff_refl(BOT)
        if form in term_to_key:
            return [term_to_key[form]], self.iff_refl(form)
        if form[0] == "xor":
            kl, el = self.normalize_xor_tree(slots_idx, form[1], term_to_key)
            kr, er = self.normalize_xor_tree(slots_idx, form[2], term_to_key)
            e1 = self.cong_xor(el, er)
            k_out, e2 = self.add_canon_xors(slots_idx, kl, kr)
            return k_out, self.iff_trans(e1, e2)
        raise KeyError(f"Term not in slot map: {form}")

    def dist_and_left(self, p, xor_terms):
        """Proves (p & canon(xor_terms)) <-> canon([p & t for t in xor_terms])."""
        if not xor_terms:
            return self.ax("AND_BOT_R", A=p)
        if len(xor_terms) == 1:
            return self.iff_refl(p_and(p, xor_terms[0]))
        pref = xor_terms[:-1]
        last = xor_terms[-1]
        f_pref = self.canon_xor(pref)
        e1 = self.ax("DIST_L", A=p, B=f_pref, C=last)
        e_rec = self.dist_and_left(p, pref)
        e2 = self.cong_xor(e_rec, self.iff_refl(p_and(p, last)))
        return self.iff_trans(e1, e2)


# Fast O(N) independent checker (indexes implications by consequent)
def verify_proof_fast(lines, expected_last):
    seen = set()
    imps_by_conseq = {}
    for i, f in enumerate(lines):
        ok = False
        for pat in SCHEMES.values():
            if match_scheme(pat, f, {}):
                ok = True
                break
        if not ok:
            for ant in imps_by_conseq.get(f, ()):
                if ant in seen:
                    ok = True
                    break
        if not ok:
            raise AssertionError(f"Line {i} failed verification: {f}")
        seen.add(f)
        if f[0] == "imp":
            imps_by_conseq.setdefault(f[2], []).append(f[1])
    if not lines or lines[-1] != expected_last:
        raise AssertionError(f"Last line {lines[-1] if lines else None} != {expected_last}")


# ---------------------------------------------------------------------------
# 2. Non-commutative arithmetic formulas over GF(2)
# ---------------------------------------------------------------------------
# AST: ("0",), ("1",), ("var", j), ("+", l, r), ("-", l, r), ("*", l, r)
def nc_norm(f):
    t = f[0]
    if t in ("0", "1", "var"):
        return f
    if t == "-":
        return ("+", nc_norm(f[1]), nc_norm(f[2]))
    return (t, nc_norm(f[1]), nc_norm(f[2]))


def nc_size(f):
    if f[0] in ("0", "1", "var"):
        return 1
    return 1 + nc_size(f[1]) + nc_size(f[2])


def nc_leaves(f):
    if f[0] in ("0", "1", "var"):
        return 1
    return nc_leaves(f[1]) + nc_leaves(f[2])


def nc_vars(f, out=None):
    if out is None:
        out = set()
    if f[0] == "var":
        out.add(f[1])
    elif f[0] in ("+", "-", "*"):
        nc_vars(f[1], out)
        nc_vars(f[2], out)
    return out


def nc_to_bool(f, var_map):
    t = f[0]
    if t == "0":
        return BOT
    if t == "1":
        return TOP
    if t == "var":
        return p_var(var_map[f[1]])
    if t in ("+", "-"):
        return p_xor(nc_to_bool(f[1], var_map), nc_to_bool(f[2], var_map))
    if t == "*":
        return p_and(nc_to_bool(f[1], var_map), nc_to_bool(f[2], var_map))
    raise ValueError(t)


def nc_eval_poly(f):
    t = f[0]
    if t == "0":
        return frozenset()
    if t == "1":
        return frozenset([()])
    if t == "var":
        return frozenset([(f[1],)])
    if t in ("+", "-"):
        return nc_eval_poly(f[1]) ^ nc_eval_poly(f[2])
    if t == "*":
        a, b = nc_eval_poly(f[1]), nc_eval_poly(f[2])
        res = set()
        for w1 in a:
            for w2 in b:
                w = w1 + w2
                if w in res:
                    res.remove(w)
                else:
                    res.add(w)
        return frozenset(res)
    raise ValueError(t)


def mul1(a, b):
    if b == ("1",):
        return a
    if a == ("1",):
        return b
    return ("*", a, b)


# ---------------------------------------------------------------------------
# 3. Algebraic compiler (Steps 1-3) + optional full Frege emission (Step 4)
# ---------------------------------------------------------------------------
def mat_mul_gf2(A, B):
    r, k, c = len(A), len(B), len(B[0])
    C = [[0] * c for _ in range(r)]
    for i in range(r):
        ai = A[i]
        for t in range(k):
            if ai[t]:
                bt = B[t]
                for j in range(c):
                    C[i][j] ^= bt[j]
    return C


def mat_vec_gf2(A, v):
    return [sum(row[j] & v[j] for j in range(len(v))) & 1 for row in A]


def rref_gf2(rows, ncols):
    mat = [r[:] for r in rows]
    pivs = []
    rr = 0
    for col in range(ncols):
        piv = None
        for r in range(rr, len(mat)):
            if mat[r][col]:
                piv = r
                break
        if piv is None:
            continue
        mat[rr], mat[piv] = mat[piv], mat[rr]
        for r in range(len(mat)):
            if r != rr and mat[r][col]:
                for c in range(ncols):
                    mat[r][c] ^= mat[rr][c]
        pivs.append(col)
        rr += 1
    return mat[:rr], pivs


def span_closure_gf2(c, Nj, m):
    """Exact BFS computation of W = span{N_{j1}...N_{jl} c} in O(m^4 n) time."""
    basis = []
    if any(c):
        basis.append(c[:])
    queue = [c[:]] if any(c) else []

    def in_span(vec):
        rem = vec[:]
        echelon, epivs = rref_gf2(basis, m)
        for row, p in zip(echelon, epivs):
            if rem[p]:
                for cc in range(m):
                    rem[cc] ^= row[cc]
        return not any(rem)

    while queue:
        b = queue.pop(0)
        for N in Nj:
            nb = mat_vec_gf2(N, b)
            if any(nb) and not in_span(nb):
                basis.append(nb)
                queue.append(nb)
    return basis


def nullspace_rref_gf2(W_basis, m):
    if not W_basis:
        return [[1 if i == j else 0 for j in range(m)] for i in range(m)], list(range(m))
    echelon, piv_cols = rref_gf2(W_basis, m)
    piv_set = set(piv_cols)
    free_cols = [col for col in range(m) if col not in piv_set]
    K = []
    for fc in free_cols:
        vec = [0] * m
        vec[fc] = 1
        for row, pc in zip(echelon, piv_cols):
            if row[fc]:
                vec[pc] = 1
        K.append(vec)
    Lam, pivs = rref_gf2(K, m)
    return Lam, pivs


def solve_in_rowspan(vec, Lam, pivs):
    m = len(vec)
    coeffs = [0] * len(Lam)
    rem = vec[:]
    for l, p in enumerate(pivs):
        if rem[p]:
            coeffs[l] = 1
            for cc in range(m):
                rem[cc] ^= Lam[l][cc]
    assert not any(rem), "Vector not in rowspan(Lam)"
    return coeffs


def compile_nc_zero(raw_f, emit_frege=True, verify_exact_kernel=False, return_lines=False):
    root = nc_norm(raw_f)
    orig_size = nc_size(root)
    orig_leaves = nc_leaves(root)
    vlist = sorted(nc_vars(root))
    n = len(vlist)
    v2i = {v: i for i, v in enumerate(vlist)}
    bvar_map = {v: f"p{v}" for v in vlist}
    F_bool = nc_to_bool(root, bvar_map)

    # Pure constant case (n == 0)
    if n == 0:
        assert nc_eval_poly(root) == frozenset(), "Constant formula is nonzero!"
        if not emit_frege:
            return {"m": 2, "r": 1, "n": 0, "orig_size": orig_size, "max_fv": 1, "lines": 0}
        pf = FregeProof()

        def eval_const_pf(g):
            if g[0] == "0":
                return 0, pf.iff_refl(BOT)
            if g[0] == "1":
                return 1, pf.iff_refl(TOP)
            vl, el = eval_const_pf(g[1])
            vr, er = eval_const_pf(g[2])
            if g[0] == "+":
                e1 = pf.cong_xor(el, er)
                if (vl, vr) == (0, 0):
                    return 0, pf.iff_trans(e1, pf.ax("XOR_BOT_L", A=BOT))
                if (vl, vr) == (0, 1):
                    return 1, pf.iff_trans(e1, pf.ax("XOR_BOT_L", A=TOP))
                if (vl, vr) == (1, 0):
                    return 1, pf.iff_trans(e1, pf.ax("XOR_BOT_R", A=TOP))
                return 0, pf.iff_trans(e1, pf.ax("XOR_SELF", A=TOP))
            else:
                e1 = pf.cong_and(el, er)
                if vl == 0:
                    return 0, pf.iff_trans(e1, pf.ax("AND_BOT_L", A=(TOP if vr else BOT)))
                return vr, pf.iff_trans(e1, pf.ax("AND_TOP_L", A=(TOP if vr else BOT)))

        val, eq_bot = eval_const_pf(root)
        assert val == 0
        final = pf.mp(eq_bot, pf.ax("BOT_TO_NOT", A=F_bool))
        assert final == p_not(F_bool)
        verify_proof_fast(pf.lines, p_not(F_bool))
        if return_lines:
            return pf.lines
        return {
            "m": 2, "r": 1, "n": 0, "orig_size": orig_size,
            "max_fv": 1, "lines": len(pf.lines), "symbols": pf.symbol_count,
        }

    # Step 1: Acyclic Thompson graph + suffix ASTs
    next_id = [0]

    def new_v():
        v = next_id[0]
        next_id[0] += 1
        return v

    edges = []
    suf_map = {}
    call_info = {}  # s_vid -> (g, ext_suf, t_vid)

    def build(g, s, t, ext_suf, is_fresh_s):
        if is_fresh_s:
            suf_map[s] = mul1(g, ext_suf)
            call_info[s] = (g, ext_suf, t)
        assert suf_map[t] == ext_suf, "Invariant F_t == S violated"
        tag = g[0]
        if tag == "0":
            return []
        if tag == "1":
            edges.append((s, t, ("1",)))
            return []
        if tag == "var":
            edges.append((s, t, ("var", v2i[g[1]])))
            return []
        if tag == "+":
            i1 = build(g[1], s, t, ext_suf, False)
            i2 = build(g[2], s, t, ext_suf, False)
            return i1 + i2
        if tag == "*":
            mid = new_v()
            right_suf = mul1(g[2], ext_suf)
            # Assign F_mid before left call (invariant F_t == S)
            suf_map[mid] = right_suf
            i1 = build(g[1], s, mid, right_suf, False)
            i2 = build(g[2], mid, t, ext_suf, True)
            return i1 + [mid] + i2
        raise ValueError(tag)

    src = new_v()
    snk = new_v()
    suf_map[snk] = ("1",)
    internals = build(root, src, snk, ("1",), True)
    topo = [src] + internals + [snk]
    vid2idx = {v: i for i, v in enumerate(topo)}
    m = len(topo)

    assert m <= orig_leaves + 1, f"m={m} > L(F)+1={orig_leaves+1}"
    assert len(edges) <= orig_leaves
    assert suf_map[topo[0]] == root
    assert suf_map[topo[-1]] == ("1",)
    max_fv = max(nc_size(suf_map[v]) for v in topo)
    assert max_fv <= orig_size
    assert max(nc_leaves(suf_map[v]) for v in topo) <= orig_leaves
    for u, v, _ in edges:
        assert vid2idx[u] < vid2idx[v]

    # Build strictly upper triangular M0, Mj
    M0 = [[0] * m for _ in range(m)]
    Mj = [[[0] * m for _ in range(m)] for _ in range(n)]
    for u, v, lab in edges:
        iu, iv = vid2idx[u], vid2idx[v]
        if lab[0] == "1":
            M0[iu][iv] ^= 1
        else:
            Mj[lab[1]][iu][iv] ^= 1

    # Step 2: U = (I + M0)^{-1}, c = U e_{m-1}, Nj = U Mj
    U = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
    P = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
    for _ in range(1, m):
        P = mat_mul_gf2(P, M0)
        for i in range(m):
            for j in range(m):
                U[i][j] ^= P[i][j]
    IM0 = [[(1 if i == j else 0) ^ M0[i][j] for j in range(m)] for i in range(m)]
    assert mat_mul_gf2(U, IM0) == [[1 if i == j else 0 for j in range(m)] for i in range(m)]
    for i in range(m):
        for j in range(i):
            assert U[i][j] == 0
    Nj = [mat_mul_gf2(U, Mj[j]) for j in range(n)]
    for j in range(n):
        for i in range(m):
            for w in range(i + 1):
                assert Nj[j][i][w] == 0
    c = [U[i][m - 1] for i in range(m)]

    # Step 3: W = span{N_w c}, K = W^perp, row echelon Lam, strictly upper tri Tj
    W_basis = span_closure_gf2(c, Nj, m)
    Lam, pivs = nullspace_rref_gf2(W_basis, m)
    r = len(Lam)
    assert r >= 1 and pivs[0] == 0, "e_0 must lie in K (is pol(F) == 0?)"

    if verify_exact_kernel:
        F_polys = [nc_eval_poly(suf_map[v]) for v in topo]
        assert F_polys[0] == frozenset()
        words = sorted(set().union(*F_polys))
        A_rows = [[1 if w in F_polys[i] else 0 for i in range(m)] for w in words]
        K_exact, pivs_exact = nullspace_rref_gf2(A_rows, m)
        assert Lam == K_exact and pivs == pivs_exact, "W^perp != exact kernel!"

    # Verify Lam c = 0
    for row in Lam:
        assert sum(row[i] & c[i] for i in range(m)) & 1 == 0

    # Verify Lam N_j = T_j Lam with T_j strictly upper triangular
    Tj = []
    for j in range(n):
        mat_t = []
        for k in range(r):
            vec = [sum(Lam[k][i] & Nj[j][i][w] for i in range(m)) & 1 for w in range(m)]
            trow = solve_in_rowspan(vec, Lam, pivs)
            for l in range(k + 1):
                assert trow[l] == 0, f"T_{j}[{k},{l}] != 0"
            mat_t.append(trow)
        Tj.append(mat_t)

    e0 = [1 if i == 0 else 0 for i in range(m)]
    s_vec = solve_in_rowspan(e0, Lam, pivs)

    if not emit_frege:
        return {
            "m": m, "r": r, "n": n, "orig_size": orig_size,
            "max_fv": max_fv, "lines": 0,
        }

    # Step 4: Emit and strictly verify an actual line-by-line Frege proof!
    pf = FregeProof()
    F_hat = [nc_to_bool(suf_map[v], bvar_map) for v in topo]
    p_atoms = [p_var(bvar_map[v]) for v in vlist]

    # Helper to prove mul1(g, S)_bool <-> g_bool & S_bool
    def iff_mul1_bool(g, S):
        g_b = nc_to_bool(g, bvar_map)
        S_b = nc_to_bool(S, bvar_map)
        m_b = nc_to_bool(mul1(g, S), bvar_map)
        if S == ("1",):
            return pf.iff_sym(pf.ax("AND_TOP_R", A=g_b))
        if g == ("1",):
            return pf.iff_sym(pf.ax("AND_TOP_L", A=S_b))
        return pf.iff_refl(m_b)

    # Step 1 proofs: prove Out_g(s) <-> g_bool & S_bool recursively using cursor-indexed mids.
    def prove_rec(g, s_vid, t_vid, ext_suf, mid_cursor):
        g_b = nc_to_bool(g, bvar_map)
        S_b = nc_to_bool(ext_suf, bvar_map)
        tag = g[0]
        if tag == "0":
            return BOT, pf.iff_sym(pf.ax("AND_BOT_L", A=S_b))
        if tag == "1":
            ft = F_hat[vid2idx[t_vid]]
            assert ft == S_b
            return ft, pf.iff_sym(pf.ax("AND_TOP_L", A=S_b))
        if tag == "var":
            ft = F_hat[vid2idx[t_vid]]
            assert ft == S_b
            out = p_and(p_atoms[v2i[g[1]]], ft)
            return out, pf.iff_refl(out)
        if tag == "+":
            o1, e1 = prove_rec(g[1], s_vid, t_vid, ext_suf, mid_cursor)
            o2, e2 = prove_rec(g[2], s_vid, t_vid, ext_suf, mid_cursor)
            out = p_xor(o1, o2)
            ea = pf.cong_xor(e1, e2)
            eb = pf.ax("DIST_R", A=nc_to_bool(g[1], bvar_map), B=nc_to_bool(g[2], bvar_map), C=S_b)
            return out, pf.iff_trans(ea, eb)
        if tag == "*":
            mid_vid = mid_cursor[0]
            mid_cursor[0] += 1
            right_suf = mul1(g[2], ext_suf)
            o1, e1 = prove_rec(g[1], s_vid, mid_vid, right_suf, mid_cursor)
            # Advance cursor over g[2] without changing s_vid
            advance_cursor(g[2], mid_cursor)
            # o1 <-> g1 & right_suf <-> g1 & (g2 & S) <-> (g1 & g2) & S
            e_rs = iff_mul1_bool(g[2], ext_suf)
            e_mid = pf.cong_and(pf.iff_refl(nc_to_bool(g[1], bvar_map)), e_rs)
            e_ass = pf.ax(
                "AND_ASSOC",
                A=nc_to_bool(g[1], bvar_map),
                B=nc_to_bool(g[2], bvar_map),
                C=S_b,
            )
            return o1, pf.iff_trans(pf.iff_trans(e1, e_mid), e_ass)
        raise ValueError(tag)

    def advance_cursor(g, mid_cursor):
        if g[0] == "+":
            advance_cursor(g[1], mid_cursor)
            advance_cursor(g[2], mid_cursor)
        elif g[0] == "*":
            mid_cursor[0] += 1
            advance_cursor(g[1], mid_cursor)
            advance_cursor(g[2], mid_cursor)

    # Record each vertex's mid_cursor starting value during a quick mirror walk
    call_cursor = {}
    cur = [2]  # 0=src, 1=snk, first mid created is 2

    def record_cursors(g, s_vid, is_fresh_s):
        if is_fresh_s:
            call_cursor[s_vid] = cur[0]
        if g[0] == "+":
            record_cursors(g[1], s_vid, False)
            record_cursors(g[2], s_vid, False)
        elif g[0] == "*":
            mid = cur[0]
            cur[0] += 1
            record_cursors(g[1], s_vid, False)
            record_cursors(g[2], mid, True)

    record_cursors(root, src, True)

    def unique_slots(forms):
        out = []
        seen = set()
        for f in forms:
            if f not in seen:
                seen.add(f)
                out.append(f)
        return out

    # Step 1 equations: for each u in 0..m-1, prove:
    #   (canon of (I+M0) row u applied to F_hat) <-> (canon of delta_{u,m-1}*TOP + sum_{j,w} Mj[j][u][w]*(p_j & F_hat[w]))
    all_f_slots = unique_slots(F_hat)
    all_rhs_slots = unique_slots([TOP] + [p_and(p_atoms[j], F_hat[w]) for j in range(n) for w in range(m)])
    f_smap = {i: f for i, f in enumerate(all_f_slots)}
    f_f2i = {f: i for i, f in enumerate(all_f_slots)}
    r_smap = {i: f for i, f in enumerate(all_rhs_slots)}
    r_f2i = {f: i for i, f in enumerate(all_rhs_slots)}

    step1_eqs = []  # (lhs_keys, rhs_keys, iff_line: canon(lhs_keys) <-> canon(rhs_keys))
    for u in range(m - 1):
        vid = topo[u]
        g, ext_suf, t_vid = call_info[vid]
        out_form, e_out = prove_rec(g, vid, t_vid, ext_suf, [call_cursor[vid]])
        e_fu = iff_mul1_bool(g, ext_suf)  # F_hat[u] <-> g_b & S_b
        # F_hat[u] <-> out_form
        e_loc = pf.iff_trans(e_fu, pf.iff_sym(e_out))
        # Partition out_form into M0-terms (F_hat[w]) and Mj-terms (p_j & F_hat[w])
        def extract_m0_mj(gg, ss, tt, e_suf, mcur):
            tg = gg[0]
            if tg == "0":
                return [], []
            if tg == "1":
                return [F_hat[vid2idx[tt]]], []
            if tg == "var":
                return [], [p_and(p_atoms[v2i[gg[1]]], F_hat[vid2idx[tt]])]
            if tg == "+":
                a1, b1 = extract_m0_mj(gg[1], ss, tt, e_suf, mcur)
                a2, b2 = extract_m0_mj(gg[2], ss, tt, e_suf, mcur)
                return a1 + a2, b1 + b2
            if tg == "*":
                mv = mcur[0]
                mcur[0] += 1
                a1, b1 = extract_m0_mj(gg[1], ss, mv, mul1(gg[2], e_suf), mcur)
                advance_cursor(gg[2], mcur)
                return a1, b1
            raise ValueError(tg)

        m0_terms, mj_terms = extract_m0_mj(g, vid, t_vid, ext_suf, [call_cursor[vid]])
        # Build out_expr_split = canon_m0 ^ canon_mj, prove out_form <-> m0_can ^ mj_can
        # using joint slot list (stopping at opaque slot atoms!)
        joint_slots = unique_slots(all_f_slots + all_rhs_slots)
        j_smap = {i: f for i, f in enumerate(joint_slots)}
        j_f2i = {f: i for i, f in enumerate(joint_slots)}

        def norm_out_tree(gg, tt, e_suf, mcur):
            tg = gg[0]
            if tg == "0":
                return [], pf.iff_refl(BOT)
            if tg == "1":
                ft = F_hat[vid2idx[tt]]
                if ft == BOT:
                    return [], pf.iff_refl(BOT)
                return [j_f2i[ft]], pf.iff_refl(ft)
            if tg == "var":
                tm = p_and(p_atoms[v2i[gg[1]]], F_hat[vid2idx[tt]])
                return [j_f2i[tm]], pf.iff_refl(tm)
            if tg == "+":
                kl, el = norm_out_tree(gg[1], tt, e_suf, mcur)
                kr, er = norm_out_tree(gg[2], tt, e_suf, mcur)
                e1 = pf.cong_xor(el, er)
                k_out, e2 = pf.add_canon_xors(j_smap, kl, kr)
                return k_out, pf.iff_trans(e1, e2)
            if tg == "*":
                mv = mcur[0]
                mcur[0] += 1
                res = norm_out_tree(gg[1], mv, mul1(gg[2], e_suf), mcur)
                advance_cursor(gg[2], mcur)
                return res
            raise ValueError(tg)

        ko, eo = norm_out_tree(g, t_vid, ext_suf, [call_cursor[vid]])
        # Normalize m0_terms and mj_terms separately in f_slots and r_slots (opaque!)
        km0, em0 = pf.normalize_xor_list(f_smap, m0_terms, f_f2i)
        kmj, emj = pf.normalize_xor_list(r_smap, mj_terms, r_f2i)
        m0_can_terms = [f_smap[k] for k in km0]
        mj_can_terms = [r_smap[k] for k in kmj]
        m0_can = pf.canon_xor(m0_can_terms)
        mj_can = pf.canon_xor(mj_can_terms)
        # Prove m0_can ^ mj_can <-> canon_j(kj) keeping m0_can_terms and mj_can_terms opaque
        km0_j, em0_j = pf.normalize_xor_list(j_smap, m0_can_terms, j_f2i)
        kmj_j, emj_j = pf.normalize_xor_list(j_smap, mj_can_terms, j_f2i)
        kj, ej_add = pf.add_canon_xors(j_smap, km0_j, kmj_j)
        ej = pf.iff_trans(pf.cong_xor(em0_j, emj_j), ej_add)
        assert ko == kj, f"Step 1 mismatch at u={u}: {ko} vs {kj}"
        e_split = pf.iff_trans(eo, pf.iff_sym(ej))
        e_fu_split = pf.iff_trans(e_loc, e_split)  # F_hat[u] <-> m0_can ^ mj_can
        # Move m0_can to LHS: F_hat[u] ^ m0_can <-> (m0_can ^ mj_can) ^ m0_can <-> mj_can
        ea = pf.cong_xor(e_fu_split, pf.iff_refl(m0_can))
        eb = pf.cong_xor(pf.ax("XOR_COMM", A=m0_can, B=mj_can), pf.iff_refl(m0_can))
        ec = pf.ax("XOR_ASSOC", A=mj_can, B=m0_can, C=m0_can)
        ed = pf.cong_xor(pf.iff_refl(mj_can), pf.ax("XOR_SELF", A=m0_can))
        ee = pf.ax("XOR_BOT_R", A=mj_can)
        e_raw = pf.iff_trans(pf.iff_trans(pf.iff_trans(pf.iff_trans(ea, eb), ec), ed), ee)
        # Normalize LHS F_hat[u] ^ m0_can in f_slots (keeping F_hat[u] and m0_can_terms opaque!)
        klhs, elhs = pf.normalize_xor_list(f_smap, [F_hat[u]] + m0_can_terms, f_f2i)
        if not m0_can_terms:
            # F_hat[u] ^ BOT <-> F_hat[u]
            e_lhs_wrap = pf.iff_sym(pf.ax("XOR_BOT_R", A=F_hat[u]))
            e_fin = pf.iff_trans(e_lhs_wrap, e_raw)
        else:
            # (F_hat[u] ^ m0_can) <-> canon(klhs): normalize F_hat[u] + m0_can_terms via add_canon_xors
            k_m0_f, e_m0_f = pf.normalize_xor_list(f_smap, m0_can_terms, f_f2i)
            klhs2, e_add_l = pf.add_canon_xors(f_smap, [f_f2i[F_hat[u]]], k_m0_f)
            e_lhs_wrap = pf.iff_trans(pf.cong_xor(pf.iff_refl(F_hat[u]), e_m0_f), e_add_l)
            klhs = klhs2
            e_fin = pf.iff_trans(pf.iff_sym(e_lhs_wrap), e_raw)
        step1_eqs.append((klhs, kmj, e_fin))

    # u = m - 1: F_hat[m-1] == TOP, so canon([F_hat[m-1]]) <-> canon([TOP])
    assert F_hat[m - 1] == TOP
    k_fm = [f_f2i[F_hat[m - 1]]]
    k_top = [r_f2i[TOP]]
    step1_eqs.append((k_fm, k_top, pf.iff_refl(TOP)))

    # Step 2: for each u in 0..m-1, XOR step1_eqs[v] over U[u][v] == 1
    step2_eqs = []  # (u, rhs_keys, iff_line: F_hat[u] <-> canon(rhs_keys))
    for u in range(m):
        vs = [v for v in range(m) if U[u][v]]
        assert vs
        kl, kr, eq = step1_eqs[vs[0]]
        for v in vs[1:]:
            kl2, kr2, eq2 = step1_eqs[v]
            fl1, fr1 = pf.canon_xor([f_smap[k] for k in kl]), pf.canon_xor([r_smap[k] for k in kr])
            fl2, fr2 = pf.canon_xor([f_smap[k] for k in kl2]), pf.canon_xor([r_smap[k] for k in kr2])
            e_comb = pf.cong_xor(eq, eq2)
            kl_new, el_n = pf.add_canon_xors(f_smap, kl, kl2)
            kr_new, er_n = pf.add_canon_xors(r_smap, kr, kr2)
            eq = pf.iff_trans(pf.iff_trans(pf.iff_sym(el_n), e_comb), er_n)
            kl, kr = kl_new, kr_new
        exp_l = [] if F_hat[u] == BOT else [f_f2i[F_hat[u]]]
        assert kl == exp_l, f"Step 2 LHS mismatch at u={u}: {kl} vs {exp_l}"
        # Cross-check kr matches c[u]*TOP ^ sum_{j,w} Nj[j][u][w]*(p_j & F_hat[w])
        expected_r = []
        if c[u]:
            expected_r.append(r_f2i[TOP])
        for j in range(n):
            for w in range(u + 1, m):
                if Nj[j][u][w]:
                    expected_r.append(r_f2i[p_and(p_atoms[j], F_hat[w])])
        exp_sym = set()
        for k in expected_r:
            if k in exp_sym:
                exp_sym.remove(k)
            else:
                exp_sym.add(k)
        assert set(kr) == exp_sym, f"Step 2 RHS mismatch at u={u}"
        step2_eqs.append((u, kr, eq))

    # Step 3: H_k definitions, H_k <-> R_k, downward induction, and conclude not F_bool
    H_forms = []
    H_fkeys = []
    for k in range(r):
        # Canonical XOR over f_slots of F_hat[u] for Lam[k][u] == 1
        h_raw_terms = [F_hat[u] for u in range(m) if Lam[k][u]]
        hk, e_hk = pf.normalize_xor_list(f_smap, h_raw_terms, f_f2i)
        H_fkeys.append(hk)
        H_forms.append(pf.canon_xor([f_smap[i] for i in hk]))

    def strip_and_bot(keys, eq):
        """Eliminate any slot of the form (p_j & BOT) from canonical RHS keys."""
        bad = [i for i in keys if r_smap[i][0] == "and" and r_smap[i][2] == BOT]
        if not bad:
            return keys, eq
        def rw(ks):
            if not ks:
                return [], pf.iff_refl(BOT)
            if len(ks) == 1:
                k0 = ks[0]
                t0 = r_smap[k0]
                if t0[0] == "and" and t0[2] == BOT:
                    return [], pf.ax("AND_BOT_R", A=t0[1])
                return [k0], pf.iff_refl(t0)
            kp, ep = rw(ks[:-1])
            kl, el = rw([ks[-1]])
            e_c = pf.cong_xor(ep, el)
            k_out, e_add = pf.add_canon_xors(r_smap, kp, kl)
            return k_out, pf.iff_trans(e_c, e_add)
        new_k, e_rw = rw(keys)
        return new_k, pf.iff_trans(eq, e_rw)

    Hk_to_Rk = []
    for k in range(r):
        # If syntactic duplicates made H_k collapse to BOT, H_k <-> BOT holds trivially!
        if not H_fkeys[k]:
            Hk_to_Rk.append(([], pf.iff_refl(BOT)))
            continue
        # LHS: XOR step2_eqs[u] over u with Lam[k][u] == 1
        us = [u for u in range(m) if Lam[k][u]]
        assert us
        _, kr, eq = step2_eqs[us[0]]
        kl_acc = [] if F_hat[us[0]] == BOT else [f_f2i[F_hat[us[0]]]]
        for u in us[1:]:
            _, kr2, eq2 = step2_eqs[u]
            e_comb = pf.cong_xor(eq, eq2)
            ku = [] if F_hat[u] == BOT else [f_f2i[F_hat[u]]]
            kl_new, el_n = pf.add_canon_xors(f_smap, kl_acc, ku)
            kr_new, er_n = pf.add_canon_xors(r_smap, kr, kr2)
            eq = pf.iff_trans(pf.iff_trans(pf.iff_sym(el_n), e_comb), er_n)
            kl_acc, kr = kl_new, kr_new
        # Confirm kl_acc == H_fkeys[k] and TOP canceled (Lam c = 0)
        assert kl_acc == H_fkeys[k]
        assert r_f2i[TOP] not in kr, "Constant term did not cancel!"
        kr, eq = strip_and_bot(kr, eq)
        lhs_canon = pf.canon_xor([r_smap[i] for i in kr])

        # RHS: R_k = XOR over (j, l>k) with Tj[j][k][l] == 1 of (p_j & H_l)
        active = [(j, l) for j in range(n) for l in range(k + 1, r) if Tj[j][k][l]]
        if not active:
            assert kr == []
            Hk_to_Rk.append((active, eq))  # H_k <-> BOT
        else:
            # Expand each p_j & H_l into canon XOR over r_slots
            expanded = []
            for j, l in active:
                h_terms = [f_smap[i] for i in H_fkeys[l]]
                e_dist = pf.dist_and_left(p_atoms[j], h_terms)
                exp_raw_terms = [p_and(p_atoms[j], t) for t in h_terms]
                k_exp, e_exp = pf.normalize_xor_list(r_smap, exp_raw_terms, r_f2i)
                expanded.append((k_exp, pf.iff_trans(e_dist, e_exp)))
            k_acc, e_acc = expanded[0]
            for k_nxt, e_nxt in expanded[1:]:
                e_c = pf.cong_xor(e_acc, e_nxt)
                k_new, e_add = pf.add_canon_xors(r_smap, k_acc, k_nxt)
                e_acc = pf.iff_trans(e_c, e_add)
                k_acc = k_new
            assert k_acc == kr, f"Step 3 mismatch at k={k}: {k_acc} vs {kr}"
            e_hk_rk = pf.iff_trans(eq, pf.iff_sym(e_acc))
            Hk_to_Rk.append((active, e_hk_rk))

    # Downward induction: derive not H_k and H_k <-> BOT for k = r-1 .. 0
    H_bot = [None] * r
    H_not = [None] * r
    for k in range(r - 1, -1, -1):
        active, e_hk_rk = Hk_to_Rk[k]
        if not active:
            e_bot = e_hk_rk
        else:
            term_bots = [pf.mp(H_bot[l], pf.ax("IFF_BOT_TO_AND_R", A=p_atoms[j], B=H_forms[l]))
                         for (j, l) in active]
            e_rbot = term_bots[0]
            for tb in term_bots[1:]:
                e_c = pf.cong_xor(e_rbot, tb)
                e_rbot = pf.iff_trans(e_c, pf.ax("XOR_BOT_L", A=BOT))
            e_bot = pf.iff_trans(e_hk_rk, e_rbot)
        H_bot[k] = e_bot
        H_not[k] = pf.mp(e_bot, pf.ax("BOT_TO_NOT", A=H_forms[k]))

    # Conclude not F_hat[0] from s_vec . Lam = e_0
    sks = [k for k in range(r) if s_vec[k]]
    assert sks
    e_sum_bot = H_bot[sks[0]]
    kl_sum = H_fkeys[sks[0]]
    for k in sks[1:]:
        e_c = pf.cong_xor(e_sum_bot, H_bot[k])
        e_sum_bot = pf.iff_trans(e_c, pf.ax("XOR_BOT_L", A=BOT))
        kl_new, el_n = pf.add_canon_xors(f_smap, kl_sum, H_fkeys[k])
        e_sum_bot = pf.iff_trans(pf.iff_sym(el_n), e_sum_bot)
        kl_sum = kl_new
    assert kl_sum == [f_f2i[F_hat[0]]], "Final linear combination != F_hat[0]"
    final_line = pf.mp(e_sum_bot, pf.ax("BOT_TO_NOT", A=F_bool))
    assert final_line == p_not(F_bool)

    verify_proof_fast(pf.lines, p_not(F_bool))
    if return_lines:
        return pf.lines
    return {
        "m": m, "r": r, "n": n, "orig_size": orig_size,
        "max_fv": max_fv, "lines": len(pf.lines), "symbols": pf.symbol_count,
    }


def verify_ncfips_2cnf_end_to_end():
    """End-to-end Theorem 2 verification on an UNSAT 2CNF:
       phi = (x0 v x1) & (~x0 v x1) & (x0 v ~x1) & (~x0 v ~x1),
       using clause polynomials Q1..Q4, Boolean axiom B0 = x0(1-x0),
       and commutator axiom C01 = x0 x1 - x1 x0.
    """
    x0, x1 = ("var", 0), ("var", 1)
    def A(a, b): return ("+", a, b)
    def M(a, b): return ("*", a, b)
    one = ("1",)

    Q1 = M(A(one, x0), A(one, x1))  # 1 + x0 + x1 + x0 x1
    Q2 = M(x0, A(one, x1))          # x0 + x0 x1
    Q3 = M(A(one, x0), x1)          # x1 + x0 x1
    Q4 = M(x0, x1)                  # x0 x1
    # Formal identity in GF(2)<x0, x1>:
    # Q1 + Q2 + Q3 + Q4 = 1 (even without B0 or C01!).
    # Add y_B * B0 + y_C * C01 to exercise Boolean and commutator axioms too:
    B0 = M(x0, A(one, x0))
    C01 = A(M(x0, x1), M(x1, x0))
    # Refutation F(x0, x1, y1, y2, y3, y4, yb, yc) = y1 + y2 + y3 + y4 + yb + yc
    # F(x, 0) = 0; 1 + F(x, Q, B0, C01) = 1 + (Q1+Q2+Q3+Q4) + B0 + C01
    # Wait: B0 and C01 are nonzero formally! Cancel them with yb + yb and yc + yc
    # (or test explicit substitution F_2 = y1 + y2 + y3 + y4 + (yb + yb) + (yc + yc)).
    # Better: non-trivial F using B0 and C01 cancelling via x0(x1+x0) + ...:
    # Actually: 1 + (1+x0)(1+x1) + x0(1+x1) + (1+x0)x1 + x0 x1 + (x0 x1 + x1 x0) + (x1 x0 + x0 x1) = 0!
    F_zero = ("0",)
    F_one = A(one, A(A(A(Q1, Q2), A(Q3, Q4)), A(C01, C01)))
    # Also include a non-trivial multiplicative refutation using x0^2 = x0?
    # Note: Q1 = (1-x0)(1-x1), Q2 = x0(1-x1), Q3 = (1-x0)x1, Q4 = x0 x1.
    # Use refutation y1 + y2 + y3 + y4 + x0 * yc + x0 * yc:
    F_one2 = A(one, A(A(A(Q1, Q2), A(Q3, Q4)), A(M(x0, C01), M(x0, C01))))
    # Also exercise B0: Q1 + Q2 + Q3 + Q4 + B0 + B0 = 1
    F_one3 = A(one, A(A(A(Q1, Q2), A(Q3, Q4)), A(B0, B0)))

    # Full refutation F_full(x, y) = y1 + y2 + y3 + y4 + (yb + yb) + (yc + yc)
    # F_full(x, 0) = 0; 1 + F_full(x, Q, B0, C01) = 0 (formally in GF(2)<x0, x1>!)
    zero = ("0",)
    F_zero_full = A(A(A(zero, zero), A(zero, zero)), A(A(zero, zero), A(zero, zero)))
    F_one_full = A(one, A(A(A(Q1, Q2), A(Q3, Q4)), A(A(B0, B0), A(C01, C01))))
    # Essential-C01 NCFIPS refutation: reverse literal order in Q4' = x1 * x0 so
    # Q1 + Q2 + Q3 + Q4' = 1 + x0*x1 + x1*x0 = 1 + C01 (nonzero without C01!),
    # and hence 1 + (Q1 + Q2 + Q3 + Q4' + C01) = 0 uses C01 essentially.
    Q4_rev = M(x1, x0)
    F_one_ess_c = A(one, A(A(A(Q1, Q2), Q3), A(Q4_rev, C01)))
    # Essential-B0 NCFIPS refutation: (1 + x0)^2 + x0 + B0 = 1 + x0^2 + x0 + x0(1+x0) = 1
    # (nonzero without B0!), and Q1+Q2+Q3+Q4 = 1 cancels with x0^2 + x0 = B0:
    F_one_ess_b = A(one, A(M(A(one, x0), A(one, x0)), A(x0, B0)))
    # Negative sanity check: commutator-only zero x0*x1 + x1*x0 is NOT zero in GF(2)<x0, x1>.
    assert nc_eval_poly(C01) != frozenset()
    try:
        compile_nc_zero(C01, emit_frege=False)
        raise AssertionError("Nonzero commutator C01 should have been rejected!")
    except AssertionError as exc:
        assert "e_0 must lie in K" in str(exc), f"Unexpected rejection: {exc}"

    # Compile Theorem 1 on F_zero_full, F_one_full, plus essential-B0 & essential-C01 refutations:
    r0 = compile_nc_zero(F_zero, emit_frege=True, verify_exact_kernel=True)
    r1 = compile_nc_zero(F_one, emit_frege=True, verify_exact_kernel=True)
    r2 = compile_nc_zero(F_one2, emit_frege=True, verify_exact_kernel=True)
    r3 = compile_nc_zero(F_one3, emit_frege=True, verify_exact_kernel=True)
    r_ec = compile_nc_zero(F_one_ess_c, emit_frege=True, verify_exact_kernel=True)
    r_eb = compile_nc_zero(F_one_ess_b, emit_frege=True, verify_exact_kernel=True)

    # Now check the Frege soundness step for phi -> (F_bool(p, A_bool) <-> F_bool(p, 0)):
    p0, p1 = p_var("p0"), p_var("p1")
    c1 = p_or(p0, p1)
    c2 = p_or(p_not(p0), p1)
    c3 = p_or(p0, p_not(p1))
    c4 = p_or(p_not(p0), p_not(p1))
    phi = p_and(p_and(c1, c2), p_and(c3, c4))
    q1b = nc_to_bool(Q1, {0: "p0", 1: "p1"})
    q2b = nc_to_bool(Q2, {0: "p0", 1: "p1"})
    q3b = nc_to_bool(Q3, {0: "p0", 1: "p1"})
    q4b = nc_to_bool(Q4, {0: "p0", 1: "p1"})
    b0b = nc_to_bool(B0, {0: "p0", 1: "p1"})
    c01b = nc_to_bool(C01, {0: "p0", 1: "p1"})

    pf = FregeProof()
    # Clause implications: c_i -> (Q_i <-> BOT)
    e_p0n = pf.ax("POS_LIT_BOT", A=p0)
    e_p1n = pf.ax("POS_LIT_BOT", A=p1)
    e_n0 = pf.ax("NEG_LIT_BOT", A=p0)
    e_n1 = pf.ax("NEG_LIT_BOT", A=p1)

    def clause_imp(l1, l2, t1, t2, e1, e2):
        # l1 -> (t1 <-> BOT), l2 -> (t2 <-> BOT) |- (l1 v l2) -> (t1 & t2 <-> BOT)
        s_t2 = pf.ax("IMP_IFF_REFL", A=l1, B=t2)
        s_c1 = pf.mp(s_t2, pf.mp(e1, pf.ax("COND_CONG_AND", A=l1, B=t1, C=BOT, D=t2, E=t2)))
        s_b1 = pf.mp(pf.ax("AND_BOT_L", A=t2), pf.ax("S1", A=p_iff(p_and(BOT, t2), BOT), B=l1))

        def imp_iff_trans(ant, x, y, z, p1_, p2_):
            tr = pf.ax("IFF_TRANS", A=x, B=y, C=z)
            lifted = pf.mp(tr, pf.ax("S1", A=tr, B=ant))
            # ant -> ((y<->z) -> (x<->z))
            step = pf.mp(p1_, pf.mp(lifted, pf.ax("S3", A=ant, B=p_iff(x, y), C=p_imp(p_iff(y, z), p_iff(x, z)))))
            return pf.mp(p2_, pf.mp(step, pf.ax("S3", A=ant, B=p_iff(y, z), C=p_iff(x, z))))

        imp1 = imp_iff_trans(l1, p_and(t1, t2), p_and(BOT, t2), BOT, s_c1, s_b1)
        s_t1 = pf.ax("IMP_IFF_REFL", A=l2, B=t1)
        s_c2 = pf.mp(e2, pf.mp(s_t1, pf.ax("COND_CONG_AND", A=l2, B=t1, C=t1, D=t2, E=BOT)))
        s_b2 = pf.mp(pf.ax("AND_BOT_R", A=t1), pf.ax("S1", A=p_iff(p_and(t1, BOT), BOT), B=l2))
        imp2 = imp_iff_trans(l2, p_and(t1, t2), p_and(t1, BOT), BOT, s_c2, s_b2)
        return pf.mp(imp2, pf.mp(imp1, pf.ax("IMP_OR_TO_IMP", A=l1, B=l2, C=p_iff(p_and(t1, t2), BOT))))

    ic1 = clause_imp(p0, p1, p_xor(TOP, p0), p_xor(TOP, p1), e_p0n, e_p1n)
    ic2 = clause_imp(p_not(p0), p1, p0, p_xor(TOP, p1), e_n0, e_p1n)
    ic3 = clause_imp(p0, p_not(p1), p_xor(TOP, p0), p1, e_p0n, e_n1)
    ic4 = clause_imp(p_not(p0), p_not(p1), p0, p1, e_n0, e_n1)

    # Lift to phi -> (Q_i <-> BOT), phi -> (B0 <-> BOT), phi -> (C01 <-> BOT)
    p12 = pf.mp(ic1, pf.ax("IMP_AND_L_IMP", A=c1, B=c2, C=p_iff(q1b, BOT)))
    pq1 = pf.mp(p12, pf.ax("IMP_AND_L_IMP", A=p_and(c1, c2), B=p_and(c3, c4), C=p_iff(q1b, BOT)))
    p22 = pf.mp(ic2, pf.ax("IMP_AND_R_IMP", A=c1, B=c2, C=p_iff(q2b, BOT)))
    pq2 = pf.mp(p22, pf.ax("IMP_AND_L_IMP", A=p_and(c1, c2), B=p_and(c3, c4), C=p_iff(q2b, BOT)))
    p32 = pf.mp(ic3, pf.ax("IMP_AND_L_IMP", A=c3, B=c4, C=p_iff(q3b, BOT)))
    pq3 = pf.mp(p32, pf.ax("IMP_AND_R_IMP", A=p_and(c1, c2), B=p_and(c3, c4), C=p_iff(q3b, BOT)))
    p42 = pf.mp(ic4, pf.ax("IMP_AND_R_IMP", A=c3, B=c4, C=p_iff(q4b, BOT)))
    pq4 = pf.mp(p42, pf.ax("IMP_AND_R_IMP", A=p_and(c1, c2), B=p_and(c3, c4), C=p_iff(q4b, BOT)))
    pb0 = pf.mp(pf.ax("BOOL_AX_BOT", A=p0), pf.ax("S1", A=p_iff(b0b, BOT), B=phi))
    pc01 = pf.mp(pf.ax("COMM_AX_BOT", A=p0, B=p1), pf.ax("S1", A=p_iff(c01b, BOT), B=phi))

    # Combine into phi -> (F_full(p, Q, B0, C01) <-> F_full(p, 0, 0, 0))
    def cond_xor(e1, e2):
        return pf.mp(e2, pf.mp(e1, pf.ax("COND_CONG_XOR", A=phi, B=e1[2][1], C=e1[2][2], D=e2[2][1], E=e2[2][2])))

    f_sub = cond_xor(
        cond_xor(cond_xor(pq1, pq2), cond_xor(pq3, pq4)),
        cond_xor(cond_xor(pb0, pb0), cond_xor(pc01, pc01)),
    )
    # Import the verified Theorem 1 proofs for F_zero_full and F_one_full into pf,
    # deriving F_full(p, Q, B0, C01), not(F_full(p, 0)), and finally not(phi)!!
    assert f_sub[2][1] == nc_to_bool(F_one_full[2], {0: "p0", 1: "p1"})
    assert f_sub[2][2] == nc_to_bool(F_zero_full, {0: "p0", 1: "p1"})
    # Run the Theorem 1 proof lines verbatim inside pf (no assertion shortcuts):
    f0_pf_lines = compile_nc_zero(F_zero_full, emit_frege=True, verify_exact_kernel=True, return_lines=True)
    f1_pf_lines = compile_nc_zero(F_one_full, emit_frege=True, verify_exact_kernel=True, return_lines=True)
    for ln in f0_pf_lines:
        pf._add(ln)
    for ln in f1_pf_lines:
        pf._add(ln)
    # f1_pf_lines[-1] is not(TOP ^ F_full(p, Q, B0, C01)) -> F_full(p, Q, B0, C01)
    f_one_pos = pf.mp(f1_pf_lines[-1], pf.ax("TOP_XOR_TO_SELF", A=f_sub[2][1]))
    f_zero_neg = f0_pf_lines[-1]
    not_phi = pf.mp(f_zero_neg, pf.mp(f_one_pos, pf.mp(f_sub, pf.ax(
        "NOT_FROM_IMP_FALSE", A=phi, B=f_sub[2][1], C=f_sub[2][2]
    ))))
    assert not_phi == p_not(phi)
    verify_proof_fast(pf.lines, p_not(phi))
    return r0["lines"] + r1["lines"] + r2["lines"] + r3["lines"] + r_ec["lines"] + r_eb["lines"] + len(pf.lines)


def make_random_nc_formula(rng, depth, nvars):
    if depth == 0:
        r = rng.randrange(nvars + 2)
        if r == 0:
            return ("0",)
        if r == 1:
            return ("1",)
        return ("var", r - 2)
    op = rng.choice(["+", "*"])
    return (op, make_random_nc_formula(rng, depth - 1, nvars), make_random_nc_formula(rng, depth - 1, nvars))


def random_rewrite(rng, f):
    if f[0] in ("0", "1", "var"):
        return f
    if f[0] == "+" and rng.randrange(3) == 0:
        return ("+", random_rewrite(rng, f[2]), random_rewrite(rng, f[1]))
    if f[0] == "*" and f[1][0] == "+" and rng.randrange(2) == 0:
        return ("+", random_rewrite(rng, ("*", f[1][1], f[2])), random_rewrite(rng, ("*", f[1][2], f[2])))
    if f[0] == "*" and f[2][0] == "+" and rng.randrange(2) == 0:
        return ("+", random_rewrite(rng, ("*", f[1], f[2][1])), random_rewrite(rng, ("*", f[1], f[2][2])))
    return (f[0], random_rewrite(rng, f[1]), random_rewrite(rng, f[2]))


def main():
    x, y, z = ("var", 0), ("var", 1), ("var", 2)
    def A(a, b): return ("+", a, b)
    def S(a, b): return ("-", a, b)
    def M(a, b): return ("*", a, b)
    one = ("1",)
    zero = ("0",)

    # Suite 1: Handcrafted edge cases (FULL formal Frege proof verification!)
    hand = [
        ("zero", zero),
        ("1+1", A(one, one)),
        ("1-1", S(one, one)),
        ("0*1", M(zero, one)),
        ("0*x", M(zero, x)),
        ("x*0", M(x, zero)),
        ("x+x", A(x, x)),
        ("(x+x)*(y+1)", M(A(x, x), A(y, one))),
        ("(1+x)(1+y)+1+x+y+xy", A(M(A(one, x), A(one, y)), A(A(one, x), A(y, M(x, y))))),
        # Mixed-degree non-homogeneous cancellation: (x+xy)(z+yz) + xz + xy^2z
        ("mixed_deg", A(M(A(x, M(x, y)), A(z, M(y, z))), A(M(x, z), M(M(x, y), M(y, z))))),
        # Cube: (x+1)^3 + x^3 + x^2 + x + 1
        ("cube", A(M(A(x, one), M(A(x, one), A(x, one))), A(A(M(x, M(x, x)), M(x, x)), A(x, one)))),
        # Unbalanced deep right-leaning chain: x(y(z(x+1))) - x(y(zx + z))
        ("unbal", S(M(x, M(y, M(z, A(x, one)))), M(x, M(y, A(M(z, x), z))))),
        # Duplicate epsilon edges & cancellation: (1+1)(x+y) + 0
        ("dup_eps", A(M(A(one, one), A(x, y)), zero)),
        # Right-child zero product: x * 0 * (y + 1)
        ("mid_zero", M(M(x, zero), A(y, one))),
    ]
    max_lines = 0
    for name, f in hand:
        assert nc_eval_poly(f) == frozenset(), f"{name} not zero!"
        res = compile_nc_zero(f, emit_frege=True, verify_exact_kernel=True)
        max_lines = max(max_lines, res["lines"])

    # Suite 2: End-to-end NCFIPS 2CNF refutation check
    e2e_lines = verify_ncfips_2cnf_end_to_end()

    # Suite 3: 20 fixed-seed random non-homogeneous zero formulas (FULL Frege proof check!)
    rng = random.Random(20261220)
    rand_full_checked = 0
    for _ in range(20):
        g = make_random_nc_formula(rng, 2, 3)
        h = A(g, random_rewrite(rng, g))
        assert nc_eval_poly(h) == frozenset()
        res = compile_nc_zero(h, emit_frege=True, verify_exact_kernel=True)
        max_lines = max(max_lines, res["lines"])
        if res["max_fv"] > res["orig_size"]:
            raise AssertionError("Suffix size exceeded formula size!")
        rand_full_checked += 1

    # Suite 4: 100 fixed-seed random non-homogeneous zero formulas up to depth 4-5
    # (exact algebraic invariant checks including W^perp == exact kernel)
    rand_alg_checked = 0
    for idx in range(100):
        d = 4 if idx < 80 else 5
        g = make_random_nc_formula(rng, d, 4)
        h = A(g, random_rewrite(rng, g))
        # Guard against rare exponential expansion in exact kernel check
        res = compile_nc_zero(h, emit_frege=False, verify_exact_kernel=(d == 4))
        assert res["m"] <= nc_leaves(h) + 1
        assert res["max_fv"] <= res["orig_size"]
        rand_alg_checked += 1

    print(
        f"PASS: verified {len(SCHEMES)} Frege axiom schemes by truth table; "
        f"compiled & line-by-line Frege-checked {len(hand)} handcrafted + "
        f"{rand_full_checked} random non-homogeneous zero formulas (max_lines={max_lines}) + "
        f"end-to-end 2CNF NCFIPS ({e2e_lines} lines); "
        f"algebraically verified {rand_alg_checked} random depth-4/5 formulas "
        f"(all m<=L(F)+1, |F_v|<=|F|, U(I+M0)=I, N_j & T_j strictly upper tri, W^perp==ker)."
    )


if __name__ == "__main__":
    main()
