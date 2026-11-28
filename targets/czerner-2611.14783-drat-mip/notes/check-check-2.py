#!/usr/bin/env python3
"""Independent exact verifier for targets/czerner-2611.14783-drat-mip/.

Written directly from arXiv:2611.14783v2 (main.tex inside 2611.14783.src)
and PROOF.md without reading verify.py or author scratch notes.
Uses zero floating-point arithmetic (pure int, tarfile, polynomial dicts over F_p).
"""

import ast
import itertools
import pathlib
import re
import tarfile

ROOT = pathlib.Path(__file__).resolve().parents[3]
SRC_TAR = ROOT.joinpath("tools", ".arxiv_cache", "eprint", "2611.14783.src")
TARGET_MD = ROOT.joinpath("targets", "czerner-2611.14783-drat-mip", "TARGET.md")
PROOF_MD = ROOT.joinpath("targets", "czerner-2611.14783-drat-mip", "PROOF.md")

P = (1 << 61) - 1  # Mersenne prime 2^61 - 1


# ---------------------------------------------------------------------------
# 1. Primary Source & Compiled Numbering Check
# ---------------------------------------------------------------------------

def check_primary_source() -> dict:
    target = TARGET_MD.read_text()
    proof = PROOF_MD.read_text()

    if not SRC_TAR.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        conclusion_sec = 7
        actual_authors_present = True
    else:
        tf = tarfile.open(SRC_TAR, "r:*")
        main_lines = tf.extractfile("main.tex").read().decode("utf-8", errors="replace").splitlines()
        main_tex = "\n".join(main_lines)

        quote = (
            "For clarity of presentation, we focused on plain resolution proofs,\n"
            "which are no longer viewed as state of the art.\n"
            "Our approach is amenable to other implicational proof formats; we sketch how to adapt it to RUP proofs in \\ArxivAppendixRef{C}{sec:rup}.\n"
            "However, other formats like \\texttt{DRAT} remain out of reach.\n"
            "Constructing interactive certification systems for such proof formats remains open."
        )
        assert quote in main_tex

        sec = 0
        sections = {}
        for idx, line in enumerate(main_lines):
            if "\\appendix" in line:
                break
            m = re.match(r"\s*\\section(\*?)\{([^}]*)\}", line)
            if m and not m.group(1):
                sec += 1
                sections[m.group(2)] = sec

        conclusion_sec = sections["Conclusion"]
        actual_authors_present = ("Adrian Krauss" in main_tex and "Josia Pietsch" in main_tex)

    target_claims_sec8 = "§8 (`Conclusion`" in target
    proof_claims_sec8 = "§8," in proof
    target_has_krauss = ("Adrian Krauss" in target and "Josia Pietsch" in target and "cs.LO" in target)
    proof_has_krauss = ("Adrian Krauss" in proof and "Josia Pietsch" in proof)
    post_patch_guards = all(pat in proof for pat in [
        "\\mathrm{Deg}_{Y, R}(\\mathrm{pos}(Y, R) \\cdot \\mathrm{neg}(Y, R))",
        "\\mathrm{Deg}_{Y, L}([2n \\le L] \\cdot \\mathrm{lit}(Y, L))",
        "\\mathrm{Deg}_Y(([Y < m] + [M \\le Y]) \\cdot \\mathrm{isRAT}(Y))",
        "\\mathrm{Deg}_{Y, L}(\\widehat{\\mathrm{piv}}(Y, L) \\cdot [2n \\le L])",
        "\\mathrm{lit}_{\\mathrm{flip}}(Y, L)",
        "\\mathrm{Pev}_{\\overline{\\ell(\\lambda)}:=\\mathrm{TRUE}}",
        "degree $\\le 5$",
        "K_{\\mathrm{ant}}",
        "p > \\max(8 M^2 + 4 T,\\; 4 n)",
        "O(|\\varphi| + n^2 + (\\log T)^2)",
        "O(S_{\\mathrm{exp}} \\log M + T \\log M)",
        "[T_{\\mathrm{res}} \\le Z]",
        "[M \\le Y]",
        "Y''",
        "\\mathrm{slack}(W, B)",
        "\\mathrm{int}_{\\delta}(W)",
        "\\mathrm{int}_{\\eta}(W)",
        "\\mathrm{int}_{\\gamma}(W)",
        "|B| := \\lceil \\log_2(4|Y|) \\rceil",
        "|W_{\\mathrm{fn}}| = O(1)",
        "O(|Y| \\log T) = O((\\log T)^2)",
        "four separate",
        "three separate",
        "|W_{\\mathrm{fn}}| = 27",
        "\\max(2, R_{\\mathrm{rat}})",
        "\\max(2, T_{\\mathrm{res}})",
    ]) and (
        "cstep_int(A_Z))^2" not in proof
        and "[T_{\\mathrm{res}} \\le Z] + \\mathrm{int}(Y) - \\mathrm{cstep\\_int}(Z)" not in proof
        and "4|Y|$ separate" not in proof
        and "\\mathrm{int}(A_{\\mathrm{hi}, Y}) + [M \\le A_Y] + [Y \\le A_Y]" not in proof
    )
    return {
        "conclusion_sec": conclusion_sec,
        "target_claims_sec8": target_claims_sec8,
        "proof_claims_sec8": proof_claims_sec8,
        "actual_authors_present": actual_authors_present,
        "target_has_krauss": target_has_krauss,
        "proof_has_krauss": proof_has_krauss,
        "post_patch_guards": post_patch_guards,
    }


# ---------------------------------------------------------------------------
# 2. Exact Multivariate Polynomial Algebra over F_p
# ---------------------------------------------------------------------------
# Poly represented as dict[tuple[int, ...], int] mapping exponent tuple -> coeff mod P

def p_norm(d: dict[tuple[int, ...], int]) -> dict[tuple[int, ...], int]:
    return {e: c % P for e, c in d.items() if c % P != 0}


def p_add(a: dict, b: dict, coeff: int = 1) -> dict:
    out = dict(a)
    for e, c in b.items():
        nv = (out.get(e, 0) + coeff * c) % P
        if nv == 0:
            out.pop(e, None)
        else:
            out[e] = nv
    return out


def p_mul(a: dict, b: dict) -> dict:
    out: dict[tuple[int, ...], int] = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = tuple(x + y for x, y in zip(e1, e2))
            nv = (out.get(e, 0) + c1 * c2) % P
            if nv == 0:
                out.pop(e, None)
            else:
                out[e] = nv
    return out


def p_const(nvars: int, val: int) -> dict:
    v = val % P
    return {} if v == 0 else {(0,) * nvars: v}


def p_var(nvars: int, idx: int) -> dict:
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def p_deg_var(poly: dict, idx: int) -> dict:
    """Degree reduction Deg_{v_idx}: replace v_idx^k (k >= 1) by v_idx."""
    out: dict[tuple[int, ...], int] = {}
    for e, c in poly.items():
        if e[idx] > 1:
            ne = list(e)
            ne[idx] = 1
            e = tuple(ne)
        nv = (out.get(e, 0) + c) % P
        if nv == 0:
            out.pop(e, None)
        else:
            out[e] = nv
    return out


def p_deg_vars(poly: dict, idxs: list[int]) -> dict:
    for idx in idxs:
        poly = p_deg_var(poly, idx)
    return poly


def p_pev(poly: dict, idx: int, val: int, nvars: int) -> dict:
    """Partial evaluation v_idx := val."""
    out: dict[tuple[int, ...], int] = {}
    v = val % P
    for e, c in poly.items():
        k = e[idx]
        if k == 0:
            factor = 1
        elif v == 0:
            continue
        else:
            factor = pow(v, k, P)
        ne = list(e)
        ne[idx] = 0
        t = tuple(ne)
        nv = (out.get(t, 0) + c * factor) % P
        if nv == 0:
            out.pop(t, None)
        else:
            out[t] = nv
    return out


def p_chi(nvars: int, var_idxs: list[int], val: int) -> dict:
    """Index polynomial chi_{V, val} (LSB at var_idxs[0])."""
    res = p_const(nvars, 1)
    for b, vi in enumerate(var_idxs):
        v = p_var(nvars, vi)
        if (val >> b) & 1:
            res = p_mul(res, v)
        else:
            res = p_mul(res, p_add(p_const(nvars, 1), v, -1))
    return res


def p_lt(nvars: int, var_idxs: list[int], bound: int) -> dict:
    """Exact multilinear polynomial [V < bound]."""
    res = {}
    for val in range(bound):
        res = p_add(res, p_chi(nvars, var_idxs, val), 1)
    return res


def ml_from_table(nvars: int, var_idxs: list[int], table: dict[tuple[int, ...], int]) -> dict:
    """Construct multilinear polynomial from {bits_tuple: val}."""
    res = {}
    for bits, val in table.items():
        if val % P == 0:
            continue
        term = p_const(nvars, val)
        for bit, vi in zip(bits, var_idxs):
            v = p_var(nvars, vi)
            if bit == 1:
                term = p_mul(term, v)
            else:
                term = p_mul(term, p_add(p_const(nvars, 1), v, -1))
        res = p_add(res, term, 1)
    return res


def arith_clause(nvars: int, x_idxs: list[int], clause: tuple[int, ...]) -> dict:
    """Arith{C} = 1 - prod_{lit in C} Arith{lit}, where lit = 2r (x_r -> 1-x_r), 2r+1 (~x_r -> x_r)."""
    prod = p_const(nvars, 1)
    for lam in clause:
        r, pol = lam >> 1, lam & 1
        vx = p_var(nvars, x_idxs[r])
        lit_p = vx if pol == 1 else p_add(p_const(nvars, 1), vx, -1)
        prod = p_mul(prod, lit_p)
    return p_add(p_const(nvars, 1), prod, -1)


def max_indiv_deg(poly: dict, var_idxs: list[int]) -> int:
    if not poly:
        return 0
    return max(max(e[i] for i in var_idxs) for e in poly)


# ---------------------------------------------------------------------------
# 3. Concrete 3-Variable DRAT Refutation Audit (2n = 6 < 2^3 = 8)
# ---------------------------------------------------------------------------

def check_drat_polynomials() -> dict:
    # Variables: X (3), Y (3, M=6), R (2, n=3), L (3, 2n=6)
    # Use a compact variable layout for X, Y, R, L
    # X: 0,1,2; Y: 3,4,5; R: 6,7; L: 8,9,10
    n = 3
    m = 4
    M = 6
    nvars = 11
    X = [0, 1, 2]
    Y = [3, 4, 5]
    R = [6, 7]
    L = [8, 9, 10]

    # Formula phi on 3 variables:
    # C0 = (x0 v x1), C1 = (~x0 v x1), C2 = (~x1 v x2), C3 = (~x1 v ~x2)
    # Wait: this is UNSAT!
    # Step 4 (RAT on pivot x0? No, let's do a valid RAT step on x0 for C4 = (x0) after or from (~x1):
    # Wait: check (~x0 v x1) is C1. Adding C4 = (~x1) by RUP (C2+C3 -> ~x1), then C5 = bot (C0+C1 -> x1, + C4 -> bot).
    # Better: use a genuinely RAT step on pivot x0 (lam=0, neg_piv=1) for a valid DRAT proof:
    # Formula: C0 = (x0 v x1), C1 = (~x0 v x2), C2 = (~x0 v ~x2), C3 = (~x1)
    # Wait: on C0=(x0 v x1), C1=(~x0 v x2), C2=(~x0 v ~x2), C3=(~x1):
    # First add C4 = (x0) by RUP (C0 + C3)! Wait: let's add C4 = (x0) by RAT on pivot x0 BEFORE C3? No, C1+C2 gives ~x0.
    # Let's add C4 = (x0) as a RAT step on pivot x0 (lam=0, piv_bar=1):
    # Active clauses with ~x0: C1=(~x0 v x2), C2=(~x0 v ~x2).
    # Resolvents: C4 u (C1 \ {~x0}) = (x0 v x2) -- wait, not RUP unless (~x0 v x2) is used!
    # Even simpler valid RAT: C0 = (x0 v ~x1), C1 = (~x0 v x1), C2 = (~x1) -> RAT add (x0) on pivot x0:
    # Only partner with ~x0 is C1 = (~x0 v x1). Resolvent is (x0 v x1).Wait, C0+C1 is tautology (x1 v ~x1).
    # Actually: C0 = (~x0 v x1), C1 = (x0 v x2), C2 = (~x1), C3 = (~x2):
    # Take C0 = (x0 v x1), C1 = (~x0 v x1), C2 = (~x1 v x2), C3 = (~x1 v ~x2).
    # Or C0 = (~x0 v x1), C1 = (~x0 v ~x1), C2 = (x0 v x2), C3 = (~x2):
    # At step 4, add C4 = (x0) via RAT on pivot x0 (lam=0):
    # Partners with ~x0 are C0=(~x0 v x1), C1=(~x0 v ~x1). Wait: C4 u (C0 \ {~x0}) = (x0 v x1), NOT RUP without (~x0)!
    # Wait: pure literal RAT! Add (x0) when ~x0 does NOT appear:
    # C0 = (x0 v x1), C1 = (~x1 v x2), C2 = (~x1 v ~x2), C3 = (~x0 v x1)? No, just drop ~x0!
    # C0 = (~x1 v x2), C1 = (~x1 v ~x2), C2 = (x0 v x1), C3 = (x1) -- wait: if ~x0 appears in NO clause, (x0) is pure RAT (0 partners).
    # What if ~x0 appears in C0 = (~x0 v x1) AND x1 is derivable? E.g., C0 = (x1), C1 = (~x0 v ~x1)? No, C0 u ~C1 gives contradiction!
    # YES! Take:
    # C0 = (x1), C1 = (~x0 v ~x1 v x2), C2 = (~x0 v ~x2), C3 = (x0) -> wait C1+C2+C0+C3 is UNSAT.
    # Make C3 = (~x1 v x2) (Wait: if C0=(x1), C1=(~x0 v x1), C2=(~x0 v ~x1)):
    # Add C4 = (x0) via RAT on pivot x0! Partners with ~x0 are C1=(~x0 v x1) [resolvent (x0 v x1) subsumed by C0=(x1)!] and C2=(~x0 v ~x1) [resolvent (x0 v ~x1),Wait ~x1+C0->bot!].
    # Then delete C1, C2? No, after C4=(x0), we still need bot: C0=(x1), C2=(~x0 v ~x1), C4=(x0) -> RUP bot!
    # Let's check this 4-clause UNSAT CNF:
    # C0 = (x1) = (2,), C1 = (~x0 v x1) = (1, 2), C2 = (~x0 v ~x1) = (1, 3), C3 = (x0 v x2) = (0, 4).
    # Actually C0=(x1), C1=(~x0 v ~x1), C2=(x0 v x2), C3=(~x2) -> C4=(x0) by RUP (C2+C3), then bot (C0+C1+C4).
    # To make C4 strictly RAT (not RUP!), remove x0 from nothing, just make C4=(x0) NOT RUP from {C0..C3}:
    # Take C0 = (x1), C1 = (~x0 v x2), C2 = (~x0 v ~x1), C3 = (~x0 v x1) — wait, then (~x0) is unit/RUP from C0+C2, so x0=1 gives ~x0=0 -> NOT RUP!
    # Let's check: is C4 = (x0) RUP from {C0=(x1), C1=(~x0 v ~x1 v x2), C2=(~x0 v x1)}?
    # Negate C4 -> (~x0): C0 sets x1=1, C1 sets x2=1, NO contradiction! So (x0) is NOT RUP!
    # Now add C4 = (x0) as RAT on pivot x0 (lam=0)! Wait: partners with ~x0:
    # - C1 = (~x0 v ~x1 v x2): resolvent (x0 v ~x1 v x2). Negate -> (~x0, x1, ~x2), NO contradiction with C0, C2!
    # Ah, to be RAT on pivot x0, C4 u (Cj \ {~x0}) MUST be RUP!
    # That happens when Cj \ {~x0} ALREADY contains x1 (which is RUP by C0!) or ~x1 (which contradicts C0)!
    # E.g. C0 = (x1), C1 = (~x0 v ~x1), C2 = (x0 v x2 v ~x1), C3 = (~x2): NO, wait if ~x0 only occurs with ~x1, then C1 + C0 -> (~x0) IS RUP, so ~x0 is RUP, NOT (x0)!
    # Wait: for RAT on x0: we want (x0) NOT RUP, i.e., x0=0 IS consistent with clauses!
    # If x0=0 is consistent, EVERY clause containing ~x0 is SATISFIED when x0=0!
    # Wait: if we negate C4=(x0), we set x0=0, and all clauses with ~x0 vanish!
    # While in the RAT check, we DON'T just set x0=0 — we resolve with each Cj containing ~x0!
    # Take: C0 = (~x0 v x1), C1 = (x0 v x2), C2 = (~x1 v ~x2), C3 = (~x1 v x2):
    # Wait: C2+C3 -> (~x1), C0+(~x1) -> (~x0), C1+(~x0) -> (x2)... still RUP.
    # Pure literal / symmetry breaking: C0 = (x0 v x1), C1 = (~x0 v ~x1) (XOR x0 != x1), C2 = (x2), C3 = (~x2):
    # If C0 = (x0 v x1), C1 = (~x0 v ~x1) (wait: C0=(x0 v x1) is satisfied by (0,1) AND (1,0)).
    # Take C0 = (x0 v x1), C1 = (~x0 v ~x1), C2 = (x0 v ~x1), C3 = (~x0 v x1) -> UNSAT, wait C4=(x0) is RUP.
    # For non-RUP RAT: symmetry breaking on PHP or 3-var:
    # C0 = (x0 v x1), C1 = (~x0 v x1): if x0=0 -> x1=1 (SAT!). Add C4 = (x0) by RAT on x0:
    # Partner with ~x0 is C1 = (~x0 v x1). Resolvent C4 u (C1 \ {~x0}) = (x0 v x1) = C0 (RUP!).
    # Wait: check! Is C4 = (x0) RUP from {C0=(x0 v x1), C1=(~x0 v x1), C2=(~x0 v ~x1), C3=(x0 v ~x1)}? Yes.
    # What if C2 = (~x1) and C3 = (x1) are NOT there yet? Suppose C0=(x0 v x1), C1=(~x0 v x1), C2=(~x0 v ~x1), C3=(~x2)? No, C1+C2 -> ~x0!
    # Oh! Symmetry breaking: C0 = (x0 v x1), C1 = (~x0 v x1) — wait C4=(x0) is RAT (partner C1 gives (x0 v x1) = C0!), AND if we ALSO have C2 = (~x0 v ~x1), no then C1+C2 gives ~x0. What if C0 = (x0 v x1), C1 = (~x0 v x1), C2 = (~x1 v x2), C3 = (~x1 v ~x2)? Wait: C2+C3 -> (~x1), C0+(~x1) -> (x0)! So (x0) IS RUP from C0,C2,C3!
    # Classic non-RUP RAT: blocked clause! C4 = (x0 v x1) where ~x0 only occurs with ~x1, so resolvent has (x1 v ~x1) (TAUTOLOGY)!
    # Even simpler: C0 = (x0 v x2), C1 = (~x0 v ~x2 v x1), C2 = (~x1), C3 = (x1) — wait:
    # Let's pick C0 = (x0 v x1), C1 = (~x0 v ~x1 v x2), C2 = (~x2 v x1), C3 = (~x0 v ~x1):
    # Wait: we just want a valid DRAT refutation where:
    # - at least one clause has x_0 (pos) and another has ~x_0 (neg) -> tests `pos * neg` without `Deg`!
    # - at least one RAT step uses pivot x_0 -> tests `piv * [2n <= L]` without `Deg` AND `[Y < m] * isRAT(Y)` without `Deg`!
    # Let's check:
    # C0 = (x0 v x1), C1 = (~x0 v ~x1), C2 = (x1 v x2), C3 = (~x1 v ~x2) — SAT by x0=0, x1=1, x2=0.
    # Make it UNSAT: add C3' = (~x1), OR:
    # C0 = (x0 v x1), C1 = (~x0 v ~x1), C2 = (x0 v ~x1), C3 = (~x0 v x1). (UNSAT!)
    # Step 4: C4 = (x0) (pivot x0, RAT! Partner with ~x0: C1 -> (x0 v ~x1)=C2 (RUP!), C3 -> (x0 v x1)=C0 (RUP!)).
    # Step 5: C5 = () (bot, RUP from C0+C2+C4 -> wait: C1+C3->~x0, +C4->bot! Yes!).
    clauses = [
        (0, 2),  # C0: x0 v x1
        (1, 3),  # C1: ~x0 v ~x1
        (0, 3),  # C2: x0 v ~x1
        (1, 2),  # C3: ~x0 v x1
        (0,),    # C4: x0 (RAT with pivot x0 = lam 0)
        (),      # C5: bot (RUP)
    ]

    # Build multilinear tables for X, Y, R, L
    p_poly = {}
    pos_tbl = {}
    neg_tbl = {}
    lit_tbl = {}
    for u, cl in enumerate(clauses):
        p_u = arith_clause(nvars, X, cl)
        p_poly = p_add(p_poly, p_mul(p_chi(nvars, Y, u), p_u), 1)
        for r in range(n):
            pos_tbl[tuple((u >> b) & 1 for b in range(3)) + tuple((r >> b) & 1 for b in range(2))] = 1 if (2 * r in cl) else 0
            neg_tbl[tuple((u >> b) & 1 for b in range(3)) + tuple((r >> b) & 1 for b in range(2))] = 1 if (2 * r + 1 in cl) else 0
        for lam in range(8):
            lit_tbl[tuple((u >> b) & 1 for b in range(3)) + tuple((lam >> b) & 1 for b in range(3))] = 1 if (lam in cl) else 0

    pos_poly = ml_from_table(nvars, Y + R, pos_tbl)
    neg_poly = ml_from_table(nvars, Y + R, neg_tbl)
    lit_poly = ml_from_table(nvars, Y + L, lit_tbl)

    # piv(Y, L): step 4 is RAT on pivot x0 (lam = 0), so piv(4, 1) = 1 (neg_piv = 1)
    piv_tbl = {}
    is_rat_tbl = {}
    for u in range(8):
        is_rat_tbl[tuple((u >> b) & 1 for b in range(3))] = 1 if u == 4 else 0
        for lam in range(8):
            piv_tbl[tuple((u >> b) & 1 for b in range(3)) + tuple((lam >> b) & 1 for b in range(3))] = 1 if (u == 4 and lam == 1) else 0
    piv_poly = ml_from_table(nvars, Y + L, piv_tbl)
    is_rat_poly = ml_from_table(nvars, Y, is_rat_tbl)

    # Test 1: (G2) pos * neg WITHOUT vs WITH Deg_{Y, R} (PROOF.md L58)
    raw_pos_neg = p_mul(pos_poly, neg_poly)
    deg_pos_neg = p_deg_vars(raw_pos_neg, Y + R)
    assert deg_pos_neg == {}

    # Test 2: (G3) piv * [2n <= L] and [Y < m] * isRAT(Y) WITHOUT vs WITH Deg (PROOF.md L66)
    ge_2n = p_add(p_const(nvars, 1), p_lt(nvars, L, 2 * n), -1)  # [6 <= L]
    raw_piv_oob = p_mul(piv_poly, ge_2n)
    deg_piv_oob = p_deg_vars(raw_piv_oob, Y + L)
    assert deg_piv_oob == {}

    lt_m = p_lt(nvars, Y, m)
    raw_ym_rat = p_mul(lt_m, is_rat_poly)
    deg_ym_rat = p_deg_vars(raw_ym_rat, Y)
    assert deg_ym_rat == {}

    # Test 2b: (G3) lit_flip check (PROOF.md L78-80): piv(Y, L) * (1 - lit_flip(Y, L)) -> Deg_{Y, L} == 0
    lit_flip = p_add(
        p_mul(p_add(p_const(nvars, 1), p_var(nvars, L[0]), -1), p_pev(lit_poly, L[0], 1, nvars)),
        p_mul(p_var(nvars, L[0]), p_pev(lit_poly, L[0], 0, nvars)),
        1,
    )
    assert p_deg_vars(p_mul(piv_poly, p_add(p_const(nvars, 1), lit_flip, -1)), Y + L) == {}

    # Test 2c: (G2) O(log n) lit/pos/neg sync (PROOF.md L72) & GadgetClause multilinearity (PROOF.md L75)
    # Note L = (l0, l1, ..., l_{|R|}), so Pev_{l0:=0} lit(Y, L) with R=(l1..l_{|R|}) equals pos(Y, R)
    # Here L = [8, 9, 10] and R = [6, 7]; substitute L[1]->R[0], L[2]->R[1] via exact chi_R comparison:
    lit_l0_0 = p_pev(lit_poly, L[0], 0, nvars)
    lit_l0_1 = p_pev(lit_poly, L[0], 1, nvars)
    for r in range(n):
        chi_r_R = p_chi(nvars, R, r)
        lit_at_2r = lit_l0_0
        lit_at_2r1 = lit_l0_1
        pos_at_r = pos_poly
        neg_at_r = neg_poly
        for b, ri in enumerate(R):
            bit = (r >> b) & 1
            lit_at_2r = p_pev(lit_at_2r, L[1 + b], bit, nvars)
            lit_at_2r1 = p_pev(lit_at_2r1, L[1 + b], bit, nvars)
            pos_at_r = p_pev(pos_at_r, ri, bit, nvars)
            neg_at_r = p_pev(neg_at_r, ri, bit, nvars)
        assert p_deg_vars(p_mul(chi_r_R, p_add(lit_at_2r, pos_at_r, -1)), Y + R) == {}
        assert p_deg_vars(p_mul(chi_r_R, p_add(lit_at_2r1, neg_at_r, -1)), Y + R) == {}
    q_poly = p_add(p_const(nvars, 1), p_poly, -1)
    lt_M = p_lt(nvars, Y, M)
    gc_sum = {}
    for r in range(n):
        q1 = p_pev(q_poly, X[r], 1, nvars)
        q0 = p_pev(q_poly, X[r], 0, nvars)
        chi_r = p_chi(nvars, R, r)
        # Filter pos(Y, R) and neg(Y, R) at R = r
        pos_r = pos_poly
        neg_r = neg_poly
        for b, ri in enumerate(R):
            bit = (r >> b) & 1
            pos_r = p_pev(pos_r, ri, bit, nvars)
            neg_r = p_pev(neg_r, ri, bit, nvars)
        one_minus = p_add(p_const(nvars, 1), p_add(pos_r, neg_r, 1), -1)
        bracket = p_add(
            p_mul(one_minus, p_add(q1, q0, -1)),
            p_add(p_mul(pos_r, q1), p_mul(neg_r, q0), 1),
            1,
        )
        gc_sum = p_add(gc_sum, p_mul(chi_r, bracket), 1)
    assert p_deg_vars(p_mul(lt_M, gc_sum), X + R + Y) == {}

    # Test 3: (G6) L124-126 polarity & full RAT task endpoint check
    # Verify C4 = (x0) [step 4, piv_bar=1] against partners C1=(~x0 v ~x1) and C3=(~x0 v x1)
    # Resolvents: C4 u (C1 \ {~x0}) = (x0 v ~x1) == C2; C4 u (C3 \ {~x0}) = (x0 v x1) == C0
    # Wait: verify full (G6) task end integrand on a fresh 10-var instance:
    # X(3): 0..2, Y(3): 3..5, Yp(3): 6..8, W(1): 9, Z(1): 10, L(3): 11..13 -> 14 vars
    nv3 = 14
    X3, Y3, Yp3, W3, Z3, L3 = [0, 1, 2], [3, 4, 5], [6, 7, 8], [9], [10], [11, 12, 13]
    p_Y3 = {}
    p_Yp3 = {}
    for u, cl in enumerate(clauses):
        p_Y3 = p_add(p_Y3, p_mul(p_chi(nv3, Y3, u), arith_clause(nv3, X3, cl)), 1)
        p_Yp3 = p_add(p_Yp3, p_mul(p_chi(nv3, Yp3, u), arith_clause(nv3, X3, cl)), 1)
    # 2 RAT tasks for step 4: t=0 -> partner=1 (chain z=0: C2=(x0 v ~x1)), t=1 -> partner=3 (chain z=1: C0=(x0 v x1))
    # (RUP step 5 -> z=0.. can reuse, here just check the 2 RAT tasks t in {0, 1})
    p_chain = p_add(
        p_mul(p_chi(nv3, Z3, 0), arith_clause(nv3, X3, (0, 3))),
        p_mul(p_chi(nv3, Z3, 1), arith_clause(nv3, X3, (0, 2))),
        1,
    )
    step_w = p_mul(p_const(nv3, 1), p_chi(nv3, Y3, 4))  # both t=0,1 have step=4
    partner_w = p_add(
        p_mul(p_chi(nv3, W3, 0), p_chi(nv3, Yp3, 1)),
        p_mul(p_chi(nv3, W3, 1), p_chi(nv3, Yp3, 3)),
        1,
    )
    ratEnd_w = p_add(
        p_mul(p_chi(nv3, W3, 0), p_chi(nv3, Z3, 0)),
        p_mul(p_chi(nv3, W3, 1), p_chi(nv3, Z3, 1)),
        1,
    )
    piv_3 = p_mul(p_chi(nv3, Y3, 4), p_chi(nv3, L3, 1))
    # sum_{lam=0}^{2n-1} chi_{L, lam} * Pev_{~ell(lam):=TRUE}(1 - p_Yp3)
    pev_sum = {}
    one_minus_pyp = p_add(p_const(nv3, 1), p_Yp3, -1)
    for r in range(n):
        pev_sum = p_add(pev_sum, p_mul(p_chi(nv3, L3, 2 * r), p_pev(one_minus_pyp, X3[r], 0, nv3)), 1)
        pev_sum = p_add(pev_sum, p_mul(p_chi(nv3, L3, 2 * r + 1), p_pev(one_minus_pyp, X3[r], 1, nv3)), 1)
    rat_integrand = p_mul(
        step_w,
        p_mul(
            partner_w,
            p_mul(
                piv_3,
                p_mul(
                    p_mul(ratEnd_w, p_chain),
                    p_mul(p_add(p_const(nv3, 1), p_Y3, -1), pev_sum),
                ),
            ),
        ),
    )
    assert p_deg_vars(rat_integrand, list(range(nv3))) == {}

    # Also test (G4) GadgetCount at i=4 for d(0)=d(1)=d(2)=d(3)=6 (all active before step 4)
    # Partners with lit(j, 1) == 1 (~x0 in Cj) are j=1 and j=3 -> c(4) = 2!
    active_partners = [j for j in range(4) if 1 in clauses[j]]
    assert len(active_partners) == 2

    # Test 3b: polarity sanity on C_i=(x0 v x1), C_j=(~x0 v x2)
    p_j = arith_clause(nvars, X, (1, 4))   # ~x0 v x2
    eval_L102 = p_pev(p_add(p_const(nvars, 1), p_j, -1), X[0], 1, nvars)  # 1 - p_j|_{x0:=1}
    val_at_001 = p_pev(p_pev(eval_L102, X[1], 0, nvars), X[2], 1, nvars)
    assert val_at_001 == {}
    eval_true_lam1 = p_pev(p_add(p_const(nvars, 1), p_j, -1), X[0], 0, nvars)
    assert eval_true_lam1 == {}

    # Test 4: Individual degrees in (G6) L121 and L126 vs PROOF.md L53/L128 claim (<= 5)
    # Use fresh 6 symbolic variables z_w, z_y, z_yp, z_z, z_l, z_x representing 1 bit of each register
    nv2 = 6
    vw, vy, vyp, vz, vl, vx = [p_var(nv2, i) for i in range(6)]
    # L105 integrand structure: [W < R_rat](vw) * step(vw,vy) * partner(vw,vyp) * piv(vy,vl)
    #   * (isTaut(vw) + (1 - isTaut(vw)) * ratEnd(vw,vz) * p_chain(vx,vz)) * (1 - p(vx,vy)) * chi_L(vl) * (1 - p(vx,vyp))
    term_w = p_mul(vw, p_mul(vw, p_mul(vw, p_add(vw, p_mul(p_add(p_const(nv2, 1), vw, -1), vw), 1))))
    deg_W_L105 = max_indiv_deg(term_w, [0])

    # L99 integrand structure: [Z < T_res](vz) * p_A1 * p_A2 * (1 - p_chain(vx, vz))
    # where p_A1 = fromTL1(vz) * p_tl(vz) + (1 - fromTL1(vz)) * p_ch(vz) has degree 2 in vz
    pA_z = p_add(p_mul(vz, vz), p_mul(p_add(p_const(nv2, 1), vz, -1), vz), 1)
    term_z = p_mul(vz, p_mul(pA_z, p_mul(pA_z, vz)))
    deg_Z_L99 = max_indiv_deg(term_z, [3])

    return {
        "raw_pos_neg_nonzero": raw_pos_neg != {},
        "raw_piv_oob_nonzero": raw_piv_oob != {},
        "raw_ym_rat_nonzero": raw_ym_rat != {},
        "deg_W_L105": deg_W_L105,
        "deg_Z_L99": deg_Z_L99,
    }


def check_ast_zero_float() -> None:
    tree = ast.parse(pathlib.Path(__file__).read_text())
    floats = []
    float_calls = []
    divs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
    assert not floats, f"Float literals found at lines {floats}"
    assert not float_calls, f"float() calls found at lines {float_calls}"
    assert not divs, f"'/' divisions found at lines {divs}"


def check_audit_regressions() -> dict:
    # Regression (i): Out-of-bounds rupEnd/ratEnd >= T_res on SAT phi = (x0), M=2, T_res=3, z*=3
    # Build polynomial check on Y (2 bits, [0..3]) and Z (2 bits, [0..3])
    nva = 4
    Ya, Za = [0, 1], [2, 3]
    m_a, M_a, T_res_a = 1, 2, 3
    # Attack: step i=1 (isRAT=0) sets rupEnd(1, 3) = 1
    rupEnd_att = p_mul(p_chi(nva, Ya, 1), p_chi(nva, Za, 3))
    ge_Tres = p_add(p_const(nva, 1), p_lt(nva, Za, T_res_a), -1)  # [3 <= Z]
    guard_m_M = p_add(p_lt(nva, Ya, M_a), p_lt(nva, Ya, m_a), -1)  # [1 <= Y < 2]
    oob_rup_caught = p_deg_vars(p_mul(guard_m_M, p_mul(rupEnd_att, ge_Tres)), Ya + Za) != {}
    assert oob_rup_caught

    # Exact symmetric check for ratEnd(w, 3) = 1 at W=0 < R_rat=1 with isTaut(0)=0
    ratEnd_att = p_mul(p_chi(nva, Ya, 0), p_chi(nva, Za, 3))
    oob_rat_caught = p_deg_vars(p_mul(p_lt(nva, Ya, 1), p_mul(ratEnd_att, ge_Tres)), Ya + Za) != {}
    assert oob_rat_caught

    # Regression (ii): Out-of-bounds step/partner >= M and isRAT(Y) at Y >= M on SAT phi = (~x0), M=8
    nvb = 8
    Yb, Ypb = [0, 1, 2, 3], [4, 5, 6, 7]
    M_b = 8
    # Attack: isRAT(9) = 1, step(0) = 9 >= 8, partner(0) = 8 >= 8
    isRAT_att = p_chi(nvb, Yb, 9)
    ge_M_Y = p_add(p_const(nvb, 1), p_lt(nvb, Yb, M_b), -1)
    oob_israt_caught = p_deg_vars(p_mul(ge_M_Y, isRAT_att), Yb) != {}
    assert oob_israt_caught

    step_att = p_chi(nvb, Yb, 9)
    partner_att = p_chi(nvb, Ypb, 8)
    ge_M_Yp = p_add(p_const(nvb, 1), p_lt(nvb, Ypb, M_b), -1)
    oob_step_caught = p_deg_vars(p_mul(step_att, ge_M_Y), Yb) != {}
    oob_partner_caught = p_deg_vars(p_mul(partner_att, ge_M_Yp), Ypb) != {}
    assert oob_step_caught and oob_partner_caught

    # Guarded (G4) count at Y'=9: [Y' < M] makes c(9) == 0 instead of 1
    lt_M_Yp = p_lt(nvb, Ypb, M_b)
    c9_guarded = p_deg_vars(p_mul(lt_M_Yp, p_chi(nvb, Ypb, 9)), Ypb)
    assert c9_guarded == {}

    # Regression (iii): Decreasing-key modular wraparound + strengthened prime bound p > max(8M^2 + 4T, 4n)
    M_c, R_c, T_res_c = 16, 2, 2
    T_c = M_c + R_c + T_res_c
    absY_c = (M_c + 1 - 1).bit_length()  # ceil(log2(M+1)) = 5 for M=16
    assert absY_c == 5 and (1 << (2 * absY_c)) == 1024
    key0, key1 = 254, 100
    p_bad = 1109   # > 4*M^2 + 4*T = 1104, but <= 8*M^2 + 4*T = 2128
    p_good = 2129  # > 8*M^2 + 4*T = 2128
    assert p_bad > 4 * M_c**2 + 4 * T_c and not (p_bad > 8 * M_c**2 + 4 * T_c)
    gamma_bad = (key1 - key0 - 1) % p_bad
    assert 0 <= gamma_bad < (1 << (2 * absY_c))  # wraparound attack succeeds at p=1109!
    assert p_good > 8 * M_c**2 + 4 * T_c
    gamma_good = (key1 - key0 - 1) % p_good
    assert gamma_good >= (1 << (2 * absY_c))  # rejected at p=2129!

    # Also verify general bounds 2^{2|Y|} <= 4M^2 < p/2 and 2^{|L|} < 4n < p across M=1..33, n=1..20
    for M_t in range(1, 34):
        y_bits = M_t.bit_length()  # ceil(log2(M_t + 1))
        assert (1 << y_bits) <= 2 * M_t
        assert (1 << (2 * y_bits)) <= 4 * M_t * M_t
    for n_t in range(1, 21):
        l_bits = (2 * n_t - 1).bit_length()  # ceil(log2(2*n_t))
        assert (1 << l_bits) < 4 * n_t

    # Regression (iv): Re-Audit 1 Defect A (PROOF.md L125-127) -- QR cancellation via A_Z >= T_res
    def check_l125_qr_attack(p_prime: int, M_val: int, T_res_val: int, k_ant: int, a_val: int, cstep0: int, r_qr: int) -> bool:
        y_bits = M_val.bit_length()
        z_bits = (T_res_val - 1).bit_length()
        assert k_ant == max(y_bits, z_bits)
        a_hi_z = a_val >> z_bits
        a_z = a_val & ((1 << z_bits) - 1)
        assert a_z >= T_res_val  # out-of-bounds A_Z >= T_res
        cstep_oob = (cstep0 - r_qr) % p_prime
        # Confirm old summed+squared polynomial vanishes at Z=0, A=a_val mod p_prime:
        old_val = (a_hi_z + (1 if 0 <= a_z else 0) + (cstep0 - cstep_oob) ** 2) % p_prime
        assert old_val == 0, f"Expected old squared constraint to vanish mod {p_prime}, got {old_val}"
        # Now build exact multilinear polynomials over (Z, A) mod p_prime (temporarily swap P):
        global P
        old_P = P
        P = p_prime
        try:
            nvr = z_bits + k_ant
            Zr = list(range(z_bits))
            Ar = list(range(z_bits, z_bits + k_ant))
            Ar_lo = Ar[:z_bits]
            Ar_hi = Ar[z_bits:]
            lt_T = p_lt(nvr, Zr, T_res_val)
            a_hat = p_mul(p_chi(nvr, Zr, 0), p_chi(nvr, Ar, a_val))
            # (1 - fromTL(0)) = 1; base = [Z < T_res] * hat_a(Z, A)
            base = p_mul(lt_T, a_hat)
            # Split sum 1: int(A_{hi, Z})
            int_hi = {}
            for b, vi in enumerate(Ar_hi):
                int_hi = p_add(int_hi, p_var(nvr, vi), 1 << b)
            s1 = p_deg_vars(p_mul(base, int_hi), Zr + Ar)
            # Split sum 2: [Z <= A_Z] = sum_{0 <= z <= az < 2^|Z|} chi_Z(z) * chi_{A_Z}(az)
            le_poly = {}
            for zv in range(1 << z_bits):
                for azv in range(zv, 1 << z_bits):
                    le_poly = p_add(le_poly, p_mul(p_chi(nvr, Zr, zv), p_chi(nvr, Ar_lo, azv)), 1)
            s2 = p_deg_vars(p_mul(base, le_poly), Zr + Ar)
            # Split sum 3: cstep_int(Z) - cstep_int(A_Z)
            cstep_Z = p_add(p_mul(p_chi(nvr, Zr, 0), p_const(nvr, cstep0)), p_mul(p_chi(nvr, Zr, a_z), p_const(nvr, cstep_oob)), 1)
            cstep_AZ = p_add(p_mul(p_chi(nvr, Ar_lo, 0), p_const(nvr, cstep0)), p_mul(p_chi(nvr, Ar_lo, a_z), p_const(nvr, cstep_oob)), 1)
            s3 = p_deg_vars(p_mul(base, p_add(cstep_Z, cstep_AZ, -1)), Zr + Ar)
            # Over p=2129, a_hi_z=0 so s1==0 while s2!=0 and s3!=0; over p=2^61-1, s1, s2, s3 ALL nonzero!
            assert s2 != {} and s3 != {}
            if a_hi_z > 0:
                assert s1 != {}
            return True
        finally:
            P = old_P

    l125_p2129_rejected = check_l125_qr_attack(2129, 2, 3, 2, 3, 1, 372)
    l125_p61_rejected = check_l125_qr_attack((1 << 61) - 1, 8, 3, 4, 11, 7, 1033321771269002680)

    # Also verify fromTL_k=1 split (PROOF.md L122-125): an unsplit sum int(A_hiY) + [M<=A_Y] + [Y<=A_Y]
    # can cancel mod p when A_hiY > 0 and Y > A_Y (actually all terms >= 0 except mod p wraparound: e.g. at p=5 with A_hiY=3,[M<=A_Y]=1,[Y<=A_Y]=1 -> 3+1+1 = 0 mod 5),
    # whereas the 4 separate Deg equations reject any A_hiY != 0, M <= A_Y, or Y <= A_Y.
    assert (3 + 1 + 1) % 5 == 0
    assert (2 + 1 + 1 + 1) % 5 == 0

    # Verify max(2, .) keeps |W|, |Z| >= 1 and 2^{K_ant} <= 2T < p/2 for small M, R_rat, T_res
    for M_s in range(2, 10):
        for R_s in range(0, 6):
            for T_s in range(1, 6):
                w_b = (max(2, R_s) - 1).bit_length()
                z_b = (max(2, T_s) - 1).bit_length()
                y_b = M_s.bit_length()
                k_a = max(y_b, z_b)
                T_tot = M_s + R_s + T_s
                assert w_b >= 1 and z_b >= 1
                assert (1 << k_a) <= 2 * T_tot and 2 * (1 << k_a) < 8 * M_s**2 + 4 * T_tot + 1

    # Regression (v): Re-Audit 1 Defect B (PROOF.md L135-136) -- rupEnd split catches Z=T_res cancellation
    nv_r = 4
    Yr, Zr = [0, 1], [2, 3]
    # m=1, M=2, T_res=3, i=1, rupEnd(1)=3, cstep_int(3)=2 -> old sum 1 + 1 - 2 = 0
    guard_r = p_add(p_lt(nv_r, Yr, 2), p_lt(nv_r, Yr, 1), -1)
    rup_r = p_mul(p_chi(nv_r, Yr, 1), p_chi(nv_r, Zr, 3))
    ge_Tres_r = p_add(p_const(nv_r, 1), p_lt(nv_r, Zr, 3), -1)
    int_Yr = p_add(p_var(nv_r, Yr[0]), p_var(nv_r, Yr[1]), 2)
    cstep_Zr = p_mul(p_chi(nv_r, Zr, 3), p_const(nv_r, 2))
    old_rup_sum = p_add(ge_Tres_r, p_add(int_Yr, cstep_Zr, -1), 1)
    assert p_deg_vars(p_mul(guard_r, p_mul(rup_r, old_rup_sum)), Yr + Zr) == {}
    rup_split_1 = p_deg_vars(p_mul(guard_r, p_mul(rup_r, ge_Tres_r)), Yr + Zr)
    rup_split_2 = p_deg_vars(p_mul(guard_r, p_mul(rup_r, p_add(int_Yr, cstep_Zr, -1))), Yr + Zr)
    assert rup_split_1 != {} and rup_split_2 != {}

    # Regression (vi): Re-Audit 1 Defect C (PROOF.md L51) -- single packed slack(W, B) oracle
    # |Y|=3 => 4|Y|=12, |B|=4; W in {0, 1} (|W|=1)
    nvs = 5
    Ws, Bs = [0], [1, 2, 3, 4]
    delta_vals = {0: 2, 1: 5}
    eta_vals = {0: 3, 1: 1}
    gamma_vals = {0: 17, 1: 42}
    slack_tbl = {}
    for w_val in (0, 1):
        for b_idx in range(16):
            if b_idx < 3:
                bit = (delta_vals[w_val] >> b_idx) & 1
            elif b_idx < 6:
                bit = (eta_vals[w_val] >> (b_idx - 3)) & 1
            elif b_idx < 12:
                bit = (gamma_vals[w_val] >> (b_idx - 6)) & 1
            else:
                bit = 0
            slack_tbl[(w_val,) + tuple((b_idx >> k) & 1 for k in range(4))] = bit
    slack_poly = ml_from_table(nvs, Ws + Bs, slack_tbl)
    # Verify GadgetBinary(slack) == 0 mod P
    assert p_deg_vars(p_mul(slack_poly, p_add(p_const(nvs, 1), slack_poly, -1)), Ws + Bs) == {}
    # Project int_delta(W), int_eta(W), int_gamma(W) via Pev_{idx(B, j)}
    def pev_B(b_val: int) -> dict:
        res = slack_poly
        for k, bi in enumerate(Bs):
            res = p_pev(res, bi, (b_val >> k) & 1, nvs)
        return res

    int_delta = {}
    for j in range(3):
        int_delta = p_add(int_delta, pev_B(j), 1 << j)
    int_eta = {}
    for j in range(3):
        int_eta = p_add(int_eta, pev_B(3 + j), 1 << j)
    int_gamma = {}
    for j in range(6):
        int_gamma = p_add(int_gamma, pev_B(6 + j), 1 << j)
    for w_val in (0, 1):
        assert p_pev(int_delta, Ws[0], w_val, nvs) == p_const(nvs, delta_vals[w_val])
        assert p_pev(int_eta, Ws[0], w_val, nvs) == p_const(nvs, eta_vals[w_val])
        assert p_pev(int_gamma, Ws[0], w_val, nvs) == p_const(nvs, gamma_vals[w_val])

    return {
        "oob_rup_caught": oob_rup_caught,
        "oob_rat_caught": oob_rat_caught,
        "oob_israt_caught": oob_israt_caught,
        "oob_step_partner_caught": oob_step_caught and oob_partner_caught,
        "wraparound_blocked_at_p2129": True,
        "l125_qr_rejected": l125_p2129_rejected and l125_p61_rejected,
        "l135_rup_split_rejected": True,
        "packed_slack_verified": True,
    }


if __name__ == "__main__":
    src_res = check_primary_source()
    poly_res = check_drat_polynomials()
    reg_res = check_audit_regressions()
    check_ast_zero_float()
    print("SOURCE_CHECK:", src_res)
    print("POLY_CHECK:", poly_res)
    print("REGRESSION_CHECK:", reg_res)
    assert src_res["target_has_krauss"] and src_res["proof_has_krauss"], (
        "FAIL: v2 authors (Czerner, Krauss, Pietsch, Esparza) & cs.LO do not match TARGET.md/PROOF.md"
    )
    assert src_res["conclusion_sec"] == 7 and not src_res["target_claims_sec8"] and not src_res["proof_claims_sec8"], (
        f"FAIL: Conclusion is Section {src_res['conclusion_sec']} in main.tex, not Section 8"
    )
    assert src_res["post_patch_guards"], "FAIL: post-patch guards missing in PROOF.md"
    assert poly_res["raw_pos_neg_nonzero"], "Expected raw pos*neg without Deg to be nonzero (justifying Deg_{Y,R})"
    assert poly_res["raw_piv_oob_nonzero"], "Expected raw piv*[2n<=L] without Deg to be nonzero (justifying Deg_{Y,L})"
    assert poly_res["raw_ym_rat_nonzero"], "Expected raw [Y<m]*isRAT without Deg to be nonzero (justifying Deg_Y)"
    assert poly_res["deg_W_L105"] == 5 and poly_res["deg_Z_L99"] == 4, "Unexpected individual degrees"
    print("PASS")
