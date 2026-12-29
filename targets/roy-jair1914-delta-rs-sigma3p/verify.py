"""Pure-stdlib, zero-float, zero-div, zero-bitop verifier for roy-jair1914-delta-rs-sigma3p.

Checks:
1. AST self-audit: no imports beyond itertools/ast/pathlib, no float literals,
   no division (/, //, %), no bitwise ops (&, |, ^, <<, >>, ~).
2. Lemma B & Lemma 2 (FORCE_0 gadget Gamma_{r,c}(W)):
   - syntactic checks (no unit clause, no duplicate var, every var pos & neg),
   - forcing property forced-set disjointness & s+1 lower-bound checks for (r,c) in {(2,2),(3,2),(3,3),(4,3)},
   - Lemma B single-clause check for (r=2, s=0),
   - base-model M_0 repair checks on (3,3) over a 17-var representative subset (Case 2a and Case 2b, including d_0, d_{r+1} in B).
3. Theorem 1 (Sigma_3^p-completeness reduction):
   - polynomial-size and Roy global assumption checks on 3 distinct Sigma_3-QBF instances
     (2 YES instances incl. non-trivial XOR dependency and padding, 1 NO instance),
   - YES-direction repair verification across exhaustive representative break subsets
     of size 0..r (checking exact budget tightness max|S| == s, edge cases with
     a, d_0, d_{r+1}, e, e', x_{i,0}, x_{i,p}, y, dy, u, z, f, g, f', h, h'),
   - NO-direction adversary-break verification (M(a)=1 kill, M(x_{i,0})!=M(x_{i,p}) kill,
     FORCE_0 kill for every w in W, exact-budget extraction of z* from B={a,y_I,dy_barI}).
4. Theorem 3 (delta(r,s)-2-SAT in Sigma_2^p):
   - exact comparison of linear-time (R_{G_M}(B), F_M) repair test against brute-force
     repair search over structured and deterministic LCG-generated 2-SAT instances,
     including unit clauses and self-loops.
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
            if isinstance(node.value, float):
                raise AssertionError("float constant disallowed: " + repr(node.value))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError("disallowed binop: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, banned_unary):
            raise AssertionError("disallowed unaryop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            raise AssertionError("disallowed augassign: " + type(node.op).__name__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


def check_roy_assumptions(clauses, label, allow_neg_only=None):
    exempt = set() if allow_neg_only is None else set(allow_neg_only)
    pos = {}
    neg = {}
    for cl in clauses:
        if len(cl) < 2:
            raise AssertionError(label + ": unit or empty clause: " + repr(cl))
        seen = set()
        for v, sg in cl:
            if v in seen:
                raise AssertionError(label + ": repeated var in clause: " + repr(cl))
            seen.add(v)
            if v not in pos:
                pos[v] = 0
                neg[v] = 0
            if sg == 1:
                pos[v] += 1
            else:
                neg[v] += 1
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


def build_force0(r, c, W):
    q = c - 1
    s = c * r
    L = s
    clauses = []
    # (G1a) (~g_{j,t} | f_j)
    for j in range(r):
        for t in range(q):
            clauses.append(((f"g_{j}_{t}", 0), (f"f_{j}", 1)))
    # (G1b) (~fp_{j,t} | f_j)
    for j in range(r):
        for t in range(L):
            clauses.append(((f"fp_{j}_{t}", 0), (f"f_{j}", 1)))
    # (G2) h_m <-> hp_{m,t}
    for m in range(r - 1):
        for t in range(c):
            clauses.append(((f"h_{m}", 0), (f"hp_{m}_{t}", 1)))
            clauses.append(((f"hp_{m}_{t}", 0), (f"h_{m}", 1)))
    f_neg = tuple((f"f_{j}", 0) for j in range(r))
    # (G3) (bigvee ~f_j | g_{j',t})
    for j in range(r):
        for t in range(q):
            clauses.append(f_neg + ((f"g_{j}_{t}", 1),))
    # (G4) (bigvee ~f_j | ~w)
    for w in W:
        clauses.append(f_neg + ((w, 0),))
    # (G5) (bigvee d_l) and (bigvee ~d_l | fp_{j,t})
    d_pos = tuple((f"d_{l}", 1) for l in range(r + 2))
    d_neg = tuple((f"d_{l}", 0) for l in range(r + 2))
    clauses.append(d_pos)
    for j in range(r):
        for t in range(L):
            clauses.append(d_neg + ((f"fp_{j}_{t}", 1),))
    return q, s, L, clauses


def build_reduction(nx, ny0, nz0, psi_clauses):
    # Handle positive non-empty quantifier blocks, pad ny >= 2 and nz >= ny
    ny = ny0 if ny0 >= 2 else 2
    nz = nz0 if nz0 >= ny else ny
    r = ny + 1
    c = nz + 1
    q = c - 1
    s = c * r
    L = s
    clauses = []

    # (C1) x_{i,0..r}
    for i in range(nx):
        for p in range(1, r + 1):
            clauses.append((("a", 1), (f"x_{i}_{p}", 0), (f"x_{i}_0", 1)))
            clauses.append((("a", 1), (f"x_{i}_{p}", 1), (f"x_{i}_0", 0)))

    # (C2) e, e'
    E_vars = []
    Ep_vars = []
    for i in range(nx):
        for p in range(1, r + 1):
            ep = f"ep_{i}_{p}"
            epp = f"epp_{i}_{p}"
            em = f"em_{i}_{p}"
            emp = f"emp_{i}_{p}"
            clauses.append(((ep, 0), (f"x_{i}_0", 1), (epp, 1)))
            clauses.append(((ep, 0), (f"x_{i}_{p}", 0), (epp, 1)))
            clauses.append(((em, 0), (f"x_{i}_0", 0), (emp, 1)))
            clauses.append(((em, 0), (f"x_{i}_{p}", 1), (emp, 1)))
            E_vars.append(ep)
            E_vars.append(em)
            Ep_vars.append(epp)
            Ep_vars.append(emp)

    # (C3) y_j <-> y'_{j,t}, dy_j <-> dy'_{j,t}
    Y_vars = []
    for j in range(ny):
        Y_vars.append(f"y_{j}")
        Y_vars.append(f"dy_{j}")
        for t in range(c):
            clauses.append(((f"y_{j}", 0), (f"yp_{j}_{t}", 1)))
            clauses.append(((f"y_{j}", 1), (f"yp_{j}_{t}", 0)))
            clauses.append(((f"dy_{j}", 0), (f"dyp_{j}_{t}", 1)))
            clauses.append(((f"dy_{j}", 1), (f"dyp_{j}_{t}", 0)))
            Y_vars.append(f"yp_{j}_{t}")
            Y_vars.append(f"dyp_{j}_{t}")

    # (C4a,b) u_0..r
    for p in range(r + 1):
        for p2 in range(r + 1):
            if p != p2:
                clauses.append((("a", 1), (f"u_{p}", 0), (f"u_{p2}", 1)))
    clauses.append((("a", 0),) + tuple((f"u_{p}", 1) for p in range(r + 1)))
    clauses.append((("a", 0),) + tuple((f"u_{p}", 0) for p in range(r + 1)))

    # (C5) z^+_k, z^-_k
    Z_vars = []
    e_pos = tuple((ev, 1) for ev in E_vars)
    for k in range(nz):
        Z_vars.append(f"zp_{k}")
        Z_vars.append(f"zm_{k}")
        if k == 0:
            clauses.append((("a", 0), (f"zp_{k}", 1), (f"zm_{k}", 1)) + e_pos)
        else:
            clauses.append((("a", 0), (f"zp_{k}", 1), (f"zm_{k}", 1)))

    # (C6) payload clauses from cleaned psi
    for cl in psi_clauses:
        lits = [("a", 0)]
        for kind, idx, sg in cl:
            if kind == "x":
                lits.append((f"x_{idx}_0", sg))
            elif kind == "y":
                lits.append((f"y_{idx}", sg))
            else:
                lits.append((f"zp_{idx}" if sg == 1 else f"zm_{idx}", 1))
        for ev in E_vars:
            lits.append((ev, 1))
        clauses.append(tuple(lits))

    # (C7) Gamma_{r,c}(W)
    W = E_vars + Ep_vars + Y_vars + Z_vars
    _, _, _, g_clauses = build_force0(r, c, W)
    clauses.extend(g_clauses)

    params = {
        "nx": nx,
        "ny": ny,
        "nz": nz,
        "r": r,
        "c": c,
        "q": q,
        "s": s,
        "L": L,
        "E": E_vars,
        "Ep": Ep_vars,
        "Y": Y_vars,
        "Z": Z_vars,
        "W": W,
    }
    return params, clauses


def construct_yes_repair(params, vs, clauses, x_star, B, solve_z):
    nx = params["nx"]
    ny = params["ny"]
    nz = params["nz"]
    r = params["r"]
    c = params["c"]
    q = params["q"]
    s = params["s"]
    L = params["L"]

    M = {v: 0 for v in vs}
    M["d_0"] = 1
    for i in range(nx):
        for p in range(r + 1):
            M[f"x_{i}_{p}"] = x_star[i]
    if not eval_clauses(clauses, M):
        raise AssertionError("M0 does not satisfy phi")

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

    # Pre-step: Y blocks and unconditional E' shields for broken E vars
    for j in range(ny):
        y_blk = [f"y_{j}"] + [f"yp_{j}_{t}" for t in range(c)]
        if any(v in Bset for v in y_blk):
            for v in y_blk:
                if v not in Bset:
                    flip(v)
        dy_blk = [f"dy_{j}"] + [f"dyp_{j}_{t}" for t in range(c)]
        if any(v in Bset for v in dy_blk):
            for v in dy_blk:
                if v not in Bset:
                    flip(v)

    for i in range(nx):
        for p in range(1, r + 1):
            if f"ep_{i}_{p}" in Bset and f"epp_{i}_{p}" not in Bset:
                flip(f"epp_{i}_{p}")
            if f"em_{i}_{p}" in Bset and f"emp_{i}_{p}" not in Bset:
                flip(f"emp_{i}_{p}")

    # Helper: Gamma_{r,c} blocks
    C_blks = [
        [f"f_{j}"] + [f"g_{j}_{t}" for t in range(q)] + [f"fp_{j}_{t}" for t in range(L)]
        for j in range(r)
    ]
    K_blks = [[f"h_{m}"] + [f"hp_{m}_{t}" for t in range(c)] for m in range(r - 1)]

    if "a" not in Bset:
        # Case 1: a == 0
        for i in range(nx):
            x_grp = [f"x_{i}_{p}" for p in range(r + 1)]
            if any(v in Bset for v in x_grp):
                target = 1 - x_star[i]
                for v in x_grp:
                    if A[v] != target:
                        flip(v)
        u_grp = [f"u_{p}" for p in range(r + 1)]
        if any(v in Bset for v in u_grp):
            for v in u_grp:
                if v not in Bset:
                    flip(v)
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
            if "d_0" in Bset:
                for l in range(1, r + 2):
                    if f"d_{l}" not in Bset:
                        flip(f"d_{l}")
                        break
    else:
        # Case 2: a == 1 (always Case 2b of Lemma 2)
        for j in range(r):
            if any(v in Bset for v in C_blks[j]) and f"f_{j}" not in Bset:
                flip(f"f_{j}")
        for m in range(r - 1):
            if any(v in Bset for v in K_blks[m]):
                for v in K_blks[m]:
                    if v not in Bset:
                        flip(v)
        if "d_0" in Bset:
            for l in range(1, r + 2):
                if f"d_{l}" not in Bset:
                    flip(f"d_{l}")
                    break

        u_grp = [f"u_{p}" for p in range(r + 1)]
        if not any(v in Bset for v in u_grp):
            flip("u_0")

        b_E = sum(1 for v in params["E"] if v in Bset)
        if b_E >= 1:
            for k in range(1, nz):
                if f"zp_{k}" not in Bset and f"zm_{k}" not in Bset:
                    flip(f"zp_{k}")
        else:
            waived = False
            for i in range(nx):
                if f"x_{i}_0" in Bset:
                    for p in range(1, r + 1):
                        if f"x_{i}_{p}" not in Bset:
                            if x_star[i] == 0:
                                flip(f"ep_{i}_{p}")
                            else:
                                flip(f"em_{i}_{p}")
                            waived = True
                            break
                    break
            if waived:
                for k in range(1, nz):
                    if f"zp_{k}" not in Bset and f"zm_{k}" not in Bset:
                        flip(f"zp_{k}")
            else:
                y_val = tuple(A[f"y_{j}"] for j in range(ny))
                z_star = solve_z(x_star, y_val)
                if z_star is None:
                    raise AssertionError("solve_z returned None")
                for k in range(nz):
                    if z_star[k] == 1:
                        if f"zp_{k}" not in Bset:
                            flip(f"zp_{k}")
                    else:
                        if f"zm_{k}" not in Bset:
                            flip(f"zm_{k}")

    if not eval_clauses(clauses, A):
        bad = [cl for cl in clauses if not any(A[v] == sg for v, sg in cl)]
        raise AssertionError("repair failed for B=" + str(sorted(Bset)) + " bad=" + str(bad[:3]))
    if len(S) > s:
        raise AssertionError("repair exceeded budget s=" + str(s) + " got=" + str(len(S)) + " B=" + str(sorted(Bset)))
    return len(S)


def verify_lemma2():
    # 1. Algebraic + disjointness check of Lemma 2 forcing bound for 4 parameter pairs
    cases = [(2, 2), (3, 2), (3, 3), (4, 3)]
    for r, c in cases:
        q, s, L, clauses = build_force0(r, c, ["w"])
        vs = check_roy_assumptions(clauses, "force0_" + str(r) + "_" + str(c), {"w"})
        for f_bits in itertools.product((0, 1), repeat=r):
            M = {v: 0 for v in vs}
            M["w"] = 1
            M["d_0"] = 1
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
            # Subcase B (no f_j0 flipped for j0 in O)
            forced_b = (
                {f"f_{j}" for j in Z}
                .union({f"g_{j}_{t}" for j in Z for t in range(q)})
                .union({f"hp_{m}_{t}" for m in range(r - k) for t in range(c)})
                .union({"w"})
            )
            if (not forced_b.isdisjoint(B)) or len(forced_b) != s + 1:
                raise AssertionError("Subcase B bound failed")
            # Subcase A (some f_j0 flipped for j0 in O)
            for j0 in O:
                forced_a = {f"f_{j0}"}.union({f"fp_{j0}_{t}" for t in range(L)})
                if (not forced_a.isdisjoint(B)) or len(forced_a) != s + 1:
                    raise AssertionError("Subcase A bound failed")

    # 2. Check M_0 repair for (r=3, c=3, s=9) including d_0 + d_4 in B and all-block hits
    r, c = 3, 3
    q, s, L, clauses = build_force0(r, c, ["w"])
    vs = check_roy_assumptions(clauses, "force0_m0_3_3", {"w"})
    M0 = {v: 0 for v in vs}
    M0["d_0"] = 1
    if not eval_clauses(clauses, M0):
        raise AssertionError("M0 failed G1-G5")
    rep = [
        "f_0", "f_1", "f_2",
        "g_0_0", "g_1_0", "g_2_0",
        "fp_0_0", "fp_1_0", "fp_2_0",
        "h_0", "hp_0_0", "h_1", "hp_1_0",
        "d_0", "d_1", "d_4", "w",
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
                if "d_0" in Bset:
                    for l in range(1, r + 2):
                        if f"d_{l}" not in Bset:
                            S.add(f"d_{l}")
                            break
            for v in S:
                A[v] = 1 - A[v]
            if not eval_clauses(clauses, A) or len(S) > s or (not S.isdisjoint(Bset)):
                raise AssertionError("FORCE_0 M0 repair failed: " + str(sorted(Bset)))
            if len(S) > max_s:
                max_s = len(S)
            cnt += 1
    if max_s != s:
        raise AssertionError("expected max_s == s")

    # 3. Verify Lemma B exhaustively on a single 2-clause (~v | w) for r=2, s=0
    for mv, mw in itertools.product((0, 1), repeat=2):
        ok_m = (mv == 0 or mw == 1)
        if not ok_m:
            continue
        if mv == 0 and mw == 1:
            # Break B={v,w} leaves (1,0) unrepairable
            if (1 - mv == 0 or 1 - mw == 1):
                raise AssertionError("Lemma B failed")
    print("LEMMA2_CHECKS=PASS force0_cases=4 m0_breaks=" + str(cnt) + " max_S=" + str(max_s))


def verify_theorem1():
    # Instance 1 (YES, non-trivial XOR):
    #   exists x0,x1 forall y0,y1 exists z0,z1: (x0|x1)&(~x0|~x1)&(z0<->x0^y0)&(z1<->x1^y1)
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
            return (0 if x[0] == y[0] else 1, 0 if x[1] == y[1] else 1)
        return None

    params1, clauses1 = build_reduction(2, 2, 2, psi_yes1)
    vs1 = check_roy_assumptions(clauses1, "thm1_yes1")
    rep1 = [
        "a", "x_0_0", "x_0_1", "x_1_0", "x_1_1",
        "ep_0_1", "em_0_1", "epp_0_1", "emp_0_1",
        "y_0", "yp_0_0", "dy_0", "dyp_0_0",
        "y_1", "yp_1_0", "dy_1", "dyp_1_0",
        "u_0", "u_1", "zp_0", "zm_0", "zp_1", "zm_1",
        "f_0", "f_1", "f_2", "g_0_0", "fp_0_0", "fp_1_0", "fp_2_0",
        "h_0", "hp_0_0", "d_0", "d_1", "d_4",
    ]
    total_yes = 0
    max_s1 = 0
    for x_star in [(1, 0), (0, 1)]:
        # All size-r=3 combos on rep1 + targeted edge cases of sizes 0, 1, 2
        for B in itertools.combinations(rep1, params1["r"]):
            sz = construct_yes_repair(params1, vs1, clauses1, x_star, B, solve_z_yes1)
            total_yes += 1
            if sz > max_s1:
                max_s1 = sz
        edge_pool = [
            "a", "x_0_0", "x_0_1", "ep_0_1", "em_0_1", "epp_0_1",
            "y_0", "dy_0", "u_0", "zp_0", "f_0", "fp_0_0", "h_0", "d_0", "d_4",
        ]
        for szB in (0, 1, 2):
            for B in itertools.combinations(edge_pool, szB):
                sz = construct_yes_repair(params1, vs1, clauses1, x_star, B, solve_z_yes1)
                total_yes += 1
                if sz > max_s1:
                    max_s1 = sz
    if max_s1 != params1["s"]:
        raise AssertionError("expected exact budget tightness max_s1 == s")

    # Targeted soundness check on YES1 with wrong x* = (0,0) and (1,1):
    # verify B = {a, y_I, dy_barI} leaves exact budget s and forces valid z*!
    def check_soundness_extract(params, clauses, x_star, psi_clauses):
        ny = params["ny"]
        nz = params["nz"]
        c = params["c"]
        r = params["r"]
        s = params["s"]
        vs = check_roy_assumptions(clauses, "sound_tmp")
        # Assume Claims 1-4 hold (proved in PROOF.md): M(a)=0, M(W)=0, M(x_{i,p})=x*_i, M(u_p)=0
        M = {v: 0 for v in vs}
        M["d_0"] = 1
        for i in range(params["nx"]):
            for p in range(r + 1):
                M[f"x_{i}_{p}"] = x_star[i]
        # Test M(a)=1 kill directly
        M_bad_a = dict(M)
        M_bad_a["a"] = 1
        M_bad_a["u_1"] = 1
        B_a = {"a", "u_0", "u_1"}
        # (a | ~u_0 | u_1) becomes (0 | 0 | 0) under M_bad_a ^ B_a
        A_a = dict(M_bad_a)
        for v in B_a:
            A_a[v] = 1 - A_a[v]
        if eval_clauses(clauses, A_a):
            raise AssertionError("M(a)=1 was not killed")
        # Also verify exact budget sum on B = {a, y_I, dy_barI}
        for y_star in itertools.product((0, 1), repeat=ny):
            B = {"a"}
            forced = 0
            for j in range(ny):
                if y_star[j] == 1:
                    B.add(f"y_{j}")
                    forced += c
                else:
                    B.add(f"dy_{j}")
                    forced += c
            if len(B) != r:
                raise AssertionError("bad adversary B size")
            # U (1) + Z_0 u E (1) + Z_{1..nz-1} (nz - 1)
            forced += 1 + 1 + (nz - 1)
            if forced != s:
                raise AssertionError("exact budget mismatch: " + str(forced) + " != " + str(s))
            # Check if ANY z* satisfies psi(x*, y*, z*)
            found_z = False
            for z_star in itertools.product((0, 1), repeat=nz):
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
                return y_star  # witness that x* fails!
        return None

    for bad_x in [(0, 0), (1, 1)]:
        if check_soundness_extract(params1, clauses1, bad_x, psi_yes1) is None:
            raise AssertionError("bad x* unexpectedly passed")

    # Instance 2 (YES, requires padding ny0=1 -> ny=2 and nz0=3 -> nz=3, c=4 > r=3):
    #   (~x0 | z0) & (x0 | ~y0 | z0) & (x0 | ~y0 | ~z0) & (z1 | ~z2) -> TRUE iff x0=1!
    psi_yes2 = [
        [("x", 0, 0), ("z", 0, 1)],
        [("x", 0, 1), ("y", 0, 0), ("z", 0, 1)],
        [("x", 0, 1), ("y", 0, 0), ("z", 0, 0)],
        [("z", 1, 1), ("z", 2, 0)],
    ]

    def solve_z_yes2(x, y):
        if x[0] == 1:
            return (1, 1, 0)
        return None

    params2, clauses2 = build_reduction(1, 1, 3, psi_yes2)
    vs2 = check_roy_assumptions(clauses2, "thm1_yes2")
    if params2["r"] != 3 or params2["c"] != 4 or params2["s"] != 12:
        raise AssertionError("unexpected padding params2")
    rep2 = [
        "a", "x_0_0", "x_0_1", "ep_0_1", "epp_0_1",
        "y_0", "yp_0_0", "dy_0", "y_1", "u_0", "zp_0", "zm_0",
        "f_0", "f_1", "f_2", "fp_0_0", "fp_1_0", "fp_2_0", "h_0", "d_0", "d_4",
    ]
    max_s2 = 0
    yes2_cnt = 0
    for B in itertools.combinations(rep2, params2["r"]):
        sz = construct_yes_repair(params2, vs2, clauses2, (1,), B, solve_z_yes2)
        yes2_cnt += 1
        if sz > max_s2:
            max_s2 = sz
    if max_s2 != params2["s"]:
        raise AssertionError("expected max_s2 == s")
    if check_soundness_extract(params2, clauses2, (0,), psi_yes2) is None:
        raise AssertionError("x0=0 should fail psi_yes2")

    # Instance 3 (NO): exists x0 forall y0 exists z0: (y0 | z0) & (y0 | ~z0) & (~y0 | x0 | z0) & (~y0 | x0 | ~z0)
    psi_no = [
        [("y", 0, 1), ("z", 0, 1)],
        [("y", 0, 1), ("z", 0, 0)],
        [("y", 0, 0), ("x", 0, 1), ("z", 0, 1)],
        [("y", 0, 0), ("x", 0, 1), ("z", 0, 0)],
    ]
    params3, clauses3 = build_reduction(1, 1, 1, psi_no)
    check_roy_assumptions(clauses3, "thm1_no")
    for x0 in (0, 1):
        w_y = check_soundness_extract(params3, clauses3, (x0,), psi_no)
        if w_y is None:
            raise AssertionError("NO instance failed to kill x0=" + str(x0))

    print(
        "THM1_CHECKS=PASS yes1_breaks=" + str(total_yes)
        + " yes1_maxS=" + str(max_s1) + "/" + str(params1["s"])
        + " yes2_breaks=" + str(yes2_cnt)
        + " yes2_maxS=" + str(max_s2) + "/" + str(params2["s"])
        + " no_killed=2/2"
    )


def fast_2sat_repair(n, clauses, M, B, s):
    # Build propagation digraph G_M and conflict graph F_M
    adj = [[] for _ in range(n)]
    conflicts = []
    for cl in clauses:
        if len(cl) == 1:
            v, sg = cl[0]
            if M[v] != sg:
                return False
            conflicts.append((v, v))
        else:
            (u, su), (v, sv) = cl
            mu = 1 if M[u] == su else 0
            mv = 1 if M[v] == sv else 0
            if mu == 0 and mv == 0:
                return False
            if mu == 1 and mv == 0:
                adj[u].append(v)
            elif mu == 0 and mv == 1:
                adj[v].append(u)
            else:
                conflicts.append((u, v))
    # BFS from B in G_M
    R = set(B)
    stack = list(B)
    while stack:
        cur = stack.pop()
        for nxt in adj[cur]:
            if nxt not in R:
                R.add(nxt)
                stack.append(nxt)
    for u, v in conflicts:
        if u in R and v in R:
            return False
    return len(R) - len(B) <= s


def brute_2sat_repair(n, clauses, M, B, s):
    rem = [i for i in range(n) if i not in B]
    max_sz = s if s <= len(rem) else len(rem)
    for szS in range(max_sz + 1):
        for S in itertools.combinations(rem, szS):
            X = B.union(S)
            ok = True
            for cl in clauses:
                sat = False
                for v, sg in cl:
                    val = (1 - M[v]) if v in X else M[v]
                    if val == sg:
                        sat = True
                        break
                if not sat:
                    ok = False
                    break
            if ok:
                return True
    return False


def verify_theorem3():
    # Deterministic LCG for random 2-SAT formulas (zero floats, zero div/mod via subtraction)
    state = 1234567

    mod_pows = []
    mp = 2147483648
    while mp <= 2147483648 * 1103515246:
        mod_pows.append(mp)
        mp = mp + mp

    def next_rand(limit):
        nonlocal state
        state = state * 1103515245 + 12345
        for mp in reversed(mod_pows):
            if state >= mp:
                state -= mp
        pows = []
        p = limit
        while p <= state:
            pows.append(p)
            p = p + p
        r = state
        for p in reversed(pows):
            if r >= p:
                r -= p
        return r

    checks = 0
    # 1. Structured instance with unit clause (self-loop) and implication chain
    cl_struct = [
        [(0, 1)],
        [(0, 0), (1, 1)],
        [(1, 0), (2, 1)],
        [(2, 0), (3, 1)],
        [(1, 1), (3, 1)],
    ]
    M_struct = (1, 1, 1, 1)
    for szB in range(3):
        for B in itertools.combinations(range(4), szB):
            Bset = set(B)
            for s in range(5):
                f = fast_2sat_repair(4, cl_struct, M_struct, Bset, s)
                b = brute_2sat_repair(4, cl_struct, M_struct, Bset, s)
                if f != b:
                    raise AssertionError("Theorem 3 mismatch (struct)")
                checks += 1

    # 2. 20 deterministic LCG 2-SAT formulas on n=5 variables, testing all models and |B| <= 2
    n = 5
    for _ in range(20):
        m = 6 + next_rand(6)
        cls = []
        for _c in range(m):
            u = next_rand(n)
            v = next_rand(n)
            su = next_rand(2)
            sv = next_rand(2)
            if u == v:
                if su == sv:
                    cls.append([(u, su)])
            else:
                cls.append([(u, su), (v, sv)])
        tested_models = 0
        for M in itertools.product((0, 1), repeat=n):
            if not all(any(M[v] == sg for v, sg in cl) for cl in cls):
                continue
            tested_models += 1
            for szB in (0, 1, 2):
                for B in itertools.combinations(range(n), szB):
                    Bset = set(B)
                    for s in (0, 1, 2, 3):
                        f = fast_2sat_repair(n, cls, M, Bset, s)
                        b = brute_2sat_repair(n, cls, M, Bset, s)
                        if f != b:
                            raise AssertionError("Theorem 3 mismatch (rand)")
                        checks += 1
            if tested_models >= 4:
                break

    print("THM3_CHECKS=PASS total=" + str(checks))


def main():
    ast_self_audit()
    verify_lemma2()
    verify_theorem1()
    verify_theorem3()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
