"""Exact zero-float verifier for Open Question A of arXiv:1307.6429v2.

Verifies the NP-hardness reduction from Positive 1-IN-3-SAT to finding a
rank-one basis/spanning set of a nonsingular rank-one generated matrix space
B_phi <= M(N, F) over every field F (arbitrary characteristic).
"""

import ast
import itertools
from pathlib import Path


def build_instance(k, clauses):
    """Build M0, rank-1 generators of H, forbidden set F, and index metadata."""
    assert k >= 1 and len(clauses) >= 1
    for a, b, c in clauses:
        assert 0 <= a < k and 0 <= b < k and 0 <= c < k
        assert len({a, b, c}) == 3

    s = len(clauses)
    P = k + s
    Q = k

    idx = 0
    r0 = idx; idx += 1
    rc = idx; idx += 1
    rT = [idx + t for t in range(2 * k)]; idx += 2 * k
    rbar = [idx + t for t in range(2 * k)]; idx += 2 * k
    rtilde = [idx + p for p in range(P)]; idx += P
    NR = idx

    idx = 0
    c0 = idx; idx += 1
    cc = idx; idx += 1
    cT = [idx + t for t in range(2 * k)]; idx += 2 * k
    cT2 = [idx + t for t in range(2 * k)]; idx += 2 * k
    chat = [idx + q for q in range(Q)]; idx += Q
    cdum = [idx + j for j in range(s)]; idx += s
    NC = idx

    assert NR == NC == 2 + 5 * k + s
    N = NR

    A = [{2 * i, 2 * i + 1} for i in range(k)] + [
        {2 * a, 2 * b, 2 * c} for (a, b, c) in clauses
    ]
    B = [{2 * i, 2 * i + 1} for i in range(k)]

    def zero_mat():
        return [[0] * N for _ in range(N)]

    def outer(u, v):
        return [[u[r] * v[c] for c in range(N)] for r in range(N)]

    M0 = zero_mat()
    M0[r0][c0] = 1
    M0[r0][cc] = 1
    M0[rc][c0] = 1
    M0[rc][cc] = 1
    for p in range(P):
        M0[rtilde[p]][cc] = 1
    for q in range(Q):
        M0[rc][chat[q]] = 1
    for t in range(2 * k):
        M0[rT[t]][cT[t]] = -1

    R_gens = []
    for t in range(2 * k):
        u = [0] * N
        v = [0] * N
        u[rT[t]] = 1
        u[rbar[t]] = 1
        for p in range(P):
            if t in A[p]:
                u[rtilde[p]] = 1
        v[c0] = 1
        v[cT[t]] = 1
        R_gens.append((t, u, v, outer(u, v)))

    S_gens = []
    for t in range(2 * k):
        u = [0] * N
        v = [0] * N
        u[r0] = 1
        u[rT[t]] = 1
        v[cT[t]] = 1
        v[cT2[t]] = 1
        for q in range(Q):
            if t in B[q]:
                v[chat[q]] = 1
        S_gens.append((t, u, v, outer(u, v)))

    forb = set()
    forb.add((r0, c0))
    forb.add((r0, cc))
    forb.add((rc, c0))
    forb.add((rc, cc))
    for p in range(P):
        forb.add((rtilde[p], cc))
        forb.add((rtilde[p], c0))
    for q in range(Q):
        forb.add((rc, chat[q]))
        forb.add((r0, chat[q]))
    for t in range(2 * k):
        forb.add((r0, cT[t]))
        forb.add((r0, cT2[t]))
        forb.add((rT[t], c0))
        forb.add((rbar[t], c0))
        forb.add((rT[t], cT[t]))
        forb.add((rbar[t], cT2[t]))
    for a, b, c in clauses:
        forb.add((rbar[2 * a], cT2[2 * b + 1]))
        forb.add((rbar[2 * a], cT2[2 * c + 1]))
        forb.add((rbar[2 * b], cT2[2 * c + 1]))

    E_cells = [(r, c) for r in range(N) for c in range(N) if (r, c) not in forb]

    meta = dict(
        k=k, clauses=clauses, s=s, P=P, Q=Q, N=N,
        r0=r0, rc=rc, rT=rT, rbar=rbar, rtilde=rtilde,
        c0=c0, cc=cc, cT=cT, cT2=cT2, chat=chat, cdum=cdum,
        A=A, B=B, forb=forb, E_cells=E_cells,
    )
    return M0, R_gens, S_gens, meta


def det_bareiss(A):
    """Exact integer determinant via Bareiss algorithm (zero division remainder)."""
    n = len(A)
    B = [row[:] for row in A]
    sign = 1
    prev = 1
    for i in range(n):
        if B[i][i] == 0:
            piv = None
            for r in range(i + 1, n):
                if B[r][i] != 0:
                    piv = r
                    break
            if piv is None:
                return 0
            B[i], B[piv] = B[piv], B[i]
            sign = -sign
        for r in range(i + 1, n):
            for c in range(i + 1, n):
                num = B[r][c] * B[i][i] - B[r][i] * B[i][c]
                assert num % prev == 0
                B[r][c] = num // prev
        prev = B[i][i]
    return sign * B[n - 1][n - 1]


def verify_structure_and_nonsingularity(k, clauses, sat_sols):
    M0, R_gens, S_gens, meta = build_instance(k, clauses)
    N = meta["N"]
    forb = meta["forb"]
    E_set = set(meta["E_cells"])

    # 1. Exact forbidden-cell symbolic table
    expected = {
        (meta["r0"], meta["c0"]): {"c": 1},
        (meta["r0"], meta["cc"]): {"c": 1},
        (meta["rc"], meta["c0"]): {"c": 1},
        (meta["rc"], meta["cc"]): {"c": 1},
    }
    for p, Ap in enumerate(meta["A"]):
        expected[(meta["rtilde"][p], meta["cc"])] = {"c": 1}
        expected[(meta["rtilde"][p], meta["c0"])] = {f"x{t}": 1 for t in Ap}
    for q, Bq in enumerate(meta["B"]):
        expected[(meta["rc"], meta["chat"][q])] = {"c": 1}
        expected[(meta["r0"], meta["chat"][q])] = {f"y{t}": 1 for t in Bq}
    for t in range(2 * k):
        expected[(meta["r0"], meta["cT"][t])] = {f"y{t}": 1}
        expected[(meta["r0"], meta["cT2"][t])] = {f"y{t}": 1}
        expected[(meta["rT"][t], meta["c0"])] = {f"x{t}": 1}
        expected[(meta["rbar"][t], meta["c0"])] = {f"x{t}": 1}
        expected[(meta["rT"][t], meta["cT"][t])] = {"c": -1, f"x{t}": 1, f"y{t}": 1}
        expected[(meta["rbar"][t], meta["cT2"][t])] = {}
    for a, b, c in clauses:
        expected[(meta["rbar"][2 * a], meta["cT2"][2 * b + 1])] = {}
        expected[(meta["rbar"][2 * a], meta["cT2"][2 * c + 1])] = {}
        expected[(meta["rbar"][2 * b], meta["cT2"][2 * c + 1])] = {}
    assert set(expected.keys()) == forb

    for r, c in forb:
        actual = {}
        if M0[r][c] != 0:
            actual["c"] = M0[r][c]
        for t, _, _, G in R_gens:
            if G[r][c] != 0:
                actual[f"x{t}"] = actual.get(f"x{t}", 0) + G[r][c]
        for t, _, _, G in S_gens:
            if G[r][c] != 0:
                actual[f"y{t}"] = actual.get(f"y{t}", 0) + G[r][c]
        assert actual == expected[(r, c)]

    # 2. All generators of H are rank 1 (outer products of nonzero integer vectors)
    for _, u, v, G in R_gens + S_gens:
        assert any(x != 0 for x in u) and any(y != 0 for y in v)
        for r in range(N):
            for c in range(N):
                assert G[r][c] == u[r] * v[c]

    # 3. Strict lower-triangular linear independence over Z (hence every field F)
    # Order: M0, R_0..R_{2k-1}, S_0..S_{2k-1}, E_{r,c}
    # Witness cells: (r0,c0), (rT[t],c0), (r0,cT[t]), (r,c)
    assert M0[meta["r0"]][meta["c0"]] == 1
    for _, _, _, G in R_gens + S_gens:
        assert G[meta["r0"]][meta["c0"]] == 0
    for r, c in E_set:
        assert (r, c) != (meta["r0"], meta["c0"])
    for t in range(2 * k):
        assert R_gens[t][3][meta["rT"][t]][meta["c0"]] == 1
        for t2 in range(t + 1, 2 * k):
            assert R_gens[t2][3][meta["rT"][t]][meta["c0"]] == 0
        for _, _, _, G in S_gens:
            assert G[meta["rT"][t]][meta["c0"]] == 0
        assert (meta["rT"][t], meta["c0"]) not in E_set
    for t in range(2 * k):
        assert S_gens[t][3][meta["r0"]][meta["cT"][t]] == 1
        for t2 in range(t + 1, 2 * k):
            assert S_gens[t2][3][meta["r0"]][meta["cT"][t]] == 0
        assert (meta["r0"], meta["cT"][t]) not in E_set

    # 4. Nonsingularity: det(M_inv) in {+1, -1} over Z (invertible over every field incl. F_2)
    s = meta["s"]
    match = (
        [(meta["rT"][t], meta["cT2"][t]) for t in range(2 * k)]
        + [(meta["rbar"][t], meta["cT"][t]) for t in range(2 * k)]
        + [(meta["rtilde"][p], meta["chat"][p]) for p in range(1, k)]
        + [(meta["rtilde"][0], meta["cdum"][0])]
        + [(meta["rtilde"][k + j], meta["cdum"][j + 1]) for j in range(s - 1)]
    )
    assert len({r for r, _ in match}) == len(match)
    assert len({c for _, c in match}) == len(match)
    M_inv = [row[:] for row in M0]
    for r, c in match:
        assert (r, c) in E_set
        M_inv[r][c] += 1
    d = det_bareiss(M_inv)
    assert d in (-1, 1), d

    # 5. Shifted basis B'_1 = M0, B'_j = M0 + B_j has entries in {-1, 0, 1}
    # and rk(M0) = 2k + 3 (via (2k+3)x(2k+3) minor of det = -1 over Z),
    # so every B'_j has rank >= 2k + 2 >= 4 over every field F.
    for r in range(N):
        for c in range(N):
            assert M0[r][c] in (-1, 0, 1)
            if M0[r][c] != 0:
                assert (r, c) in forb
    for _, _, _, G in R_gens + S_gens:
        for r in range(N):
            for c in range(N):
                assert (M0[r][c] + G[r][c]) in (-1, 0, 1)
    sub_idx_r = [meta["r0"], meta["rc"], meta["rtilde"][0]] + meta["rT"]
    sub_idx_c = [meta["c0"], meta["cc"], meta["chat"][0]] + meta["cT"]
    sub = [[M0[r][c] for c in sub_idx_c] for r in sub_idx_r]
    assert det_bareiss(sub) == -1

    # 6. Check SAT witnesses M* in M0 + H (rank 1, {0,1}-entries) & exact extraction
    for sol in sat_sols:
        for a, b, c in clauses:
            assert sol[a] + sol[b] + sol[c] == 1
        x = []
        y = []
        for i in range(k):
            z = sol[i]
            x.extend([z, 1 - z])
            y.extend([1 - z, z])
        u = [0] * N
        v = [0] * N
        u[meta["r0"]] = 1
        u[meta["rc"]] = 1
        v[meta["c0"]] = 1
        v[meta["cc"]] = 1
        for t in range(2 * k):
            u[meta["rT"][t]] = x[t]
            u[meta["rbar"][t]] = x[t]
            v[meta["cT"][t]] = y[t]
            v[meta["cT2"][t]] = y[t]
        for p, Ap in enumerate(meta["A"]):
            u[meta["rtilde"][p]] = sum(x[t] for t in Ap)
            assert u[meta["rtilde"][p]] == 1
        for q, Bq in enumerate(meta["B"]):
            v[meta["chat"][q]] = sum(y[t] for t in Bq)
            assert v[meta["chat"][q]] == 1
        Mstar = [[u[r] * v[c] for c in range(N)] for r in range(N)]
        for r in range(N):
            for c in range(N):
                assert Mstar[r][c] in (0, 1)
        diff = [[Mstar[r][c] - M0[r][c] for c in range(N)] for r in range(N)]
        for t, _, _, G in R_gens:
            for r in range(N):
                for c in range(N):
                    diff[r][c] -= x[t] * G[r][c]
        for t, _, _, G in S_gens:
            for r in range(N):
                for c in range(N):
                    diff[r][c] -= y[t] * G[r][c]
        for r, c in forb:
            assert diff[r][c] == 0
        # Extraction check (works after rescaling by any nonzero scalar, e.g. 7)
        scale = 7
        Qmat = [[scale * Mstar[r][c] for c in range(N)] for r in range(N)]
        denom = Qmat[meta["r0"]][meta["c0"]]
        assert denom == scale
        extracted = tuple(Qmat[meta["rT"][2 * i]][meta["c0"]] // denom for i in range(k))
        assert extracted == sol


def verify_algebraic_reverse_direction():
    # Exhaustive single-variable gadget over F_p for p in {2, 3, 5, 7, 11, 13}
    for p in (2, 3, 5, 7, 11, 13):
        sols = []
        for xp, xm, yp, ym in itertools.product(range(p), repeat=4):
            if (xp + xm) % p != 1 or (yp + ym) % p != 1:
                continue
            if ((xp - 1) * (yp - 1)) % p != 0 or ((xm - 1) * (ym - 1)) % p != 0:
                continue
            if (xp * yp) % p != 0 or (xm * ym) % p != 0:
                continue
            sols.append((xp, xm, yp, ym))
        assert sols == [(0, 1, 1, 0), (1, 0, 0, 1)], (p, sols)

    # Exhaustive full system over F_2 (all 2^12 (x, y) pairs) for SAT and UNSAT k=3
    k = 3
    clauses_sat = [(0, 1, 2)]
    _, _, _, meta = build_instance(k, clauses_sat)
    found = set()
    for xv in itertools.product((0, 1), repeat=2 * k):
        if any(sum(xv[t] for t in Ap) % 2 != 1 for Ap in meta["A"]):
            continue
        for yv in itertools.product((0, 1), repeat=2 * k):
            if any(sum(yv[t] for t in Bq) % 2 != 1 for Bq in meta["B"]):
                continue
            if any(((xv[t] - 1) * (yv[t] - 1)) % 2 != 0 for t in range(2 * k)):
                continue
            if any((xv[t] * yv[t]) % 2 != 0 for t in range(2 * k)):
                continue
            if any(
                (xv[2 * a] * yv[2 * b + 1]) % 2 != 0
                or (xv[2 * a] * yv[2 * c + 1]) % 2 != 0
                or (xv[2 * b] * yv[2 * c + 1]) % 2 != 0
                for (a, b, c) in clauses_sat
            ):
                continue
            found.add(tuple(xv[2 * i] for i in range(k)))
    assert found == {(1, 0, 0), (0, 1, 0), (0, 0, 1)}, found

    # Clause equation over F_p for all z_a, z_b, z_c in {0, 1}
    for p in (2, 3, 5, 7, 11, 13):
        good = set()
        for za, zb, zc in itertools.product((0, 1), repeat=3):
            if (za + zb + zc) % p == 1 and za * zb == 0 and za * zc == 0 and zb * zc == 0:
                good.add((za, zb, zc))
        assert good == {(1, 0, 0), (0, 1, 0), (0, 0, 1)}, (p, good)

    # UNSAT k=4 (all 4 triples): no Boolean solution satisfies 1-IN-3-SAT over any F_p
    clauses_unsat = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    for p in (2, 3, 5, 7):
        for z in itertools.product((0, 1), repeat=4):
            ok = all(
                (z[a] + z[b] + z[c]) % p == 1
                and z[a] * z[b] == 0
                and z[a] * z[c] == 0
                and z[b] * z[c] == 0
                for (a, b, c) in clauses_unsat
            )
            assert not ok


def verify_no_float_ast():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            bad.append("Div")
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(f"Const({node.value!r})")
        if isinstance(node, ast.Pow):
            bad.append("Pow")
    assert bad == [], bad


def main():
    verify_no_float_ast()
    verify_structure_and_nonsingularity(
        3, [(0, 1, 2)], [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    )
    verify_structure_and_nonsingularity(
        4, [(0, 1, 2), (1, 2, 3)], [(1, 0, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)]
    )
    verify_structure_and_nonsingularity(
        4, [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)], []
    )
    verify_structure_and_nonsingularity(
        5, [(0, 1, 2), (0, 3, 4), (1, 3, 4)], [(0, 0, 1, 1, 0), (0, 0, 1, 0, 1)]
    )
    verify_algebraic_reverse_direction()
    print("PASS")


if __name__ == "__main__":
    main()
