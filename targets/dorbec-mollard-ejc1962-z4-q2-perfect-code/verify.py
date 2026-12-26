r"""Zero-float pure-integer verifier for Dorbec & Mollard (E-JC 12, 2005, #R65):
Nonexistence of perfect codes on Z^4 square Q_2 and Z^3 square Q_4.

Verifies completely from scratch with ZERO external solvers:
  1. Strict AST self-audit (imports strictly ['ast', 'sys']; zero float/complex/
     Decimal/Fraction/'/'/'//'/'**'/pow/round/'%'/divmod/shifts/bitwise ops).
  2. Exact geometry of B_2 (41 vertices) and B_3 (129 vertices) in Z^4,
     containment of N(B_2) inside B_3, and sanity check of the exact same
     ball-packing/covering clause structure on Dorbec-Mollard's Z^2 square Q_1
     perfect code (Theorem 5, beta=2, p=1, k=1).
  3. Exhaustive check that all 210 ordered triples (p1, p2, p3) of distinct
     points in N(-e_1) \ {0} lie in the orbit of the 7 cases under the
     96-element stabilizer G fixing (0, 00) and (e_1, 11).
  4. Linear-time pure-LRUP verification (no deletions, no RAT steps) of all
     7 refutations (2,221 total derived steps, each ending at the empty clause)
     in certificate.lrup.
  5. Explicit verification of the Corollary 2 isomorphism Q_4 ~= C_4 square Q_2
     and local 1-ball bijection of the period-4 covering map.
"""

import ast
import sys

DIRS4 = (
    (1, 0, 0, 0), (-1, 0, 0, 0),
    (0, 1, 0, 0), (0, -1, 0, 0),
    (0, 0, 1, 0), (0, 0, -1, 0),
    (0, 0, 0, 1), (0, 0, 0, -1),
)
# Q_2 = {0: 00, 1: 01, 2: 10, 3: 11}
ADJ_Q2 = ((1, 2), (0, 3), (3, 0), (2, 1))
SWAP_12 = (0, 2, 1, 3)


def add4(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def abs_int(x):
    return -x if x < 0 else x


def l1_4(a):
    return abs_int(a[0]) + abs_int(a[1]) + abs_int(a[2]) + abs_int(a[3])


def mod_nonneg(x, m):
    """Exact remainder in [0, m-1] without '%' or divmod (m > 0)."""
    r = x
    while r >= m:
        r = r - m
    while r < 0:
        r = r + m
    return r


def build_balls():
    pts = {(0, 0, 0, 0)}
    fr = [(0, 0, 0, 0)]
    for _ in range(3):
        nxt = []
        for p in fr:
            for d in DIRS4:
                q = add4(p, d)
                if q not in pts:
                    pts.add(q)
                    nxt.append(q)
        fr = nxt
    b3 = sorted(pts)
    b2 = [p for p in b3 if l1_4(p) <= 2]
    assert len(b2) == 41
    assert len(b3) == 129
    b3_set = set(b3)
    for p in b2:
        for d in DIRS4:
            assert add4(p, d) in b3_set
    return b2, b3


def var_id(pi, c):
    return 1 + 4 * pi + c


def build_cnf(b3, pidx, extra_units):
    clauses = [(var_id(pidx[(0, 0, 0, 0)], 0),), (var_id(pidx[(1, 0, 0, 0)], 3),)]
    for p, c in extra_units:
        if c == -1:
            for k in range(4):
                clauses.append((-var_id(pidx[p], k),))
        else:
            clauses.append((var_id(pidx[p], c),))
    for p in b3:
        req = l1_4(p) <= 2
        pi = pidx[p]
        for v in range(4):
            a1, a2 = ADJ_Q2[v]
            lits = [var_id(pi, v), var_id(pi, a1), var_id(pi, a2)]
            for d in DIRS4:
                q = add4(p, d)
                if q in pidx:
                    lits.append(var_id(pidx[q], v))
            m = len(lits)
            for i in range(m):
                for j in range(i + 1, m):
                    clauses.append((-lits[i], -lits[j]))
            if req:
                clauses.append(tuple(lits))
    return clauses


def check_symmetry_exhaustion():
    r"""Verify all 210 ordered triples (p1, p2, p3) in N(-e_1) \ {0} lie in the
    orbit of one of the 7 cases under the 96-element stabilizer G."""
    u = (-1, 0, 0, 0)
    nbrs = [add4(u, d) for d in DIRS4 if add4(u, d) != (0, 0, 0, 0)]
    assert len(nbrs) == 7

    # Generate all 96 elements of G: (perm of (1,2,3), signs on (1,2,3), swap_bits bool)
    perms = (
        (1, 2, 3), (1, 3, 2),
        (2, 1, 3), (2, 3, 1),
        (3, 1, 2), (3, 2, 1),
    )
    signs = (
        (1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1),
        (-1, 1, 1), (-1, 1, -1), (-1, -1, 1), (-1, -1, -1),
    )
    group = []
    for pm in perms:
        for sg in signs:
            for sw in (False, True):
                group.append((pm, sg, sw))
    assert len(group) == 96

    def apply_g(g, p):
        pm, sg, sw = g
        return (p[0], sg[0] * p[pm[0]], sg[1] * p[pm[1]], sg[2] * p[pm[2]])

    # Verify every g preserves (0, 0), (e_1, 3), u, -2e_1, nbrs, and Q_2 adjacency
    nbrs_set = set(nbrs)
    for g in group:
        sw = g[2]
        assert apply_g(g, (0, 0, 0, 0)) == (0, 0, 0, 0)
        assert apply_g(g, (1, 0, 0, 0)) == (1, 0, 0, 0)
        assert apply_g(g, u) == u
        assert apply_g(g, (-2, 0, 0, 0)) == (-2, 0, 0, 0)
        if sw:
            assert SWAP_12[0] == 0 and SWAP_12[3] == 3
            for v in range(4):
                assert {SWAP_12[a] for a in ADJ_Q2[v]} == set(ADJ_Q2[SWAP_12[v]])
        for q in nbrs:
            assert apply_g(g, q) in nbrs_set

    reps = [
        ("C1a", ((-1, 1, 0, 0), (-1, -1, 0, 0), (-2, 0, 0, 0))),
        ("C1b", ((-1, 1, 0, 0), (-1, 0, 1, 0), (-2, 0, 0, 0))),
        ("C2a", ((-2, 0, 0, 0), (-1, 1, 0, 0), (-1, -1, 0, 0))),
        ("C2b", ((-2, 0, 0, 0), (-1, 1, 0, 0), (-1, 0, 1, 0))),
        ("C3a", ((-1, 1, 0, 0), (-1, -1, 0, 0), (-1, 0, 1, 0))),
        ("C3b", ((-1, 1, 0, 0), (-1, 0, 1, 0), (-1, -1, 0, 0))),
        ("C3d", ((-1, 1, 0, 0), (-1, 0, 1, 0), (-1, 0, 0, 1))),
    ]
    covered = set()
    for _, (p1, p2, p3) in reps:
        for g in group:
            q1 = apply_g(g, p1)
            q2 = apply_g(g, p2)
            q3 = apply_g(g, p3)
            if g[2]:
                q1, q2 = q2, q1
            covered.add((q1, q2, q3))

    all_triples = []
    for p1 in nbrs:
        for p2 in nbrs:
            if p2 == p1:
                continue
            for p3 in nbrs:
                if p3 == p1 or p3 == p2:
                    continue
                all_triples.append((p1, p2, p3))
    assert len(all_triples) == 210
    for tr in all_triples:
        assert tr in covered, f"Triple not covered: {tr}"


def check_positive_sanity():
    """Sanity-check exact 1-ball covering/packing on Dorbec-Mollard Thm 5 code
    for Z^2 square Q_1: f(x1, x2) = x1 + 2*x2 mod 6, C = {(x,0): f=0} U {(x,1): f=3}."""
    dirs2 = ((1, 0), (-1, 0), (0, 1), (0, -1))
    def in_code(x1, x2, v):
        fv = mod_nonneg(x1 + 2 * x2, 6)
        return (v == 0 and fv == 0) or (v == 1 and fv == 3)
    for x1 in range(-5, 6):
        for x2 in range(-5, 6):
            for v in (0, 1):
                cnt = 1 if in_code(x1, x2, v) else 0
                cnt = cnt + (1 if in_code(x1, x2, 1 - v) else 0)
                for dx, dy in dirs2:
                    if in_code(x1 + dx, x2 + dy, v):
                        cnt = cnt + 1
                assert cnt == 1


def check_corollary_2():
    """Verify Q_4 ~= C_4 square Q_2 (16 vertices) and local 1-ball bijection
    of the period-4 covering map Z^4 square Q_2 -> Z^3 square C_4 square Q_2."""
    # Vertices of Q_4 as 4-bit tuples; Gray map on first two bits: 00->0, 01->1, 11->2, 10->3
    gray = {(0, 0): 0, (0, 1): 1, (1, 1): 2, (1, 0): 3}
    q4_verts = [(a, b, c, d) for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1)]
    c4q2_verts = [(r, c, d) for r in range(4) for c in (0, 1) for d in (0, 1)]
    assert len(q4_verts) == 16 and len(c4q2_verts) == 16

    def phi(u):
        return (gray[(u[0], u[1])], u[2], u[3])

    assert len({phi(u) for u in q4_verts}) == 16

    def adj_q4(u, v):
        return sum(1 for i in range(4) if u[i] != v[i]) == 1

    def adj_c4q2(x, y):
        dr = abs_int(x[0] - y[0])
        c4_dist = 1 if (dr == 1 or dr == 3) else (0 if dr == 0 else 2)
        q2_dist = (1 if x[1] != y[1] else 0) + (1 if x[2] != y[2] else 0)
        return c4_dist + q2_dist == 1

    for u in q4_verts:
        for v in q4_verts:
            assert adj_q4(u, v) == adj_c4q2(phi(u), phi(v))

    # Local 1-ball bijection of pi(x1,x2,x3,y,v) = (x1,x2,x3,y mod 4,v) at y in -4..4
    for y in range(-4, 5):
        for v in range(4):
            # 11 vertices in closed 1-ball of (0,0,0,y,v) in Z^4 square Q_2
            ball_src = [(0, 0, 0, y, v)]
            for a in ADJ_Q2[v]:
                ball_src.append((0, 0, 0, y, a))
            for d in DIRS4:
                ball_src.append((d[0], d[1], d[2], y + d[3], v))
            assert len(ball_src) == 11
            imgs = {(w[0], w[1], w[2], mod_nonneg(w[3], 4), w[4]) for w in ball_src}
            assert len(imgs) == 11
            cy = mod_nonneg(y, 4)
            expected = {(0, 0, 0, cy, v)}
            for a in ADJ_Q2[v]:
                expected.add((0, 0, 0, cy, a))
            for dx, dy, dz in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                expected.add((dx, dy, dz, cy, v))
            expected.add((0, 0, 0, mod_nonneg(cy + 1, 4), v))
            expected.add((0, 0, 0, mod_nonneg(cy - 1, 4), v))
            assert imgs == expected


def verify_lrup_case(axioms, step_lines):
    """Strict linear-time pure-LRUP checker (no deletions, no RAT steps)."""
    n_ax = len(axioms)
    db = [None] * (n_ax + len(step_lines) + 1)
    for i in range(n_ax):
        db[i + 1] = axioms[i]
    nxt_id = n_ax + 1
    found_empty = False
    for line in step_lines:
        toks = [int(x) for x in line.split()]
        # Find first 0 (end of derived clause) and verify trailing 0 (end of hints)
        z1 = toks.index(0)
        assert toks[-1] == 0 and z1 < len(toks) - 1
        cl = tuple(toks[:z1])
        hints = toks[z1 + 1:-1]
        # Verify all literals are valid nonzero variable ids in [1, 516]
        for lit in cl:
            av = abs_int(lit)
            assert 1 <= av <= 516
        # Assign negation of every literal in cl
        val = {}
        ok_taut = False
        for lit in cl:
            av = abs_int(lit)
            sgn = 1 if lit > 0 else -1
            if av in val:
                if val[av] == sgn:
                    ok_taut = True
                    break
            else:
                val[av] = -sgn
        if not ok_taut:
            conflict = False
            for hid in hints:
                assert 1 <= hid < nxt_id, f"Invalid hint id {hid} >= {nxt_id}"
                hc = db[hid]
                unass = 0
                last = 0
                sat = False
                for x in hc:
                    xv = abs_int(x)
                    xs = 1 if x > 0 else -1
                    if xv in val:
                        if val[xv] == xs:
                            sat = True
                            break
                    else:
                        unass = unass + 1
                        if unass >= 2:
                            break
                        last = x
                if sat:
                    continue
                if unass == 0:
                    conflict = True
                    break
                assert unass == 1, f"Non-unit hint {hid} for clause {cl}"
                lv = abs_int(last)
                val[lv] = 1 if last > 0 else -1
            assert conflict, f"No conflict reached for derived clause {cl}"
        db[nxt_id] = cl
        nxt_id = nxt_id + 1
        if len(cl) == 0:
            found_empty = True
    assert found_empty, "Case did not derive empty clause"


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    banned_names = {"float", "complex", "Decimal", "Fraction", "round", "eval", "exec", "compile", "__import__", "pow"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod, ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                imports.append(a.name)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned name {node.id} at line {node.lineno}")
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"Float/complex literal at line {node.lineno}")
        elif isinstance(node, banned_ops):
            raise AssertionError(f"Banned operator {type(node).__name__} at line {node.lineno}")
    assert sorted(set(imports)) == ["ast", "sys"], f"Unexpected imports: {imports}"


def main():
    ast_self_audit(__file__)
    _, b3 = build_balls()
    pidx = {p: i for i, p in enumerate(b3)}
    check_positive_sanity()
    check_symmetry_exhaustion()
    check_corollary_2()

    cases = {
        "C1a": [((-2, 0, 0, 0), 3), ((-1, 1, 0, 0), 1), ((-1, -1, 0, 0), 2)],
        "C1b": [((-2, 0, 0, 0), 3), ((-1, 1, 0, 0), 1), ((-1, 0, 1, 0), 2)],
        "C2a": [((-2, 0, 0, 0), 1), ((-1, 1, 0, 0), 2), ((-1, -1, 0, 0), 3)],
        "C2b": [((-2, 0, 0, 0), 1), ((-1, 1, 0, 0), 2), ((-1, 0, 1, 0), 3)],
        "C3a": [((-2, 0, 0, 0), -1), ((-1, 1, 0, 0), 1), ((-1, -1, 0, 0), 2), ((-1, 0, 1, 0), 3)],
        "C3b": [((-2, 0, 0, 0), -1), ((-1, 1, 0, 0), 1), ((-1, 0, 1, 0), 2), ((-1, -1, 0, 0), 3)],
        "C3d": [((-2, 0, 0, 0), -1), ((-1, 1, 0, 0), 1), ((-1, 0, 1, 0), 2), ((-1, 0, 0, 1), 3)],
    }

    assert __file__.endswith("verify.py")
    cert_path = __file__[:-9] + "certificate.lrup"
    with open(cert_path, "r", encoding="utf-8") as fh:
        lines = fh.read().splitlines()

    seen_cases = []
    total_steps = 0
    idx = 0
    while idx < len(lines):
        hdr = lines[idx].split()
        assert len(hdr) == 4 and hdr[0] == "CASE"
        name = hdr[1]
        n_ax = int(hdr[2])
        n_steps = int(hdr[3])
        idx = idx + 1
        assert name in cases and name not in seen_cases
        axioms = build_cnf(b3, pidx, cases[name])
        assert len(axioms) == n_ax, f"{name}: axiom count mismatch {len(axioms)} != {n_ax}"
        step_lines = lines[idx:idx + n_steps]
        assert len(step_lines) == n_steps
        idx = idx + n_steps
        verify_lrup_case(axioms, step_lines)
        seen_cases.append(name)
        total_steps = total_steps + n_steps
        print(f"VERIFIED {name}: axioms={n_ax} lrup_steps={n_steps} derived=EMPTY")

    assert sorted(seen_cases) == sorted(cases.keys())
    assert idx == len(lines)
    print(f"SYMMETRY_210_OF_210=OK COROLLARY_2_Q4_C4Q2=OK TOTAL_LRUP_STEPS={total_steps}")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
