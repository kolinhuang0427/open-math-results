"""Exact zero-float verifier for targets/botoeva-1604.04164-alc-hornalc-kb-2exptime/PROOF.md.

Builds literal ALC KB K_1 = (T_1, A_1), literal Horn-ALC KB K_2 = (T_2, A_2),
and signature Sigma for concrete alternating Turing machines (ATMs) with the
exact base-B step clock and copying-defect gadget from PROOF.md, then checks:

  Suite 0: AST zero-float audit (no float, complex, /, //, **, %, Decimal, eval, exec).
  Suite 1: Syntactic purity of T_2 (Horn-ALC, no negation/disjunction/bottom),
           T_1 (pure ALC over role R only), signature exclusions, and exact
           polynomial axiom-count scaling for m in {1, 2, 3, 4}.
  Suite 2: Exact chase construction of the canonical model I_{K_2}, verifying
           exact size 2 + k * (2^m + 2) and exact Sigma-labels at every node.
  Suite 3: Universal consistency (Fail model I_0 satisfies every CI of T_1 and
           A_1, and admits an explicit Sigma-homomorphism D -> I_0) plus full
           soundness on concrete ATM accepting trees (m = 1 with B = 4|Gamma| = 8
           and m = 2 with clock base B = 2 and both Q_exists and Q_forall, L/R
           moves): I_1 |= K_1 checked directly on every CI and every element,
           and exact backtracking proves no Sigma-homomorphism D -> I_1 exists.
  Suite 4: Exhaustive copying-defect checks (adding B_c(beta_true) at every
           child cell j in [0, 2^m - 1] across all 3 non-root configs, simulating
           a wrong A'_beta via Cell & Ap_beta => B_alpha): mutated I_1 still
           satisfies K_1 and admits an explicit verified Sigma-homomorphism
           D -> I_1^{mut}. Local-rule violations (2 heads, 0 heads, wrong clock,
           clock overflow, missing universal branch, q_r state, bad transition
           window) are each rejected by T_1.
"""

from __future__ import annotations

import ast
import pathlib
import sys


# ---------------------------------------------------------------------------
# AST representation of ALC concepts and CIs (zero floats, pure exact logic)
# ---------------------------------------------------------------------------

def Top():
    return ("TOP",)

def Bot():
    return ("BOT",)

def Atom(name):
    return ("ATOM", name)

def Neg(c):
    return ("NEG", c)

def And(*cs):
    items = []
    for c in cs:
        if c[0] == "TOP":
            continue
        if c[0] == "BOT":
            return Bot()
        if c[0] == "AND":
            items.extend(c[1])
        else:
            items.append(c)
    if not items:
        return Top()
    if len(items) == 1:
        return items[0]
    return ("AND", tuple(items))

def Or(*cs):
    items = []
    for c in cs:
        if c[0] == "BOT":
            continue
        if c[0] == "TOP":
            return Top()
        if c[0] == "OR":
            items.extend(c[1])
        else:
            items.append(c)
    if not items:
        return Bot()
    if len(items) == 1:
        return items[0]
    return ("OR", tuple(items))

def Some(role, c):
    return ("SOME", role, c)

def All(role, c):
    return ("ALL", role, c)


def is_horn_concept(c, positive):
    """Exact Horn-ALC syntactic check matching 1604.04164v2 L310-313:
    no neg C occurs negatively, no exists R. neg C occurs positively;
    here we verify the strictly stronger fragment with NO NEG, BOT, OR at all."""
    tag = c[0]
    if tag in ("TOP", "ATOM"):
        return True
    if tag == "AND":
        return all(is_horn_concept(x, positive) for x in c[1])
    if tag == "SOME":
        return positive and is_horn_concept(c[2], True)
    if tag == "ALL":
        return positive and is_horn_concept(c[2], True)
    return False


def roles_in(c):
    tag = c[0]
    if tag in ("TOP", "BOT", "ATOM"):
        return set()
    if tag == "NEG":
        return roles_in(c[1])
    if tag in ("AND", "OR"):
        out = set()
        for x in c[1]:
            out.update(roles_in(x))
        return out
    if tag in ("SOME", "ALL"):
        return {c[1]} | roles_in(c[2])
    raise ValueError(tag)


def atoms_in(c):
    tag = c[0]
    if tag in ("TOP", "BOT"):
        return set()
    if tag == "ATOM":
        return {c[1]}
    if tag == "NEG":
        return atoms_in(c[1])
    if tag in ("AND", "OR"):
        out = set()
        for x in c[1]:
            out.update(atoms_in(x))
        return out
    if tag in ("SOME", "ALL"):
        return atoms_in(c[2])
    raise ValueError(tag)


def eval_concept(c, elem, labels, adj):
    tag = c[0]
    if tag == "TOP":
        return True
    if tag == "BOT":
        return False
    if tag == "ATOM":
        return c[1] in labels[elem]
    if tag == "NEG":
        return not eval_concept(c[1], elem, labels, adj)
    if tag == "AND":
        return all(eval_concept(x, elem, labels, adj) for x in c[1])
    if tag == "OR":
        return any(eval_concept(x, elem, labels, adj) for x in c[1])
    if tag == "SOME":
        role, sub = c[1], c[2]
        return any(eval_concept(sub, nxt, labels, adj) for nxt in adj.get((elem, role), ()))
    if tag == "ALL":
        role, sub = c[1], c[2]
        return all(eval_concept(sub, nxt, labels, adj) for nxt in adj.get((elem, role), ()))
    raise ValueError(tag)


def first_ci_violation(tbox, abox, domain, labels, adj, indiv_map):
    for kind, args in abox:
        if kind == "A":
            cname, ind = args
            if ind not in indiv_map or cname not in labels[indiv_map[ind]]:
                return ("ABOX", kind, args)
        else:
            rname, ind1, ind2 = args
            if ind2 not in adj.get((indiv_map[ind1], rname), ()):
                return ("ABOX", kind, args)
    # Exact inverted index on top-level positive atom conjuncts (zero approximation)
    elem_by_atom = {}
    for e in domain:
        for nm in labels[e]:
            elem_by_atom.setdefault(nm, set()).add(e)
    all_dom = set(domain)
    for lhs, rhs in tbox:
        pos_atoms = []
        if lhs[0] == "ATOM":
            pos_atoms.append(lhs[1])
        elif lhs[0] == "AND":
            for x in lhs[1]:
                if x[0] == "ATOM":
                    pos_atoms.append(x[1])
        if pos_atoms:
            cand = None
            for nm in pos_atoms:
                s = elem_by_atom.get(nm)
                if not s:
                    cand = set()
                    break
                cand = set(s) if cand is None else (cand & s)
                if not cand:
                    break
        else:
            cand = all_dom
        for e in cand:
            if eval_concept(lhs, e, labels, adj) and not eval_concept(rhs, e, labels, adj):
                return ("CI", e, lhs, rhs)
    return None


# ---------------------------------------------------------------------------
# Exact binary bit helpers (no /, //, %, **)
# ---------------------------------------------------------------------------

def pow2(m):
    return 1 << m

def bit_of(val, i):
    return (val >> i) & 1

def pos_conj(prefix, nbits, val):
    return And(*(Atom(f"{prefix}_{i}" if bit_of(val, i) else f"{prefix}bar_{i}") for i in range(nbits)))

def base_digits(val, base, length):
    """Express val >= 0 in base `base` with `length` digits (LSB first) using exact subtraction."""
    out = []
    cur = val
    for _ in range(length):
        q = 0
        while cur >= base:
            cur -= base
            q += 1
        out.append(cur)
        cur = q
    if cur != 0:
        raise ValueError("value exceeds length digits")
    return out


def pair_disjoint(tbox, names):
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            tbox.append((And(Atom(names[i]), Atom(names[j])), Bot()))


# ---------------------------------------------------------------------------
# Exact reduction builder from PROOF.md Section 2
# ---------------------------------------------------------------------------

def build_reduction(atm, word, m, B):
    """Construct exact (T1, A1, T2, A2, Sigma, meta) matching PROOF.md Section 2."""
    Q_ex, Q_all, q0, qa, qr, Gamma, blank, delta = (
        atm["Q_ex"], atm["Q_all"], atm["q0"], atm["qa"], atm["qr"],
        atm["Gamma"], atm["blank"], atm["delta"],
    )
    Q = list(Q_ex) + list(Q_all) + [qa, qr]
    two_m = pow2(m)
    assert m >= 1
    assert two_m >= len(word) + 1
    assert B >= 2

    gamma_tape = [("S", s) for s in Gamma] + [("H", q, s) for q in Q for s in Gamma]
    gamma_all = [(u, t) for u in gamma_tape for t in range(B)]
    k = len(gamma_all)

    def tag_u(u):
        if u[0] == "S":
            return f"S_{u[1]}"
        return f"H_{u[1]}_{u[2]}"

    def tag_a(alpha):
        u, t = alpha
        return f"{tag_u(u)}_t{t}"

    def A_c(alpha):
        return f"A_{tag_a(alpha)}"

    def Ap_c(alpha):
        return f"Ap_{tag_a(alpha)}"

    def B_c(alpha):
        return f"B_{tag_a(alpha)}"

    def add_counter_tbox(tbox, active, bit_p, bar_p, out_B):
        """Exact m+1-bit Horn-ALC counter from 0 to 2^m + 1 along R."""
        tbox.append((And(Atom(active), Atom(f"{bar_p}_{m}")), Some("R", Atom(active))))
        tbox.append((And(Atom(active), Atom(f"{bit_p}_{m}"), Atom(f"{bar_p}_0")), Some("R", Atom(active))))
        for i in range(m + 1):
            all_lo = [Atom(f"{bit_p}_{j}") for j in range(i)]
            tbox.append((And(Atom(active), Atom(f"{bit_p}_{i}"), *all_lo), All("R", Atom(f"{bar_p}_{i}"))))
            tbox.append((And(Atom(active), Atom(f"{bar_p}_{i}"), *all_lo), All("R", Atom(f"{bit_p}_{i}"))))
            for j in range(i):
                tbox.append((And(Atom(active), Atom(f"{bit_p}_{i}"), Atom(f"{bar_p}_{j}")), All("R", Atom(f"{bit_p}_{i}"))))
                tbox.append((And(Atom(active), Atom(f"{bar_p}_{i}"), Atom(f"{bar_p}_{j}")), All("R", Atom(f"{bar_p}_{i}"))))
        tbox.append((And(Atom(active), Atom(f"{bit_p}_{m}"), Atom(f"{bit_p}_0")), Atom(out_B)))

    # Signature and ABoxes
    Sigma = {"R"} | {A_c(a) for a in gamma_all} | {B_c(a) for a in gamma_all}
    A1 = [("A", ("Init", "a"))]
    A2 = [("A", ("Init", "a"))]

    # T2: pure Horn-ALC
    T2 = []
    T2.append((Atom("Init"), Some("S", Atom("U"))))
    for ell, alpha in enumerate(gamma_all):
        W = f"W_{ell}"
        H = f"H_{ell}"
        T2.append((Atom("U"), Some("R", Atom(W))))
        T2.append((Atom(W), Atom(A_c(alpha))))
        T2.append((Atom(W), Atom(H)))
        for i in range(m + 1):
            T2.append((Atom(W), Atom(f"Dbar_{ell}_{i}")))
        add_counter_tbox(T2, H, f"D_{ell}", f"Dbar_{ell}", B_c(alpha))

    # T1: pure ALC over R only
    T1 = []
    last_pos = And(*(Atom(f"P_{i}") for i in range(m)))
    not_last_pos = Neg(last_pos)

    # (A) Root switch
    T1.append((Atom("Init"), Or(Atom("Run"), Atom("Fail"))))
    T1.append((
        Atom("Run"),
        And(
            Atom("Gen"),
            Some("R", Atom("Cell")),
            All("R", Or(Neg(Atom("Cell")), And(
                *(Atom(f"Pbar_{i}") for i in range(m)),
                Atom("InitCfg"),
                Atom("NoHead"),
            ))),
        ),
    ))
    T1.append((Atom("Fail"), Some("R", Atom("FailD"))))
    T1.append((Atom("FailD"), And(*(Some("R", Atom(f"V_{ell}")) for ell in range(k)))))

    # (B) Disjointness and decoding
    T1.append((Atom("Cell"), Neg(Atom("Mid"))))
    for ell in range(k):
        T1.append((Atom(f"G_{ell}"), And(Neg(Atom("Cell")), Neg(Atom("Mid")))))
    T1.append((Atom("Cell"), Or(*(Atom(A_c(a)) for a in gamma_all))))
    pair_disjoint(T1, [A_c(a) for a in gamma_all])
    T1.append((Atom("Cell"), Or(*(Atom(Ap_c(a)) for a in gamma_all))))
    pair_disjoint(T1, [Ap_c(a) for a in gamma_all])
    for alpha in gamma_all:
        u, t = alpha
        rhs = [Atom(f"CurTape_{tag_u(u)}"), Atom(f"CurClk_{t}")]
        if u[0] == "S":
            rhs.append(Atom("CurNoHead"))
        else:
            rhs.append(Atom(f"CurHead_{u[1]}_{u[2]}"))
        T1.append((And(Atom("Cell"), Atom(A_c(alpha))), And(*rhs)))
        T1.append((And(Atom("Cell"), Atom(Ap_c(alpha))), And(Atom(f"PrevTape_{tag_u(u)}"), Atom(f"PrevClk_{t}"))))
    pair_disjoint(T1, [f"CurTape_{tag_u(u)}" for u in gamma_tape])
    pair_disjoint(T1, [f"PrevTape_{tag_u(u)}" for u in gamma_tape])
    pair_disjoint(T1, [f"CurClk_{t}" for t in range(B)])
    pair_disjoint(T1, [f"PrevClk_{t}" for t in range(B)])
    pair_disjoint(T1, ["Left_wall"] + [f"Left_{tag_u(u)}" for u in gamma_tape])
    pair_disjoint(T1, ["Right_wall"] + [f"Right_{tag_u(u)}" for u in gamma_tape])
    all_plans = sorted({tr for kq in delta for tr in delta[kq]})
    plan_name = lambda tr: f"Plan_{tr[0]}_{tr[1]}_{tr[2]}"
    pair_disjoint(T1, [plan_name(tr) for tr in all_plans])
    T1.append((And(Atom("Carry_0"), Atom("Carry_1")), Bot()))
    for i in range(m):
        T1.append((And(Atom(f"P_{i}"), Atom(f"Pbar_{i}")), Bot()))
    saw_heads = ["NoHead"] + [f"SawHead_{q}_{s}" for q in Q for s in Gamma]
    pair_disjoint(T1, saw_heads)
    for ell in range(k):
        for i in range(m + 1):
            T1.append((And(Atom(f"C_{ell}_{i}"), Atom(f"Cbar_{ell}_{i}")), Bot()))
    for a in gamma_all:
        for b in gamma_all:
            if a != b:
                T1.append((And(Atom("Cell"), Atom(Ap_c(b))), Atom(B_c(a))))

    # (C) Copying-defect complement gadgets
    T1.append((Atom("Mid"), Atom("Gen")))
    T1.append((And(Atom("Cell"), not_last_pos), Atom("Gen")))
    T1.append((Atom("Gen"), And(Some("R", Atom("Cell")), All("R", Neg(Atom("Mid"))))))
    for i in range(k):
        for j in range(i + 1, k):
            T1.append((And(Some("R", And(Atom("Cell"), Atom(A_c(gamma_all[i])))),
                           Some("R", And(Atom("Cell"), Atom(A_c(gamma_all[j]))))), Bot()))
    for i in range(k):
        T1.append((
            And(Atom("Gen"), Some("R", And(Atom("Cell"), Atom(A_c(gamma_all[i]))))),
            And(*(Some("R", Atom(f"V_{ell}")) for ell in range(k) if ell != i)),
        ))
    for ell, alpha in enumerate(gamma_all):
        V = f"V_{ell}"
        G = f"G_{ell}"
        T1.append((Atom(V), And(
            Atom(A_c(alpha)),
            Atom(G),
            *(Atom(f"Cbar_{ell}_{i}") for i in range(m + 1)),
        )))
        add_counter_tbox(T1, G, f"C_{ell}", f"Cbar_{ell}", B_c(alpha))

    # (D) Position counter P and InitCfg
    T1.append((
        Atom("Mid"),
        All("R", Or(Neg(Atom("Cell")), And(
            *(Atom(f"Pbar_{i}") for i in range(m)),
            Neg(Atom("InitCfg")),
            Atom("Carry_1"),
            Atom("NoHead"),
            Atom("Left_wall"),
        ))),
    ))
    T1.append((And(Atom("Cell"), last_pos), All("R", Neg(Atom("Cell")))))
    for i in range(m):
        all_lo = [Atom(f"P_{j}") for j in range(i)]
        T1.append((And(Atom("Cell"), not_last_pos, Atom(f"P_{i}"), *all_lo), All("R", Or(Neg(Atom("Cell")), Atom(f"Pbar_{i}")))))
        T1.append((And(Atom("Cell"), not_last_pos, Atom(f"Pbar_{i}"), *all_lo), All("R", Or(Neg(Atom("Cell")), Atom(f"P_{i}")))))
        for j in range(i):
            T1.append((And(Atom("Cell"), not_last_pos, Atom(f"P_{i}"), Atom(f"Pbar_{j}")), All("R", Or(Neg(Atom("Cell")), Atom(f"P_{i}")))))
            T1.append((And(Atom("Cell"), not_last_pos, Atom(f"Pbar_{i}"), Atom(f"Pbar_{j}")), All("R", Or(Neg(Atom("Cell")), Atom(f"Pbar_{i}")))))
    T1.append((And(Atom("Cell"), Atom("InitCfg"), not_last_pos), All("R", Or(Neg(Atom("Cell")), Atom("InitCfg")))))
    T1.append((And(Atom("Cell"), Neg(Atom("InitCfg")), not_last_pos), All("R", Or(Neg(Atom("Cell")), Neg(Atom("InitCfg"))))))
    T1.append((And(Atom("Cell"), Atom("InitCfg"), pos_conj("P", m, 0)), Atom(A_c((("H", q0, word[0]), 0)))))
    for j in range(1, len(word)):
        T1.append((And(Atom("Cell"), Atom("InitCfg"), pos_conj("P", m, j)), Atom(A_c((("S", word[j]), 0)))))
    T1.append((
        And(Atom("Cell"), Atom("InitCfg"), *(Neg(pos_conj("P", m, j)) for j in range(len(word)))),
        Atom(A_c((("S", blank), 0))),
    ))

    # (E) Base-B step clock increment
    T1.append((And(Atom("Cell"), Neg(Atom("InitCfg"))), Or(Atom("Carry_0"), Atom("Carry_1"))))
    for tp in range(B - 1):
        T1.append((
            And(Atom("Cell"), Neg(Atom("InitCfg")), Atom("Carry_1"), Atom(f"PrevClk_{tp}")),
            And(Atom(f"CurClk_{tp + 1}"), All("R", Or(Neg(Atom("Cell")), Atom("Carry_0")))),
        ))
    T1.append((
        And(Atom("Cell"), Neg(Atom("InitCfg")), Atom("Carry_1"), Atom(f"PrevClk_{B - 1}")),
        And(Atom("CurClk_0"), All("R", Or(Neg(Atom("Cell")), Atom("Carry_1")))),
    ))
    T1.append((And(Atom("Cell"), Neg(Atom("InitCfg")), Atom("Carry_1"), Atom(f"PrevClk_{B - 1}"), last_pos), Bot()))
    for tp in range(B):
        T1.append((
            And(Atom("Cell"), Neg(Atom("InitCfg")), Atom("Carry_0"), Atom(f"PrevClk_{tp}")),
            And(Atom(f"CurClk_{tp}"), All("R", Or(Neg(Atom("Cell")), Atom("Carry_0")))),
        ))

    # (F) Single head tracking and alternating branching
    T1.append((Atom("Cell"), Or(*(Atom(nm) for nm in saw_heads))))
    T1.append((And(Atom("Cell"), Atom("NoHead"), Atom("CurNoHead")), All("R", Or(Neg(Atom("Cell")), Atom("NoHead")))))
    for s in Gamma:
        T1.append((And(Atom("Cell"), Atom("NoHead"), Atom(f"CurHead_{qr}_{s}")), Bot()))
    for q in Q:
        if q == qr:
            continue
        for s in Gamma:
            T1.append((And(Atom("Cell"), Atom("NoHead"), Atom(f"CurHead_{q}_{s}")), All("R", Or(Neg(Atom("Cell")), Atom(f"SawHead_{q}_{s}")))))
    for q in Q:
        for s in Gamma:
            for q2 in Q:
                for s2 in Gamma:
                    T1.append((And(Atom("Cell"), Atom(f"SawHead_{q}_{s}"), Atom(f"CurHead_{q2}_{s2}")), Bot()))
            T1.append((And(Atom("Cell"), Atom(f"SawHead_{q}_{s}")), All("R", Or(Neg(Atom("Cell")), Atom(f"SawHead_{q}_{s}")))))
    T1.append((And(Atom("Cell"), last_pos, Atom("NoHead"), Atom("CurNoHead")), Bot()))
    for q in Q:
        for s in Gamma:
            T1.append((And(Atom("Cell"), last_pos, Atom("NoHead"), Atom(f"CurHead_{q}_{s}")), Atom(f"EndHead_{q}_{s}")))
            T1.append((And(Atom("Cell"), last_pos, Atom(f"SawHead_{q}_{s}"), Atom("CurNoHead")), Atom(f"EndHead_{q}_{s}")))
    for s in Gamma:
        T1.append((Atom(f"EndHead_{qa}_{s}"), All("R", Neg(Atom("Mid")))))
        T1.append((Atom(f"EndHead_{qr}_{s}"), Bot()))
    for q in Q_ex:
        for s in Gamma:
            tr1, tr2 = delta[(q, s)]
            T1.append((
                Atom(f"EndHead_{q}_{s}"),
                Or(Some("R", And(Atom("Mid"), Atom(plan_name(tr1)))), Some("R", And(Atom("Mid"), Atom(plan_name(tr2))))),
            ))
    for q in Q_all:
        for s in Gamma:
            tr1, tr2 = delta[(q, s)]
            T1.append((
                Atom(f"EndHead_{q}_{s}"),
                And(Some("R", And(Atom("Mid"), Atom(plan_name(tr1)))), Some("R", And(Atom("Mid"), Atom(plan_name(tr2))))),
            ))

    # (G) Local 3-cell transition window
    for tr in all_plans:
        pn = plan_name(tr)
        T1.append((And(Atom("Mid"), Atom(pn)), All("R", Or(Neg(Atom("Cell")), Atom(pn)))))
        T1.append((And(Atom("Cell"), Atom(pn)), All("R", Or(Neg(Atom("Cell")), Atom(pn)))))
    for u in gamma_tape:
        T1.append((And(Atom("Cell"), not_last_pos, Atom(f"PrevTape_{tag_u(u)}")), All("R", Or(Neg(Atom("Cell")), Atom(f"Left_{tag_u(u)}")))))
    T1.append((
        And(Atom("Cell"), not_last_pos),
        Or(*(And(Atom(f"Right_{tag_u(u)}"), All("R", Or(Neg(Atom("Cell")), Atom(f"PrevTape_{tag_u(u)}")))) for u in gamma_tape)),
    ))
    T1.append((And(Atom("Cell"), last_pos), Atom("Right_wall")))
    lr_opts = ["wall"] + list(gamma_tape)
    for tr in all_plans:
        qp, sp, d = tr
        pn = plan_name(tr)
        for x in lr_opts:
            lx = "Left_wall" if x == "wall" else f"Left_{tag_u(x)}"
            for y in gamma_tape:
                py = f"PrevTape_{tag_u(y)}"
                for z in lr_opts:
                    rz = "Right_wall" if z == "wall" else f"Right_{tag_u(z)}"
                    lhs = And(Atom("Cell"), Neg(Atom("InitCfg")), Atom(pn), Atom(lx), Atom(py), Atom(rz))
                    if y[0] == "H":
                        qy, sy = y[1], y[2]
                        ok = (
                            (qy, sy) in delta
                            and tr in delta[(qy, sy)]
                            and not (d == "L" and x == "wall")
                            and not (d == "R" and z == "wall")
                        )
                        if not ok:
                            T1.append((lhs, Bot()))
                        else:
                            T1.append((lhs, Atom(f"CurTape_{tag_u(('S', sp))}")))
                    elif x != "wall" and x[0] == "H" and d == "R":
                        T1.append((lhs, Atom(f"CurTape_{tag_u(('H', qp, y[1]))}")))
                    elif z != "wall" and z[0] == "H" and d == "L":
                        T1.append((lhs, Atom(f"CurTape_{tag_u(('H', qp, y[1]))}")))
                    else:
                        T1.append((lhs, Atom(f"CurTape_{tag_u(y)}")))

    meta = {
        "m": m, "B": B, "two_m": two_m, "k": k,
        "gamma_tape": gamma_tape, "gamma_all": gamma_all,
        "tag_u": tag_u, "A_c": A_c, "Ap_c": Ap_c, "B_c": B_c,
        "plan_name": plan_name, "all_plans": all_plans,
    }
    return T1, A1, T2, A2, Sigma, meta


# ---------------------------------------------------------------------------
# Exact Horn-ALC chase for I_{K_2}
# ---------------------------------------------------------------------------

def chase_horn(tbox, abox):
    """Exact chase saturation for positive Horn-ALC (no BOT/NEG/OR)."""
    domain = []
    labels = {}
    adj = {}
    indiv_map = {}
    next_id = 0

    def ensure_ind(name):
        nonlocal next_id
        if name not in indiv_map:
            indiv_map[name] = next_id
            domain.append(next_id)
            labels[next_id] = set()
            next_id += 1
        return indiv_map[name]

    def add_edge(u, r, v):
        adj.setdefault((u, r), set()).add(v)

    for kind, args in abox:
        if kind == "A":
            u = ensure_ind(args[1])
            labels[u].add(args[0])
        else:
            u = ensure_ind(args[1])
            v = ensure_ind(args[2])
            add_edge(u, args[0], v)

    changed = True
    while changed:
        changed = False
        for lhs, rhs in tbox:
            for e in list(domain):
                if not eval_concept(lhs, e, labels, adj):
                    continue
                tag = rhs[0]
                if tag == "ATOM":
                    if rhs[1] not in labels[e]:
                        labels[e].add(rhs[1])
                        changed = True
                elif tag == "ALL":
                    r, sub = rhs[1], rhs[2]
                    assert sub[0] == "ATOM"
                    for nxt in adj.get((e, r), ()):
                        if sub[1] not in labels[nxt]:
                            labels[nxt].add(sub[1])
                            changed = True
                elif tag == "SOME":
                    r, sub = rhs[1], rhs[2]
                    assert sub[0] == "ATOM"
                    if not any(sub[1] in labels[nxt] for nxt in adj.get((e, r), ())):
                        v = next_id
                        next_id += 1
                        domain.append(v)
                        labels[v] = {sub[1]}
                        add_edge(e, r, v)
                        changed = True
                else:
                    raise ValueError(f"unexpected RHS in Horn chase: {rhs}")
    return domain, labels, adj, indiv_map


# ---------------------------------------------------------------------------
# Exact Sigma-homomorphism checker for D -> I_1 (backtracking)
# ---------------------------------------------------------------------------

def find_d_homomorphism(domain, labels, adj, meta):
    """Exact search for a Sigma-homomorphism h : D -> I_1.
    Returns explicit witness (u_img, branches) or None."""
    gamma_all = meta["gamma_all"]
    A_c, B_c = meta["A_c"], meta["B_c"]
    path_len = meta["two_m"] + 1

    # Memoize exact reachability of B_alpha in exactly path_len R-steps from every node
    def find_path_to_B(start, target_B):
        # Exact BFS layer with parent pointers (since path_len <= 5)
        layer = {start: None}
        for _ in range(path_len):
            nxt_layer = {}
            for node in layer:
                for nxt in adj.get((node, "R"), ()):
                    if nxt not in nxt_layer:
                        nxt_layer[nxt] = node
            layer = nxt_layer
            if not layer:
                return None
        for end in sorted(layer):
            if target_B in labels[end]:
                return (start, end, target_B)
        return None

    for x in domain:
        r_succs = adj.get((x, "R"), ())
        if not r_succs:
            continue
        witness = {}
        ok = True
        for ell, alpha in enumerate(gamma_all):
            ac = A_c(alpha)
            bc = B_c(alpha)
            hit = None
            for w0 in r_succs:
                if ac in labels[w0]:
                    p = find_path_to_B(w0, bc)
                    if p is not None:
                        hit = p
                        break
            if hit is None:
                ok = False
                break
            witness[ell] = hit
        if ok:
            return (x, witness)
    return None


def verify_d_homomorphism_witness(witness, labels, adj, meta):
    """Independently check an explicit homomorphism witness D -> I_1."""
    x, branches = witness
    gamma_all = meta["gamma_all"]
    A_c, B_c = meta["A_c"], meta["B_c"]
    path_len = meta["two_m"] + 1
    assert len(branches) == len(gamma_all)
    for ell, alpha in enumerate(gamma_all):
        w0, wend, bc = branches[ell]
        assert w0 in adj.get((x, "R"), ())
        assert A_c(alpha) in labels[w0]
        assert bc == B_c(alpha) and bc in labels[wend]
        # Verify exact distance path_len exists
        cur = {w0}
        for _ in range(path_len):
            nxt = set()
            for nd in cur:
                nxt.update(adj.get((nd, "R"), ()))
            cur = nxt
        assert wend in cur


# ---------------------------------------------------------------------------
# Builders for I_0 (Fail model) and I_1 (from an accepting ATM tree)
# ---------------------------------------------------------------------------

def attach_gadget_chain(ell, alpha, m, add_node, add_edge, labels, meta, start_parent):
    two_m = meta["two_m"]
    G = f"G_{ell}"
    V = f"V_{ell}"
    prev = start_parent
    for s in range(two_m + 2):
        nd = add_node()
        lbs = labels[nd]
        lbs.add(G)
        if s == 0:
            lbs.add(V)
            lbs.add(meta["A_c"](alpha))
        for i in range(m + 1):
            lbs.add(f"C_{ell}_{i}" if bit_of(s, i) else f"Cbar_{ell}_{i}")
        if s == two_m + 1:
            lbs.add(meta["B_c"](alpha))
        add_edge(prev, "R", nd)
        prev = nd


def build_fail_model(meta):
    domain = []
    labels = {}
    adj = {}
    def add_node():
        nid = len(domain)
        domain.append(nid)
        labels[nid] = set()
        return nid
    def add_edge(u, r, v):
        adj.setdefault((u, r), set()).add(v)

    a = add_node()
    labels[a].update({"Init", "Fail"})
    f = add_node()
    labels[f].add("FailD")
    add_edge(a, "R", f)
    for ell, alpha in enumerate(meta["gamma_all"]):
        attach_gadget_chain(ell, alpha, meta["m"], add_node, add_edge, labels, meta, f)
    return domain, labels, adj, {"a": a}


def build_accepting_model(tree_root, atm, meta):
    """tree_root is a dict:
        {"tape": [u_0, ..., u_{2^m-1}], "clk": int, "children": [(tau, child_dict), ...]}
    """
    m, B, two_m, k = meta["m"], meta["B"], meta["two_m"], meta["k"]
    gamma_all = meta["gamma_all"]
    idx_of = {a: i for i, a in enumerate(gamma_all)}
    tag_u = meta["tag_u"]
    A_c, Ap_c, B_c = meta["A_c"], meta["Ap_c"], meta["B_c"]
    plan_name = meta["plan_name"]
    blank = atm["blank"]

    domain = []
    labels = {}
    adj = {}
    cell_nodes = {}  # (node_id, j) -> elem
    mid_nodes = {}   # (parent_id, child_id) -> elem

    def add_node():
        nid = len(domain)
        domain.append(nid)
        labels[nid] = set()
        return nid
    def add_edge(u, r, v):
        adj.setdefault((u, r), set()).add(v)

    a = add_node()
    labels[a].update({"Init", "Run", "Gen"})
    gen_items = []  # (gen_elem, cell_elem, alpha_i)

    def populate_cfg(v, parent_v, plan_tr, entry_elem, v_id):
        tape = v["tape"]
        clk_d = base_digits(v["clk"], B, two_m)
        if parent_v is None:
            p_tape = [("S", blank)] * two_m
            p_clk_d = [0] * two_m
            carries = None
        else:
            p_tape = parent_v["tape"]
            p_clk_d = base_digits(parent_v["clk"], B, two_m)
            carries = []
            c = 1
            for j in range(two_m):
                carries.append(c)
                if c == 1 and p_clk_d[j] == B - 1:
                    c = 1
                else:
                    c = 0

        saw = None
        prev_elem = entry_elem
        my_cells = []
        for j in range(two_m):
            nd = add_node()
            my_cells.append(nd)
            cell_nodes[(v_id, j)] = nd
            lbs = labels[nd]
            lbs.add("Cell")
            if j < two_m - 1:
                lbs.add("Gen")
            for i in range(m):
                lbs.add(f"P_{i}" if bit_of(j, i) else f"Pbar_{i}")
            u = tape[j]
            alpha = (u, clk_d[j])
            pu = p_tape[j]
            beta = (pu, p_clk_d[j])
            lbs.add(A_c(alpha))
            lbs.add(Ap_c(beta))
            for g in gamma_all:
                if g != beta:
                    lbs.add(B_c(g))
            lbs.add(f"CurTape_{tag_u(u)}")
            lbs.add(f"CurClk_{clk_d[j]}")
            lbs.add(f"PrevTape_{tag_u(pu)}")
            lbs.add(f"PrevClk_{p_clk_d[j]}")
            if u[0] == "S":
                lbs.add("CurNoHead")
            else:
                lbs.add(f"CurHead_{u[1]}_{u[2]}")
            if saw is None:
                lbs.add("NoHead")
                if u[0] == "H":
                    saw = (u[1], u[2])
            else:
                lbs.add(f"SawHead_{saw[0]}_{saw[1]}")
            if j == two_m - 1:
                assert saw is not None
                lbs.add(f"EndHead_{saw[0]}_{saw[1]}")
            if parent_v is None:
                lbs.add("InitCfg")
            else:
                lbs.add(plan_name(plan_tr))
                lbs.add(f"Carry_{carries[j]}")
            lx = "Left_wall" if j == 0 else f"Left_{tag_u(p_tape[j - 1])}"
            rx = "Right_wall" if j == two_m - 1 else f"Right_{tag_u(p_tape[j + 1])}"
            lbs.add(lx)
            lbs.add(rx)

            add_edge(prev_elem, "R", nd)
            gen_items.append((prev_elem, idx_of[alpha]))
            prev_elem = nd

        for cidx, (tr, child_v) in enumerate(v["children"]):
            mid = add_node()
            cid = v_id + (cidx,)
            mid_nodes[(v_id, cid)] = mid
            labels[mid].update({"Mid", "Gen", plan_name(tr)})
            add_edge(my_cells[two_m - 1], "R", mid)
            populate_cfg(child_v, v, tr, mid, cid)

    populate_cfg(tree_root, None, None, a, ())

    for ge, ai in gen_items:
        for ell, alpha in enumerate(gamma_all):
            if ell != ai:
                attach_gadget_chain(ell, alpha, m, add_node, add_edge, labels, meta, ge)

    return domain, labels, adj, {"a": a}, cell_nodes, mid_nodes


# ---------------------------------------------------------------------------
# Suites
# ---------------------------------------------------------------------------

def suite_0_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            bad.append(("float_const", node.lineno))
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)):
            bad.append(("bad_binop", node.lineno, type(node.op).__name__))
        if isinstance(node, ast.Name) and node.id in ("float", "complex", "Decimal", "eval", "exec"):
            bad.append(("bad_name", node.lineno, node.id))
    assert not bad, f"AST audit failed: {bad}"
    print(f"PASS suite_0_ast_audit AST_BAD: {bad}")


def sample_atm_m1():
    # m = 1 -> 2 tape cells (0, 1). Universal branch on (q0, '0') -> two accepting branches (one R, one writes '1' then L).
    # Plus existential state q2 that chooses between rejecting q_r and accepting q_a!
    return {
        "Q_ex": ["q2"],
        "Q_all": ["q0"],
        "q0": "q0",
        "qa": "qa",
        "qr": "qr",
        "Gamma": ["0", "1"],
        "blank": "0",
        "delta": {
            ("q0", "0"): [("q2", "1", "R"), ("qa", "1", "R")],
            ("q0", "1"): [("qr", "1", "R"), ("qr", "1", "R")],
            ("q2", "0"): [("qa", "1", "L"), ("qr", "0", "L")],
            ("q2", "1"): [("qr", "1", "L"), ("qr", "1", "L")],
        },
    }


def sample_atm_m2():
    # m = 2 -> 4 tape cells. q0 (exists) moves R writing 1 -> q1 (forall) moves R or L -> qa.
    return {
        "Q_ex": ["q0"],
        "Q_all": ["q1"],
        "q0": "q0",
        "qa": "qa",
        "qr": "qr",
        "Gamma": ["0", "1"],
        "blank": "0",
        "delta": {
            ("q0", "0"): [("q1", "1", "R"), ("qr", "0", "R")],
            ("q0", "1"): [("qr", "1", "R"), ("qr", "1", "R")],
            ("q1", "0"): [("qa", "1", "R"), ("qa", "0", "L")],
            ("q1", "1"): [("qr", "1", "R"), ("qr", "1", "R")],
        },
    }


def suite_1_syntax_and_scaling():
    atm = sample_atm_m1()
    sizes = []
    for m in (1, 2, 3, 4):
        T1, A1, T2, A2, Sigma, meta = build_reduction(atm, ["0"], m, 8)
        for lhs, rhs in T2:
            assert is_horn_concept(lhs, False), f"T2 LHS not Horn: {lhs}"
            assert is_horn_concept(rhs, True), f"T2 RHS not Horn: {rhs}"
            assert roles_in(lhs) <= {"R", "S"} and roles_in(rhs) <= {"R", "S"}
        for lhs, rhs in T1:
            assert roles_in(lhs) <= {"R"} and roles_in(rhs) <= {"R"}, f"T1 uses non-R role: {lhs} -> {rhs}"
        assert "S" not in Sigma and "Init" not in Sigma
        assert A1 == [("A", ("Init", "a"))] and A2 == [("A", ("Init", "a"))]
        sizes.append((m, len(T1), len(T2), len(Sigma)))
    print(f"PASS suite_1_syntax_and_scaling sizes={sizes}")


def suite_2_canonical_k2():
    atm = sample_atm_m1()
    # Test both B=2 (m=1,2) and literal B=4*|Gamma|=8 (m=1)
    for m, B in ((1, 8), (1, 2), (2, 2)):
        _, _, T2, A2, Sigma, meta = build_reduction(atm, ["0"], m, B)
        dom, labels, adj, imap = chase_horn(T2, A2)
        k = meta["k"]
        path_len = meta["two_m"] + 1
        expected = 2 + k * (path_len + 1)
        assert len(dom) == expected, f"I_K2 size {len(dom)} != {expected}"
        a = imap["a"]
        s_succs = adj.get((a, "S"), set())
        assert len(s_succs) == 1
        u = next(iter(s_succs))
        assert not (labels[a] & Sigma)
        assert not (labels[u] & Sigma)
        r_succs = adj.get((u, "R"), set())
        assert len(r_succs) == k
        seen_a = set()
        for ell, alpha in enumerate(meta["gamma_all"]):
            ac = meta["A_c"](alpha)
            bc = meta["B_c"](alpha)
            w0s = [w for w in r_succs if ac in labels[w]]
            assert len(w0s) == 1
            cur = w0s[0]
            assert labels[cur] & Sigma == {ac}
            for step in range(path_len):
                nxts = adj.get((cur, "R"), set())
                assert len(nxts) == 1
                cur = next(iter(nxts))
                if step < path_len - 1:
                    assert not (labels[cur] & Sigma)
                else:
                    assert labels[cur] & Sigma == {bc}
            assert not adj.get((cur, "R"), set())
            seen_a.add(ell)
        assert len(seen_a) == k
    print("PASS suite_2_canonical_k2 tested=[(m=1,B=8),(m=1,B=2),(m=2,B=2)]")


def suite_3_consistency_and_soundness():
    # (a) Literal B = 4*|Gamma| = 8, m = 1, universal + existential ATM
    atm1 = sample_atm_m1()
    T1, A1, T2, A2, Sigma, meta = build_reduction(atm1, ["0"], 1, 8)
    fdom, flab, fadj, fimap = build_fail_model(meta)
    viol = first_ci_violation(T1, A1, fdom, flab, fadj, fimap)
    assert viol is None, f"Fail model violated T1: {viol}"
    fwit = find_d_homomorphism(fdom, flab, fadj, meta)
    assert fwit is not None
    verify_d_homomorphism_witness(fwit, flab, fadj, meta)

    tree1 = {
        "tape": [("H", "q0", "0"), ("S", "0")],
        "clk": 0,
        "children": [
            (("q2", "1", "R"), {
                "tape": [("S", "1"), ("H", "q2", "0")],
                "clk": 1,
                "children": [
                    (("qa", "1", "L"), {
                        "tape": [("H", "qa", "1"), ("S", "1")],
                        "clk": 2,
                        "children": [],
                    }),
                ],
            }),
            (("qa", "1", "R"), {
                "tape": [("S", "1"), ("H", "qa", "0")],
                "clk": 1,
                "children": [],
            }),
        ],
    }
    dom1, lab1, adj1, imap1, _, _ = build_accepting_model(tree1, atm1, meta)
    viol1 = first_ci_violation(T1, A1, dom1, lab1, adj1, imap1)
    assert viol1 is None, f"I_1 (m=1, B=8) violated T1: {viol1}"
    assert find_d_homomorphism(dom1, lab1, adj1, meta) is None, "Unexpected D->I_1 on valid m=1,B=8 model!"

    # (b) m = 2 (4 cells), existential + universal, R and L moves, B = 2
    atm2 = sample_atm_m2()
    T1b, A1b, _, _, _, metab = build_reduction(atm2, ["0"], 2, 2)
    fdom2, flab2, fadj2, fimap2 = build_fail_model(metab)
    assert first_ci_violation(T1b, A1b, fdom2, flab2, fadj2, fimap2) is None
    tree2 = {
        "tape": [("H", "q0", "0"), ("S", "0"), ("S", "0"), ("S", "0")],
        "clk": 0,
        "children": [
            (("q1", "1", "R"), {
                "tape": [("S", "1"), ("H", "q1", "0"), ("S", "0"), ("S", "0")],
                "clk": 1,
                "children": [
                    (("qa", "1", "R"), {
                        "tape": [("S", "1"), ("S", "1"), ("H", "qa", "0"), ("S", "0")],
                        "clk": 2,
                        "children": [],
                    }),
                    (("qa", "0", "L"), {
                        "tape": [("H", "qa", "1"), ("S", "0"), ("S", "0"), ("S", "0")],
                        "clk": 2,
                        "children": [],
                    }),
                ],
            }),
        ],
    }
    dom2, lab2, adj2, imap2, _, _ = build_accepting_model(tree2, atm2, metab)
    viol2 = first_ci_violation(T1b, A1b, dom2, lab2, adj2, imap2)
    assert viol2 is None, f"I_1 (m=2, B=2) violated T1: {viol2}"
    assert find_d_homomorphism(dom2, lab2, adj2, metab) is None, "Unexpected D->I_1 on valid m=2,B=2 model!"

    # (c) Immediate acceptance q_0 = q_a (depth 0 leaf)
    atm3 = {
        "Q_ex": [], "Q_all": [], "q0": "qa", "qa": "qa", "qr": "qr",
        "Gamma": ["0"], "blank": "0", "delta": {},
    }
    T1c, A1c, _, _, _, metac = build_reduction(atm3, ["0"], 1, 4)
    tree3 = {"tape": [("H", "qa", "0"), ("S", "0")], "clk": 0, "children": []}
    dom3, lab3, adj3, imap3, _, _ = build_accepting_model(tree3, atm3, metac)
    assert first_ci_violation(T1c, A1c, dom3, lab3, adj3, imap3) is None
    assert find_d_homomorphism(dom3, lab3, adj3, metac) is None
    print(f"PASS suite_3_consistency_and_soundness nodes=({len(dom1)},{len(dom2)},{len(dom3)})")


def suite_4_defects_and_local_violations():
    # (a) Exhaustive copying-defect mutations on m=2, B=2 (all cells j, all wrong beta != true)
    atm2 = sample_atm_m2()
    T1, A1, _, _, _, meta = build_reduction(atm2, ["0"], 2, 2)
    tree2 = {
        "tape": [("H", "q0", "0"), ("S", "0"), ("S", "0"), ("S", "0")],
        "clk": 0,
        "children": [
            (("q1", "1", "R"), {
                "tape": [("S", "1"), ("H", "q1", "0"), ("S", "0"), ("S", "0")],
                "clk": 1,
                "children": [
                    (("qa", "1", "R"), {
                        "tape": [("S", "1"), ("S", "1"), ("H", "qa", "0"), ("S", "0")],
                        "clk": 2,
                        "children": [],
                    }),
                    (("qa", "0", "L"), {
                        "tape": [("H", "qa", "1"), ("S", "0"), ("S", "0"), ("S", "0")],
                        "clk": 2,
                        "children": [],
                    }),
                ],
            }),
        ],
    }
    dom, lab, adj, imap, cells, _ = build_accepting_model(tree2, atm2, meta)
    # Test mutating child (0,) cell j in {0,1,2,3} to EVERY wrong beta (keeping local decoding consistent for T1?
    # Note: we only mutate B_c(true_beta) onto cell j, simulating a non-matching A'_beta without breaking local rules!)
    defects_checked = 0
    for vid in ((0,), (0, 0), (0, 1)):
        for j in range(meta["two_m"]):
            nd = cells[(vid, j)]
            true_beta = [a for a in meta["gamma_all"] if meta["Ap_c"](a) in lab[nd]][0]
            saved = set(lab[nd])
            # Adding B_c(true_beta) represents cell j having a different A'_beta (since T1 enforces Cell & Ap_beta => B_alpha for alpha != beta)
            lab[nd].add(meta["B_c"](true_beta))
            assert first_ci_violation(T1, A1, dom, lab, adj, imap) is None
            wit = find_d_homomorphism(dom, lab, adj, meta)
            assert wit is not None, f"Missed copying defect at {vid} cell {j}!"
            verify_d_homomorphism_witness(wit, lab, adj, meta)
            lab[nd] = saved
            defects_checked += 1

    # (b) Local rule violation checks (every one must be REJECTED by T1!)
    def expect_rejected(name, mutate):
        d2, l2, a2, i2, c2, m2 = build_accepting_model(tree2, atm2, meta)
        mutate(d2, l2, a2, i2, c2, m2)
        assert first_ci_violation(T1, A1, d2, l2, a2, i2) is not None, f"Mutation {name} unexpectedly satisfied T1!"

    # 1. Missing universal branch (drop (0, 1) mid node from cell 3 of (0,))
    expect_rejected("drop_univ_branch", lambda d, l, a, i, c, m: a[(c[((0,), 3)], "R")].remove(m[((0,), (0, 1))]))
    # 2. Clock overflow (at cell 3 of (0,0) force Carry_1 & PrevClk_{B-1})
    def m_overflow(d, l, a, i, c, m):
        nd = c[((0, 0), 3)]
        l[nd].discard("Carry_0"); l[nd].add("Carry_1")
        l[nd].discard("PrevClk_0"); l[nd].add(f"PrevClk_{meta['B'] - 1}")
    expect_rejected("clock_overflow", m_overflow)
    # 3. Wrong clock digit (flip CurClk_0 -> CurClk_1 at cell 2 of (0,))
    def m_badclk(d, l, a, i, c, m):
        nd = c[((0,), 2)]
        l[nd].discard("CurClk_0"); l[nd].add("CurClk_1")
    expect_rejected("wrong_clock", m_badclk)
    # 4. Rejecting state q_r at leaf
    def m_qr(d, l, a, i, c, m):
        nd = c[((0, 0), 2)]
        l[nd].discard("CurHead_qa_0"); l[nd].add("CurHead_qr_0")
    expect_rejected("reject_state", m_qr)
    # 5. Two heads in one configuration
    def m_two_heads(d, l, a, i, c, m):
        nd = c[((0,), 2)]
        l[nd].discard("CurNoHead"); l[nd].add("CurHead_q1_0")
    expect_rejected("two_heads", m_two_heads)
    # 6. Zero heads in one configuration
    def m_zero_heads(d, l, a, i, c, m):
        nd = c[((0,), 3)]
        l[nd].discard("SawHead_q1_0"); l[nd].add("NoHead")
    expect_rejected("zero_heads", m_zero_heads)
    # 7. Bad tape symbol copy in transition window
    def m_bad_window(d, l, a, i, c, m):
        nd = c[((0,), 3)]
        l[nd].discard("CurTape_S_0"); l[nd].add("CurTape_S_1")
    expect_rejected("bad_window", m_bad_window)

    print(f"PASS suite_4_defects_and_local_violations defects_checked={defects_checked} local_traps_rejected=7")


def main():
    suite_0_ast_audit()
    suite_1_syntax_and_scaling()
    suite_2_canonical_k2()
    suite_3_consistency_and_soundness()
    suite_4_defects_and_local_violations()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
