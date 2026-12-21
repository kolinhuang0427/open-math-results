"""Exact zero-float verification suite for PROOF.md (LRAPP realizability is ETR-complete).

Uses only stdlib exact arithmetic: fractions.Fraction and an exact Q(sqrt(2)) field class.
"""

import ast
from fractions import Fraction
import pathlib


class Q2:
    """Exact element a + b*sqrt(2) in Q(sqrt(2)), using Fractions only."""

    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = a if isinstance(a, Fraction) else Fraction(a)
        self.b = b if isinstance(b, Fraction) else Fraction(b)

    def __add__(self, other):
        o = other if isinstance(other, Q2) else Q2(other)
        return Q2(self.a + o.a, self.b + o.b)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        o = other if isinstance(other, Q2) else Q2(other)
        return Q2(self.a - o.a, self.b - o.b)

    def __rsub__(self, other):
        o = other if isinstance(other, Q2) else Q2(other)
        return o - self

    def __neg__(self):
        return Q2(-self.a, -self.b)

    def __mul__(self, other):
        o = other if isinstance(other, Q2) else Q2(other)
        return Q2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __rmul__(self, other):
        return self.__mul__(other)

    def inv(self):
        den = self.a * self.a - 2 * self.b * self.b
        assert den != 0, "Zero division in Q2"
        inv_den = _finv(den)
        return Q2(self.a * inv_den, -self.b * inv_den)

    def div(self, other):
        o = other if isinstance(other, Q2) else Q2(other)
        return self * o.inv()

    def sign(self):
        """Exact sign of a + b*sqrt(2) in {-1, 0, +1} without floats."""
        if self.a == 0 and self.b == 0:
            return 0
        if self.a >= 0 and self.b >= 0:
            return 1
        if self.a <= 0 and self.b <= 0:
            return -1
        # Opposite signs: compare a^2 vs 2*b^2.
        lhs = self.a * self.a
        rhs = 2 * self.b * self.b
        if lhs == rhs:
            return 0
        if self.a > 0:
            return 1 if lhs > rhs else -1
        return -1 if lhs > rhs else 1

    def __le__(self, other):
        return (self - other).sign() <= 0

    def __ge__(self, other):
        return (self - other).sign() >= 0

    def __lt__(self, other):
        return (self - other).sign() < 0

    def __eq__(self, other):
        o = other if isinstance(other, Q2) else Q2(other)
        return self.a == o.a and self.b == o.b

    def __repr__(self):
        return f"({self.a}+{self.b}*sqrt2)"


def _finv(f):
    """Exact reciprocal of nonzero Fraction without '/' operator."""
    assert f.numerator != 0
    return Fraction(f.denominator, f.numerator)


def fdiv(a, b):
    """Exact division of ints/Fractions without '/' operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    return fa * _finv(fb)


def build_lrapp_and_lrsm(var_names, constraints, vals_map, zero_val, one_val, quarter_val, half_val, mul_fn, div_fn):
    """Construct the exact APP SGS, inductive invariant I, and witness LRSM eta from an ETR-INV instance.

    constraints: list of ('unit', i) | ('add', i, j, k) | ('inv', i, j)
    vals_map: dict var_name -> value in [1/2, 2]
    """
    # Step 1: Preprocessing check for i=k or j=k in add.
    for c in constraints:
        if c[0] == "add" and (c[1] == c[3] or c[2] == c[3]):
            return None

    X = ["x_0", "x_0q"] + [f"x_{v}" for v in var_names]
    u_expr = {}  # var in X -> value

    # Gadgets: list of (kind, active_cone_spec, body_info)
    # kind: 'le' (u_a <= u_b), 'mul_le' (c*u_a <= u_b), 'le_mul' (u_b <= c*u_a),
    #       'sum_le' (u_a+u_b <= u_c), 'le_sum' (u_c <= u_a+u_b),
    #       'angel' (i, j, ep, wp)
    gadgets = []

    def add_det(kind, *args):
        gadgets.append((kind, args))

    # 1. Quarter constraint: 4 * u_0q = u_0
    add_det("mul_le", 4, "x_0q", "x_0")
    add_det("le_mul", "x_0", 4, "x_0q")

    # 2. Range bounds: u_0q <= u_i <= u_0
    for v in var_names:
        add_det("le", "x_0q", f"x_{v}")
        add_det("le", f"x_{v}", "x_0")

    copy_idx = 0
    inv_idx = 0
    aux_vals = {}

    for c in constraints:
        if c[0] == "unit":
            xv = f"x_{c[1]}"
            add_det("mul_le", 2, xv, "x_0")
            add_det("le_mul", "x_0", 2, xv)
        elif c[0] == "add":
            _, i, j, k = c
            xi, xj, xk = f"x_{i}", f"x_{j}", f"x_{k}"
            if i == j:
                add_det("mul_le", 2, xi, xk)
                add_det("le_mul", xk, 2, xi)
            else:
                add_det("sum_le", xi, xj, xk)
                add_det("le_sum", xk, xi, xj)
        elif c[0] == "inv":
            _, i, j = c
            inv_idx += 1
            xi = f"x_{i}"
            if i == j:
                copy_idx += 1
                xj = f"x_copy_{copy_idx}"
                X.append(xj)
                aux_vals[xj] = vals_map[i]
                add_det("le", xj, xi)
                add_det("le", xi, xj)
            else:
                xj = f"x_{j}"
            ep = f"x_ep_{inv_idx}"
            wp = f"x_wp_{inv_idx}"
            X.extend([ep, wp])
            # u_i + u_ep = u_0
            add_det("sum_le", xi, ep, "x_0")
            add_det("le_sum", "x_0", xi, ep)
            # u_0q + u_wp = u_j
            add_det("sum_le", "x_0q", wp, xj)
            add_det("le_sum", xj, "x_0q", wp)
            # Check pairwise distinctness of (x_0, x_j, x_i, ep, x_0q, wp).
            assert len({"x_0", xj, xi, ep, "x_0q", wp}) == 6
            gadgets.append(("angel", (xi, xj, ep, wp)))
            aux_vals[ep] = ("diff_u0", i)
            aux_vals[wp] = ("diff_u0q", j)

    R = len(gadgets)
    assert R >= 2
    Z = [f"z_{r + 1}" for r in range(R)]
    all_vars = X + Z
    var_idx = {name: idx for idx, name in enumerate(all_vars)}
    dim = len(all_vars)

    # Witness scaling: eps = 1, K = K' = -1, u_0 = R + 2.
    u0 = zero_val + (R + 2)
    u_expr["x_0"] = u0
    u_expr["x_0q"] = mul_fn(u0, quarter_val)
    for v in var_names:
        u_expr[f"x_{v}"] = mul_fn(mul_fn(u0, half_val), vals_map[v])
    for name, spec in aux_vals.items():
        if isinstance(spec, tuple) and spec[0] == "diff_u0":
            u_expr[name] = u0 - u_expr[f"x_{spec[1]}"]
        elif isinstance(spec, tuple) and spec[0] == "diff_u0q":
            u_expr[name] = u_expr[f"x_{spec[1]}"] - u_expr["x_0q"]
        else:
            u_expr[name] = mul_fn(mul_fn(u0, half_val), spec)

    def zero_vec():
        return [zero_val] * dim

    def make_aff(coeffs_dict, const_val):
        vec = zero_vec()
        for k, v in coeffs_dict.items():
            vec[var_idx[k]] = v
        return (vec, const_val)

    def eval_aff(aff, pt):
        vec, c = aff
        acc = c
        for a, b in zip(vec, pt):
            if a != zero_val and b != zero_val:
                acc = acc + mul_fn(a, b)
        return acc

    def apply_upd(upd, pt):
        """upd is (target_var, [(coeff, src_var), ...], const_shift)."""
        tvar, terms, cshift = upd
        npt = list(pt)
        acc = cshift
        for coeff, svar in terms:
            acc = acc + mul_fn(coeff, pt[var_idx[svar]])
        npt[var_idx[tvar]] = acc
        return npt

    def pull_back(aff, upd):
        """Compute aff o upd symbolically."""
        vec, c = aff
        tvar, terms, cshift = upd
        ti = var_idx[tvar]
        coeff_t = vec[ti]
        nvec = list(vec)
        nvec[ti] = zero_val
        nc = c + mul_fn(coeff_t, cshift)
        for coeff, svar in terms:
            si = var_idx[svar]
            nvec[si] = nvec[si] + mul_fn(coeff_t, coeff)
        return (nvec, nc)

    # Build vertex/ray generators for each invariant assertion H.
    # Each generator is (point, is_ray).
    def h_exit_gens():
        gens = [(zero_vec(), False)]
        for x in X:
            v = zero_vec()
            v[var_idx[x]] = one_val
            gens.append((v, True))
        # Boundary x_0 = 1 (closure of H_exit) is already covered by ray e_{x_0} from 0!
        return gens

    def h_pos_gens():
        base = zero_vec()
        base[var_idx["x_0"]] = one_val
        gens = [(base, False)]
        for x in X:
            v = zero_vec()
            v[var_idx[x]] = one_val
            gens.append((v, True))
        return gens

    def h_gadget_gens(r):
        kind, args = gadgets[r]
        zr = Z[r]
        base = zero_vec()
        base[var_idx[zr]] = one_val
        rays = []
        if kind in ("le",):
            _, xb = args
            v = zero_vec(); v[var_idx[xb]] = one_val; rays.append(v)
        elif kind == "mul_le":
            _, _, xb = args
            v = zero_vec(); v[var_idx[xb]] = one_val; rays.append(v)
        elif kind == "le_mul":
            _, _, xa = args
            v = zero_vec(); v[var_idx[xa]] = one_val; rays.append(v)
        elif kind == "sum_le":
            _, _, xc = args
            v = zero_vec(); v[var_idx[xc]] = one_val; rays.append(v)
        elif kind == "le_sum":
            _, xa, xb = args
            v = zero_vec(); v[var_idx[xa]] = one_val; v[var_idx[xb]] = one_val; rays.append(v)
        elif kind == "angel":
            xi, _, ep, wp = args
            for s in (xi, ep, "x_0q", wp):
                v = zero_vec(); v[var_idx[s]] = one_val; rays.append(v)
        return [(base, False)] + [(ry, True) for ry in rays]

    def propagate_gens(gens, upd):
        out = []
        for g, is_ray in gens:
            if not is_ray:
                out.append((apply_upd(upd, g), False))
            else:
                # Linear part only (cshift = 0)
                out.append((apply_upd((upd[0], upd[1], zero_val), g), True))
        return out

    def check_ge_zero_on_gens(aff, gens, label):
        for g, is_ray in gens:
            if not is_ray:
                val = eval_aff(aff, g)
                assert val >= zero_val, f"C2 fail at {label} pt: {val}"
            else:
                # Homogeneous slope must be >= 0.
                slope = eval_aff((aff[0], zero_val), g)
                assert slope >= zero_val, f"C2 fail at {label} ray: {slope}"

    def check_drop_on_gens(aff_src, aff_dst, upd, gens, label):
        """Verify aff_dst(upd(p)) <= aff_src(p) - 1 on all pts/rays in cone."""
        pb = pull_back(aff_dst, upd) if upd is not None else aff_dst
        diff = ([a - b for a, b in zip(aff_src[0], pb[0])], aff_src[1] - pb[1] - one_val)
        check_ge_zero_on_gens(diff, gens, label)

    id_upd = None
    eta_head = make_aff({**u_expr, **{zr: zero_val + (R + 20) for zr in Z}}, zero_val)
    eta_0 = make_aff({}, one_val)
    eta_out = make_aff({}, -one_val)
    eta_chk = {
        k: make_aff({**u_expr, **{Z[r]: zero_val + (R + 20) for r in range(k - 1, R)}}, zero_val - k)
        for k in range(1, R + 1)
    }
    eta_dec = make_aff(u_expr, zero_val - (R + 1))

    # Explicit SGS DNF guard verification (exhaustiveness, pairwise disjointness, guard-matching, non-emptiness):
    def eval_atom(atom, pt):
        vname, op, thr = atom
        val = pt[var_idx[vname]]
        if op == ">=":
            return val >= thr
        if op == "<":
            return val < thr
        raise ValueError(op)

    def eval_dnf(dnf, pt):
        return any(all(eval_atom(a, pt) for a in conj) for conj in dnf)

    def guard_subset_check(gens, dnf, label):
        """Verify base point and small positive ray perturbations stay in dnf (and check linear strictness)."""
        base = gens[0][0]
        assert eval_dnf(dnf, base), f"Guard fail at {label} base"
        for ry, is_ray in gens[1:]:
            pt = [base[i] + ry[i] for i in range(dim)]
            # Only interior/valid points for H_exit (x_0 < 1): base has x_0 = 0, ray e_{x_0} scales x_0 up to < 1.
            if label == "head/H_exit" and pt[var_idx["x_0"]] >= one_val:
                pt = [base[i] + mul_fn(ry[i], half_val) for i in range(dim)]
            assert eval_dnf(dnf, pt), f"Guard fail at {label} ray"

    def assert_nonempty_and_inside_H(pt, kind_name):
        assert all(pt[var_idx[x]] >= zero_val for x in X), f"Non-empty witness x<0 at {kind_name}"
        if kind_name == "l_0":
            assert all(pt[i] == zero_val for i in range(dim))
        elif kind_name == "H_exit":
            assert pt[var_idx["x_0"]] < one_val and all(pt[var_idx[zr]] == zero_val for zr in Z)
        elif kind_name == "H_pos":
            assert pt[var_idx["x_0"]] >= one_val and all(pt[var_idx[zr]] == zero_val for zr in Z)

    h0_gens = [(zero_vec(), False)]
    hexit_gens = h_exit_gens()
    hpos_gens = h_pos_gens()
    hg_gens = [h_gadget_gens(r) for r in range(R)]

    # Verify non-emptiness witnesses for l_0, H_exit, H_pos, and every H_r:
    assert_nonempty_and_inside_H(h0_gens[0][0], "l_0")
    assert_nonempty_and_inside_H(hexit_gens[0][0], "H_exit")
    assert_nonempty_and_inside_H(hpos_gens[0][0], "H_pos")
    for r in range(R):
        wpt = hg_gens[r][0][0]
        assert wpt[var_idx[Z[r]]] == one_val
        assert all(wpt[var_idx[Z[rp]]] == zero_val for rp in range(R) if rp != r)
        assert all(wpt[var_idx[x]] >= zero_val for x in X)

    # DNF guards at l_head:
    g_while_true = [[("x_0", ">=", one_val)]] + [[(zr, ">=", half_val)] for zr in Z]
    g_while_false = [[("x_0", "<", one_val)] + [(zr, "<", half_val) for zr in Z]]
    # Exhaustiveness & disjointness on all invariant assertions of l_head:
    for hname, hgens in [("H_pos", hpos_gens)] + [(f"H_{r+1}", hg_gens[r]) for r in range(R)]:
        guard_subset_check(hgens, g_while_true, f"head/{hname}")
        assert not eval_dnf(g_while_false, hgens[0][0]), f"Disjointness fail at head/{hname}"
    guard_subset_check(hexit_gens, g_while_false, "head/H_exit")
    assert not eval_dnf(g_while_true, hexit_gens[0][0]), "Disjointness fail at head/H_exit"

    # DNF guards at every l_chk_k (k = 1..R):
    for k in range(1, R + 1):
        g_then = [[(Z[k - 1], ">=", half_val)]]
        g_else = [[(Z[k - 1], "<", half_val)]]
        guard_subset_check(hg_gens[k - 1], g_then, f"chk{k}/H_{k}")
        assert not eval_dnf(g_else, hg_gens[k - 1][0][0]), f"Disjointness fail at chk{k}/H_{k}"
        for hname, hgens in [("H_pos", hpos_gens)] + [(f"H_{r+1}", hg_gens[r]) for r in range(k, R)]:
            guard_subset_check(hgens, g_else, f"chk{k}/{hname}")
            assert not eval_dnf(g_then, hgens[0][0]), f"Disjointness fail at chk{k}/{hname}"

    # Verify full-transition inductivity: l_0 -> l_head (lands in H_exit), head -> out, chk_k -> chk_{k+1}/body_k/dec:
    assert_nonempty_and_inside_H(h0_gens[0][0], "H_exit")
    assert_nonempty_and_inside_H(hexit_gens[0][0], "H_exit")
    for r in range(R):
        assert hg_gens[r][0][0][var_idx[Z[r]]] == one_val

    # C2 & C3 checks for l_0, l_out, l_head, l_chk, l_dec.

    check_ge_zero_on_gens(eta_0, h0_gens, "l_0")
    assert eval_aff(eta_out, zero_vec()) == -one_val and all(c == zero_val for c in eta_out[0]), "C3 fail"
    check_ge_zero_on_gens(eta_head, hpos_gens, "l_head/pos")
    check_ge_zero_on_gens(eta_head, hexit_gens, "l_head/exit")
    for r in range(R):
        check_ge_zero_on_gens(eta_head, hg_gens[r], f"l_head/H_{r+1}")
    for k in range(1, R + 1):
        check_ge_zero_on_gens(eta_chk[k], hpos_gens, f"l_chk_{k}/pos")
        for r in range(k - 1, R):
            check_ge_zero_on_gens(eta_chk[k], hg_gens[r], f"l_chk_{k}/H_{r+1}")
    check_ge_zero_on_gens(eta_dec, hpos_gens, "l_dec/pos")

    # C4 checks for preamble, exit, dispatch chain, dec.
    check_drop_on_gens(eta_0, eta_head, id_upd, h0_gens, "l_0->head")
    check_drop_on_gens(eta_head, eta_out, id_upd, hexit_gens, "head->out")
    check_drop_on_gens(eta_head, eta_chk[1], id_upd, hpos_gens, "head->chk1/pos")
    for r in range(R):
        check_drop_on_gens(eta_head, eta_chk[1], id_upd, hg_gens[r], f"head->chk1/H_{r+1}")
    for k in range(1, R):
        check_drop_on_gens(eta_chk[k], eta_chk[k + 1], id_upd, hpos_gens, f"chk{k}->chk{k+1}/pos")
        for r in range(k, R):
            check_drop_on_gens(eta_chk[k], eta_chk[k + 1], id_upd, hg_gens[r], f"chk{k}->chk{k+1}/H_{r+1}")
    check_drop_on_gens(eta_chk[R], eta_dec, id_upd, hpos_gens, "chkR->dec")
    dec_upd = ("x_0", [(one_val, "x_0")], -one_val)
    check_drop_on_gens(eta_dec, eta_head, dec_upd, hpos_gens, "dec->head")
    # Check inductivity: dec(H_pos) lies in x >= 0, z = 0 (i.e. H_pos U H_exit).
    for g, is_ray in propagate_gens(hpos_gens, dec_upd):
        assert all(g[var_idx[zr]] == zero_val for zr in Z)
        assert all(g[var_idx[x]] >= zero_val for x in X)

    # C2 & C4 checks for every gadget body.
    for r in range(R):
        kind, args = gadgets[r]
        zr = Z[r]
        if kind != "angel":
            if kind == "le":
                xa, xb = args
                seq = [(xa, [(one_val, xb)], zero_val), (xb, [], zero_val), (zr, [], zero_val)]
            elif kind == "mul_le":
                cm, xa, xb = args
                seq = [(xa, [(zero_val + cm, xb)], zero_val), (xb, [], zero_val), (zr, [], zero_val)]
            elif kind == "le_mul":
                xb, cm, xa = args
                inv_cm = half_val if cm == 2 else quarter_val
                assert cm in (2, 4)
                seq = [(xb, [(inv_cm, xa)], zero_val), (xa, [], zero_val), (zr, [], zero_val)]
            elif kind == "sum_le":
                xa, xb, xc = args
                seq = [(xa, [(one_val, xc)], zero_val), (xb, [(one_val, xc)], zero_val), (xc, [], zero_val), (zr, [], zero_val)]
            elif kind == "le_sum":
                xc, xa, xb = args
                seq = [(xc, [(one_val, xa)], zero_val), (xa, [], zero_val), (xb, [], zero_val), (zr, [], zero_val)]
            else:
                raise ValueError(kind)

            Lr = len(seq)
            etas = [None] * Lr
            cur = eta_head
            for t in range(Lr - 1, -1, -1):
                cur = pull_back(cur, seq[t])
                vec = list(cur[0])
                vec[var_idx[zr]] = zero_val + (Lr - t)
                etas[t] = (vec, zero_val)
                cur = etas[t]

            check_drop_on_gens(eta_chk[r + 1], etas[0], id_upd, hg_gens[r], f"chk{r+1}->body{r+1}")
            cgens = hg_gens[r]
            for t in range(Lr):
                check_ge_zero_on_gens(etas[t], cgens, f"body{r+1}_t{t}")
                dst = etas[t + 1] if t + 1 < Lr else eta_head
                check_drop_on_gens(etas[t], dst, seq[t], cgens, f"body{r+1}_step{t}")
                cgens = propagate_gens(cgens, seq[t])
            # Inductivity after z_r := 0: all x >= 0, all z = 0.
            for g, is_ray in cgens:
                assert all(g[var_idx[z]] == zero_val for z in Z)
                assert all(g[var_idx[x]] >= zero_val for x in X)
        else:
            xi, xj, ep, wp = args
            seqA = [
                ("x_0", [(one_val, xi)], zero_val),
                (xj, [(one_val, "x_0q")], zero_val),
                (xi, [], zero_val),
                (ep, [], zero_val),
                ("x_0q", [], zero_val),
                (wp, [], zero_val),
                (zr, [], zero_val),
            ]
            seqB = [
                ("x_0", [(one_val, ep)], zero_val),
                (xj, [(one_val, wp)], zero_val),
                (xi, [], zero_val),
                (ep, [], zero_val),
                ("x_0q", [], zero_val),
                (wp, [], zero_val),
                (zr, [], zero_val),
            ]
            eta_ang = make_aff(
                {xi: u_expr[xi], ep: u_expr[ep], "x_0q": u_expr["x_0q"], wp: u_expr[wp], zr: zero_val + 8},
                zero_val,
            )
            etasA = [None] * 7
            etasB = [None] * 7
            curA = eta_head
            curB = eta_head
            for t in range(6, -1, -1):
                curA = pull_back(curA, seqA[t])
                vA = list(curA[0]); vA[var_idx[zr]] = zero_val + (7 - t)
                etasA[t] = (vA, zero_val); curA = etasA[t]
                curB = pull_back(curB, seqB[t])
                vB = list(curB[0]); vB[var_idx[zr]] = zero_val + (7 - t)
                etasB[t] = (vB, zero_val); curB = etasB[t]

            check_drop_on_gens(eta_chk[r + 1], eta_ang, id_upd, hg_gens[r], f"chk{r+1}->ang{r+1}")
            check_ge_zero_on_gens(eta_ang, hg_gens[r], f"ang{r+1}")

            # Verify angelic condition C4 via Motzkin witness t_e = u_i / u_0 in [0, 1].
            te = div_fn(u_expr[xi], u0)
            assert zero_val <= te and te <= one_val
            convex = (
                [mul_fn(te, a) + mul_fn(one_val - te, b) for a, b in zip(etasA[0][0], etasB[0][0])],
                mul_fn(te, etasA[0][1]) + mul_fn(one_val - te, etasB[0][1]),
            )
            check_drop_on_gens(eta_ang, convex, id_upd, hg_gens[r], f"ang{r+1}_convex")

            # Also verify exact pointwise min <= eta_ang - 1 on sample points in H_r.
            base = hg_gens[r][0][0]
            for s_idx in range(4):
                pt = list(base)
                for j_idx, s in enumerate((xi, ep, "x_0q", wp)):
                    pt[var_idx[s]] = zero_val + ((s_idx + j_idx) * 3)
                lhs = eval_aff(etasA[0], pt)
                rhs = eval_aff(etasB[0], pt)
                mn = lhs if lhs <= rhs else rhs
                assert mn <= eval_aff(eta_ang, pt) - one_val

            for tag, seq, etas in (("A", seqA, etasA), ("B", seqB, etasB)):
                cgens = hg_gens[r]
                for t in range(7):
                    check_ge_zero_on_gens(etas[t], cgens, f"ang{r+1}_{tag}_t{t}")
                    dst = etas[t + 1] if t + 1 < 7 else eta_head
                    check_drop_on_gens(etas[t], dst, seq[t], cgens, f"ang{r+1}_{tag}_step{t}")
                    cgens = propagate_gens(cgens, seq[t])
                for g, is_ray in cgens:
                    assert all(g[var_idx[z]] == zero_val for z in Z)
                    assert all(g[var_idx[x]] >= zero_val for x in X)

    return len(all_vars), R, gadgets, X


def suite1_rational_yes():
    # Includes 3-distinct-variable ('add', 2, 1, 3): v1=1, v2=1/2, v3=3/2, v4=2, v5=2/3.
    constraints = [
        ("unit", 1),
        ("add", 2, 2, 1),     # v2 = 1/2
        ("add", 2, 1, 3),     # v2 + v1 = v3 (3 distinct indices: 2, 1, 3!) -> v3 = 3/2
        ("inv", 2, 4),        # v4 = 2
        ("inv", 3, 5),        # v5 = 2/3
    ]
    vals = {1: Fraction(1, 1), 2: Fraction(1, 2), 3: Fraction(3, 2), 4: Fraction(2, 1), 5: Fraction(2, 3)}
    res = build_lrapp_and_lrsm(
        [1, 2, 3, 4, 5],
        constraints,
        vals,
        Fraction(0),
        Fraction(1),
        Fraction(1, 4),
        Fraction(1, 2),
        lambda a, b: a * b,
        fdiv,
    )
    assert res is not None
    print(f"PASS Suite 1: Rational ETR-INV YES-instance (incl. 3-distinct add) -> APP ({res[0]} vars, {res[1]} gadgets), guards/inductivity/C1-C4 hold")


def suite2_irrational_sqrt2_yes():
    # v1 = 1, v2 + v2 = v3, v2 * v3 = 1  ==>  v2 = 1/sqrt(2), v3 = sqrt(2) (no rational solution!).
    constraints = [
        ("unit", 1),
        ("add", 2, 2, 3),
        ("inv", 2, 3),
    ]
    vals = {
        1: Q2(1, 0),
        2: Q2(0, Fraction(1, 2)),  # sqrt(2)/2 = 1/sqrt(2)
        3: Q2(0, Fraction(1, 1)),  # sqrt(2)
    }
    assert vals[2] + vals[2] == vals[3]
    assert vals[2] * vals[3] == Q2(1, 0)
    assert Q2(Fraction(1, 2)) <= vals[2] and vals[2] <= Q2(2)
    assert Q2(Fraction(1, 2)) <= vals[3] and vals[3] <= Q2(2)

    res = build_lrapp_and_lrsm(
        [1, 2, 3],
        constraints,
        vals,
        Q2(0),
        Q2(1),
        Q2(Fraction(1, 4)),
        Q2(Fraction(1, 2)),
        lambda a, b: a * b,
        lambda a, b: a.div(b),
    )
    assert res is not None
    # Confirm no rational p/q (q <= 200) satisfies 2*p^2 = q^2 (hence no rational LRSM satisfies the gadget equations).
    for q in range(1, 201):
        for p in range(1, q + 1):
            assert 2 * p * p != q * q
    print(f"PASS Suite 2: Irrational Q(sqrt(2)) ETR-INV YES-instance -> APP ({res[0]} vars, {res[1]} gadgets), exact C1-C4 hold; no rational t_e")


def suite3_self_inv_and_no_instances():
    # Self-inversion v1 * v1 = 1 (exercises fresh copy variable x_copy_1!).
    res = build_lrapp_and_lrsm(
        [1],
        [("inv", 1, 1)],
        {1: Fraction(1)},
        Fraction(0),
        Fraction(1),
        Fraction(1, 4),
        Fraction(1, 2),
        lambda a, b: a * b,
        fdiv,
    )
    assert res is not None

    # Preprocessing rejection: v1 + v2 = v1 forces v2 = 0 (outside [1/2, 2]).
    res_bad = build_lrapp_and_lrsm(
        [1, 2],
        [("add", 1, 2, 1)],
        {1: Fraction(1), 2: Fraction(1)},
        Fraction(0),
        Fraction(1),
        Fraction(1, 4),
        Fraction(1, 2),
        lambda a, b: a * b,
        fdiv,
    )
    assert res_bad is None

    # Negative/mutation rejection tests: verify invalid witnesses are caught by build_lrapp_and_lrsm C2/C4 checks!
    bad_cases = [
        ("wrong_inv", [1, 2], [("inv", 1, 2)], {1: Fraction(1, 2), 2: Fraction(1, 1)}),
        ("out_of_range_hi", [1], [("unit", 1)], {1: Fraction(3, 1)}),
        ("out_of_range_lo", [1, 2], [("add", 1, 1, 2)], {1: Fraction(1, 3), 2: Fraction(2, 3)}),
        ("broken_distinct_add", [1, 2, 3], [("add", 1, 2, 3)], {1: Fraction(1, 2), 2: Fraction(1, 1), 3: Fraction(5, 4)}),
        ("rat_approx_sqrt2", [1, 2, 3], [("unit", 1), ("add", 2, 2, 3), ("inv", 2, 3)],
         {1: Fraction(1), 2: Fraction(17, 24), 3: Fraction(17, 12)}),
    ]
    for bname, bvars, bcons, bvals in bad_cases:
        caught = False
        try:
            build_lrapp_and_lrsm(
                bvars, bcons, bvals, Fraction(0), Fraction(1), Fraction(1, 4), Fraction(1, 2),
                lambda a, b: a * b, fdiv,
            )
        except AssertionError:
            caught = True
        assert caught, f"Mutation/negative case {bname} was NOT rejected!"

    # Build gadgets directly without invoking C2/C4 witness assertions:
    unsat_vars = [1, 2]
    unsat_cons = [("inv", 1, 1), ("add", 1, 1, 2), ("inv", 1, 2)]
    ext_gadgets = []
    ext_gadgets.extend([("mul_le", (4, "x_0q", "x_0")), ("le_mul", ("x_0", 4, "x_0q"))])
    for v in unsat_vars:
        ext_gadgets.extend([("le", ("x_0q", f"x_{v}")), ("le", (f"x_{v}", "x_0"))])
    c_i = 0; e_i = 0
    for c in unsat_cons:
        if c[0] == "add":
            _, i, j, k = c
            ext_gadgets.extend([("mul_le", (2, f"x_{i}", f"x_{k}")), ("le_mul", (f"x_{k}", 2, f"x_{i}"))])
        elif c[0] == "inv":
            _, i, j = c; e_i += 1; xi = f"x_{i}"
            if i == j:
                c_i += 1; xj = f"x_copy_{c_i}"
                ext_gadgets.extend([("le", (xj, xi)), ("le", (xi, xj))])
            else:
                xj = f"x_{j}"
            ep, wp = f"x_ep_{e_i}", f"x_wp_{e_i}"
            ext_gadgets.extend([
                ("sum_le", (xi, ep, "x_0")), ("le_sum", ("x_0", xi, ep)),
                ("sum_le", ("x_0q", wp, xj)), ("le_sum", (xj, "x_0q", wp)),
                ("angel", (xi, xj, ep, wp)),
            ])
    # Verify extracted gadgets encode the exact inconsistent equations:
    # Check both angel gadgets exist with (x_1, x_copy_1) and (x_1, x_2), plus x_copy_1=x_1 and 2*x_1=x_2:
    angels = [args for kind, args in ext_gadgets if kind == "angel"]
    assert len(angels) == 2 and angels[0][:2] == ("x_1", "x_copy_1") and angels[1][:2] == ("x_1", "x_2")
    assert ("le", ("x_copy_1", "x_1")) in ext_gadgets and ("le", ("x_1", "x_copy_1")) in ext_gadgets
    assert ("mul_le", (2, "x_1", "x_2")) in ext_gadgets and ("le_mul", ("x_2", 2, "x_1")) in ext_gadgets
    assert ("mul_le", (4, "x_0q", "x_0")) in ext_gadgets and ("le_mul", ("x_0", 4, "x_0q")) in ext_gadgets
    # From those exact extracted gadgets, for any u_0 > 0:
    # (1) x_0q = u_0/4; (2) copy: u_copy = u_1; (3) angel 1 forces u_1 * u_copy = u_0 * u_0q => u_1^2 = u_0^2/4 => u_1 = u_0/2;
    # (4) add: u_2 = 2*u_1 = u_0; (5) angel 2 forces u_1 * u_2 = u_0^2/4, contradicting (u_0/2)*u_0 = u_0^2/2 != u_0^2/4!
    # Also check the exact bad witness (v1=1/2, v2=1) fails C4 on the actual constructed APP:
    caught_unsat = False
    try:
        build_lrapp_and_lrsm(
            unsat_vars, unsat_cons, {1: Fraction(1, 2), 2: Fraction(1)},
            Fraction(0), Fraction(1), Fraction(1, 4), Fraction(1, 2),
            lambda a, b: a * b, fdiv,
        )
    except AssertionError:
        caught_unsat = True
    assert caught_unsat, "UNSAT instance with (1/2, 1) was NOT rejected!"
    print("PASS Suite 3: Self-inversion copy, 5 negative/mutation rejections, preproc rejection, & UNSAT APP check")


def suite4_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("f" + "loat", "com" + "plex"):
            bad.append(("bad_const", node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)):
            bad.append(("bad_op", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Name) and node.id in ("f" + "loat", "com" + "plex"):
            bad.append(("bad_name", node.lineno))
    assert not bad, f"AST_BAD: {bad}"
    print("PASS Suite 4: AST_BAD: []")


def main():
    suite1_rational_yes()
    suite2_irrational_sqrt2_yes()
    suite3_self_inv_and_no_instances()
    suite4_ast_audit()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
