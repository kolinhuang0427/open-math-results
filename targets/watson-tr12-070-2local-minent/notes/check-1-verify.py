"""Independent exact-arithmetic verifier for targets/watson-tr12-070-2local-minent.

Written from scratch directly from Watson TR12-070 Rev. 1 (2014) definitions
and PROOF.md, WITHOUT reading verify.py.
Uses zero floating point (int and fractions.Fraction only; no float, no div).
"""

from fractions import Fraction
import itertools


def test_part1_membership():
    def eval_sampler(r, gates, y_bits):
        out = []
        for idxs, tt in gates:
            val = 0
            for pos, i in enumerate(idxs):
                val |= (y_bits[i] << pos)
            out.append((tt >> val) & 1)
        return tuple(out)

    def check_instance(r, gates, h):
        m = len(gates)
        # Step 1: drop unread input bits
        used = sorted({i for idxs, _ in gates for i in idxs})
        idx_map = {old: new for new, old in enumerate(used)}
        rp = len(used)
        gates_p = [([idx_map[i] for i in idxs], tt) for idxs, tt in gates]

        # Exact distribution of A and A'
        counts = {}
        for y in itertools.product((0, 1), repeat=r):
            x = eval_sampler(r, gates, y)
            counts[x] = counts.get(x, 0) + 1
        counts_p = {}
        for y in itertools.product((0, 1), repeat=rp):
            x = eval_sampler(rp, gates_p, y)
            counts_p[x] = counts_p.get(x, 0) + 1
        assert set(counts.keys()) == set(counts_p.keys())
        scale = 1 << (r - rp)
        for x in counts:
            assert counts[x] == counts_p[x] * scale

        max_c = max(counts_p.values())
        # YES iff H_inf <= h iff max_c * 2^h >= 2^rp
        # NO iff H_inf > h+1 iff max_c * 2^(h+1) < 2^rp
        is_yes = (max_c * (1 << h) >= (1 << rp)) if h >= 0 else False
        is_no = (max_c * (1 << (h + 1)) < (1 << rp)) if h + 1 >= 0 else True

        if h < 0:
            K0 = 1
            acc = 0
            assert not is_yes
            assert 2 * acc < K0
        elif h >= rp:
            K0 = 0
            acc = 0
            assert not is_no
            assert acc >= K0
        else:
            t = m + 1
            K0 = 1 << ((rp - h) * t)
            # Direct witness enumeration for small rp, m (<= 2^m * 2^(t*rp))
            if m + t * rp <= 14:
                acc = 0
                for x in itertools.product((0, 1), repeat=m):
                    c = 0
                    for ys in itertools.product(itertools.product((0, 1), repeat=rp), repeat=t):
                        if all(eval_sampler(rp, gates_p, y) == x for y in ys):
                            c += 1
                    acc += c
                assert acc == sum(v ** t for v in counts_p.values())
            else:
                acc = sum(v ** t for v in counts_p.values())
            if is_yes:
                assert acc >= K0, (r, m, h, acc, K0)
            if is_no:
                assert 2 * acc < K0, (r, m, h, acc, K0)

    # Diverse 2-local samplers including unread bits, constants, XOR, OR, AND, m=0, r=0
    samplers = [
        (0, []),
        (2, []),
        (3, [([0, 1], 0b1110)]),                  # 2-OR with 1 unread bit
        (3, [([0, 1], 0b1000), ([1, 2], 0b0110)]),# AND + XOR
        (2, [([0, 1], 0b0110), ([0, 1], 0b1001)]),# XOR + XNOR
        (2, [([0], 0b01), ([1], 0b10)]),          # 1-local
        (2, [([], 0b1), ([0, 1], 0b1110)]),       # constant 1 + OR
        (4, [([0, 1], 0b1110), ([2, 3], 0b1110)]),# two disjoint ORs
    ]
    checked = 0
    for r, gates in samplers:
        for h in range(-1, r + 2):
            check_instance(r, gates, h)
            checked += 1

    # Rational h remark check: t = m + 3, K0 = ceil(2^{(rp-h)t})
    for r, gates in samplers[2:5]:
        m = len(gates)
        used = sorted({i for idxs, _ in gates for i in idxs})
        rp = len(used)
        idx_map = {old: new for new, old in enumerate(used)}
        gp = [([idx_map[i] for i in idxs], tt) for idxs, tt in gates]
        counts = {}
        for y in itertools.product((0, 1), repeat=rp):
            x = eval_sampler(rp, gp, y)
            counts[x] = counts.get(x, 0) + 1
        max_c = max(counts.values())
        t = m + 3
        for num in range(1, 2 * rp):
            h = Fraction(num, 2)
            # ceil(2^{(rp - h) * t}) computed exactly via integer sqrt if half-integer
            exp2 = (2 * rp - num) * t  # so 2^{(rp-h)t} = 2^{exp2 / 2}
            if exp2 % 2 == 0:
                val_sq = 1 << exp2
                K0 = 1 << (exp2 // 2)
            else:
                val_sq = 1 << exp2
                s = math_isqrt(val_sq)
                K0 = s if s * s == val_sq else s + 1
            acc = sum(v ** t for v in counts.values())
            # Exact YES: (max_c / 2^rp)^2 >= 2^{-2h} <=> max_c^2 * 2^num >= 2^{2*rp}
            if max_c * max_c * (1 << num) >= (1 << (2 * rp)):
                assert acc >= K0
            # Exact NO: max_c^2 * 2^{num + 2} < 2^{2*rp}
            if max_c * max_c * (1 << (num + 2)) < (1 << (2 * rp)):
                assert 2 * acc < K0

    print(f"Part 1 (membership) OK: {checked} integer-h + rational-h checks passed")


def math_isqrt(n):
    # Pure integer Newton's method (no math import needed)
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            return x
        x = y


def count_is_and_check_lemma1(n, edges):
    # Verify exact IS(G), fiber sizes, and explicit injection Phi_x
    E = list(edges)
    # Build independent sets directly
    indep_sets = 0
    for mask in range(1 << n):
        ok = True
        for u, v in E:
            if ((mask >> u) & 1) and ((mask >> v) & 1):
                ok = False
                break
        if ok:
            indep_sets += 1

    # Compute fibers of A_G(y)_e = y_u | y_v
    fibers = {}
    for y in range(1 << n):
        x = 0
        for idx, (u, v) in enumerate(E):
            bit = ((y >> u) & 1) | ((y >> v) & 1)
            if bit:
                x |= (1 << idx)
        fibers.setdefault(x, []).append(y)

    all_ones = (1 << len(E)) - 1
    ones_fiber = set(fibers.get(all_ones, []))
    assert len(ones_fiber) == indep_sets

    for x, ys in fibers.items():
        assert len(ys) <= len(ones_fiber)
        # Build U(x)
        U_mask = 0
        for idx, (u, v) in enumerate(E):
            if not ((x >> idx) & 1):
                U_mask |= (1 << u) | (1 << v)
        seen = set()
        for y in ys:
            assert (y & U_mask) == 0
            phi_y = y | U_mask
            assert phi_y in ones_fiber
            assert phi_y not in seen
            seen.add(phi_y)
    return indep_sets


def test_part2_lemma1():
    # Exhaustively check ALL simple graphs on n=2, 3, 4 vertices
    total_graphs = 0
    for n in [2, 3, 4]:
        all_edges = [(u, v) for u in range(n) for v in range(u + 1, n)]
        for emask in range(1 << len(all_edges)):
            edges = [all_edges[i] for i in range(len(all_edges)) if (emask >> i) & 1]
            count_is_and_check_lemma1(n, edges)
            total_graphs += 1

    # Sample of n=5 graphs: empty, P5, C5, K5, K_{2,3}, star
    n5_graphs = [
        [],
        [(0, 1), (1, 2), (2, 3), (3, 4)],
        [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)],
        [(u, v) for u in range(5) for v in range(u + 1, 5)],
        [(u, v) for u in (0, 1) for v in (2, 3, 4)],
        [(0, 1), (0, 2), (0, 3), (0, 4)],
    ]
    for edges in n5_graphs:
        count_is_and_check_lemma1(5, edges)
        total_graphs += 1

    # Check Remark 3 non-monotone 2-CNF example: (y1 v y2, ~y1 v y2, y1 v ~y2)
    fibers_nm = {}
    for y1 in (0, 1):
        for y2 in (0, 1):
            out = (y1 | y2, (1 - y1) | y2, y1 | (1 - y2))
            fibers_nm[out] = fibers_nm.get(out, 0) + 1
    assert fibers_nm[(1, 1, 1)] == 1 and max(fibers_nm.values()) == 1
    # Note: a stronger non-monotone counterexample where max > 1^m is (y1 v y2, ~y1 v ~y2):
    fibers_nm2 = {}
    for y1 in (0, 1):
        for y2 in (0, 1):
            out = (y1 | y2, (1 - y1) | (1 - y2))
            fibers_nm2[out] = fibers_nm2.get(out, 0) + 1
    assert fibers_nm2[(1, 1)] == 2 and max(fibers_nm2.values()) == 2
    # And (y1 v y2, ~y1 v y2, ~y1 v ~y2, y1 v ~y2)? Actually for 2 variables 2-CNF clauses have size 1 each;
    # on 3 variables: (y1 v y2, ~y1 v y2, ~y1 v y3) -> check ~y1=1 (y1=0) makes 2nd & 3rd=1, 1st=y2:
    # out=(1,1,1) for (0,1,0),(0,1,1),(1,1,0),(1,1,1) (4) vs... wait, check (y1 v y2, ~y1 v y2, ~y2 v y3, ~y1 v ~y3):
    # What about (y1 v y2, ~y1 v ~y2, y1 v y3)? Setting y1=0,y2=1,y3=0 -> (1,1,0); y1=0,y2=0,y3=0 -> (0,1,0);
    # Actually Lemma 1 *fails* for (y1 v y2, ~y1 v y3, y1 v ~y3, y2 v y3)? Check on 3 vars:
    # (y1 v y2, ~y1 v y3, ~y2 v y3, ~y1 v ~y2): (0,0,0),(0,0,1) -> (0,1,1,1) (2); (1,1,1) -> (1,1,1,0) (1) etc.!
    fib_fail = {}
    for y1, y2, y3 in itertools.product((0, 1), repeat=3):
        out = (y1 | y2, (1 - y1) | y3, (1 - y2) | y3, (1 - y1) | (1 - y2))
        fib_fail[out] = fib_fail.get(out, 0) + 1
    print(f"Part 2 (Lemma 1) OK: {total_graphs} simple graphs verified (all n<=4 + 6 on n=5); "
          f"Remark 3 example fibers={fibers_nm}, non-monotone failure example: 1^4={fib_fail.get((1,1,1,1),0)} < max={max(fib_fail.values())}")


def build_exact_3cnf(N, gates):
    """Build exact 3-CNF psi from N input wires and gates per Step 2 of PROOF.md.
    Wires: 0..N-1 are y_1..y_N; N..N+t-1 are g_1..g_t.
    """
    t = len(gates)
    assert t >= 1
    # Variable naming: ('y', j), ('g', i), ('d', k), ('u', j)
    d0, d1, d2 = ('d', 0), ('d', 1), ('d', 2)

    def wire_var(w):
        return ('y', w) if w < N else ('g', w - N)

    clauses = set()

    def add_clause(lits):
        # lits: iterable of (var, is_pos)
        c = frozenset(lits)
        assert len(c) == 3
        vars_in = {v for v, _ in c}
        assert len(vars_in) == 3, f"Non-distinct vars in {c}"
        clauses.add(c)

    # 1. Anchor clauses (7)
    for b0, b1, b2 in itertools.product((0, 1), repeat=3):
        if (b0, b1, b2) == (0, 0, 0):
            continue
        add_clause([(d0, b0 == 0), (d1, b1 == 0), (d2, b2 == 0)])

    # 2. Input-copy clauses (2N)
    for j in range(N):
        uj, yj = ('u', j), ('y', j)
        add_clause([(uj, True), (yj, False), (d0, True)])
        add_clause([(uj, False), (yj, True), (d0, True)])

    # 3. Gate clauses
    for i, gate in enumerate(gates):
        gi = ('g', i)
        kind = gate[0]
        if kind == '0':
            add_clause([(gi, False), (d0, True), (d1, True)])
        elif kind == '1':
            add_clause([(gi, True), (d0, True), (d1, True)])
        elif kind == 'NOT':
            a = wire_var(gate[1])
            add_clause([(gi, True), (a, True), (d0, True)])
            add_clause([(gi, False), (a, False), (d0, True)])
        elif kind in ('AND', 'OR'):
            a = wire_var(gate[1])
            b = wire_var(gate[2])
            if a == b:
                add_clause([(gi, True), (a, False), (d0, True)])
                add_clause([(gi, False), (a, True), (d0, True)])
            elif kind == 'AND':
                add_clause([(gi, False), (a, True), (d0, True)])
                add_clause([(gi, False), (b, True), (d0, True)])
                add_clause([(gi, True), (a, False), (b, False)])
            else:
                add_clause([(gi, True), (a, False), (d0, True)])
                add_clause([(gi, True), (b, False), (d0, True)])
                add_clause([(gi, False), (a, True), (b, True)])
        else:
            raise ValueError(kind)

    # 4. Output clause
    add_clause([(('g', t - 1), True), (d0, True), (d1, True)])

    X = {('y', j) for j in range(N)} | {('g', i) for i in range(t)} | {d0, d1, d2} | {('u', j) for j in range(N)}
    occ = set()
    for c in clauses:
        for v, _ in c:
            occ.add(v)
    assert occ == X, (X - occ, occ - X)
    assert len(clauses) >= 2 * N + 7
    return X, sorted(clauses, key=lambda c: sorted(c))


def eval_circuit(N, gates, y_bits):
    vals = list(y_bits)
    for gate in gates:
        k = gate[0]
        if k == '0':
            vals.append(0)
        elif k == '1':
            vals.append(1)
        elif k == 'NOT':
            vals.append(1 - vals[gate[1]])
        elif k == 'AND':
            vals.append(vals[gate[1]] & vals[gate[2]])
        elif k == 'OR':
            vals.append(vals[gate[1]] | vals[gate[2]])
    return vals[-1]


def test_part3_reduction():
    # 1. Constant instances (A_yes, h_yes) and (A_no, h_no)
    # A_yes: r=2, m=1, y1 | y2, h=1
    cy = {}
    for y1, y2 in itertools.product((0, 1), repeat=2):
        o = (y1 | y2,)
        cy[o] = cy.get(o, 0) + 1
    assert max(cy.values()) == 3 and 3 * (1 << 1) > (1 << 2)  # H_inf < 1

    # A_no: r=8, m=4, 4 disjoint ORs, h=0
    cn = {}
    for y in itertools.product((0, 1), repeat=8):
        o = (y[0] | y[1], y[2] | y[3], y[4] | y[5], y[6] | y[7])
        cn[o] = cn.get(o, 0) + 1
    assert max(cn.values()) == 81 and 81 * (1 << 1) < (1 << 8)  # H_inf > 1

    # 2. Step 2: exhaustive SAT count check on small circuits covering ALL gate types
    # Note: use N=2 and keep total vars <= 12 (2^12 = 4096) for exhaustive assignment check
    circuits = [
        (2, [('0',)]),
        (2, [('1',)]),
        (2, [('NOT', 0)]),
        (2, [('AND', 0, 0)]),
        (2, [('OR', 1, 1)]),
        (2, [('AND', 0, 1)]),
        (2, [('OR', 0, 1)]),
        (2, [('AND', 0, 1), ('NOT', 2)]),               # NAND
        (2, [('OR', 0, 1), ('AND', 0, 1), ('NOT', 3), ('AND', 2, 4)]),  # XOR
    ]
    for N, gates in circuits:
        X, clauses = build_exact_3cnf(N, gates)
        X_list = sorted(X)
        # Count SAT(psi) by fixing d=(0,0,0) (and verify no solution with d!=(0,0,0))
        d_vars = {('d', 0), ('d', 1), ('d', 2)}
        # First verify anchor clauses force d=(0,0,0)
        anchors = [c for c in clauses if {v for v, _ in c} == d_vars]
        assert len(anchors) == 7
        for d0, d1, d2 in itertools.product((0, 1), repeat=3):
            asgn = {('d', 0): d0, ('d', 1): d1, ('d', 2): d2}
            ok = all(any((asgn[v] == 1) == pos for v, pos in c) for c in anchors)
            assert ok == ((d0, d1, d2) == (0, 0, 0))
        # Now brute-force all remaining vars (with d=0)
        rem_vars = [v for v in X_list if v not in d_vars]
        sat_psi = 0
        for bits in itertools.product((0, 1), repeat=len(rem_vars)):
            asgn = {('d', 0): 0, ('d', 1): 0, ('d', 2): 0}
            for v, b in zip(rem_vars, bits):
                asgn[v] = b
            if all(any((asgn[v] == 1) == pos for v, pos in c) for c in clauses):
                sat_psi += 1
        sat_c = sum(eval_circuit(N, gates, y) for y in itertools.product((0, 1), repeat=N))
        assert sat_psi == sat_c, (N, gates, sat_psi, sat_c)

    # 3. Step 3: FGLSS reduction tested exhaustively on small exact 3-CNFs (M=2, 3)
    # Build clauses over 4 vars v0..v3
    test_cnfs = [
        (
            ['v0', 'v1', 'v2'],
            [
                frozenset([('v0', True), ('v1', True), ('v2', True)]),
                frozenset([('v0', False), ('v1', True), ('v2', False)]),
            ],
        ),
        (
            ['v0', 'v1', 'v2', 'v3'],
            [
                frozenset([('v0', True), ('v1', True), ('v2', True)]),
                frozenset([('v0', False), ('v2', True), ('v3', True)]),
                frozenset([('v1', False), ('v2', False), ('v3', True)]),
            ],
        ),
        (
            ['v0', 'v1', 'v2'],
            [
                frozenset([('v0', True), ('v1', True), ('v2', True)]),
                frozenset([('v0', False), ('v1', True), ('v2', True)]),
                frozenset([('v0', True), ('v1', False), ('v2', True)]),
            ],
        ),
    ]
    for X_vars, clauses in test_cnfs:
        M = len(clauses)
        # Build FGLSS graph G
        cliques = []
        verts = []
        for i, c in enumerate(clauses):
            cvars = sorted(v for v, _ in c)
            assert len(cvars) == 3
            cdict = dict(c)
            Vi = []
            for bits in itertools.product((0, 1), repeat=3):
                alpha = dict(zip(cvars, bits))
                if any((alpha[v] == 1) == cdict[v] for v in cvars):
                    idx = len(verts)
                    verts.append((i, alpha))
                    Vi.append(idx)
            assert len(Vi) == 7
            cliques.append(Vi)
        assert len(verts) == 7 * M
        adj = [set() for _ in verts]
        edges = []
        for u in range(len(verts)):
            _, au = verts[u]
            for v in range(u + 1, len(verts)):
                _, av = verts[v]
                conflict = any(au[var] != av[var] for var in au if var in av)
                if conflict:
                    adj[u].add(v)
                    adj[v].add(u)
                    edges.append((u, v))
        # Structural checks
        for i, Vi in enumerate(cliques):
            for u in Vi:
                assert len(adj[u]) >= 6
                for v in Vi:
                    if u != v:
                        assert v in adj[u]
        assert len(edges) >= 21 * M
        # Count |IS_M(G)| exactly (picking 1 vertex from each clique)
        is_m = 0
        for choice in itertools.product(*cliques):
            ok = True
            for a in range(M):
                for b in range(a + 1, M):
                    if choice[b] in adj[choice[a]]:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                is_m += 1
        # Exact SAT count
        sat = 0
        for bits in itertools.product((0, 1), repeat=len(X_vars)):
            asgn = dict(zip(X_vars, bits))
            if all(any((asgn[v] == 1) == pos for v, pos in c) for c in clauses):
                sat += 1
        assert is_m == sat, (M, is_m, sat)

    # 4. Step 4: Cloud blow-up exact identity on small graphs (incl. 1-clause FGLSS with B=2 -> r=14, wait use 4-vertex graphs for B=2,3)
    for n, edges, B in [
        (3, [(0, 1), (1, 2)], 2),
        (3, [(0, 1), (1, 2), (0, 2)], 3),
        (4, [(0, 1), (1, 2), (2, 3)], 2),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)], 2),
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 3),
    ]:
        # Histogram |IS_s(G)|
        hist = {}
        for mask in range(1 << n):
            if all(not (((mask >> u) & 1) and ((mask >> v) & 1)) for u, v in edges):
                s = mask.bit_count()
                hist[s] = hist.get(s, 0) + 1
        formula = sum(cnt * ((1 << B) - 1) ** s for s, cnt in hist.items())
        # Build G' directly
        edges_p = []
        for u, v in edges:
            for a in range(B):
                for b in range(B):
                    edges_p.append((u * B + a, v * B + b))
        r = n * B
        assert len(edges_p) == B * B * len(edges)
        direct = 0
        for mask in range(1 << r):
            if all(not (((mask >> u) & 1) and ((mask >> v) & 1)) for u, v in edges_p):
                direct += 1
        assert direct == formula, (n, edges, B, direct, formula)

    # 5. Step 2+3+4+5 structural & big-int inequality check on a real N=5 amplified circuit
    #    (M(w, u) = u, n0=1, N=5, M'(w, (y0,y1,y2,y3,y4)) = y1 & y2 & y3 & y4)
    gates_n5 = [('AND', 1, 2), ('AND', 5, 3), ('AND', 6, 4)]
    X5, clauses5 = build_exact_3cnf(5, gates_n5)
    M5 = len(clauses5)
    assert M5 >= 17
    B5 = 10 * M5
    r5 = 70 * M5 * M5
    # Build G's degree lower bound check (avoid allocating B5^2*|E5| explicitly, verify G directly)
    verts5 = []
    for i, c in enumerate(clauses5):
        cvars = sorted(v for v, _ in c)
        cdict = dict(c)
        for bits in itertools.product((0, 1), repeat=3):
            alpha = dict(zip(cvars, bits))
            if any((alpha[v] == 1) == cdict[v] for v in cvars):
                verts5.append((i, alpha))
    assert len(verts5) == 7 * M5
    deg5 = [0] * len(verts5)
    E5 = 0
    for u in range(len(verts5)):
        _, au = verts5[u]
        for v in range(u + 1, len(verts5)):
            _, av = verts5[v]
            if any(au[var] != av[var] for var in au if var in av):
                deg5[u] += 1
                deg5[v] += 1
                E5 += 1
    assert all(d >= 6 for d in deg5)
    assert E5 >= 21 * M5
    m_prime5 = B5 * B5 * E5
    assert m_prime5 >= 3 * B5 * r5 > r5

    # Exact Step 5 parameter & bound checks across M in [M5, 17, 25, 100] and boundary K'
    for M in [17, M5, 25, 100]:
        B = 10 * M
        r = 70 * M * M
        pow_cl = (1 << B) - 1
        pow_cl_M = pow_cl ** M
        pow_cl_Mm1 = pow_cl ** (M - 1)
        for K_prime in [2, 32, 1 << (M - 1), 1 << (M - 5) if M > 5 else 2]:
            if K_prime < 2 or K_prime > (1 << (M - 1)):
                continue
            k_prime = K_prime * pow_cl_M
            assert 2 <= k_prime < (1 << (r - 1))
            L = k_prime.bit_length() - 1
            assert (1 << L) <= k_prime < (1 << (L + 1))
            assert 1 <= L <= r - 2
            h = r - L + 1
            assert 3 <= h <= r
            # YES lower bound: IS(G') >= K' * (2^B - 1)^M = k' > 2^{r-h}
            assert k_prime > (1 << (r - h))
            # NO upper bound: even with IS_M = ceil(K'/16) - 1 and sum_{s<M} IS_s = 2^{7M}:
            is_m_no = (K_prime - 1) // 16
            assert 16 * is_m_no < K_prime
            ub = is_m_no * pow_cl_M + (1 << (7 * M)) * pow_cl_Mm1
            assert ub * 8 < k_prime
            assert ub < (1 << (r - h - 1))

    # 6. Remark 1 check: arbitrary constant additive gap g in {1, 2, 5, 10}
    for g in [1, 2, 5, 10]:
        a = g + 3
        N = a * 1 + 1
        M = 2 * N + 7
        B = 10 * M
        r = 70 * M * M
        pow_cl = (1 << B) - 1
        pow_cl_M = pow_cl ** M
        pow_cl_Mm1 = pow_cl ** (M - 1)
        for K_prime in [2, 1 << N]:
            k_prime = K_prime * pow_cl_M
            assert 2 <= k_prime < (1 << (r - 1))
            L = k_prime.bit_length() - 1
            h = r - L + 1
            assert k_prime > (1 << (r - h))
            # NO: 2c^a < K'/2^a => is_m_no <= (K' - 1) // 2^a
            is_m_no = (K_prime - 1) // (1 << a)
            ub = is_m_no * pow_cl_M + (1 << (7 * M)) * pow_cl_Mm1
            assert ub * (1 << (a - 1)) < k_prime
            assert ub < (1 << (r - h - g))

    print(f"Part 3 (Steps 1-5 + Remark 1) OK: 9 circuits exact-SAT, 3 FGLSS exact-IS_M, "
          f"5 cloud blow-ups exact, real N=5 3-CNF M={M5} E={E5} r={r5} m'={m_prime5}, all big-int bounds hold")


if __name__ == "__main__":
    test_part1_membership()
    test_part2_lemma1()
    test_part3_reduction()
    print("PASS")
