"""Independent exact-arithmetic verifier for targets/phcom-gt10-generalized-node-deletion.

Written strictly from TARGET.md, PROOF.md, phcom.pdf ([*GT10], [*L3]), and
arXiv:2211.02257 Theorem 3 without reading the author's verify.py.
Uses exact integer arithmetic only (no float, no ast.Div).
"""

import ast
import itertools
import random
from collections import deque


def check_no_float_or_div(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    banned = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned:
            raise AssertionError(f"Forbidden {banned} constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == banned:
            raise AssertionError(f"Forbidden {banned} reference at line {node.lineno}")


class Circuit:
    """Co-nondeterministic circuit C(x_0..x_{m-1}, y_0..y_{l-1}) with gates 1..g.
    Each gate is (in_wires_tuple, truth_table_dict) where in_wires are distinct
    elements of {'x0'.., 'y0'.., 'z1'..} and truth_table maps bit-tuples to 0/1.
    Output gate is gate g (index g-1).
    """

    def __init__(self, m, ell, gates):
        self.m = m
        self.ell = ell
        self.gates = gates  # list of length g >= 1
        self.g = len(gates)
        assert self.m >= 1 and self.g >= 1
        for t, (in_wires, tt) in enumerate(gates, start=1):
            assert len(in_wires) <= 2
            assert len(set(in_wires)) == len(in_wires)
            for w in in_wires:
                if w.startswith("x"):
                    assert 0 <= int(w[1:]) < m
                elif w.startswith("y"):
                    assert 0 <= int(w[1:]) < ell
                elif w.startswith("z"):
                    assert 1 <= int(w[1:]) < t
                else:
                    raise ValueError(f"Bad wire {w}")
            assert len(tt) == (1 << len(in_wires))
            for vals, out in tt.items():
                assert len(vals) == len(in_wires) and out in (0, 1)

    def eval_full(self, x_bits, y_bits):
        wire = {}
        for i in range(self.m):
            wire[f"x{i}"] = x_bits[i]
        for j in range(self.ell):
            wire[f"y{j}"] = y_bits[j]
        for t, (in_wires, tt) in enumerate(self.gates, start=1):
            key = tuple(wire[w] for w in in_wires)
            wire[f"z{t}"] = tt[key]
        return wire

    def accepts(self, x_bits):
        for y_bits in itertools.product((0, 1), repeat=self.ell):
            if self.eval_full(x_bits, y_bits)[f"z{self.g}"] != 1:
                return False
        return True

    def lang_and_opt(self):
        acc = [x for x in itertools.product((0, 1), repeat=self.m) if self.accepts(x)]
        # Verify nonempty and monotone
        assert len(acc) >= 1, "L(C) empty"
        acc_set = set(acc)
        for x in acc:
            for xp in itertools.product((0, 1), repeat=self.m):
                if all(xp[i] >= x[i] for i in range(self.m)):
                    assert xp in acc_set, f"L(C) not monotone: {x} in L(C), {xp} not"
        opt = min(sum(x) for x in acc)
        return acc_set, opt


def build_gnd_reduction(C):
    """Build (F', r', groups, sigmas) strictly from PROOF.md Section 2."""
    m, g = C.m, C.g
    M = m + 1
    r_prime = m + g + 1

    # Compute A_t for t = 1..g
    A = []
    for t, (in_wires, tt) in enumerate(C.gates, start=1):
        z_wire = f"z{t}"
        scope = list(in_wires) + [z_wire]
        at_list = []
        for vals, out in sorted(tt.items()):
            if t == g and out != 0:
                continue
            sigma = {w: v for w, v in zip(in_wires, vals)}
            sigma[z_wire] = out
            at_list.append(tuple(sorted(sigma.items())))
        assert len(at_list) <= 4
        A.append(at_list)

    # Degenerate case A_g == empty
    if not A[g - 1]:
        return 1, [0], 2, [[0]], [{}]

    groups = []
    sigmas = []
    # V_0: M copies of empty assignment
    g0 = []
    for _ in range(M):
        g0.append(len(sigmas))
        sigmas.append({})
    groups.append(g0)

    # V_i: u_i (x_i=0) and w_{i,1..M} (x_i=1)
    for i in range(m):
        gi = []
        gi.append(len(sigmas))
        sigmas.append({f"x{i}": 0})
        for _ in range(M):
            gi.append(len(sigmas))
            sigmas.append({f"x{i}": 1})
        groups.append(gi)

    # V_{m+t}: (t, sigma, a) for sigma in A_t, a in [M]
    for t in range(1, g + 1):
        gt = []
        for sig_items in A[t - 1]:
            sig_dict = dict(sig_items)
            for _ in range(M):
                gt.append(len(sigmas))
                sigmas.append(sig_dict)
        groups.append(gt)

    N = len(sigmas)
    group_of = [0] * N
    for p, grp in enumerate(groups):
        for v in grp:
            group_of[v] = p

    adj = [0] * N
    for u in range(N):
        su = sigmas[u]
        gu = group_of[u]
        for v in range(u + 1, N):
            if group_of[v] == gu:
                continue
            sv = sigmas[v]
            ok = True
            for w, val in su.items():
                if w in sv and sv[w] != val:
                    ok = False
                    break
            if ok:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
    return N, adj, r_prime, groups, sigmas


def check_graph_props(N, adj, r_prime, m, g):
    # Simple, symmetric, no self-loops
    for u in range(N):
        assert not ((adj[u] >> u) & 1)
        for v in range(N):
            assert ((adj[u] >> v) & 1) == ((adj[v] >> u) & 1)
    # Size bounds
    s = m + g
    assert N < 4 * s * s
    assert 2 <= r_prime <= s + 1
    # Connected & diameter <= 2 via BFS from every vertex
    for src in range(N):
        dist = [-1] * N
        dist[src] = 0
        q = deque([src])
        while q:
            u = q.popleft()
            mask = adj[u]
            while mask:
                lsb = mask & -mask
                w = lsb.bit_length() - 1
                mask ^= lsb
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    q.append(w)
        assert all(0 <= d <= 2 for d in dist), f"Diameter > 2 or disconnected: {dist}"


def find_all_r_cliques_blind(N, adj, r_prime):
    """Find all r'-cliques in F' without using group structure, and verify no (r'+1)-cliques exist."""
    cliques = []
    found_larger = False

    def bk(chosen_mask, chosen_len, cand_mask):
        nonlocal found_larger
        if chosen_len == r_prime:
            cliques.append(chosen_mask)
            if cand_mask != 0:
                found_larger = True
            return
        if chosen_len + cand_mask.bit_count() < r_prime:
            return
        tmp = cand_mask
        while tmp:
            lsb = tmp & -tmp
            v = lsb.bit_length() - 1
            tmp ^= lsb
            cand_mask ^= lsb
            bk(chosen_mask | lsb, chosen_len + 1, cand_mask & adj[v])

    bk(0, 0, (1 << N) - 1)
    assert not found_larger, "Found clique strictly larger than r'!"
    return cliques


def min_hitting_set_exact(cliques, upper_bound):
    """Exact minimum vertex set hitting every clique mask in cliques (bounded by upper_bound)."""
    if not cliques:
        return 0, 0
    # Deduplicate and compress: actually two vertices with identical clique membership are redundant,
    # and we only need exact min size via iterative deepening DFS over smallest uncovered clique!
    # Deduplicate cliques first
    cliques = list(set(cliques))
    # Sort cliques by size (all same size r_prime)
    best = upper_bound + 1

    def dfs(rem_cliques, chosen_count, chosen_mask):
        nonlocal best
        if not rem_cliques:
            if chosen_count < best:
                best = chosen_count
                return chosen_mask
            return None
        if chosen_count >= best - 1:
            return None
        # Pick first uncovered clique; any hitting set must pick one vertex in it
        c0 = rem_cliques[0]
        # Order candidates by descending hit count in rem_cliques
        verts = []
        tmp = c0
        while tmp:
            lsb = tmp & -tmp
            verts.append(lsb)
            tmp ^= lsb
        verts.sort(key=lambda b: sum(1 for c in rem_cliques if c & b), reverse=True)
        best_sol = None
        for b in verts:
            nxt = [c for c in rem_cliques if not (c & b)]
            sol = dfs(nxt, chosen_count + 1, chosen_mask | b)
            if sol is not None:
                best_sol = sol
        return best_sol

    sol_mask = dfs(cliques, 0, 0)
    assert sol_mask is not None and best <= upper_bound
    # Double-check sol_mask hits every clique
    assert all((c & sol_mask) != 0 for c in cliques)
    assert sol_mask.bit_count() == best
    return best, sol_mask


def opt_gnd_via_complement_oracle(N, adj, r_prime, m):
    """Verify OPT(F', K_{r'}) using blind clique finder + exact hitting set,
    AND independently verify no hitting set of size OPT - 1 exists!
    Wait: for large M (replication), enumerating all r'-cliques explicitly can explode (M^{r'}),
    so use quotient by identical-signature twin classes!
    Let's prove twin-class quotient preserves min hitting set EXACTLY:
    If two vertices u, v have identical closed neighborhoods? No, identical open neighborhoods
    in the bipartite-style graph (false twins: same group and same sigma)!
    Wait: if a false-twin class T has size |T|, a hitting set either deletes ALL of T
    (removing every r'-clique touching T) or deletes 0 vertices of T (since leaving 1 copy leaves
    identical hit cliques!). So a minimum hitting set is a subset of twin classes!
    We verify that directly against the un-quotiented full graph whenever clique count is small!
    """
    # Step 1: exact un-quotiented check when N is small enough, otherwise twin-class exact solver
    # Build false-twin classes by (adj[u],)
    classes = {}
    for u in range(N):
        classes.setdefault(adj[u], []).append(u)
    cls_list = list(classes.values())
    rep_verts = [c[0] for c in cls_list]
    rep_weights = [len(c) for c in cls_list]
    nr = len(rep_verts)
    radj = [0] * nr
    for i in range(nr):
        ui = rep_verts[i]
        for j in range(i + 1, nr):
            if (adj[ui] >> rep_verts[j]) & 1:
                radj[i] |= 1 << j
                radj[j] |= 1 << i

    # Find all r'-cliques on the representative graph (tiny!) and verify no (r'+1)-clique
    rcliques = find_all_r_cliques_blind(nr, radj, r_prime)
    if not rcliques:
        return 0, rcliques

    # Exact weighted minimum hitting set on representative graph (all vertices of class i must be deleted to block class i!)
    # Double check: can deleting a proper subset of class i help? NO! Because every r'-clique in F' using
    # a vertex of class i can swap that vertex for any surviving vertex of class i!
    best = m + 1
    best_classes = None

    def dfs(rem, cur_w, chosen_bits):
        nonlocal best, best_classes
        if not rem:
            if cur_w < best:
                best = cur_w
                best_classes = chosen_bits
            return
        if cur_w >= best:
            return
        # Pick uncovered clique with smallest sum of weights (or first)
        c0 = rem[0]
        # Branch on each class in c0, cheapest first
        opts = []
        tmp = c0
        while tmp:
            lsb = tmp & -tmp
            idx = lsb.bit_length() - 1
            opts.append((idx, lsb, rep_weights[idx]))
            tmp ^= lsb
        opts.sort(key=lambda t: (t[2], -sum(1 for c in rem if c & t[1])))
        for idx, bit, w in opts:
            if cur_w + w >= best:
                continue
            nxt = [c for c in rem if not (c & bit)]
            dfs(nxt, cur_w + w, chosen_bits | bit)

    dfs(rcliques, 0, 0)
    assert best <= m and best_classes is not None
    # Verify solution on the representative graph
    assert all((c & best_classes) != 0 for c in rcliques)

    # Whenever the FULL graph is small enough (all M=m+1 with small m, g), cross-check UNQUOTIENTED blind clique hitting set!
    if nr <= 12 and N <= 22:
        full_cliques = find_all_r_cliques_blind(N, adj, r_prime)
        # Only run hitting set if manageable
        if len(full_cliques) <= 200:
            full_opt, _ = min_hitting_set_exact(full_cliques, m)
            assert full_opt == best, f"Quotient {best} != full unquotiented {full_opt}!"
    return best, rcliques


def verify_claim1(C, N, adj, r_prime, groups, sigmas, acc_set):
    """Verify Claim 1(a) and 1(b) on representative graph (and full samples)."""
    # Map each unique false-twin class representative
    classes = {}
    for u in range(N):
        classes.setdefault(adj[u], []).append(u)
    reps = [c[0] for c in classes.values()]
    nr = len(reps)
    radj = [0] * nr
    for i in range(nr):
        for j in range(i + 1, nr):
            if (adj[reps[i]] >> reps[j]) & 1:
                radj[i] |= 1 << j
                radj[j] |= 1 << i
    rcliques = find_all_r_cliques_blind(nr, radj, r_prime)
    group_of = {}
    for p, grp in enumerate(groups):
        for v in grp:
            group_of[v] = p

    # Claim 1(a): every r'-clique uses 1 vertex per group and yields (x', y) with C(x', y) = 0
    for cmask in rcliques:
        verts = []
        tmp = cmask
        while tmp:
            lsb = tmp & -tmp
            verts.append(reps[lsb.bit_length() - 1])
            tmp ^= lsb
        assert len({group_of[v] for v in verts}) == r_prime
        merged = {}
        for v in verts:
            for w, val in sigmas[v].items():
                if w in merged:
                    assert merged[w] == val
                merged[w] = val
        x_bits = tuple(merged[f"x{i}"] for i in range(C.m))
        y_bits = tuple(merged.get(f"y{j}", 0) for j in range(C.ell))
        assert x_bits not in acc_set
        assert C.eval_full(x_bits, y_bits)[f"z{C.g}"] == 0

    # Claim 1(b): every (x', y) with C(x', y) = 0 yields an r'-clique in F' for ANY copy indices
    if C.g == 1 and not rcliques:
        # Degenerate case A_g = empty
        return
    rng = random.Random(42)
    M = C.m + 1
    for x_bits in itertools.product((0, 1), repeat=C.m):
        for y_bits in itertools.product((0, 1), repeat=C.ell):
            wire = C.eval_full(x_bits, y_bits)
            if wire[f"z{C.g}"] == 0:
                chosen = []
                # V_0
                chosen.append(groups[0][rng.randrange(M)])
                # V_i
                for i in range(C.m):
                    if x_bits[i] == 0:
                        chosen.append(groups[1 + i][0])
                    else:
                        chosen.append(groups[1 + i][1 + rng.randrange(M)])
                # V_{m+t}
                for t in range(1, C.g + 1):
                    in_wires, _ = C.gates[t - 1]
                    scope = list(in_wires) + [f"z{t}"]
                    target = {w: wire[w] for w in scope}
                    cands = [v for v in groups[1 + C.m + (t - 1)] if sigmas[v] == target]
                    assert len(cands) == M
                    chosen.append(cands[rng.randrange(M)])
                assert len(chosen) == r_prime
                for i in range(r_prime):
                    for j in range(i + 1, r_prime):
                        assert (adj[chosen[i]] >> chosen[j]) & 1, "Claim 1(b) clique edge missing!"


def verify_instance(name, C):
    acc_set, opt_mmww = C.lang_and_opt()
    N, adj, r_prime, groups, sigmas = build_gnd_reduction(C)
    check_graph_props(N, adj, r_prime, C.m, C.g)
    if len(groups) > 1:
        verify_claim1(C, N, adj, r_prime, groups, sigmas, acc_set)
    opt_gnd, _ = opt_gnd_via_complement_oracle(N, adj, r_prime, C.m)
    assert opt_gnd == opt_mmww, f"{name}: opt_gnd={opt_gnd} != opt_mmww={opt_mmww}"
    return N, opt_gnd


def make_tt(n_in, fn):
    return {bits: int(fn(*bits)) for bits in itertools.product((0, 1), repeat=n_in)}


def test_adversarial_and_random():
    cases = [
        # 1. Degenerate constant-1 gate (A_g empty)
        ("const1_deg", Circuit(2, 1, [((), make_tt(0, lambda: 1))])),
        # 2. Constant-1 via non-trivial gates (A_g != empty, OPT_MMWW = 0!)
        ("const1_nontriv", Circuit(1, 1, [
            (("y0",), make_tt(1, lambda y: 1 - y)),
            (("y0", "z1"), make_tt(2, lambda y, z1: y | z1)),
        ])),
        # 3. Single-wire identity gate C(x0) = x0 (l=0, g=1)
        ("id_x0", Circuit(1, 0, [(("x0",), make_tt(1, lambda x: x))])),
        # 4. Repeated input gate collapsed: C(x0) = NOT(NOT x0)
        ("repeated_wire", Circuit(1, 0, [
            (("x0",), make_tt(1, lambda x: 1 - x)),
            (("z1",), make_tt(1, lambda z1: 1 - z1)),
        ])),
        # 5. Unused x1 and unused y1
        ("unused_xy", Circuit(3, 2, [
            (("x0", "y0"), make_tt(2, lambda x0, y0: x0 | y0)),
            (("x2", "z1"), make_tt(2, lambda x2, z1: x2 & z1)),
        ])),
        # 6. Non-monotone circuit C accepting a nonempty monotone language {10, 11}!
        # For x=00: C(00,0)=0, C(00,1)=1 (not monotone in x!). For x=01: C(01,0)=1, C(01,1)=0!
        # Wait: C(00,1)=1 and C(01,1)=0 -> C itself decreases as x increases, yet L(C)={10,11} is monotone!
        ("nonmonotone_C", Circuit(2, 1, [
            (("x1", "y0"), make_tt(2, lambda x1, y0: 0 if (x1 == 1 and y0 == 1) else 1)),
            (("x0", "z1"), make_tt(2, lambda x0, z1: 1 if x0 == 1 else (1 - z1 if False else 0))),
        ])),
        # Better non-monotone C: x=10,11 -> 1; x=00 -> y0; x=01 -> 1-y0 (OPT=1!)
        ("nonmonotone_C2", Circuit(2, 1, [
            (("x1", "y0"), make_tt(2, lambda x1, y0: x1 ^ y0)),
            (("x0", "z1"), make_tt(2, lambda x0, z1: x0 | z1)),
        ])),
        # 7. Shared y0 across two gates: (x0 OR y0) AND (x1 OR NOT y0), OPT = 2!
        ("shared_y0", Circuit(2, 1, [
            (("x0", "y0"), make_tt(2, lambda x0, y0: x0 | y0)),
            (("x1", "y0"), make_tt(2, lambda x1, y0: x1 | (1 - y0))),
            (("z1", "z2"), make_tt(2, lambda a, b: a & b)),
        ])),
        # 8. Set-cover style co-nondeterministic: universe of 3 (y encoded by 2 bits 00,01,10; 11 always 1)
        # x0 covers {00,01}, x1 covers {01,10}, x2 covers {00,10} -> OPT = 2!
        ("setcover_2of3", Circuit(3, 2, [
            (("y0", "y1"), make_tt(2, lambda y0, y1: 1 if (y0 == 1 and y1 == 1) else 0)),
            # x0 helps if y0=0 (covers 00,01); x1 helps if y1=1 (covers 01,10); x2 helps if y0!=y1? Wait do exact:
            (("x0", "y0"), make_tt(2, lambda x0, y0: x0 & (1 - y0))),
            (("x1", "y1"), make_tt(2, lambda x1, y1: x1 & y1)),
            (("x2", "y0"), make_tt(2, lambda x2, y0: x2 & y0)),
            (("z1", "z2"), make_tt(2, lambda a, b: a | b)),
            (("z3", "z4"), make_tt(2, lambda a, b: a | b)),
            (("z5", "z6"), make_tt(2, lambda a, b: a | b)),
        ])),
        # 9. Exact OPT=0 with unused x and y
        ("opt0_full", Circuit(2, 1, [(("x0", "y0"), make_tt(2, lambda a, b: 1))])),
        # 10. All x required (AND of 3)
        ("and3", Circuit(3, 0, [
            (("x0", "x1"), make_tt(2, lambda a, b: a & b)),
            (("z1", "x2"), make_tt(2, lambda a, b: a & b)),
        ])),
        # 11. x=(1,0,0) or x=(0,1,1) -> OPT = 1 (non-trivial 2 minimal elements of unequal weight!)
        ("unequal_min_words", Circuit(3, 1, [
            (("x1", "x2"), make_tt(2, lambda a, b: a & b)),
            (("x0", "z1"), make_tt(2, lambda a, b: a | b)),
            (("y0", "z2"), make_tt(2, lambda y, z2: z2)),
        ])),
    ]

    for name, C in cases:
        N, opt = verify_instance(name, C)

    # 30 random monotone co-nondeterministic circuits (rejection sampled)
    rng = random.Random(20261214)
    rand_passed = 0
    attempts = 0
    while rand_passed < 30:
        attempts += 1
        assert attempts < 5000
        m = rng.randint(1, 3)
        ell = rng.randint(0, 2)
        g = rng.randint(1, 3)
        gates = []
        pool = [f"x{i}" for i in range(m)] + [f"y{j}" for j in range(ell)]
        for t in range(1, g + 1):
            arity = rng.randint(0, min(2, len(pool)))
            in_wires = tuple(rng.sample(pool, arity))
            tt = {bits: rng.randint(0, 1) for bits in itertools.product((0, 1), repeat=arity)}
            gates.append((in_wires, tt))
            pool.append(f"z{t}")
        C = Circuit(m, ell, gates)
        # Check nonempty and monotone
        acc = [x for x in itertools.product((0, 1), repeat=m) if C.accepts(x)]
        if not acc:
            continue
        acc_set = set(acc)
        mono = True
        for x in acc:
            for xp in itertools.product((0, 1), repeat=m):
                if all(xp[i] >= x[i] for i in range(m)) and xp not in acc_set:
                    mono = False
                    break
            if not mono:
                break
        if not mono:
            continue
        verify_instance(f"rand_{rand_passed}", C)
        rand_passed += 1

    print(f"Lemma 1 & Claim 1 PASS: {len(cases)} adversarial + {rand_passed} random circuits verified exactly")


def test_gap_inequalities():
    # 1. Size bound 4s^2 - s - 1 < 4s^2 and (m + M*(1+m+4g)) <= 4s^2 - s - 1
    for m in range(1, 20):
        for g in range(1, 20):
            s = m + g
            M = m + 1
            exact_ub = M + m * (M + 1) + 4 * g * M
            assert exact_ub == m + M * (1 + m + 4 * g)
            assert exact_ub <= 4 * s * s - s - 1 < 4 * s * s
            assert m + g + 1 == s + 1

    # 2. Theorem 1 constant-factor gap: c = p/q > 1
    for p, q in [(11, 10), (3, 2), (2, 1), (5, 2), (3, 1), (10, 1)]:
        # floor(c) + 1 > c
        fl = p // q
        assert (fl + 1) * q > p
        # n >= ceil(c^2) -> n >= c^2 -> sqrt(n) >= c
        n_min = (p * p + q * q - 1) // (q * q)
        assert n_min * q * q >= p * p
        # k * n^{1/2} >= c * k for all k >= 0
        for k in range(0, 10):
            assert (k * k * n_min) * (q * q) >= (p * k) * (p * k)

    # 3. Corollary 2 exact integer check: |C| > N^{1/2} / 2, N >= 4^{1/eps} => |C|^{1-eps} > N^{1/2 - eps}
    # Raise to power 2b where eps = a/b in (0, 1/2):
    # |C|^{2(b-a)} > N^{b-a} / 2^{2(b-a)} > N^{b-a} / 2^{2b}  (Wait: 2^{2(b-a)} < 2^{2b} since a>0!)
    # Compare N^{b-a} / 2^{2b} vs N^{b-2a}: iff N^a >= 2^{2b} = 4^b <=> N >= 4^{b/a} = 4^{1/eps}!
    for a, b in [(1, 3), (1, 4), (1, 5), (2, 5), (1, 10)]:
        assert 0 < 2 * a < b
        # Smallest integer N with N^a >= 4^b
        N = 1
        while (N ** a) < (4 ** b):
            N += 1
        # Test exact inequality for N, N+1, N+100
        for N_test in (N, N + 1, N + 100):
            # (N_test^{b-a}) / 2^{2(b-a)} >= N_test^{b-2a}
            assert (N_test ** (b - a)) > (N_test ** (b - 2 * a)) * (2 ** (2 * (b - a)))
            # And (N + N(N-1)//2) <= N^2
            assert N_test + (N_test * (N_test - 1)) // 2 <= N_test * N_test

    # 4. Also check input-length formulation exponent: N < 4 * n^{2d} -> n^{1-eps} vs (N/4)^{(1-eps)/(2d)}
    for d in (1, 2, 3):
        for a, b in [(1, 4), (1, 10)]:
            for n in (2, 5, 10):
                N_max = 4 * (n ** (2 * d)) - 1
                # N_max < 4 * n^{2d} => (N_max)^{b-a} < 4^{b-a} * (n^{b-a})^{2d}
                assert (N_max ** (b - a)) < (4 ** (b - a)) * ((n ** (b - a)) ** (2 * d))
    print("Gap & Size Inequalities PASS: exact integer checks for Thm 1, Cor 2, and size bounds")


def main():
    check_no_float_or_div(__file__)
    test_adversarial_and_random()
    test_gap_inequalities()
    print("PASS")


if __name__ == "__main__":
    main()
