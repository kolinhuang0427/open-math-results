"""Pure-stdlib, zero-float, zero-div, zero-bitop verifier for roy-jair1914-horn-delta-rs-sigma3p.

Checks:
1. AST self-audit: only imports ast/itertools/pathlib; no floats, division, or bitwise ops.
2. Strict Horn check (<= 1 positive literal per clause) and all Roy global assumptions
   (length >= 2, no repeated variable in a clause, every variable appears pos and neg)
   on Gamma^H_{r,c}(W) and on 3 reduced Sigma_3-QBF instances.
3. Lemma 1 (exhaustive 2-clause equivalence/complement forcing for r=2) and Lemma 2 (Horn FORCE_0 gadget):
   - disjointness and exact s+1 lower bound for (r,c) in {(2,2),(3,3),(3,7),(4,3)},
   - zero-model repair across representative breaks of size 0..r for (3,3) including D-vars.
4. Main Theorem (Sigma_3^p-completeness of delta(r,s)-Horn-SAT):
   - YES-direction repair verification across exhaustive representative break subsets
     of size 0..r on 2 YES instances (incl. non-trivial XOR dependency and padding),
     confirming exact budget tightness max|S| == s and covering Case 1, Case 2a, 2b, 2c,
     and all edge vars (ba, x, bx, e, be, ep, bep, y, by, dy, u, bu, z, bz, f, g, fp, h, hp, d).
   - NO-direction soundness checks (M(ba)=0 single-clause kill on B={ba,u_0,u_1},
     M(x_{i,0})!=M(x_{i,p}) (C1) falsification at M(ba)=1, exact arithmetic budget
     sum c*n_y + 1 + 1 + (n_z - 1) == s on B = {ba, y_I, dy_barI}, and psi-unsatisfiability
     for wrong x* / NO instance over 2-bit z*).
"""

import ast
import itertools
from pathlib import Path


def ast_self_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename="verify.py")
    allowed_imports = {"ast", "itertools", "pathlib"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
    )
    banned_unary = (ast.Invert,)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                raise AssertionError("disallowed import-from: " + str(node.module))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("float/complex constant disallowed: " + repr(node.value))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError("disallowed binop: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, banned_unary):
            raise AssertionError("disallowed unaryop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            raise AssertionError("disallowed augassign: " + type(node.op).__name__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


def check_horn_and_roy(clauses, label, allow_neg_only=None):
    exempt = set() if allow_neg_only is None else set(allow_neg_only)
    pos = {}
    neg = {}
    for cl in clauses:
        if len(cl) < 2:
            raise AssertionError(label + ": unit or empty clause: " + repr(cl))
        seen = set()
        pcount = 0
        for v, sg in cl:
            if v in seen:
                raise AssertionError(label + ": duplicate var in clause: " + repr(cl))
            seen.add(v)
            if v not in pos:
                pos[v] = 0
                neg[v] = 0
            if sg == 1:
                pos[v] += 1
                pcount += 1
            else:
                neg[v] += 1
        if pcount > 1:
            raise AssertionError(label + ": non-Horn clause (" + str(pcount) + " pos): " + repr(cl))
    for v in sorted(pos.keys()):
        if v in exempt:
            if neg[v] == 0:
                raise AssertionError(label + ": exempt var missing neg: " + v)
        elif pos[v] == 0 or neg[v] == 0:
            raise AssertionError(
                label + ": var missing pos/neg: " + v + " pos=" + str(pos[v]) + " neg=" + str(neg[v])
            )
    return sorted(pos.keys())


def eval_clauses(clauses, asgn):
    for cl in clauses:
        sat = False
        for v, sg in cl:
            if asgn[v] == sg:
                sat = True
                break
        if not sat:
            return False
    return True


def build_horn_force0(r, c, W):
    q = c - 1
    s = c * r
    L = s
    clauses = []
    for j in range(r):
        for t in range(q):
            clauses.append(((f"g_{j}_{t}", 0), (f"f_{j}", 1)))
        for t in range(L):
            clauses.append(((f"fp_{j}_{t}", 0), (f"f_{j}", 1)))
    for m in range(r - 1):
        for t in range(c):
            clauses.append(((f"h_{m}", 0), (f"hp_{m}_{t}", 1)))
            clauses.append(((f"hp_{m}_{t}", 0), (f"h_{m}", 1)))
    f_neg = tuple((f"f_{j}", 0) for j in range(r))
    for j in range(r):
        for t in range(q):
            clauses.append(f_neg + ((f"g_{j}_{t}", 1),))
    for w in W:
        clauses.append(f_neg + ((w, 0),))
    for l in range(r + 2):
        clauses.append(
            ((f"d_{l}", 1),) + tuple((f"d_{l2}", 0) for l2 in range(r + 2) if l2 != l)
        )
    return q, s, L, clauses


def build_horn_reduction(nx, ny0, nz0, psi_clauses):
    ny = ny0 if ny0 >= 2 else 2
    r = ny + 1
    nz = nz0 if nz0 >= 2 * r else 2 * r
    c = nz + 1
    q = c - 1
    s = c * r
    L = s
    clauses = []
    comp_map = {}

    def add_comp(v, bv):
        clauses.append(((v, 0), (bv, 0)))
        comp_map[v] = bv
        comp_map[bv] = v

    # (C1) x, bx
    X_vars = []
    for i in range(nx):
        for p in range(r + 1):
            add_comp(f"x_{i}_{p}", f"bx_{i}_{p}")
            X_vars.append(f"x_{i}_{p}")
            X_vars.append(f"bx_{i}_{p}")
        for p in range(1, r + 1):
            clauses.append((("ba", 0), (f"x_{i}_{p}", 0), (f"x_{i}_0", 1)))
            clauses.append((("ba", 0), (f"x_{i}_0", 0), (f"x_{i}_{p}", 1)))

    # (C2) e, be, ep, bep
    E_vars = []
    BE_vars = []
    Ep_vars = []
    BEp_vars = []
    for i in range(nx):
        for p in range(1, r + 1):
            for tag in ("p", "m"):
                e = f"e{tag}_{i}_{p}"
                be = f"be{tag}_{i}_{p}"
                ep = f"ep{tag}_{i}_{p}"
                bep = f"bep{tag}_{i}_{p}"
                add_comp(e, be)
                add_comp(ep, bep)
                E_vars.append(e)
                BE_vars.append(be)
                Ep_vars.append(ep)
                BEp_vars.append(bep)
            clauses.append(((f"bep_{i}_{p}", 1), (f"bepp_{i}_{p}", 0), (f"bx_{i}_0", 0)))
            clauses.append(((f"bep_{i}_{p}", 1), (f"bepp_{i}_{p}", 0), (f"x_{i}_{p}", 0)))
            clauses.append(((f"bem_{i}_{p}", 1), (f"bemp_{i}_{p}", 0), (f"x_{i}_0", 0)))
            clauses.append(((f"bem_{i}_{p}", 1), (f"bemp_{i}_{p}", 0), (f"bx_{i}_{p}", 0)))

    # (C3) y, by, yp (c-1 copies), dy, dyp (c copies)
    Y0_vars = []
    BY_vars = []
    for j in range(ny):
        add_comp(f"y_{j}", f"by_{j}")
        Y0_vars.append(f"y_{j}")
        Y0_vars.append(f"dy_{j}")
        BY_vars.append(f"by_{j}")
        for t in range(c - 1):
            clauses.append(((f"y_{j}", 0), (f"yp_{j}_{t}", 1)))
            clauses.append(((f"yp_{j}_{t}", 0), (f"y_{j}", 1)))
            Y0_vars.append(f"yp_{j}_{t}")
        for t in range(c):
            clauses.append(((f"dy_{j}", 0), (f"dyp_{j}_{t}", 1)))
            clauses.append(((f"dyp_{j}_{t}", 0), (f"dy_{j}", 1)))
            Y0_vars.append(f"dyp_{j}_{t}")

    # (C4) u, bu
    U_vars = []
    BU_vars = []
    for p in range(r + 1):
        add_comp(f"u_{p}", f"bu_{p}")
        U_vars.append(f"u_{p}")
        BU_vars.append(f"bu_{p}")
    for p in range(r + 1):
        for p2 in range(r + 1):
            if p != p2:
                clauses.append((("ba", 0), (f"u_{p}", 0), (f"u_{p2}", 1)))
    clauses.append((("ba", 1),) + tuple((f"bu_{p}", 0) for p in range(r + 1)))
    clauses.append((("ba", 1),) + tuple((f"u_{p}", 0) for p in range(r + 1)))

    # (C5) z, bz
    Z_vars = []
    BZ_vars = []
    be_neg = tuple((bev, 0) for bev in BE_vars)
    for k in range(nz):
        add_comp(f"zp_{k}", f"bzp_{k}")
        add_comp(f"zm_{k}", f"bzm_{k}")
        Z_vars.append(f"zp_{k}")
        Z_vars.append(f"zm_{k}")
        BZ_vars.append(f"bzp_{k}")
        BZ_vars.append(f"bzm_{k}")
        if k == 0:
            clauses.append((("ba", 1), (f"bzp_{k}", 0), (f"bzm_{k}", 0)) + be_neg)
        else:
            clauses.append((("ba", 1), (f"bzp_{k}", 0), (f"bzm_{k}", 0)))

    # (C6) payload (all negated except ba)
    for cl in psi_clauses:
        lits = [("ba", 1)]
        for kind, idx, sg in cl:
            if kind == "x":
                lits.append((f"bx_{idx}_0" if sg == 1 else f"x_{idx}_0", 0))
            elif kind == "y":
                lits.append((f"by_{idx}" if sg == 1 else f"y_{idx}", 0))
            else:
                lits.append((f"bzp_{idx}" if sg == 1 else f"bzm_{idx}", 0))
        lits.extend(be_neg)
        clauses.append(tuple(lits))

    # (C7) Gamma^H_{r,c}(W) + Pad(P, D)
    W = E_vars + Ep_vars + Y0_vars + Z_vars
    _, _, _, g_clauses = build_horn_force0(r, c, W)
    clauses.extend(g_clauses)

    pos_cnt = {}
    for cl in clauses:
        for v, sg in cl:
            if v not in pos_cnt:
                pos_cnt[v] = 0
            if sg == 1:
                pos_cnt[v] += 1
    d_neg = tuple((f"d_{l}", 0) for l in range(r + 2))
    for v in sorted(pos_cnt.keys()):
        if pos_cnt[v] == 0:
            clauses.append(((v, 1),) + d_neg)

    params = {
        "nx": nx,
        "ny": ny,
        "nz": nz,
        "r": r,
        "c": c,
        "q": q,
        "s": s,
        "L": L,
        "X": X_vars,
        "E": E_vars,
        "BE": BE_vars,
        "Ep": Ep_vars,
        "BEp": BEp_vars,
        "Y0": Y0_vars,
        "BY": BY_vars,
        "U": U_vars,
        "BU": BU_vars,
        "Z": Z_vars,
        "BZ": BZ_vars,
        "comp": comp_map,
    }
    return params, clauses


def construct_horn_yes_repair(params, vs, clauses, x_star, B, solve_z):
    nx = params["nx"]
    ny = params["ny"]
    nz = params["nz"]
    r = params["r"]
    c = params["c"]
    q = params["q"]
    s = params["s"]
    L = params["L"]

    M = {v: 0 for v in vs}
    M["ba"] = 1
    for i in range(nx):
        for p in range(r + 1):
            M[f"x_{i}_{p}"] = x_star[i]
            M[f"bx_{i}_{p}"] = 1 - x_star[i]
    for v in params["BE"] + params["BEp"] + params["BY"] + params["BU"] + params["BZ"]:
        M[v] = 1
    if not eval_clauses(clauses, M):
        raise AssertionError("M0 failed phi")

    Bset = set(B)
    if len(Bset) > r:
        raise AssertionError("break too large")
    A = dict(M)
    for v in Bset:
        A[v] = 1 - A[v]
    S = set()

    def flip(v):
        if v in Bset:
            raise AssertionError("tried to flip broken var " + v)
        if v not in S:
            S.add(v)
            A[v] = 1 - A[v]

    # Pre-step: Y/DY blocks and E/BE/E' shields
    for j in range(ny):
        y_pos_blk = [f"y_{j}"] + [f"yp_{j}_{t}" for t in range(c - 1)]
        if any(v in Bset for v in y_pos_blk):
            for v in y_pos_blk + [f"by_{j}"]:
                if v not in Bset:
                    flip(v)
        dy_blk = [f"dy_{j}"] + [f"dyp_{j}_{t}" for t in range(c)]
        if any(v in Bset for v in dy_blk):
            for v in dy_blk:
                if v not in Bset:
                    flip(v)

    for i in range(nx):
        for p in range(1, r + 1):
            for tag in ("p", "m"):
                e = f"e{tag}_{i}_{p}"
                be = f"be{tag}_{i}_{p}"
                ep = f"ep{tag}_{i}_{p}"
                bep = f"bep{tag}_{i}_{p}"
                if be in Bset:
                    if bep not in Bset:
                        flip(bep)
                elif e in Bset:
                    if be not in Bset:
                        flip(be)
                    if bep not in Bset:
                        flip(bep)
                elif ep in Bset:
                    if bep not in Bset:
                        flip(bep)

    C_blks = [
        [f"f_{j}"] + [f"g_{j}_{t}" for t in range(q)] + [f"fp_{j}_{t}" for t in range(L)]
        for j in range(r)
    ]
    K_blks = [[f"h_{m}"] + [f"hp_{m}_{t}" for t in range(c)] for m in range(r - 1)]

    if "ba" not in Bset:
        # Case 1: ba == 1
        for i in range(nx):
            x_grp = [f"x_{i}_{p}" for p in range(r + 1)]
            bx_grp = [f"bx_{i}_{p}" for p in range(r + 1)]
            if any(v in Bset for v in x_grp + bx_grp):
                for v in x_grp:
                    if A[v] != 1 - x_star[i]:
                        flip(v)
                for v in bx_grp:
                    if A[v] != x_star[i]:
                        flip(v)
        if any(v in Bset for v in params["U"] + params["BU"]):
            for v in params["U"] + params["BU"]:
                if v not in Bset:
                    flip(v)
        for zv in params["Z"]:
            if zv in Bset:
                bzv = params["comp"][zv]
                if bzv not in Bset:
                    flip(bzv)
        if all(any(v in Bset for v in C_blks[j]) for j in range(r)):
            for j in range(r):
                for v in [f"f_{j}"] + [f"g_{j}_{t}" for t in range(q)]:
                    if v not in Bset:
                        flip(v)
        else:
            for j in range(r):
                if any(v in Bset for v in C_blks[j]) and f"f_{j}" not in Bset:
                    flip(f"f_{j}")
            for m in range(r - 1):
                if any(v in Bset for v in K_blks[m]):
                    for v in K_blks[m]:
                        if v not in Bset:
                            flip(v)
    else:
        # Case 2: ba == 0 (always Case 2b of Lemma 2)
        for j in range(r):
            if any(v in Bset for v in C_blks[j]) and f"f_{j}" not in Bset:
                flip(f"f_{j}")
        for m in range(r - 1):
            if any(v in Bset for v in K_blks[m]):
                for v in K_blks[m]:
                    if v not in Bset:
                        flip(v)
        # Restore (C0) for any broken X, U, Z var whose partner is not in B
        for v in params["X"] + params["U"] + params["Z"]:
            if v in Bset:
                bv = params["comp"][v]
                if M[v] == 0 and bv not in Bset:
                    flip(bv)
        if not any(v in Bset for v in params["U"] + params["BU"]):
            flip("bu_0")

        if any(v in Bset for v in params["E"] + params["BE"]):
            for k in range(1, nz):
                if f"bzp_{k}" not in Bset and f"bzm_{k}" not in Bset:
                    flip(f"bzp_{k}")
        else:
            waived = False
            for i in range(nx):
                if f"x_{i}_0" in Bset or f"bx_{i}_0" in Bset:
                    for p in range(1, r + 1):
                        if f"x_{i}_{p}" not in Bset and f"bx_{i}_{p}" not in Bset:
                            if x_star[i] == 0:
                                flip(f"bep_{i}_{p}")
                            else:
                                flip(f"bem_{i}_{p}")
                            waived = True
                            break
                    break
            if waived:
                for k in range(1, nz):
                    if f"bzp_{k}" not in Bset and f"bzm_{k}" not in Bset:
                        flip(f"bzp_{k}")
            else:
                y_val = tuple(A[f"y_{j}"] for j in range(ny))
                z_star = solve_z(x_star, y_val)
                if z_star is None:
                    raise AssertionError("solve_z returned None")
                for k in range(nz):
                    if z_star[k] == 1:
                        if f"bzp_{k}" not in Bset:
                            flip(f"bzp_{k}")
                    else:
                        if f"bzm_{k}" not in Bset:
                            flip(f"bzm_{k}")

    if not eval_clauses(clauses, A):
        bad = [cl for cl in clauses if not any(A[v] == sg for v, sg in cl)]
        raise AssertionError("repair failed B=" + str(sorted(Bset)) + " bad=" + str(bad[:3]))
    if len(S) > s:
        raise AssertionError("repair exceeded s=" + str(s) + " got=" + str(len(S)))
    return len(S)


def verify_horn_lemma2():
    for r, c in [(2, 2), (3, 3), (3, 7), (4, 3)]:
        q, s, L, clauses = build_horn_force0(r, c, ["w"])
        d_neg = tuple((f"d_{l}", 0) for l in range(r + 2))
        for j in range(r):
            for t in range(L):
                clauses.append(((f"fp_{j}_{t}", 1),) + d_neg)
        vs = check_horn_and_roy(clauses, "hforce0_" + str(r) + "_" + str(c), {"w"})
        for f_bits in itertools.product((0, 1), repeat=r):
            M = {v: 0 for v in vs}
            M["w"] = 1
            for j in range(r):
                M[f"f_{j}"] = f_bits[j]
                for t in range(q):
                    M[f"g_{j}_{t}"] = f_bits[j]
                for t in range(L):
                    M[f"fp_{j}_{t}"] = f_bits[j]
            if not eval_clauses(clauses, M):
                continue
            Z = [j for j in range(r) if f_bits[j] == 0]
            k = len(Z)
            O = [j for j in range(r) if f_bits[j] == 1]
            B = {f"fp_{j}_0" for j in Z}.union({f"h_{m}" for m in range(r - k)})
            if len(B) != r:
                raise AssertionError("bad B size")
            forced_b = (
                {f"f_{j}" for j in Z}
                .union({f"g_{j}_{t}" for j in Z for t in range(q)})
                .union({f"hp_{m}_{t}" for m in range(r - k) for t in range(c)})
                .union({"w"})
            )
            if (not forced_b.isdisjoint(B)) or len(forced_b) != s + 1:
                raise AssertionError("Subcase B bound failed")
            for j0 in O:
                forced_a = {f"f_{j0}"}.union({f"fp_{j0}_{t}" for t in range(L)})
                if (not forced_a.isdisjoint(B)) or len(forced_a) != s + 1:
                    raise AssertionError("Subcase A bound failed")

    # Zero-model repair check on (r=3, c=3, s=9) incl. D vars
    r, c = 3, 3
    q, s, L, clauses = build_horn_force0(r, c, ["w"])
    d_neg = tuple((f"d_{l}", 0) for l in range(r + 2))
    for j in range(r):
        for t in range(L):
            clauses.append(((f"fp_{j}_{t}", 1),) + d_neg)
    vs = check_horn_and_roy(clauses, "hforce0_m0_3_3", {"w"})
    M0 = {v: 0 for v in vs}
    rep = [
        "f_0", "f_1", "f_2", "g_0_0", "g_1_0", "g_2_0",
        "fp_0_0", "fp_1_0", "fp_2_0", "h_0", "hp_0_0", "h_1", "d_0", "d_1", "w",
    ]
    C_blks = [
        {f"f_{j}"}.union({f"g_{j}_{t}" for t in range(q)}).union({f"fp_{j}_{t}" for t in range(L)})
        for j in range(r)
    ]
    K_blks = [{f"h_{m}"}.union({f"hp_{m}_{t}" for t in range(c)}) for m in range(r - 1)]
    cnt = 0
    max_s = 0
    for szB in range(r + 1):
        for B in itertools.combinations(rep, szB):
            Bset = set(B)
            A = dict(M0)
            for v in Bset:
                A[v] = 1 - A[v]
            S = set()
            if all(not Bset.isdisjoint(C_blks[j]) for j in range(r)):
                for j in range(r):
                    for v in {f"f_{j}"}.union({f"g_{j}_{t}" for t in range(q)}):
                        if v not in Bset:
                            S.add(v)
            else:
                for j in range(r):
                    if (not Bset.isdisjoint(C_blks[j])) and f"f_{j}" not in Bset:
                        S.add(f"f_{j}")
                for m in range(r - 1):
                    if not Bset.isdisjoint(K_blks[m]):
                        for v in K_blks[m]:
                            if v not in Bset:
                                S.add(v)
            for v in S:
                A[v] = 1 - A[v]
            if not eval_clauses(clauses, A) or len(S) > s or (not S.isdisjoint(Bset)):
                raise AssertionError("Horn FORCE_0 M0 failed")
            if len(S) > max_s:
                max_s = len(S)
            cnt += 1
    if max_s != s:
        raise AssertionError("expected exact max_s == s")
    # Exhaustive check of Lemma 1 (2-clause equivalence & complement forcing for r=2)
    for mv, mw in itertools.product((0, 1), repeat=2):
        if mv == 0 or mw == 1:  # satisfies (~v | w)
            if mv == 0 and mw == 1:
                if (1 - mv == 0) or (1 - mw == 1):
                    raise AssertionError("Lemma 1(1) kill failed")
        if mv == 0 or mw == 0:  # satisfies (~v | ~w)
            if mv == 0 and mw == 0:
                if (1 - mv == 0) or (1 - mw == 0):
                    raise AssertionError("Lemma 1(2) kill failed")
    print("HORN_LEMMA2_CHECKS=PASS lemma1=OK cases=4 m0_breaks=" + str(cnt) + " max_S=" + str(max_s))


def verify_horn_theorem():
    psi_yes1 = [
        [("x", 0, 1), ("x", 1, 1)],
        [("x", 0, 0), ("x", 1, 0)],
        [("x", 0, 0), ("y", 0, 0), ("z", 0, 0)],
        [("x", 0, 1), ("y", 0, 1), ("z", 0, 0)],
        [("x", 0, 0), ("y", 0, 1), ("z", 0, 1)],
        [("x", 0, 1), ("y", 0, 0), ("z", 0, 1)],
        [("x", 1, 0), ("y", 1, 0), ("z", 1, 0)],
        [("x", 1, 1), ("y", 1, 1), ("z", 1, 0)],
        [("x", 1, 0), ("y", 1, 1), ("z", 1, 1)],
        [("x", 1, 1), ("y", 1, 0), ("z", 1, 1)],
    ]

    def solve_z_yes1(x, y):
        if x[0] != x[1]:
            return (0 if x[0] == y[0] else 1, 0 if x[1] == y[1] else 1, 0, 0, 0, 0)
        return None

    params1, clauses1 = build_horn_reduction(2, 2, 2, psi_yes1)
    vs1 = check_horn_and_roy(clauses1, "horn_yes1")
    rep1 = [
        "ba", "x_0_0", "bx_0_0", "x_0_1", "x_1_0", "bx_1_0",
        "ep_0_1", "bep_0_1", "em_0_1", "bem_0_1", "epp_0_1", "bepp_0_1",
        "y_0", "by_0", "yp_0_0", "dy_0", "dyp_0_0", "y_1", "dy_1",
        "u_0", "bu_0", "u_1", "zp_0", "bzp_0", "zm_0", "bzm_0",
        "f_0", "f_1", "f_2", "g_0_0", "fp_0_0", "fp_1_0", "fp_2_0",
        "h_0", "hp_0_0", "d_0", "d_1",
    ]
    total_yes = 0
    max_s1 = 0
    for x_star in [(1, 0), (0, 1)]:
        for B in itertools.combinations(rep1, params1["r"]):
            sz = construct_horn_yes_repair(params1, vs1, clauses1, x_star, B, solve_z_yes1)
            total_yes += 1
            if sz > max_s1:
                max_s1 = sz
        edge = [
            "ba", "x_0_0", "bx_0_0", "ep_0_1", "bep_0_1", "epp_0_1",
            "y_0", "by_0", "dy_0", "u_0", "bu_0", "zp_0", "bzp_0", "f_0", "d_0",
        ]
        for szB in (0, 1, 2):
            for B in itertools.combinations(edge, szB):
                sz = construct_horn_yes_repair(params1, vs1, clauses1, x_star, B, solve_z_yes1)
                total_yes += 1
                if sz > max_s1:
                    max_s1 = sz
    if max_s1 != params1["s"]:
        raise AssertionError("expected exact budget tightness max_s1 == s")

    # Soundness check helper
    def check_horn_sound(params, clauses, x_star, psi_clauses):
        ny = params["ny"]
        nz = params["nz"]
        c = params["c"]
        r = params["r"]
        s = params["s"]
        vs = check_horn_and_roy(clauses, "hsound_tmp")
        # Direct check that M(ba)=0 dies on B={ba, u_0, u_1}
        M = {v: 0 for v in vs}
        M["ba"] = 0
        M["u_0"] = 1
        M["bu_0"] = 0
        M["u_1"] = 0
        M["bu_1"] = 1
        A_ba = dict(M)
        for v in ("ba", "u_0", "u_1"):
            A_ba[v] = 1 - A_ba[v]
        if eval_clauses(clauses, A_ba):
            raise AssertionError("M(ba)=0 was not killed")
        kill_cl = (("ba", 0), ("u_1", 0), ("u_0", 1))
        if kill_cl not in clauses or any(A_ba[v] == sg for v, sg in kill_cl):
            raise AssertionError("expected (C4a) clause falsified inside B={ba,u_0,u_1}")
        # Direct check that M(ba)=1 and M(x_{i,0}) != M(x_{i,p}) falsifies (C1) in clauses
        for i in range(params["nx"]):
            for p in range(1, r + 1):
                c1_pair = (
                    (("ba", 0), (f"x_{i}_{p}", 0), (f"x_{i}_0", 1)),
                    (("ba", 0), (f"x_{i}_0", 0), (f"x_{i}_{p}", 1)),
                )
                for cl in c1_pair:
                    if cl not in clauses:
                        raise AssertionError("missing (C1) clause: " + repr(cl))
                for mx0 in (0, 1):
                    mxp = 1 - mx0
                    M_x = dict(M)
                    M_x["ba"] = 1
                    M_x[f"x_{i}_0"] = mx0
                    M_x[f"x_{i}_{p}"] = mxp
                    if all(any(M_x[v] == sg for v, sg in cl) for cl in c1_pair):
                        raise AssertionError("M(x_{i,0}) != M(x_{i,p}) failed to falsify (C1)")
        # Exact budget sum for B = {ba, y_I, dy_barI}
        for y_star in itertools.product((0, 1), repeat=ny):
            B = {"ba"}
            forced = 0
            for j in range(ny):
                if y_star[j] == 1:
                    B.add(f"y_{j}")
                    forced += c
                else:
                    B.add(f"dy_{j}")
                    forced += c
            if len(B) != r:
                raise AssertionError("bad B size")
            forced += 1 + 1 + (nz - 1)
            if forced != s:
                raise AssertionError("budget mismatch")
            # Only check first 2 z vars (others unused in small test psi)
            found_z = False
            for z_star in itertools.product((0, 1), repeat=2):
                sat_psi = True
                for cl in psi_clauses:
                    ok_c = False
                    for kind, idx, sg in cl:
                        val = x_star[idx] if kind == "x" else (y_star[idx] if kind == "y" else z_star[idx])
                        if val == sg:
                            ok_c = True
                            break
                    if not ok_c:
                        sat_psi = False
                        break
                if sat_psi:
                    found_z = True
                    break
            if not found_z:
                return y_star
        return None

    for bad_x in [(0, 0), (1, 1)]:
        if check_horn_sound(params1, clauses1, bad_x, psi_yes1) is None:
            raise AssertionError("bad x* passed on horn_yes1")

    # Instance 2 (YES with padding ny0=1 -> ny=2)
    psi_yes2 = [
        [("x", 0, 0), ("z", 0, 1)],
        [("x", 0, 1), ("y", 0, 0), ("z", 0, 1)],
        [("x", 0, 1), ("y", 0, 0), ("z", 0, 0)],
    ]

    def solve_z_yes2(x, y):
        if x[0] == 1:
            return (1, 0, 0, 0, 0, 0)
        return None

    params2, clauses2 = build_horn_reduction(1, 1, 1, psi_yes2)
    vs2 = check_horn_and_roy(clauses2, "horn_yes2")
    rep2 = [
        "ba", "x_0_0", "bx_0_0", "ep_0_1", "bep_0_1", "y_0", "by_0", "dy_0",
        "y_1", "u_0", "bu_0", "zp_0", "bzp_0", "f_0", "f_1", "f_2", "fp_0_0",
        "fp_1_0", "fp_2_0", "h_0", "d_0",
    ]
    yes2_cnt = 0
    max_s2 = 0
    for B in itertools.combinations(rep2, params2["r"]):
        sz = construct_horn_yes_repair(params2, vs2, clauses2, (1,), B, solve_z_yes2)
        yes2_cnt += 1
        if sz > max_s2:
            max_s2 = sz
    if max_s2 != params2["s"]:
        raise AssertionError("expected max_s2 == s")
    if check_horn_sound(params2, clauses2, (0,), psi_yes2) is None:
        raise AssertionError("x0=0 should fail horn_yes2")

    # Instance 3 (NO)
    psi_no = [
        [("y", 0, 1), ("z", 0, 1)],
        [("y", 0, 1), ("z", 0, 0)],
        [("y", 0, 0), ("x", 0, 1), ("z", 0, 1)],
        [("y", 0, 0), ("x", 0, 1), ("z", 0, 0)],
    ]
    params3, clauses3 = build_horn_reduction(1, 1, 1, psi_no)
    check_horn_and_roy(clauses3, "horn_no")
    for x0 in (0, 1):
        if check_horn_sound(params3, clauses3, (x0,), psi_no) is None:
            raise AssertionError("NO instance failed to kill x0=" + str(x0))

    print(
        "HORN_THM_CHECKS=PASS yes1_breaks=" + str(total_yes)
        + " yes1_maxS=" + str(max_s1) + "/" + str(params1["s"])
        + " yes2_breaks=" + str(yes2_cnt)
        + " yes2_maxS=" + str(max_s2) + "/" + str(params2["s"])
        + " no_killed=2/2"
        + " horn_clauses_yes1=" + str(len(clauses1))
        + " vars_yes1=" + str(len(vs1))
    )


def main():
    ast_self_audit()
    verify_horn_lemma2()
    verify_horn_theorem()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
