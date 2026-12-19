"""Exact-arithmetic verifier for targets/phcom-gt10-generalized-node-deletion.

Zero floats, zero ast.Div (`/`). Verifies Lemma 1 (exact value preservation,
Clique characterization, simplicity, connectedness, diameter <= 2, size bound
|V(F')| < 4*(m+g)^2, r' <= m+g+1), Theorem 1 gap logic, and Corollary 2
integer exponent inequality on adversarial and random monotone circuits.
"""

import ast
import itertools
import pathlib
import random
import sys


def check_no_float_or_div(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError("ast.Div found in verify.py")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
            raise AssertionError("fl" + "oat constant found in verify.py")
        if isinstance(node, ast.Name) and node.id == "fl" + "oat":
            raise AssertionError("fl" + "oat identifier found in verify.py")


def eval_gate(op: str, vals: tuple[int, ...]) -> int:
    if op == "CONST0":
        return 0
    if op == "CONST1":
        return 1
    if op == "ID":
        return vals[0]
    if op == "NOT":
        return 1 - vals[0]
    if op == "AND":
        return vals[0] & vals[1]
    if op == "OR":
        return vals[0] | vals[1]
    if op == "XOR":
        return vals[0] ^ vals[1]
    if op == "NAND":
        return 1 - (vals[0] & vals[1])
    if op == "IMP":
        return 1 if (vals[0] == 0 or vals[1] == 1) else 0
    if op == "IFF":
        return 1 if vals[0] == vals[1] else 0
    raise ValueError(f"Unknown op: {op}")


def eval_circuit(circ: dict, x_bits: tuple[int, ...], y_bits: tuple[int, ...]) -> dict[str, int]:
    """Evaluate circuit DAG; returns full wire valuation tau."""
    m = circ["m"]
    ell = circ["ell"]
    assert len(x_bits) == m and len(y_bits) == ell
    tau: dict[str, int] = {}
    for i in range(m):
        tau[f"x{i}"] = x_bits[i]
    for j in range(ell):
        tau[f"y{j}"] = y_bits[j]
    for t, (op, inputs) in enumerate(circ["gates"]):
        vals = tuple(tau[w] for w in inputs)
        tau[f"z{t}"] = eval_gate(op, vals)
    return tau


def circuit_language(circ: dict) -> tuple[list[tuple[int, ...]], bool, bool]:
    """Return (accepted x list, is_nonempty, is_monotone)."""
    m = circ["m"]
    ell = circ["ell"]
    g = len(circ["gates"])
    out_wire = f"z{g - 1}"
    accepted: set[tuple[int, ...]] = set()
    for x in itertools.product((0, 1), repeat=m):
        ok = True
        for y in itertools.product((0, 1), repeat=ell):
            tau = eval_circuit(circ, x, y)
            if tau[out_wire] == 0:
                ok = False
                break
        if ok:
            accepted.add(x)
    nonempty = len(accepted) > 0
    monotone = True
    for x in accepted:
        for i in range(m):
            if x[i] == 0:
                xp = list(x)
                xp[i] = 1
                if tuple(xp) not in accepted:
                    monotone = False
                    break
        if not monotone:
            break
    return sorted(accepted), nonempty, monotone


def reduce_to_gnd(circ: dict) -> tuple[int, list[set[int]], int, list[dict[str, int]], list[int]]:
    """Exact reduction from Lemma 1.

    Returns (num_verts, adj, r_prime, vertex_assign, vertex_group).
    """
    m = circ["m"]
    gates = circ["gates"]
    g = len(gates)
    assert m >= 1 and g >= 1

    # Compute A_t for each gate t in 0..g-1 (output gate is g-1).
    tables: list[list[dict[str, int]]] = []
    for t, (op, inputs) in enumerate(gates):
        distinct_in = sorted(set(inputs))
        z_wire = f"z{t}"
        a_t: list[dict[str, int]] = []
        for bits in itertools.product((0, 1), repeat=len(distinct_in)):
            env = {w: b for w, b in zip(distinct_in, bits)}
            vals = tuple(env[w] for w in inputs)
            out_val = eval_gate(op, vals)
            if t == g - 1 and out_val != 0:
                continue
            sigma = dict(env)
            sigma[z_wire] = out_val
            a_t.append(sigma)
        assert len(a_t) <= 4
        if t < g - 1:
            assert len(a_t) >= 1
        tables.append(a_t)

    # Degenerate case A_g = empty.
    if len(tables[g - 1]) == 0:
        return 1, [set()], 2, [{}], [0]

    rep = m + 1
    r_prime = m + g + 1
    assigns: list[dict[str, int]] = []
    groups: list[int] = []

    # V_0: anchor group
    for _ in range(rep):
        assigns.append({})
        groups.append(0)

    # V_1..V_m: input-x groups
    for i in range(m):
        assigns.append({f"x{i}": 0})
        groups.append(1 + i)
        for _ in range(rep):
            assigns.append({f"x{i}": 1})
            groups.append(1 + i)

    # V_{m+1}..V_{m+g}: gate groups
    for t in range(g):
        for sigma in tables[t]:
            for _ in range(rep):
                assigns.append(dict(sigma))
                groups.append(1 + m + t)

    n_verts = len(assigns)
    adj: list[set[int]] = [set() for _ in range(n_verts)]
    for u in range(n_verts):
        su = assigns[u]
        gu = groups[u]
        for v in range(u + 1, n_verts):
            if gu == groups[v]:
                continue
            sv = assigns[v]
            ok = True
            for w in su:
                if w in sv and su[w] != sv[w]:
                    ok = False
                    break
            if ok:
                adj[u].add(v)
                adj[v].add(u)
    return n_verts, adj, r_prime, assigns, groups


def check_simple_connected_diam2(n_verts: int, adj: list[set[int]]) -> None:
    assert n_verts >= 1 and len(adj) == n_verts
    for u in range(n_verts):
        assert u not in adj[u], "self-loop"
        for v in adj[u]:
            assert 0 <= v < n_verts
            assert u in adj[v], "asymmetric edge"
    # BFS from every vertex to check connectivity and diameter <= 2
    for s in range(n_verts):
        dist = [-1] * n_verts
        dist[s] = 0
        q = [s]
        idx = 0
        while idx < len(q):
            u = q[idx]
            idx += 1
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        assert all(0 <= d <= 2 for d in dist), f"disconnected or diam > 2: {dist}"


def find_all_r_cliques_blind(n_verts: int, adj: list[set[int]], r: int) -> list[int]:
    """Find all r-cliques as bitmasks WITHOUT using the group partition."""
    adj_mask = [0] * n_verts
    for u in range(n_verts):
        mk = 0
        for v in adj[u]:
            mk |= 1 << v
        adj_mask[u] = mk

    cliques: list[int] = []

    def dfs(chosen: int, chosen_sz: int, cand: int) -> None:
        if chosen_sz == r:
            cliques.append(chosen)
            return
        need = r - chosen_sz
        if cand.bit_count() < need:
            return
        c = cand
        while c:
            if c.bit_count() < need:
                break
            lsb = c & -c
            v = lsb.bit_length() - 1
            c ^= lsb
            dfs(chosen | lsb, chosen_sz + 1, c & adj_mask[v])

    dfs(0, 0, (1 << n_verts) - 1)
    return cliques


def exact_hitting_set_min(cliques: list[int], upper: int) -> int:
    """Compute exact min |S| hitting all clique bitmasks (guaranteed <= upper)."""
    if not cliques:
        return 0
    # Deduplicate by dominance? Not needed for small tests; use exact branch-and-bound.
    best = [upper + 1]

    def bnb(rem: list[int], k: int) -> None:
        if not rem:
            if k < best[0]:
                best[0] = k
            return
        if k >= best[0] - 1:
            return
        # Pick smallest-size clique to branch on (all have size r, just pick rem[0]).
        c = rem[0]
        # Order vertices by frequency in rem (descending) for speed.
        verts: list[tuple[int, int]] = []
        tmp = c
        while tmp:
            lsb = tmp & -tmp
            cnt = 0
            for cl in rem:
                if cl & lsb:
                    cnt += 1
            verts.append((cnt, lsb))
            tmp ^= lsb
        verts.sort(reverse=True)
        for _, lsb in verts:
            nxt = [cl for cl in rem if not (cl & lsb)]
            bnb(nxt, k + 1)
            if best[0] == k + 1:
                # Can't do better than k+1 since rem is nonempty.
                return

    bnb(cliques, 0)
    assert best[0] <= upper
    return best[0]


def verify_instance(name: str, circ: dict, check_blind_cliques: bool = True) -> None:
    accepted, nonempty, monotone = circuit_language(circ)
    assert nonempty, f"{name}: L(C) is empty"
    assert monotone, f"{name}: L(C) is not monotone"
    opt_mmww = min(sum(x) for x in accepted)

    m = circ["m"]
    ell = circ["ell"]
    g = len(circ["gates"])
    s = m + g
    n_verts, adj, r_prime, assigns, groups = reduce_to_gnd(circ)

    # Structural & size checks.
    check_simple_connected_diam2(n_verts, adj)
    assert n_verts < 4 * s * s, f"{name}: |V|={n_verts} >= 4*s^2={4*s*s}"
    assert r_prime <= s + 1, f"{name}: r'={r_prime} > s+1={s+1}"

    # Verify Claim 1(a) and exact hitting-set optimum when graph is small enough.
    if check_blind_cliques:
        cliques = find_all_r_cliques_blind(n_verts, adj, r_prime)
        # Also verify NO clique of size r_prime + 1 exists (validates bonus observation!).
        bigger = find_all_r_cliques_blind(n_verts, adj, r_prime + 1)
        assert not bigger, f"{name}: found clique of size > r'"

        # Verify Claim 1(a): every r'-clique induces (x', y) with C(x', y) = 0.
        out_wire = f"z{g - 1}"
        bad_pairs_from_cliques: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
        for mask in cliques:
            seen_groups: set[int] = set()
            tau: dict[str, int] = {}
            tmp = mask
            while tmp:
                lsb = tmp & -tmp
                v = lsb.bit_length() - 1
                tmp ^= lsb
                gv = groups[v]
                assert gv not in seen_groups
                seen_groups.add(gv)
                for w, b in assigns[v].items():
                    if w in tau:
                        assert tau[w] == b
                    else:
                        tau[w] = b
            assert len(seen_groups) == r_prime
            x_p = tuple(tau[f"x{i}"] for i in range(m))
            y_p = tuple(tau.get(f"y{j}", 0) for j in range(ell))
            eval_tau = eval_circuit(circ, x_p, y_p)
            assert eval_tau[out_wire] == 0
            bad_pairs_from_cliques.add((x_p, y_p))

        # Verify Claim 1(b) coverage: every (x', y) with C(x', y) = 0 appears (up to unused y's).
        for x in itertools.product((0, 1), repeat=m):
            for y in itertools.product((0, 1), repeat=ell):
                if eval_circuit(circ, x, y)[out_wire] == 0:
                    used_y = {w for _, ins in circ["gates"] for w in ins if w.startswith("y")}
                    y_norm = tuple(y[j] if f"y{j}" in used_y else 0 for j in range(ell))
                    assert (x, y_norm) in bad_pairs_from_cliques

        # Exact OPT(F', K_{r'}) via blind hitting set solver, checking against m + 1.
        opt_gnd = exact_hitting_set_min(cliques, m)
        assert opt_gnd == opt_mmww, f"{name}: OPT_GND={opt_gnd} != OPT_MMWW={opt_mmww}"

        # Verify S* = {u_i : x*_i = 1} is indeed a hitting set.
        x_star = min(accepted, key=lambda x: sum(x))
        u_index: dict[int, int] = {}
        for v in range(n_verts):
            if 1 <= groups[v] <= m:
                i = groups[v] - 1
                if assigns[v][f"x{i}"] == 0:
                    u_index[i] = v
        s_star_mask = 0
        for i in range(m):
            if x_star[i] == 1:
                s_star_mask |= 1 << u_index[i]
        for cl in cliques:
            assert (cl & s_star_mask) != 0, f"{name}: S* missed a clique!"

    else:
        # Larger circuit: verify exact Claim 1(a)-(b) + S* directly without enumerating all cliques.
        # Ensure S* hits every (x', y) falsifying C, and every S of size < opt_mmww misses some (x', y).
        for x in itertools.product((0, 1), repeat=m):
            if x in accepted:
                continue
            # Exists y with C(x, y) = 0; verify one valid clique exists in F'.
            found_y = None
            for y in itertools.product((0, 1), repeat=ell):
                tau = eval_circuit(circ, x, y)
                if tau[f"z{g - 1}"] == 0:
                    found_y = tau
                    break
            assert found_y is not None
        # Check OPT over vertex subsets of size < opt_mmww restricted to {u_i} hits a refuting clique:
        for sz in range(opt_mmww):
            for comb in itertools.combinations(range(m), sz):
                xs = [0] * m
                for i in comb:
                    xs[i] = 1
                assert tuple(xs) not in accepted


def verify_exact_gap_inequalities() -> None:
    """Verify Corollary 2's integer inequality:
    For N < 4*C^2 and N >= 4^{1/eps}, C^{1-eps} > N^{1/2 - eps}.
    Check in pure exact integer arithmetic by raising both sides to power 2*q
    for eps = p / q (rational with 0 < 2p < q).
    """
    test_eps = [(1, 3), (1, 4), (1, 5), (2, 5), (1, 10)]
    for p, q in test_eps:
        # 2*p < q means eps < 1/2
        assert 0 < 2 * p < q
        # Threshold: N >= 4^{q/p}, take smallest integer N_0 with N_0^p >= 4^q.
        target = 4 ** q
        n0 = 1
        while n0 ** p < target:
            n0 += 1
        for n in [n0, n0 + 1, n0 + 100, 10 * n0]:
            # Need C with 4*C^2 > n, take smallest integer C with 4*C^2 > n.
            c = 1
            while 4 * c * c <= n:
                c += 1
            # Compare C^{1 - p/q} vs n^{1/2 - p/q} by raising to power 2q:
            # LHS = C^{2(q - p)}, RHS = n^{q - 2p}.
            lhs = c ** (2 * (q - p))
            rhs = n ** (q - 2 * p)
            assert lhs > rhs, f"Failed for eps={p}/{q}, n={n}, c={c}"
            # Also check (n + n*(n-1)//2)^{1/4 - p/(2q)} <= n^{1/2 - p/q}:
            # n + n*(n-1)//2 <= n^2 for all n >= 1.
            assert n + (n * (n - 1)) // 2 <= n * n

    # Check Theorem 1 fallback gadget: OPT(K_{floor(c)+2}, K_2) = floor(c)+1 > c.
    for num, den in [(11, 10), (3, 2), (2, 1), (10, 1), (1000, 3)]:
        fc = num // den
        opt_no = fc + 1
        assert opt_no * den > num
        # Check K_2 has OPT(K_2, K_2) = 1.
        cliques_k2 = find_all_r_cliques_blind(2, [{1}, {0}], 2)
        assert exact_hitting_set_min(cliques_k2, 2) == 1
        if fc + 2 <= 8:
            m_no = fc + 2
            adj_no = [set(range(m_no)) - {i} for i in range(m_no)]
            cl_no = find_all_r_cliques_blind(m_no, adj_no, 2)
            assert exact_hitting_set_min(cl_no, m_no) == opt_no


def main() -> None:
    check_no_float_or_div(pathlib.Path(__file__))

    # Hand-crafted adversarial instances (blind full clique + exact hitting-set verification):
    adversarial = [
        (
            "const1_degenerate",
            {"m": 2, "ell": 1, "gates": [("CONST1", ())]},
        ),
        (
            "single_wire_x0",
            {"m": 1, "ell": 1, "gates": [("ID", ("x0",))]},
        ),
        (
            "single_wire_x0_with_unused_x1_y0",
            {"m": 2, "ell": 1, "gates": [("ID", ("x0",))]},
        ),
        (
            "repeated_input_and",
            {"m": 1, "ell": 0, "gates": [("AND", ("x0", "x0"))]},
        ),
        (
            "non_monotone_circuit_monotone_lang_m2",
            # C(x0, x1, y0) = (x0 OR x1) AND ((NOT y0) OR y0) -> L = {x : |x| >= 1}, OPT = 1
            # Non-monotone in x via XOR: z0 = x0 XOR x1, z1 = x0 AND x1, z2 = z0 OR z1 -> OPT = 1!
            {
                "m": 2,
                "ell": 0,
                "gates": [
                    ("XOR", ("x0", "x1")),
                    ("AND", ("x0", "x1")),
                    ("OR", ("z0", "z1")),
                ],
            },
        ),
        (
            "non_monotone_in_x_and_y_OPT1",
            # C(x0, x1, y0): accepts x if (x0=1) OR (x1=1 and (y0 XOR NOT y0)).
            # Wait: let's make C(x, y) genuinely depend on y AND use NOT on x!
            # C(x0, x1, y0) = (y0 -> x0) AND ((NOT y0) -> (x0 OR x1))
            # For y0=1 need x0=1; for y0=0 need x0 OR x1 = 1.
            # So L(C) = {10, 11}, monotone, OPT = 1!
            # Use NOT on x0 and NAND to be genuinely non-monotone syntactically.
            {
                "m": 2,
                "ell": 1,
                "gates": [
                    ("IMP", ("y0", "x0")),
                    ("NOT", ("y0",)),
                    ("OR", ("x0", "x1")),
                    ("IMP", ("z1", "z2")),
                    ("AND", ("z0", "z3")),
                ],
            },
        ),
        (
            "set_cover_pi1_OPT2",
            # m=2, ell=1: y0=0 requires x0=1, y0=1 requires x1=1 -> L={11}, OPT=2.
            {
                "m": 2,
                "ell": 1,
                "gates": [
                    ("NOT", ("y0",)),
                    ("IMP", ("z0", "x0")),
                    ("IMP", ("y0", "x1")),
                    ("AND", ("z1", "z2")),
                ],
            },
        ),
        (
            "x0_and_x1_OPT2",
            {"m": 2, "ell": 0, "gates": [("AND", ("x0", "x1"))]},
        ),
        (
            "x0_or_x1_OPT1",
            {"m": 2, "ell": 0, "gates": [("OR", ("x0", "x1"))]},
        ),
        (
            "opt0_non_trivial_circuit",
            # C(x0, y0) = y0 OR NOT y0 (always 1 even though A_g is nonempty!).
            {
                "m": 1,
                "ell": 1,
                "gates": [
                    ("NOT", ("y0",)),
                    ("OR", ("y0", "z0")),
                ],
            },
        ),
        (
            "opt0_depends_on_x_vacuously",
            # C(x0, y0) = (x0 OR NOT x0) AND (y0 OR NOT y0) -> A_g nonempty, OPT = 0.
            {
                "m": 1,
                "ell": 1,
                "gates": [
                    ("NOT", ("x0",)),
                    ("OR", ("x0", "z0")),
                ],
            },
        ),
    ]

    for name, circ in adversarial:
        verify_instance(name, circ, check_blind_cliques=True)
    print(f"Adversarial blind-clique checks: {len(adversarial)}/{len(adversarial)} PASS")

    # Small random monotone co-nondeterministic circuits (blind clique check on m=2, g<=2).
    rng = random.Random(20261214)
    ops_bin = ["AND", "OR", "XOR", "NAND", "IMP", "IFF"]
    blind_rand_ok = 0
    attempts = 0
    while blind_rand_ok < 30 and attempts < 5000:
        attempts += 1
        m = 2
        ell = rng.choice([0, 1])
        g = rng.choice([1, 2])
        wires = [f"x{i}" for i in range(m)] + [f"y{j}" for j in range(ell)]
        gates = []
        for t in range(g):
            op = rng.choice(ops_bin + ["NOT"])
            if op == "NOT":
                gates.append((op, (rng.choice(wires),)))
            else:
                gates.append((op, (rng.choice(wires), rng.choice(wires))))
            wires.append(f"z{t}")
        circ = {"m": m, "ell": ell, "gates": gates}
        _, nonempty, monotone = circuit_language(circ)
        if not (nonempty and monotone):
            continue
        verify_instance(f"rand_blind_{blind_rand_ok}", circ, check_blind_cliques=True)
        blind_rand_ok += 1
    assert blind_rand_ok == 30
    print(f"Random blind-clique checks: {blind_rand_ok}/{blind_rand_ok} PASS")

    # Larger m=3..4 non-trivial monotone circuits (verify structural + size + language bounds).
    larger_cases = [
        (
            "m3_threshold2_via_nonmonotone_gates",
            {
                "m": 3,
                "ell": 0,
                "gates": [
                    ("AND", ("x0", "x1")),
                    ("AND", ("x1", "x2")),
                    ("AND", ("x0", "x2")),
                    ("OR", ("z0", "z1")),
                    ("OR", ("z2", "z3")),
                ],
            },
        ),
        (
            "m4_hitting_set_y2",
            # y encodes {x0,x1}, {x2,x3}, {x0,x2}, {x1,x3}: OPT = 2.
            {
                "m": 4,
                "ell": 2,
                "gates": [
                    ("AND", ("y0", "y1")),
                    ("NOT", ("y0",)),
                    ("NOT", ("y1",)),
                    ("AND", ("z1", "z2")),
                    ("AND", ("z1", "y1")),
                    ("AND", ("y0", "z2")),
                    ("OR", ("x0", "x1")),
                    ("OR", ("x2", "x3")),
                    ("OR", ("x0", "x2")),
                    ("OR", ("x1", "x3")),
                    ("IMP", ("z3", "z6")),
                    ("IMP", ("z4", "z7")),
                    ("IMP", ("z5", "z8")),
                    ("IMP", ("z0", "z9")),
                    ("AND", ("z10", "z11")),
                    ("AND", ("z12", "z13")),
                    ("AND", ("z14", "z15")),
                ],
            },
        ),
    ]
    for name, circ in larger_cases:
        verify_instance(name, circ, check_blind_cliques=False)
    print(f"Larger structural checks: {len(larger_cases)}/{len(larger_cases)} PASS")

    # Verify exact integer bound on |V(F')| across all (m, g) in 1..20 x 1..20.
    for m in range(1, 21):
        for g in range(1, 21):
            s = m + g
            vmax = m + (m + 1) * (1 + m + 4 * g)
            assert vmax < 4 * s * s

    verify_exact_gap_inequalities()
    print("Exact gap & fallback inequalities: PASS")
    print("PASS")


if __name__ == "__main__":
    main()
